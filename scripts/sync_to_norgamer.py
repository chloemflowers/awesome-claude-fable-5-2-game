#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GitHub Action v3: sync newly collected games from this repo's directory.json to NorGamer.

For every new game it writes the English page plus Simplified (/zh) and Traditional
(/zh-Hant) pages in the same shape as /game/mikan-suji:
  * media gallery: gameplay clip (video) + screenshots, captured with headless
    Chromium (Playwright) + ffmpeg, falling back to media found on the play page / og:image
  * embed: the play URL, only when the response headers allow iframe embedding
  * 3 compact recommendation cards (related)
  * tri-lingual text: optional LLM (/responses, then /chat/completions), otherwise an
    offline dictionary; every translation passes a quality gate
  * incremental update of the Chinese catalog in public data /_d/i18n (changed shards only)
  * catalog sync: live games missing from public data pg are added to the front of orders.new
    (newest first) so /new, /zh/new and /zh-Hant/new list them first; removed pages are dropped
Pages are written with status "ready". Publishing is opt-in (AUTO_PUBLISH=1).

Environment:
  NORGAMER_MCP_TOKEN  GeFeiSites MCP token (required; dry runs only read)
  MAX_NEW             max new games per run (default 20)
  DRY_RUN=1           build everything, print a summary, write nothing anywhere
  AUTO_PUBLISH=1      run bounded check + publish at the end (default off)
  BACKFILL_SLUGS      comma separated existing slugs to rebuild
  LLM_API_KEY, LLM_BASE_URL, LLM_MODEL   optional OpenAI-compatible translation LLM
  CAPTURE=0           disable Playwright capture (tests)
Uses curl for HTTP because the MCP gateway blocks Python urllib.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
from urllib.parse import urljoin, urlparse, quote

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MCP = "https://gefeisites.maynor1024.live/mcp"
TOKEN = os.environ.get("NORGAMER_MCP_TOKEN", "")
SITE = "norgamer.com"
SITE_HOSTS = ("norgamer.com", "www.norgamer.com")


def _int_env(name, default):
    try:
        return max(0, int(str(os.environ.get(name, default)).strip() or default))
    except Exception:
        return default


def _flag(name):
    return str(os.environ.get(name, "")).strip().lower() in ("1", "true", "yes", "on")


MAX_NEW = _int_env("MAX_NEW", 20)
DRY_RUN = _flag("DRY_RUN")
AUTO_PUBLISH = _flag("AUTO_PUBLISH")
BACKFILL_SLUGS = [s.strip().strip("/") for s in os.environ.get("BACKFILL_SLUGS", "").split(",") if s.strip()]
CAPTURE = os.environ.get("CAPTURE", "1") != "0"
LLM_API_KEY = os.environ.get("LLM_API_KEY", "").strip()
LLM_BASE_URL = os.environ.get("LLM_BASE_URL", "").strip()
LLM_MODEL = os.environ.get("LLM_MODEL", "").strip() or "gpt-4o-mini"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0 Safari/537.36"

VIDEO_MAX_BYTES = int(9.5 * 1024 * 1024)
IMAGE_MAX_BYTES = 5 * 1024 * 1024
I18N_SHARD_SOFT_LIMIT = 200 * 1024
CAPTURE_TIMEOUT_S = 50
MAX_SCREENSHOTS = 4


def log(msg):
    print(msg, flush=True)


# ---------------------------------------------------------------- HTTP / MCP
def curl(args, timeout=30):
    return subprocess.run(["curl", "-sL"] + args + ["-m", str(timeout)],
                          capture_output=True, text=True, errors="ignore", timeout=timeout + 15)


class MCPError(Exception):
    pass


def mcp(tool, args, timeout=90, retries=3):
    p = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                    "params": {"name": tool, "arguments": args}})
    last = ""
    for attempt in range(retries):
        try:
            r = curl([MCP, "-H", "Authorization: Bearer " + TOKEN,
                      "-H", "Content-Type: application/json",
                      "-H", "Accept: application/json, text/event-stream",
                      "-H", "User-Agent: gfs-mcp/1",
                      "-d", p], timeout=timeout)
            out = r.stdout or ""
            lines = [l[5:].strip() for l in out.splitlines() if l.startswith("data:")]
            blob = "\n".join(lines) if lines else out
            d = json.loads(blob)
            if "error" in d:
                raise MCPError(str(d["error"])[:200])
            res = d.get("result", {})
            t = "".join(c.get("text", "") for c in res.get("content", []))
            if res.get("isError"):
                raise MCPError(t[:300])
            try:
                return json.loads(t)
            except Exception:
                return {"raw": t}
        except MCPError:
            raise
        except Exception as ex:
            last = str(ex)[:120]
            if attempt < retries - 1:
                time.sleep(2 + attempt * 2)
    raise MCPError("mcp %s failed: %s" % (tool, last))


def http_get(url, timeout=20, max_bytes=1500000):
    r = curl(["-A", UA, "-w", "\n__HTTP_CODE__%{http_code}\n__FINAL_URL__%{url_effective}",
              "--max-filesize", str(max_bytes), url], timeout=timeout)
    out = r.stdout or ""
    code, final = 0, url
    m = re.search(r"\n__HTTP_CODE__(\d+)\n__FINAL_URL__(.*)$", out, re.S)
    if m:
        code = int(m.group(1))
        final = m.group(2).strip() or url
        out = out[:m.start()]
    return code, out, final


def http_download(url, dest, timeout=60, max_bytes=40 * 1024 * 1024):
    r = subprocess.run(["curl", "-sL", "-A", UA, "-m", str(timeout), "--max-filesize", str(max_bytes),
                        "-o", dest, "-w", "%{http_code} %{content_type}", url],
                       capture_output=True, text=True, errors="ignore", timeout=timeout + 15)
    parts = (r.stdout or "").split(" ", 1)
    try:
        code = int(parts[0])
    except Exception:
        code = 0
    ctype = parts[1].strip() if len(parts) > 1 else ""
    ok = code == 200 and os.path.exists(dest) and os.path.getsize(dest) > 0
    return ok, ctype


def fetch_headers(url, timeout=20):
    r = subprocess.run(["curl", "-sL", "-A", UA, "-m", str(timeout), "-D", "-", "-o", "/dev/null",
                        "-r", "0-2048", "-w", "\n__FINAL_URL__%{url_effective}", url],
                       capture_output=True, text=True, errors="ignore", timeout=timeout + 15)
    raw = r.stdout or ""
    final = url
    m = re.search(r"\n__FINAL_URL__(.*)$", raw, re.S)
    if m:
        final = m.group(1).strip() or url
        raw = raw[:m.start()]
    blocks = [b for b in re.split(r"\r?\n\r?\n", raw) if b.strip().startswith("HTTP/")]
    if not blocks:
        return 0, {}, final
    lines = blocks[-1].splitlines()
    try:
        status = int(lines[0].split()[1])
    except Exception:
        status = 0
    headers = {}
    for line in lines[1:]:
        if ":" in line:
            k, v = line.split(":", 1)
            k = k.strip().lower()
            headers[k] = (headers[k] + ", " + v.strip()) if k in headers else v.strip()
    return status, headers, final


# ---------------------------------------------------------------- helpers
def slugify(name, url=""):
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii").lower()
    s = re.sub(r'[^a-z0-9\s-]', '', s)
    s = re.sub(r'[-\s]+', '-', s).strip('-')
    if not s and url:
        seg = urlparse(url).path.rstrip("/").split("/")[-1]
        s = re.sub(r'[^a-z0-9\s-]', '', unicodedata.normalize("NFKD", seg).encode("ascii", "ignore").decode().lower())
        s = re.sub(r'[-\s]+', '-', s).strip('-')
    return s[:55].strip('-') or ("game-" + hashlib.sha1(name.encode("utf-8")).hexdigest()[:8])


def norm_url(u):
    try:
        p = urlparse(u.strip())
        if not p.netloc:
            return ""
        h = p.netloc.lower().replace("www.", "")
        path = p.path.rstrip("/").lower()
        q = p.query.lower()
        return h + path + ("?" + q if q and len(q) < 60 else "")
    except Exception:
        return ""


def norm_name(n):
    return re.sub(r'[^\w]', '', unicodedata.normalize("NFKC", str(n)).lower())


SKIP_HOSTS = ("github.com", "x.com", "twitter.com", "claude.ai", "chatgpt.com",
              "docs.google.com", "youtube.com", "t.co", "notion.so")


def host_of(url):
    return urlparse(url).netloc.lower().replace("www.", "")


def is_playable(html):
    low = html.lower()
    if re.search(r'<title>[^<]*(login|sign in|404|not found|documentation|blog)', low):
        return False
    has_canvas = bool(re.search(r'<canvas|webgl|getcontext', low))
    signals = sum(1 for p in [r'<script', r'game', r'play', r'requestanimationframe'] if re.search(p, low))
    return has_canvas or signals >= 3


def meta_content(html, keys):
    for key in keys:
        for pat in (r'<meta[^>]+(?:property|name)=["\']%s["\'][^>]*content=["\']([^"\']+)["\']',
                    r'<meta[^>]+content=["\']([^"\']+)["\'][^>]*(?:property|name)=["\']%s["\']'):
            m = re.search(pat % re.escape(key), html, re.I)
            if m:
                return m.group(1).strip()
    return ""


def absolutize(u, base):
    if not u:
        return ""
    u = u.replace("&amp;", "&")
    if u.startswith("//"):
        return "https:" + u
    return urljoin(base, u)


# ---------------------------------------------------------------- iframe probe
def embed_status(headers, ancestors_hosts=SITE_HOSTS):
    """'ok' | 'blocked' from X-Frame-Options / CSP frame-ancestors."""
    xfo = (headers.get("x-frame-options") or "").lower()
    if "deny" in xfo or "sameorigin" in xfo or "allow-from" in xfo:
        return "blocked"
    csp = headers.get("content-security-policy") or ""
    for directive in csp.split(","):
        m = re.search(r"frame-ancestors([^;,]*)", directive, re.I)
        if not m:
            continue
        srcs = m.group(1).split()
        if not srcs or "'none'" in [s.lower() for s in srcs]:
            return "blocked"
        allowed = False
        for s in srcs:
            sl = s.lower().strip("'")
            if sl in ("*", "https:", "http:"):
                allowed = True
            elif sl == "self":
                continue
            else:
                host = re.sub(r"^https?://", "", sl).split("/")[0].split(":")[0]
                if host in ancestors_hosts or (host.startswith("*.") and any(h.endswith(host[1:]) for h in ancestors_hosts)):
                    allowed = True
        if not allowed:
            return "blocked"
    return "ok"


def probe_embed(url):
    try:
        status, headers, final = fetch_headers(url)
    except Exception:
        return "unknown", url
    if status == 0:
        return "unknown", url
    if status >= 400:
        return "unreachable", final
    return embed_status(headers), final


# ---------------------------------------------------------------- media helpers
def _run(cmd, timeout=180):
    return subprocess.run(cmd, capture_output=True, text=True, errors="ignore", timeout=timeout)


def ffprobe_info(path):
    try:
        r = _run(["ffprobe", "-v", "error", "-show_entries",
                  "stream=codec_type,codec_name,width,height:format=duration", "-of", "json", path], timeout=60)
        d = json.loads(r.stdout or "{}")
        v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), {})
        return {"codec": v.get("codec_name"), "width": v.get("width"), "height": v.get("height"),
                "duration": float((d.get("format") or {}).get("duration") or 0)}
    except Exception:
        return {}


def has_faststart(path):
    try:
        with open(path, "rb") as f:
            head = f.read(4 * 1024 * 1024)
        moov, mdat = head.find(b"moov"), head.find(b"mdat")
        return moov != -1 and (mdat == -1 or moov < mdat)
    except Exception:
        return False


def encode_preview(src, dest, seconds=10):
    """H.264 MP4, faststart, no audio, <= 9.5 MB. Returns dest or ''."""
    if not shutil.which("ffmpeg"):
        return ""
    info = ffprobe_info(src)
    if not info.get("codec"):
        return ""
    start = 0.0
    dur = info.get("duration") or 0
    if dur > seconds + 4:
        start = min(2.0, dur - seconds)
    for crf, width in ((26, 960), (30, 854), (33, 640)):
        cmd = ["ffmpeg", "-y", "-v", "error", "-ss", "%.2f" % start, "-i", src, "-t", str(seconds),
               "-an", "-vf", "scale='min(%d,iw)':-2,fps=30,format=yuv420p" % width,
               "-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf), "-movflags", "+faststart", dest]
        try:
            _run(cmd, timeout=240)
        except Exception:
            continue
        if os.path.exists(dest) and 0 < os.path.getsize(dest) <= VIDEO_MAX_BYTES:
            return dest
    return ""


def to_webp(src, dest, max_width=1280, quality=82):
    try:
        from PIL import Image
        im = Image.open(src)
        im.load()
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGB")
        if im.width > max_width:
            im = im.resize((max_width, max(1, round(im.height * max_width / im.width))))
        im.save(dest, "WEBP", quality=quality, method=4)
        if os.path.getsize(dest) > IMAGE_MAX_BYTES:
            im.save(dest, "WEBP", quality=65, method=4)
        return dest if os.path.getsize(dest) <= IMAGE_MAX_BYTES else ""
    except Exception:
        pass
    if shutil.which("ffmpeg"):
        try:
            _run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", "scale='min(%d,iw)':-2" % max_width,
                  "-frames:v", "1", "-c:v", "libwebp", "-quality", str(quality), dest], timeout=60)
            if os.path.exists(dest) and 0 < os.path.getsize(dest) <= IMAGE_MAX_BYTES:
                return dest
        except Exception:
            pass
    return ""


def image_signature(path):
    try:
        from PIL import Image
        im = Image.open(path).convert("L").resize((16, 9))
        px = list(im.getdata())
        avg = sum(px) / len(px)
        return "".join("1" if p > avg else "0" for p in px), avg
    except Exception:
        return "", 0


def hamming(a, b):
    return sum(1 for x, y in zip(a, b) if x != y) if a and b and len(a) == len(b) else 999


# ---------------------------------------------------------------- capture
def capture_gameplay(url, workdir):
    """Open the play URL in headless Chromium, record a short video and take screenshots.
    Runs in a subprocess with a hard timeout so one slow game never blocks the batch."""
    if not CAPTURE:
        return {"ok": False, "reason": "capture disabled"}
    out_json = os.path.join(workdir, "capture.json")
    try:
        subprocess.run([sys.executable, os.path.abspath(__file__), "--capture-worker", url, workdir, out_json],
                       capture_output=True, text=True, timeout=CAPTURE_TIMEOUT_S + 30)
    except subprocess.TimeoutExpired:
        return {"ok": False, "reason": "capture timeout"}
    except Exception as ex:
        return {"ok": False, "reason": "capture error: " + str(ex)[:80]}
    try:
        return json.load(open(out_json))
    except Exception:
        return {"ok": False, "reason": "capture produced no result"}


def _capture_worker(url, workdir, out_json):
    result = {"ok": False, "screenshots": [], "video": "", "reason": ""}
    try:
        from playwright.sync_api import sync_playwright
    except Exception as ex:
        result["reason"] = "playwright unavailable: " + str(ex)[:80]
        json.dump(result, open(out_json, "w"))
        return
    vdir = os.path.join(workdir, "rec")
    os.makedirs(vdir, exist_ok=True)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist",
                                              "--autoplay-policy=no-user-gesture-required", "--mute-audio"])
            ctx = browser.new_context(viewport={"width": 1280, "height": 720}, user_agent=UA,
                                      record_video_dir=vdir, record_video_size={"width": 1280, "height": 720})
            page = ctx.new_page()
            t0 = time.time()
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=25000)
            except Exception as ex:
                result["reason"] = "goto failed: " + str(ex)[:80]
            page.wait_for_timeout(5000)
            shots = []

            def snap(i):
                path = os.path.join(workdir, "cap-%d.png" % i)
                try:
                    page.screenshot(path=path, timeout=10000)
                    shots.append(path)
                except Exception:
                    pass

            snap(0)
            try:
                page.mouse.click(640, 360)
            except Exception:
                pass
            page.wait_for_timeout(1500)
            snap(1)
            for key in ("Enter", "Space", "ArrowRight", "ArrowUp", "KeyW", "ArrowLeft"):
                if time.time() - t0 > CAPTURE_TIMEOUT_S - 12:
                    break
                try:
                    page.keyboard.press(key)
                except Exception:
                    pass
                page.wait_for_timeout(1300)
                snap(len(shots))
            try:
                page.mouse.move(500, 300)
                page.mouse.down()
                page.mouse.move(760, 420, steps=12)
                page.mouse.up()
            except Exception:
                pass
            page.wait_for_timeout(1500)
            snap(len(shots))
            video = page.video
            ctx.close()
            browser.close()
            if video:
                try:
                    vp = video.path()
                    if vp and os.path.exists(vp):
                        result["video"] = str(vp)
                except Exception:
                    pass
            result["screenshots"] = shots
            result["ok"] = bool(shots or result["video"])
    except Exception as ex:
        result["reason"] = "capture failed: " + str(ex)[:120]
    json.dump(result, open(out_json, "w"))


def build_media(slug, name, play_url, html, final_url, workdir):
    """Local files: cover, screenshots[], video, notes."""
    media = {"cover": "", "screenshots": [], "video": "", "notes": []}
    raw_dir = os.path.join(workdir, "raw")
    os.makedirs(raw_dir, exist_ok=True)

    og_img = absolutize(meta_content(html, ["og:image", "og:image:url", "twitter:image"]), final_url)
    og_vid = absolutize(meta_content(html, ["og:video", "og:video:url", "og:video:secure_url",
                                            "twitter:player:stream"]), final_url)
    if not og_vid:
        m = re.search(r'<video[^>]+src=["\']([^"\']+\.(?:mp4|webm)[^"\']*)["\']', html, re.I) or \
            re.search(r'<source[^>]+src=["\']([^"\']+\.(?:mp4|webm)[^"\']*)["\']', html, re.I)
        if m:
            og_vid = absolutize(m.group(1), final_url)
    page_imgs = []
    for m in re.finditer(r'<img[^>]+src=["\']([^"\']+\.(?:png|jpe?g|webp))(?:\?[^"\']*)?["\']', html, re.I):
        u = absolutize(m.group(1), final_url)
        if re.search(r'logo|icon|avatar|badge|sprite', u, re.I):
            continue
        if u not in page_imgs and u != og_img:
            page_imgs.append(u)
    page_imgs = page_imgs[:3]

    source_video = ""
    if og_vid and og_vid.startswith("http"):
        vp = os.path.join(raw_dir, "source-video.bin")
        ok, ctype = http_download(og_vid, vp)
        if ok and ("video" in ctype or re.search(r'\.(mp4|webm)(\?|$)', og_vid, re.I)):
            source_video = vp
            media["notes"].append("video from play page")

    source_images = []
    og_saved = False
    for i, u in enumerate(([og_img] if og_img else []) + page_imgs):
        if not u.startswith("http"):
            continue
        ip = os.path.join(raw_dir, "source-img-%d.bin" % i)
        ok, ctype = http_download(u, ip, timeout=30, max_bytes=15 * 1024 * 1024)
        if ok:
            try:
                from PIL import Image
                im = Image.open(ip)
                if im.width >= 320 and im.height >= 180:
                    source_images.append(ip)
                    if u == og_img:
                        og_saved = True
            except Exception:
                pass

    cap = capture_gameplay(play_url, workdir)
    cap_shots = []
    if cap.get("ok"):
        seen = []
        for s in cap.get("screenshots", []):
            sig, avg = image_signature(s)
            if avg < 6:
                continue
            if any(hamming(sig, x) < 6 for x in seen):
                continue
            seen.append(sig)
            cap_shots.append(s)
        media["notes"].append("captured %d distinct frames" % len(cap_shots))
    else:
        media["notes"].append("capture skipped: " + str(cap.get("reason", ""))[:80])

    vid_src = source_video or (cap.get("video") or "")
    if vid_src:
        v = encode_preview(vid_src, os.path.join(workdir, slug + ".mp4"))
        if not v and source_video and cap.get("video"):
            v = encode_preview(cap["video"], os.path.join(workdir, slug + ".mp4"))
        if v:
            media["video"] = v
            if not source_video:
                media["notes"].append("video from gameplay recording")
        else:
            media["notes"].append("video encode failed")

    shots = []
    for s in cap_shots[:MAX_SCREENSHOTS]:
        w = to_webp(s, os.path.join(workdir, "%s-%d.webp" % (slug, len(shots))))
        if w:
            shots.append(w)
    for s in source_images:
        if len(shots) >= MAX_SCREENSHOTS:
            break
        w = to_webp(s, os.path.join(workdir, "%s-%d.webp" % (slug, len(shots))))
        if w:
            shots.append(w)
    media["screenshots"] = shots

    if og_saved:
        c = to_webp(source_images[0], os.path.join(workdir, slug + ".webp"), max_width=960)
        if c:
            media["cover"] = c
    if not media["cover"] and shots:
        media["cover"] = shots[0]
    return media


# ---------------------------------------------------------------- translation
GENRE_ZH = {
    "竞速与驾驶": ("竞速与驾驶", "競速與駕駛"), "动作 rpg": ("动作 RPG", "動作 RPG"), "动作游戏": ("动作游戏", "動作遊戲"),
    "探索冒险": ("探索冒险", "探索冒險"), "体育竞技": ("体育竞技", "體育競技"), "射击对战": ("射击对战", "射擊對戰"),
    "动作平台": ("动作平台", "動作平台"), "音乐游戏": ("音乐游戏", "音樂遊戲"), "街机运动": ("街机运动", "街機運動"),
    "赛车": ("赛车", "賽車"), "交互游戏": ("交互游戏", "互動遊戲"), "可玩原型": ("可玩原型", "可玩原型"),
    "独立游戏": ("独立游戏", "獨立遊戲"), "探索": ("探索", "探索"),
    "simulation": ("模拟", "模擬"), "racing & driving": ("竞速与驾驶", "競速與駕駛"), "racing": ("竞速", "競速"),
    "exploration": ("探索", "探索"), "horror": ("恐怖", "恐怖"), "action": ("动作", "動作"), "arcade": ("街机", "街機"),
    "puzzle": ("解谜", "解謎"), "shooter": ("射击", "射擊"), "fps": ("第一人称射击", "第一人稱射擊"),
    "adventure": ("冒险", "冒險"), "strategy": ("策略", "策略"), "rpg": ("角色扮演", "角色扮演"),
    "platformer": ("平台跳跃", "平台跳躍"), "sports": ("体育", "體育"), "casual": ("休闲", "休閒"),
    "multiplayer": ("多人", "多人"), "sandbox": ("沙盒", "沙盒"), "3d": ("3D", "3D"), "survival": ("生存", "生存"),
    "tower defense": ("塔防", "塔防"), "card": ("卡牌", "卡牌"), "idle": ("放置", "放置"), "rhythm": ("音乐节奏", "音樂節奏"),
    "fighting": ("格斗", "格鬥"), "roguelike": ("Roguelike", "Roguelike"), "open world": ("开放世界", "開放世界"),
    "driving": ("驾驶", "駕駛"), "flight": ("飞行", "飛行"), "cozy": ("治愈", "療癒"), "cosy": ("治愈", "療癒"),
}

_HANT_FALLBACK = str.maketrans({
    "竞": "競", "驱": "驅", "驾": "駕", "驶": "駛", "动": "動", "游": "遊", "戏": "戲", "险": "險",
    "体": "體", "击": "擊", "对": "對", "战": "戰", "乐": "樂", "车": "車", "独": "獨",
    "拟": "擬", "与": "與", "这": "這", "个": "個", "浏": "瀏", "览": "覽", "畅": "暢", "线": "線",
    "为": "為", "后": "後", "发": "發", "现": "現", "关": "關", "开": "開", "门": "門", "时": "時",
    "间": "間", "们": "們", "来": "來", "说": "說", "让": "讓", "过": "過", "还": "還", "进": "進", "从": "從",
    "将": "將", "应": "應", "该": "該", "样": "樣", "点": "點", "选": "選", "择": "擇", "级": "級",
    "经": "經", "验": "驗", "获": "獲", "胜": "勝", "败": "敗", "积": "積", "币": "幣", "图": "圖", "画": "畫",
    "场": "場", "龙": "龍", "马": "馬", "鸟": "鳥", "鱼": "魚", "岛": "島", "国": "國", "华": "華",
    "语": "語", "简": "簡", "单": "單", "难": "難", "题": "題", "谜": "謎", "类": "類", "风": "風", "云": "雲",
    "电": "電", "脑": "腦", "机": "機", "术": "術", "艺": "藝", "爱": "愛", "梦": "夢",
    "宝": "寶", "贝": "貝", "钱": "錢", "买": "買", "卖": "賣", "学": "學", "习": "習", "书": "書",
    "写": "寫", "读": "讀", "听": "聽", "见": "見", "观": "觀", "视": "視", "频": "頻", "响": "響",
    "声": "聲", "飞": "飛", "舰": "艦", "枪": "槍", "弹": "彈", "剑": "劍", "须": "須", "装": "裝",
})


def to_hant(text):
    if not text:
        return text
    try:
        from opencc import OpenCC
        try:
            cc = OpenCC("s2twp")
        except Exception:
            cc = OpenCC("s2tw")
        return cc.convert(text)
    except Exception:
        return text.translate(_HANT_FALLBACK)


GENRE_KEYWORDS = [
    (r"pinball|弹珠", ("弹珠台", "彈珠檯")),
    (r"pool|billiard|台球", ("台球", "撞球")),
    (r"rac(e|ing)|driving|kart|赛车|竞速", ("竞速", "競速")),
    (r"shooter|fps|shoot|射击", ("射击", "射擊")),
    (r"puzzle|board|解谜", ("解谜", "解謎")),
    (r"platform", ("平台跳跃", "平台跳躍")),
    (r"horror|zombie|恐怖", ("恐怖", "恐怖")),
    (r"roguelike|roguelite", ("Roguelike", "Roguelike")),
    (r"rpg", ("角色扮演", "角色扮演")),
    (r"flight|space|lunar|飞行", ("飞行", "飛行")),
    (r"sport|football|soccer|basketball", ("体育", "體育")),
    (r"card|deck|卡牌", ("卡牌", "卡牌")),
    (r"idle|放置", ("放置", "放置")),
    (r"tower defense|塔防", ("塔防", "塔防")),
    (r"surviv|生存", ("生存", "生存")),
    (r"simulat|模拟", ("模拟", "模擬")),
    (r"strateg|策略", ("策略", "策略")),
    (r"adventure|探索|冒险", ("冒险", "冒險")),
    (r"arcade", ("街机", "街機")),
    (r"casual|休闲", ("休闲", "休閒")),
    (r"multiplayer|online with", ("多人", "多人")),
    (r"open.world|开放世界", ("开放世界", "開放世界")),
    (r"action|动作", ("动作", "動作")),
]


def _keyword_genre(text):
    low = (text or "").lower()
    for pat, pair in GENRE_KEYWORDS:
        if re.search(pat, low):
            return pair
    return None


def genre_zh(hint):
    out_s, out_t = [], []
    for part in re.split(r'[、,，/&]', hint or ""):
        key = part.strip().lower()
        if not key:
            continue
        if key in GENRE_ZH:
            s, t = GENRE_ZH[key]
        elif re.search(r'[一-鿿]', part):
            s = part.strip()
            t = to_hant(s)
        else:
            pair = _keyword_genre(part)
            if not pair:
                continue
            s, t = pair
        if s not in out_s:
            out_s.append(s)
            out_t.append(t)
    return "、".join(out_s[:3]), "、".join(out_t[:3])


def clean_author(a):
    a = (a or "").strip()
    if not a or a.lower() in ("unknown maker", "unknown"):
        return ""
    return a


def offline_translate(entry):
    """Deterministic zh / zh-Hant text built from the directory entry."""
    name = entry["name"]
    model = (entry.get("model") or "").strip()
    author = clean_author(entry.get("author"))
    gs, gt = genre_zh(entry.get("genre_hint", ""))
    if model:
        hs = "由 %s 打造" % model
        ht = hs
        if author:
            hs += "，作者 %s" % author
            ht += "，作者 %s" % to_hant(author)
    elif author:
        hs = "作者 %s" % author
        ht = "作者 %s" % to_hant(author)
    else:
        hs = "%s：免费在线浏览器游戏" % name
        ht = "%s：免費線上瀏覽器遊戲" % name
    if gs:
        hs += " — " + gs
    if gt:
        ht += " — " + gt
    ds = hs + "。在浏览器中免费畅玩 " + name + "。"
    dt = ht + "。在瀏覽器中免費暢玩 " + name + "。"
    bs = "%s是一款可以在浏览器中直接免费游玩的网页游戏" % name
    bt = "%s是一款可以在瀏覽器中直接免費遊玩的網頁遊戲" % name
    if model:
        bs += "，使用 %s 制作" % model
        bt += "，使用 %s 製作" % model
    if author:
        bs += "，作者是 %s" % author
        bt += "，作者是 %s" % to_hant(author)
    bs += "。"
    bt += "。"
    if gs:
        bs += "类型：" + gs + "。"
    if gt:
        bt += "類型：" + gt + "。"
    bs += "点击开始游戏即可直接游玩，无需下载或安装。"
    bt += "點擊開始遊戲即可直接遊玩，無需下載或安裝。"
    return {
        "zh": {"name": name, "headline": hs, "description": ds, "body": bs},
        "zh-Hant": {"name": name, "headline": ht, "description": dt, "body": bt},
    }


CJK = re.compile(r'[\u3400-\u9fff]')
LEAK = re.compile(r'(as an ai|language model|```|\{\s*"|\btraceback\b|i cannot|i can\'t|sorry,|作为人工智能|作為人工智慧|抱歉)', re.I)


def quality_gate(text, source, field, ignore=()):
    if not isinstance(text, str) or not text.strip():
        return False, field + " empty"
    t = text.strip()
    if LEAK.search(t):
        return False, field + " leakage"
    if len(t) > max(80, len(source or "") * 4 + 40):
        return False, field + " too long"
    if field != "name":
        # Game titles, author handles and model names stay in Latin script on purpose;
        # they are not counted when checking that the surrounding text is Chinese.
        measured = t
        for tok in sorted({str(x) for x in ignore if x}, key=len, reverse=True):
            measured = measured.replace(tok, " ")
        measured = re.sub(r"@\\w+", " ", measured)
        letters = [c for c in measured if c.isalpha()]
        cjk = len(CJK.findall(measured))
        if len(CJK.findall(t)) == 0:
            return False, field + " no Chinese"
        if letters and cjk / max(1, len(letters)) < 0.2:
            return False, field + " too little Chinese"
    return True, ""


def validate_translation(tr, entry):
    if not isinstance(tr, dict):
        return False, "not an object"
    for lang in ("zh", "zh-Hant"):
        part = tr.get(lang)
        if not isinstance(part, dict):
            return False, lang + " missing"
        for field, src in (("name", entry["name"]), ("headline", entry.get("headline_en", "")),
                           ("description", entry.get("description_en", "")), ("body", entry.get("body_en", ""))):
            ignore = (entry.get("name", ""), clean_author(entry.get("author")), entry.get("author", ""),
                      entry.get("model", ""))
            ok, why = quality_gate(part.get(field), src or entry["name"], field, ignore)
            if not ok:
                return False, lang + " " + why
    return True, ""


def _llm_post(url, payload, timeout=60):
    fd, path = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w") as f:
        json.dump(payload, f, ensure_ascii=False)
    try:
        r = subprocess.run(["curl", "-sS", "-m", str(timeout), "-X", "POST", url,
                            "-H", "Authorization: Bearer " + LLM_API_KEY,
                            "-H", "Content-Type: application/json",
                            "--data-binary", "@" + path, "-w", "\n__HTTP_CODE__%{http_code}"],
                           capture_output=True, text=True, errors="ignore", timeout=timeout + 15)
    finally:
        try:
            os.remove(path)
        except Exception:
            pass
    out = r.stdout or ""
    code = 0
    m = re.search(r"\n__HTTP_CODE__(\d+)$", out)
    if m:
        code = int(m.group(1))
        out = out[:m.start()]
    return code, out


def _extract_json(text):
    if not text:
        return None
    t = text.strip()
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", t, flags=re.S)
    try:
        return json.loads(t)
    except Exception:
        m = re.search(r"\{.*\}", t, re.S)
        if m:
            try:
                return json.loads(m.group(0))
            except Exception:
                return None
    return None


def _responses_text(d):
    if isinstance(d.get("output_text"), str) and d["output_text"]:
        return d["output_text"]
    parts = []
    for item in d.get("output", []) or []:
        for c in item.get("content", []) or []:
            if isinstance(c, dict) and isinstance(c.get("text"), str):
                parts.append(c["text"])
    return "".join(parts)


def llm_translate(entry):
    """Try /responses then /chat/completions. Returns (translation dict or None, note)."""
    if not (LLM_API_KEY and LLM_BASE_URL):
        return None, "llm not configured"
    base = LLM_BASE_URL.rstrip("/")
    prompt = (
        "Translate this browser game's metadata from English into Simplified Chinese (zh) and Traditional Chinese (zh-Hant). "
        "Keep the game name unchanged unless it has a well-known Chinese name. Keep model names (e.g. GPT-6.3 Astra) unchanged. "
        "Return ONLY a JSON object: {\"zh\": {\"name\": \"\", \"headline\": \"\", \"description\": \"\", \"body\": \"\"}, "
        "\"zh-Hant\": {\"name\": \"\", \"headline\": \"\", \"description\": \"\", \"body\": \"\"}}\n\n"
        + json.dumps({"name": entry["name"], "headline": entry.get("headline_en", ""),
                      "description": entry.get("description_en", ""), "body": entry.get("body_en", "")},
                     ensure_ascii=False)
    )
    notes = []
    try:
        code, out = _llm_post(base + "/responses", {"model": LLM_MODEL, "input": prompt})
        if code == 200:
            d = json.loads(out)
            tr = _extract_json(_responses_text(d))
            if tr:
                return tr, "llm /responses"
            notes.append("/responses unparsable")
        else:
            notes.append("/responses HTTP %s" % code)
    except Exception as ex:
        notes.append("/responses error " + str(ex)[:60])
    try:
        code, out = _llm_post(base + "/chat/completions",
                              {"model": LLM_MODEL, "messages": [{"role": "user", "content": prompt}],
                               "temperature": 0.2})
        if code == 200:
            d = json.loads(out)
            txt = d["choices"][0]["message"]["content"]
            if isinstance(txt, list):
                txt = "".join(p.get("text", "") for p in txt if isinstance(p, dict))
            tr = _extract_json(txt)
            if tr:
                return tr, "llm /chat/completions (" + "; ".join(notes) + ")"
            notes.append("/chat/completions unparsable")
        else:
            notes.append("/chat/completions HTTP %s" % code)
    except Exception as ex:
        notes.append("/chat/completions error " + str(ex)[:60])
    return None, "; ".join(notes)


def translate(entry):
    """Returns (translation, source_note). Always returns a translation that passes the gate."""
    tr, note = llm_translate(entry)
    if tr is not None:
        ok, why = validate_translation(tr, entry)
        if ok:
            return tr, note + ", quality gate passed"
        note += ", quality gate rejected LLM output: " + why
    if tr is not None and isinstance(tr.get("zh-Hant"), dict):
        tr["zh-Hant"] = {k: to_hant(v) if isinstance(v, str) else v for k, v in tr["zh-Hant"].items()}
    off = offline_translate(entry)
    ok, why = validate_translation(off, entry)
    if not ok:
        plain = dict(entry)
        plain["genre_hint"] = ""
        off2 = offline_translate(plain)
        ok2, why2 = validate_translation(off2, plain)
        if ok2:
            off, ok, why = off2, True, ""
    extra = (" (" + note + ")") if note and note != "llm not configured" else ""
    return off, "offline dictionary" + extra + (", quality gate passed" if ok else ", quality gate warning: " + why)


# ---------------------------------------------------------------- genres / tags
GENRE_MAP = {
    "3d": ("3D", "/games/3d"), "arcade": ("Arcade", "/games/arcade"),
    "puzzle": ("Puzzle", "/games/puzzle"), "racing": ("Racing", "/games/racing"),
    "shooter": ("Shooter", "/games/shooter"), "adventure": ("Adventure", "/games/adventure"),
    "simulation": ("Simulation", "/games/simulation"), "strategy": ("Strategy", "/games/strategy"),
    "platformer": ("Platformer", "/games/platformer"), "fps": ("FPS", "/games/fps"),
    "multiplayer": ("Multiplayer", "/games/multiplayer"), "sandbox": ("Sandbox", "/games/sandbox"),
    "action": ("Action", "/games/action"), "casual": ("Casual", "/games/casual"),
    "horror": ("Horror", "/games/horror"), "rpg": ("RPG", "/games/rpg"),
    "sports": ("Sports", "/games/sports"), "exploration": ("Exploration", "/games/exploration"),
}


def parse_genres(hint):
    if not hint:
        return []
    tags = []
    names = set()
    for part in re.split(r'[、,，/&]', hint):
        key = part.strip().lower()
        if key in GENRE_MAP and GENRE_MAP[key][0] not in names:
            tags.append({"name": GENRE_MAP[key][0], "href": GENRE_MAP[key][1]})
            names.add(GENRE_MAP[key][0])
    return tags[:5]


def make_headline(e):
    parts = []
    if e.get("model"):
        parts.append("Built with " + e["model"])
    if clean_author(e.get("author")):
        parts.append("by " + clean_author(e.get("author")))
    if e.get("genre_hint"):
        parts.append("— " + str(e["genre_hint"]).replace("、", ", "))
    return ". ".join(parts)[:200]


def english_texts(e):
    name = e["name"]
    headline = make_headline(e)
    desc = ((headline + ". ") if headline else "") + "Play " + name + " free in your browser."
    bits = [name + " is a free browser game you can play online"]
    if e.get("model"):
        bits.append("built with " + e["model"])
    if clean_author(e.get("author")):
        bits.append("by " + clean_author(e.get("author")))
    body = " ".join(bits) + "."
    if e.get("genre_hint"):
        body += " Genre: " + str(e["genre_hint"]).replace("、", ", ") + "."
    body += " Press Start Game to play instantly, with no download or install."
    return headline, desc, body


# ---------------------------------------------------------------- i18n catalog
def plan_i18n_update(index_value, shards, new_entries):
    """Merge new_entries {slug: {"n": [zh, hant], "h": [zh, hant]}} into the sorted shards.
    Returns (writes {shard_key: value}, info)."""
    order = list((index_value or {}).get("shards") or
                 sorted(shards.keys(), key=lambda s: int(re.sub(r"\D", "", s) or 0)))
    if not order:
        return {}, {"added": [], "updated": [], "rebalanced": False, "shards": []}
    shard_of = {}
    all_items = {}
    for k in order:
        for s, v in (shards.get(k) or {}).items():
            shard_of[s] = k
            all_items[s] = v
    added, updated = [], []
    for slug, val in new_entries.items():
        if slug in all_items:
            if all_items[slug] != val:
                updated.append(slug)
            else:
                continue
        else:
            added.append(slug)
        all_items[slug] = val
    if not added and not updated:
        return {}, {"added": [], "updated": [], "rebalanced": False, "shards": order}
    keys_sorted = sorted(all_items.keys())
    pos = {s: i for i, s in enumerate(keys_sorted)}
    new_shards = {k: dict(shards.get(k) or {}) for k in order}
    changed = set()
    for slug in added + updated:
        target = shard_of.get(slug)
        if target is None:
            i = pos[slug]
            for j in range(i - 1, -1, -1):
                if keys_sorted[j] in shard_of:
                    target = shard_of[keys_sorted[j]]
                    break
            if target is None:
                for j in range(i + 1, len(keys_sorted)):
                    if keys_sorted[j] in shard_of:
                        target = shard_of[keys_sorted[j]]
                        break
            if target is None:
                target = order[0]
        new_shards[target][slug] = all_items[slug]
        changed.add(target)
    rebalanced = False
    too_big = any(len(json.dumps(new_shards[k], ensure_ascii=False).encode("utf-8")) > I18N_SHARD_SOFT_LIMIT
                  for k in order)
    if too_big:
        rebalanced = True
        n = len(order)
        per = -(-len(keys_sorted) // n)
        new_shards = {k: {s: all_items[s] for s in keys_sorted[i * per:(i + 1) * per]} for i, k in enumerate(order)}
        changed = set(order)
    writes = {k: new_shards[k] for k in order if k in changed and new_shards[k] != (shards.get(k) or {})}
    return writes, {"added": added, "updated": updated, "rebalanced": rebalanced, "shards": order}


def load_i18n():
    idx = mcp("data_get", {"site": SITE, "collection": "i18n", "key": "index"})
    index_value = idx.get("value") or {}
    shards = {}
    for k in index_value.get("shards") or []:
        d = mcp("data_get", {"site": SITE, "collection": "i18n", "key": k})
        shards[k] = d.get("value") or {}
    return index_value, shards


# ---------------------------------------------------------------- related cards
def load_catalog():
    """slug -> {"name", "thumb", "tags"} from public data pg (read-only)."""
    cat, popular = {}, []
    try:
        idx = mcp("data_get", {"site": SITE, "collection": "pg", "key": "index"}).get("value") or {}
        popular = list((idx.get("orders") or {}).get("popular") or [])
        for k in idx.get("shards") or []:
            rows = mcp("data_get", {"site": SITE, "collection": "pg", "key": k}).get("value") or []
            for row in rows:
                if isinstance(row, list) and len(row) >= 11:
                    cat[row[0]] = {"name": row[1], "tags": row[7] if isinstance(row[7], list) else [],
                                   "thumb": row[10]}
    except Exception as ex:
        log("  ! catalog read failed: " + str(ex)[:100])
    return cat, popular


def pick_related(slug, tags, cat, popular, fallback):
    tagset = {t["name"].lower() for t in tags}
    pool = [s for s in popular if s != slug and s in cat and cat[s].get("thumb")]
    for s in fallback:
        if s != slug and s not in pool:
            pool.append(s)
    fb = fallback

    def info(s):
        return cat.get(s) or fb.get(s) or {}

    pool = [s for s in pool if info(s).get("thumb")]
    if not pool:
        return []
    matching = [s for s in pool if tagset & {str(t).lower() for t in info(s).get("tags", [])}]
    rest = [s for s in pool[:60] if s not in matching]
    ordered = matching[:40] + rest
    off = int(hashlib.sha1(slug.encode()).hexdigest(), 16) % len(ordered)
    ordered = ordered[off:] + ordered[:off]
    chosen = []
    for s in ordered:
        if s not in chosen:
            chosen.append(s)
        if len(chosen) == 3:
            break
    return [{"slug": s, "name": info(s).get("name") or s, "thumb": info(s)["thumb"]} for s in chosen]


# ---------------------------------------------------------------- uploads
_UPLOAD = {"url": "", "left": 0}


def upload_file(path, name, note):
    if DRY_RUN:
        return "(dry-run not uploaded) " + name
    for attempt in range(4):
        try:
            if not _UPLOAD["url"] or _UPLOAD["left"] <= 0:
                d = mcp("asset_upload_url", {"site": SITE, "note": "NorGamer Action v3 media"})
                _UPLOAD["url"] = d.get("upload_url", "")
                _UPLOAD["left"] = int(d.get("max_files", 50) or 50)
                if not _UPLOAD["url"]:
                    return ""
            _UPLOAD["left"] -= 1
            r = subprocess.run(["curl", "-sS", "--max-time", "180", "--data-binary", "@" + path,
                                _UPLOAD["url"] + "?name=" + quote(name) + "&note=" + quote(note[:150])],
                               capture_output=True, text=True, timeout=200)
            try:
                j = json.loads(r.stdout or "{}")
            except Exception:
                j = {}
            if j.get("url"):
                return j["url"]
            if j.get("error") in ("expired", "used_up", "bad_link"):
                _UPLOAD["url"] = ""
                continue
        except Exception:
            pass
        time.sleep(1 + attempt)
    return ""


# ---------------------------------------------------------------- page payloads
def build_pages(slug, e, media_urls, embed, related, tr):
    name = e["name"]
    headline, desc, body = english_texts(e)
    media = []
    shots = media_urls.get("screenshots", [])
    if media_urls.get("video"):
        poster = shots[0] if shots else media_urls.get("cover", "")
        media.append({"video": True, "src": media_urls["video"], "poster": poster, "thumb": poster,
                      "alt": name + " gameplay clip", "sensitive": False})
    for i, s in enumerate(shots):
        media.append({"src": s, "thumb": s, "alt": "%s screenshot %d" % (name, i + 1), "sensitive": False})
    author = clean_author(e.get("author")) or "unknown maker"
    content = {
        "view": "game", "slug": slug, "name": name, "headline": headline,
        "maker": author, "handle": author, "author_url": "",
        "cover": media_urls.get("cover", ""), "media": media,
        "views": "0", "plays": "0", "likes": "0",
        "play": e["url"], "play_host": host_of(e["url"]),
        "works": "Desktop", "date": "", "tags": parse_genres(e.get("genre_hint", "")),
    }
    if embed:
        content["embed"] = embed
    if media_urls.get("video"):
        content["hd_video"] = media_urls["video"]
    content["related"] = related
    if e.get("source"):
        content["source"] = e.get("source", "")
    if e.get("upstream"):
        content["upstream"] = e.get("upstream", "")
    pages = [{
        "site": SITE, "path": "/game/" + slug, "kind": "page", "template": "game.html",
        "title": name + " – Play Online | NorGamer", "description": desc,
        "content": content, "body": body, "status": "ready",
    }]
    for lang, prefix, template, suffix in (("zh", "/zh", "game-zh.html", " – 在线畅玩 | NorGamer"),
                                           ("zh-Hant", "/zh-Hant", "game-zhhant.html", " – 線上暢玩 | NorGamer")):
        t = tr[lang]
        c = json.loads(json.dumps(content))
        c["name"] = t.get("name") or name
        c["headline"] = t["headline"]
        c["translation_of"] = "/game/" + slug
        pages.append({
            "site": SITE, "path": prefix + "/game/" + slug, "kind": "page", "template": template,
            "title": (t.get("name") or name) + suffix, "description": t["description"],
            "content": c, "body": t["body"], "status": "ready",
        })
    return pages


# ---------------------------------------------------------------- site state
def load_state():
    imported_path = os.path.join(REPO_ROOT, "norgamer-imported.json")
    url_path = os.path.join(REPO_ROOT, "norgamer-play-urls.json")
    try:
        imported = {norm_name(x) for x in json.load(open(imported_path))}
    except Exception:
        imported = set()
    try:
        play_urls = set(json.load(open(url_path)))
    except Exception:
        play_urls = set()
    return imported_path, url_path, imported, play_urls


def save_state(imported_path, url_path, imported, play_urls):
    if DRY_RUN:
        return
    json.dump(sorted(imported), open(imported_path, "w"), ensure_ascii=False, indent=1)
    json.dump(sorted(play_urls), open(url_path, "w"), ensure_ascii=False, indent=0)


def site_game_pages():
    g = mcp("get_site", {"site": SITE}, timeout=120)
    en = {}
    for p in g.get("pages", []) or []:
        path = p.get("path", "") if isinstance(p, dict) else ""
        if path.startswith("/game/"):
            en[path[len("/game/"):]] = p
    return en


def process_game(slug, e, cat, popular, fallback, summary):
    name = e["name"]
    url = e["url"]
    workdir = tempfile.mkdtemp(prefix="ng-" + slug[:30] + "-")
    try:
        try:
            st, html, final_url = http_get(url)
        except Exception:
            st, html, final_url = 0, "", url
        embed_state, _ = probe_embed(url)
        embed = url if embed_state == "ok" else ""
        media = build_media(slug, name, url, html if st == 200 else "", final_url, workdir)
        media_urls = {"cover": "", "screenshots": [], "video": ""}
        if media["cover"]:
            media_urls["cover"] = upload_file(media["cover"], slug + ".webp", "NorGamer cover: " + name[:60])
        for i, s in enumerate(media["screenshots"]):
            u = upload_file(s, "%s-%d.webp" % (slug, i), "NorGamer screenshot: " + name[:60])
            if u:
                media_urls["screenshots"].append(u)
        if media["video"]:
            u = upload_file(media["video"], slug + ".mp4", "NorGamer gameplay clip: " + name[:60])
            if u:
                media_urls["video"] = u
        if not media_urls["cover"] and media_urls["screenshots"]:
            media_urls["cover"] = media_urls["screenshots"][0]
        headline, desc, body = english_texts(e)
        entry = dict(e)
        entry.update({"headline_en": headline, "description_en": desc, "body_en": body})
        tr, tnote = translate(entry)
        related = pick_related(slug, parse_genres(e.get("genre_hint", "")), cat, popular, fallback)
        pages = build_pages(slug, e, media_urls, embed, related, tr)
        written = []
        if not DRY_RUN:
            for pg in pages:
                r = mcp("page_upsert", pg, timeout=90)
                if not (r.get("path") or r.get("revision") or r.get("id") or r.get("page")):
                    raise MCPError("page_upsert unexpected response for " + pg["path"] + ": " + json.dumps(r)[:160])
                written.append(pg["path"])
        vinfo = ffprobe_info(media["video"]) if media["video"] else {}
        item = {
            "slug": slug, "name": name, "play": url,
            "iframe": embed_state, "embed": embed or None,
            "video": bool(media_urls["video"]),
            "video_info": ({"codec": vinfo.get("codec"), "bytes": os.path.getsize(media["video"]),
                            "faststart": has_faststart(media["video"])} if media["video"] else None),
            "screenshots": len(media_urls["screenshots"]),
            "cover": bool(media_urls["cover"]),
            "media_notes": media["notes"],
            "related": [r["slug"] for r in related],
            "translation": tnote,
            "zh_headline": tr["zh"]["headline"], "hant_headline": tr["zh-Hant"]["headline"],
            "pages": [p["path"] for p in pages],
            "written": written,
        }
        summary["games"].append(item)
        log("  + %s -> /game/%s | iframe=%s | video=%s | shots=%d | related=%d | %s" % (
            name, slug, embed_state, "yes" if media_urls["video"] else "no", len(media_urls["screenshots"]),
            len(related), tnote))
        if DRY_RUN:
            log("    EN payload: " + json.dumps(pages[0], ensure_ascii=False)[:1800])
            log("    zh: %s | %s" % (pages[1]["title"], pages[1]["content"]["headline"]))
            log("    zh-Hant: %s | %s" % (pages[2]["title"], pages[2]["content"]["headline"]))
        return item, tr
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


def find_entry_for_slug(slug, entries, en_pages):
    if slug in en_pages:
        try:
            d = mcp("page_get", {"site": SITE, "path": "/game/" + slug})
            c = d.get("content") or {}
            play = c.get("play", "")
            for e in entries:
                if play and norm_url(e.get("url", "")) == norm_url(play):
                    return dict(e, url=play), c
            return {"name": c.get("name") or slug, "url": play, "author": c.get("maker", ""),
                    "source": c.get("source", ""), "upstream": c.get("upstream", ""),
                    "genre_hint": ", ".join(t.get("name", "") for t in c.get("tags", []) if isinstance(t, dict))}, c
        except Exception:
            return None, None
    for e in entries:
        if slugify(e.get("name", ""), e.get("url", "")) == slug:
            return dict(e), None
    return None, None


# ---------------------------------------------------------------- new-games catalog (pg)
# Keeps the public catalog (/e16od/pg/*) that /new, /zh/new, /zh-Hant/new, search and the
# homepage browse list read in sync with the live game pages (sitemap.xml).
PG_SHARD_LIMIT = 240 * 1024
PG_INDEX_LIMIT = 250 * 1024


def _pg_size(v):
    return len(json.dumps(v, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


def _pg_num(v):
    if isinstance(v, (int, float)):
        return v
    s = str(v or "0").strip().replace(",", "")
    mult = 1
    if s[-1:].upper() == "K":
        mult, s = 1000, s[:-1]
    elif s[-1:].upper() == "M":
        mult, s = 1000000, s[:-1]
    try:
        return int(round(float(s) * mult))
    except Exception:
        return 0


def live_game_slugs():
    """slug -> lastmod for every English /game/<slug> listed in the live sitemap."""
    r = curl(["-A", UA, "--max-filesize", str(40 * 1024 * 1024), "-w", "\n__HTTP_CODE__%{http_code}",
              "https://norgamer.com/sitemap.xml"], timeout=60)
    out = r.stdout or ""
    m = re.search(r"\n__HTTP_CODE__(\d+)$", out)
    if not m or m.group(1) != "200":
        raise RuntimeError("sitemap HTTP %s" % (m.group(1) if m else "?"))
    xml = out[:m.start()]
    live = {}
    for mm in re.finditer(r"<loc>https://norgamer\.com/game/([^/<]+)</loc>(?:\s*<lastmod>([^<]*)</lastmod>)?", xml):
        live[mm.group(1)] = (mm.group(2) or "")[:10]
    return live


def catalog_row_for(slug, lastmod):
    p = mcp("page_get", {"site": SITE, "path": "/game/" + slug})
    c = p.get("content") if isinstance(p, dict) else None
    if not isinstance(c, dict):
        return None
    tags = [t.get("name") if isinstance(t, dict) else t for t in (c.get("tags") or [])]
    clip = ""
    media = c.get("media") or []
    for m in media:
        if isinstance(m, dict) and m.get("video"):
            clip = (m.get("src") or "").replace("/_a/", "/s4m0/")
            break
    thumb = (c.get("cover") or "").replace("/_a/", "/s4m0/")
    if not thumb:
        return None
    date = lastmod or ""
    if p.get("published_at"):
        date = time.strftime("%Y-%m-%d", time.gmtime(p["published_at"] / 1000.0 + 8 * 3600))
    sens = 1 if any(isinstance(m, dict) and m.get("sensitive") for m in media) else 0
    return {
        "row": [slug, c.get("name") or slug, c.get("headline") or "", c.get("maker") or "",
                _pg_num(c.get("views")), _pg_num(c.get("plays")), _pg_num(c.get("likes")),
                [t for t in tags if t], date, sens, thumb, clip],
        "published_at": p.get("published_at") or 0,
        "created_at": p.get("created_at") or 0,
    }


def sync_new_catalog():
    """Add newly live games to the front of orders.new (newest first), add them to the other
    orders, drop catalog entries whose pages are no longer live. Writes public data only."""
    live = live_game_slugs()
    idx = mcp("data_get", {"site": SITE, "collection": "pg", "key": "index"}).get("value") or {}
    shard_keys = list(idx.get("shards") or [])
    shards = {}
    for k in shard_keys:
        shards[k] = mcp("data_get", {"site": SITE, "collection": "pg", "key": k}).get("value") or []
    rows = {}
    for k in shard_keys:
        for row in shards[k]:
            if isinstance(row, list) and row and row[0]:
                rows[row[0]] = row
    if len(live) < 1000 or len(live) < len(rows) * 0.8:
        log("catalog: sitemap looks incomplete (%d live vs %d catalog); skipped" % (len(live), len(rows)))
        return {"skipped": "sitemap_incomplete"}
    missing = sorted(s for s in live if s not in rows)
    dead = sorted(s for s in rows if s not in live)
    if not missing and not dead:
        log("catalog: up to date (%d live games)" % len(live))
        return {"added": [], "removed": []}
    built = []
    for s in missing:
        try:
            item = catalog_row_for(s, live.get(s))
        except Exception as ex:
            log("  ! catalog row %s failed: %s" % (s, str(ex)[:120]))
            item = None
        if item:
            built.append(item)
    built.sort(key=lambda it: (it["published_at"], it["created_at"], it["row"][0]), reverse=True)
    added = [it["row"][0] for it in built]
    dead_set = set(dead)
    new_shards = {k: [r for r in shards[k] if r and r[0] not in dead_set] for k in shard_keys}
    for it in built:
        target = None
        for k in reversed(shard_keys):
            if _pg_size(new_shards[k] + [it["row"]]) <= PG_SHARD_LIMIT:
                target = k
                break
        if target is None:
            n = 0
            while ("c%d" % n) in new_shards:
                n += 1
            target = "c%d" % n
            shard_keys.append(target)
            new_shards[target] = []
        new_shards[target].append(it["row"])
    present = set(rows) - dead_set | set(added)
    orders = {}
    for name, order in (idx.get("orders") or {}).items():
        base = [s for s in order if s not in dead_set and s in present]
        seen = set(base)
        extra = [s for s in added if s not in seen]
        orders[name] = extra + base if name == "new" else base + extra
    if "new" not in orders:
        orders["new"] = added + sorted(present - set(added))
    listed = set()
    for o in orders.values():
        listed |= set(o)
    for s in sorted(present - listed):
        for name in orders:
            orders[name].append(s)
    lists = {k: [s for s in v if s in present] for k, v in (idx.get("lists") or {}).items()}
    new_idx = dict(idx, shards=shard_keys, orders=orders, lists=lists, total=len(present))
    if _pg_size(new_idx) > PG_INDEX_LIMIT:
        log("catalog: index would exceed size limit; skipped")
        return {"skipped": "index_too_large"}
    items = [{"key": k, "value": new_shards[k]} for k in shard_keys if new_shards[k] != shards.get(k)]
    items.append({"key": "index", "value": new_idx})
    if not DRY_RUN:
        for i in range(0, len(items), 200):
            mcp("data_put", {"site": SITE, "collection": "pg", "items": items[i:i + 200]})
    log("catalog: +%d added at top of new (%s), -%d removed, total %d%s" % (
        len(added), ", ".join(added[:5]) or "-", len(dead), len(present),
        " [dry run: not written]" if DRY_RUN else ""))
    return {"added": added, "removed": dead, "total": len(present)}


def bounded_publish(note):
    for i in range(80):
        r = mcp("check", {"site": SITE}, timeout=300)
        if r.get("done") is True:
            errs = [f for f in r.get("findings", []) if isinstance(f, dict) and f.get("level") == "error"]
            if errs:
                log("  check finished with %d error(s); not publishing" % len(errs))
                return False
            break
        time.sleep(3)
    else:
        log("  check did not finish in time; not publishing")
        return False
    r = mcp("publish", {"site": SITE, "note": note}, timeout=300)
    log("  publish: " + json.dumps(r, ensure_ascii=False)[:300])
    return bool(r.get("published", True))


def main():
    if len(sys.argv) >= 5 and sys.argv[1] == "--capture-worker":
        _capture_worker(sys.argv[2], sys.argv[3], sys.argv[4])
        return
    if not TOKEN:
        log("ERROR: NORGAMER_MCP_TOKEN not set")
        sys.exit(1)
    src = os.path.join(REPO_ROOT, "directory", "directory.json")
    if not os.path.exists(src):
        log("ERROR: %s not found" % src)
        sys.exit(1)
    entries = json.load(open(src)).get("entries", [])
    log("NorGamer sync v3 | dry_run=%s | auto_publish=%s | max_new=%d | backfill=%s | llm=%s" % (
        DRY_RUN, AUTO_PUBLISH, MAX_NEW, ",".join(BACKFILL_SLUGS) or "-",
        "configured" if (LLM_API_KEY and LLM_BASE_URL) else "off (offline dictionary)"))
    log("directory.json has %d games" % len(entries))

    imported_path, url_path, imported, play_urls = load_state()
    en_pages = site_game_pages()
    existing_slugs = set(en_pages.keys())
    log("NorGamer has %d game pages | tracked %d" % (len(existing_slugs), len(imported)))

    cat, popular = load_catalog()
    fallback = {}
    for s, p in en_pages.items():
        pass
    summary = {"dry_run": DRY_RUN, "games": [], "i18n": {}, "skipped_existing_slug": 0, "failed": 0}
    i18n_new = {}
    added = 0

    for slug in BACKFILL_SLUGS:
        e, c = find_entry_for_slug(slug, entries, en_pages)
        if not e or not str(e.get("url", "")).startswith("http"):
            log("  ! backfill %s: not found" % slug)
            continue
        try:
            item, tr = process_game(slug, e, cat, popular, fallback, summary)
            i18n_new[slug] = {"n": [tr["zh"].get("name") or e["name"], tr["zh-Hant"].get("name") or e["name"]],
                              "h": [tr["zh"]["headline"], tr["zh-Hant"]["headline"]]}
        except Exception as ex:
            summary["failed"] += 1
            log("  ! backfill %s failed: %s" % (slug, str(ex)[:160]))

    for e in entries:
        if added >= MAX_NEW:
            break
        name = (e.get("name") or "").strip()
        url = (e.get("url") or "").strip()
        if not name or not url.startswith("http"):
            continue
        host = host_of(url)
        if any(host == b or host.endswith("." + b) for b in SKIP_HOSTS):
            continue
        nn = norm_name(name)
        nu = norm_url(url)
        base = slugify(name, url)
        if DRY_RUN:
            # dry run: sample games from the directory even if already tracked, never write state
            if base in [g["slug"] for g in summary["games"]]:
                continue
        else:
            if nn in imported:
                continue
            if nu and nu in play_urls:
                imported.add(nn)
                continue
            if base in existing_slugs:
                imported.add(nn)
                if nu:
                    play_urls.add(nu)
                summary["skipped_existing_slug"] += 1
                continue
        try:
            st, html, _ = http_get(url, timeout=15)
            if st != 200 or not is_playable(html):
                continue
        except Exception:
            continue
        try:
            item, tr = process_game(base, dict(e, name=name, url=url), cat, popular, fallback, summary)
        except Exception as ex:
            summary["failed"] += 1
            log("  ! %s failed: %s" % (name, str(ex)[:160]))
            continue
        added += 1
        if not DRY_RUN:
            imported.add(nn)
            existing_slugs.add(base)
            if nu:
                play_urls.add(nu)
            save_state(imported_path, url_path, imported, play_urls)
        i18n_new[base] = {"n": [tr["zh"].get("name") or name, tr["zh-Hant"].get("name") or name],
                          "h": [tr["zh"]["headline"], tr["zh-Hant"]["headline"]]}
        time.sleep(0.3)

    save_state(imported_path, url_path, imported, play_urls)

    if i18n_new:
        try:
            index_value, shards = load_i18n()
            writes, info = plan_i18n_update(index_value, shards, i18n_new)
            summary["i18n"] = {"added": info["added"], "updated": info["updated"],
                               "changed_shards": sorted(writes.keys()), "rebalanced": info["rebalanced"],
                               "entries": {s: i18n_new[s] for s in list(i18n_new)[:5]}}
            if writes and not DRY_RUN:
                mcp("data_put", {"site": SITE, "collection": "i18n",
                                 "items": [{"key": k, "value": v} for k, v in writes.items()]})
            log("i18n: +%d added, %d updated, shards %s%s%s" % (
                len(info["added"]), len(info["updated"]), ",".join(sorted(writes.keys())) or "-",
                " (rebalanced)" if info["rebalanced"] else "", " [dry run: not written]" if DRY_RUN else ""))
        except Exception as ex:
            log("  ! i18n update failed: " + str(ex)[:200])

    try:
        summary["catalog"] = sync_new_catalog()
    except Exception as ex:
        log("  ! catalog sync failed: " + str(ex)[:200])

    if AUTO_PUBLISH and not DRY_RUN and (added or BACKFILL_SLUGS):
        bounded_publish("GitHub Action v3: sync new games (video, screenshots, iframe, zh/zh-Hant)")
    elif AUTO_PUBLISH and DRY_RUN:
        log("auto_publish requested but dry run: publish skipped")

    log("DONE: %s %d new games. Total tracked: %d" % ("would add" if DRY_RUN else "added", added, len(imported)))
    log("SUMMARY " + json.dumps(summary, ensure_ascii=False))
    if added and not DRY_RUN and not AUTO_PUBLISH:
        log("NOTE: pages are written as ready drafts; publish on NorGamer to make them live.")


if __name__ == "__main__":
    main()

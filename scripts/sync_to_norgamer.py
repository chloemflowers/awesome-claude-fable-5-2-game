#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GitHub Action v4: sync newly collected games from this repo's directory.json to NorGamer.

For every new game it builds English, Simplified Chinese and Traditional Chinese content,
uploads media to https://img.norgamer.com/s_5l11253z6n5o63/ through NorGamer, and writes one
trilingual row to the standalone NorGamer D1 database via POST /api/admin/games/upsert.
The worker publishes new games at the top of /new and invalidates the site cache.

Environment:
  NORGAMER_ADMIN_TOKEN  Bearer token for the standalone NorGamer sync API (required)
  MAX_NEW               max new games per run (default 40)
  DRY_RUN=1             build everything, print a summary, write nothing anywhere
  BACKFILL_SLUGS        comma separated existing slugs to rebuild
  LLM_API_KEY, LLM_BASE_URL, LLM_MODEL   optional OpenAI-compatible translation LLM
  CAPTURE=0             disable Playwright capture (tests)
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
from urllib.parse import urljoin, urlparse, quote, parse_qsl, urlencode, unquote

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NORGAMER_URL = "https://norgamer.com"
IMG_CDN = "https://img.norgamer.com/s_5l11253z6n5o63/"
SYNC_TOKEN = os.environ.get("NORGAMER_ADMIN_TOKEN", "").strip()
_SITE_GAMES = None
SITE = "norgamer.com"
SITE_HOSTS = ("norgamer.com", "www.norgamer.com")


def _int_env(name, default):
    try:
        return max(0, int(str(os.environ.get(name, default)).strip() or default))
    except Exception:
        return default


def _flag(name):
    return str(os.environ.get(name, "")).strip().lower() in ("1", "true", "yes", "on")


MAX_NEW = _int_env("MAX_NEW", 40)
DRY_RUN = _flag("DRY_RUN")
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


# ---------------------------------------------------------------- HTTP
def curl(args, timeout=30):
    return subprocess.run(["curl", "-sL"] + args + ["-m", str(timeout)],
                          capture_output=True, text=True, errors="ignore", timeout=timeout + 15)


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


TRACKING_PARAMS = {"fbclid", "gclid", "dclid", "msclkid", "yclid", "igshid", "mc_cid", "mc_eid",
                   "ref", "ref_src", "referrer", "source", "src", "si", "feature", "_ga", "_gl", "spm"}


def norm_url(u):
    """Canonical key for a play URL: ignores scheme, www, trailing slash, fragments,
    tracking parameters and query order, so the same game is recognised across sources."""
    try:
        u = str(u or "").strip()
        if not u:
            return ""
        if u.startswith("//"):
            u = "https:" + u
        elif not re.match(r"^[a-z][a-z0-9+.-]*://", u, re.I):
            u = "https://" + u
        p = urlparse(u)
        h = (p.hostname or "").lower().rstrip(".")
        if h.startswith("www."):
            h = h[4:]
        if not h:
            return ""
        if p.port and p.port not in (80, 443):
            h += ":%d" % p.port
        path = unquote(p.path or "")
        path = re.sub(r"/(?:index\.html?)?$", "", path, flags=re.I).rstrip("/").lower()
        q = []
        for k, v in parse_qsl(p.query, keep_blank_values=False):
            kl = k.strip().lower()
            if kl.startswith("utm_") or kl in TRACKING_PARAMS:
                continue
            q.append((kl, v))
        q.sort()
        return h + path + ("?" + urlencode(q) if q else "")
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
                                              "--autoplay-policy=no-user-gesture-required", "--mute-audio",
                                              "--disable-blink-features=AutomationControlled"])
            ctx = browser.new_context(viewport={"width": 1280, "height": 720}, user_agent=UA,
                                      locale="en-US",
                                      extra_http_headers={"Accept-Language": "en-US,en;q=0.9"},
                                      record_video_dir=vdir, record_video_size={"width": 1280, "height": 720})
            ctx.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            page = ctx.new_page()
            t0 = time.time()
            resp = None
            try:
                resp = page.goto(url, wait_until="domcontentloaded", timeout=25000)
            except Exception as ex:
                result["reason"] = "goto failed: " + str(ex)[:80]
            status = resp.status if resp is not None else 0
            result["status"] = status
            blocked = ""
            if status in (401, 403, 429, 503):
                blocked = "http %d" % status
            else:
                try:
                    title = (page.title() or "").lower()
                except Exception:
                    title = ""
                try:
                    head = (page.content() or "")[:20000].lower()
                except Exception:
                    head = ""
                if any(k in title for k in ("attention required", "just a moment", "access denied")) or \
                        ("challenge-platform" in head and "cf-" in head) or "cf-error-details" in head:
                    blocked = "cloudflare challenge"
            if blocked:
                # Never screenshot a Cloudflare / error page: report blocked so fallbacks run.
                result["blocked"] = True
                result["reason"] = "blocked: " + blocked
                ctx.close()
                browser.close()
                json.dump(result, open(out_json, "w"))
                return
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


# ---------------------------------------------------------------- cover fallbacks
PLACEHOLDER_RE = re.compile(r"norgamer[\s_-]*studio|placeholder|default[-_]?(cover|thumb|og)|/logo[^/]*\.(png|jpe?g|webp|svg)", re.I)


def is_placeholder_url(u):
    return bool(u) and bool(PLACEHOLDER_RE.search(u))


GITHUB_CARD_HOSTS = ("opengraph.githubassets.com", "repository-images.githubusercontent.com",
                     "github.githubassets.com", "socialify.git.ci")


def is_github_card_url(u):
    """GitHub repository social preview cards (repo name, Contributors/Issues/Stars/Forks) are not gameplay."""
    try:
        host = (urlparse(str(u or "")).hostname or "").lower()
    except Exception:
        return False
    return any(host == h or host.endswith("." + h) for h in GITHUB_CARD_HOSTS)


def looks_like_github_card(path):
    """Detect the GitHub repository preview card layout: 2:1 canvas, near-white background,
    dark repo title, grey description lines and the thin yellow/red accent bar at the bottom."""
    try:
        from PIL import Image
        im = Image.open(path).convert("RGB")
        ratio = im.width / max(1, im.height)
        if not (1.9 <= ratio <= 2.1):
            return False
        sm = im.resize((200, 100))
        px = sm.load()
        white = sum(1 for y in range(100) for x in range(200)
                    if min(px[x, y]) > 235) / 20000.0
        if white < 0.55:
            return False
        # accent bar: GitHub cards end in a saturated colour strip (language colour) across the width
        import colorsys
        bar = 0
        for y in range(94, 100):
            c = 0
            for x in range(200):
                r, g, b = px[x, y]
                _h, sat, val = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
                if sat > 0.35 and val > 0.35:
                    c += 1
            bar = max(bar, c)
        if bar < 150:
            return False
        # dark text block in the upper-left half (owner/repo title)
        dark = sum(1 for y in range(15, 50) for x in range(5, 120) if max(px[x, y]) < 90)
        return dark >= 8
    except Exception:
        return False


def is_github_card(path, url=""):
    return is_github_card_url(url) or looks_like_github_card(path)


def looks_like_cloudflare_image(path):
    """Cloudflare block pages are mostly white/flat with a small orange logo; reject flat near-white images."""
    try:
        from PIL import Image
        im = Image.open(path).convert("RGB").resize((64, 36))
        px = list(im.getdata())
        white = sum(1 for r, g, b in px if r > 235 and g > 235 and b > 235) / len(px)
        colors = len(set((r // 16, g // 16, b // 16) for r, g, b in px))
        return white > 0.80 and colors < 40
    except Exception:
        return False


def save_cover_candidate(url, dest_base):
    """Download an image URL and return a local raster path if it is a usable cover, else ''."""
    if not url or not url.startswith("http") or is_placeholder_url(url) or is_github_card_url(url):
        return ""
    ok, ctype = http_download(url, dest_base, timeout=30, max_bytes=15 * 1024 * 1024)
    if not ok:
        return ""
    try:
        from PIL import Image
        im = Image.open(dest_base)
        if im.width < 320 or im.height < 180:
            return ""
        if im.width / max(1, im.height) > 3.2:
            return ""
    except Exception:
        return ""
    if looks_like_cloudflare_image(dest_base):
        return ""
    if looks_like_github_card(dest_base):
        return ""
    return dest_base


def x_status_media(url):
    """Image URLs from a public X post via fxtwitter / vxtwitter (photos, video thumbnails)."""
    m = re.search(r"(?:x|twitter|fxtwitter|vxtwitter)\.com/[^/]+/status/(\d+)", url or "")
    if not m:
        return []
    sid = m.group(1)
    out = []
    for api in ("https://api.fxtwitter.com/status/" + sid, "https://api.vxtwitter.com/Twitter/status/" + sid):
        code, body, _ = http_get(api, timeout=20, max_bytes=2000000)
        if code != 200 or not body:
            continue
        try:
            d = json.loads(body)
        except Exception:
            continue
        tweet = d.get("tweet") if isinstance(d.get("tweet"), dict) else d
        media = tweet.get("media") or {}
        if isinstance(media, dict):
            for p in media.get("photos") or []:
                if isinstance(p, dict) and p.get("url"):
                    out.append(p["url"])
            for v in media.get("videos") or []:
                if isinstance(v, dict) and v.get("thumbnail_url"):
                    out.append(v["thumbnail_url"])
            for a in media.get("all") or []:
                if isinstance(a, dict):
                    if a.get("type") == "photo" and a.get("url"):
                        out.append(a["url"])
                    elif a.get("thumbnail_url"):
                        out.append(a["thumbnail_url"])
        for p in tweet.get("mediaURLs") or []:
            if isinstance(p, str) and re.search(r"\.(jpe?g|png|webp)", p, re.I):
                out.append(p)
        if out:
            break
    seen, uniq = set(), []
    for u in out:
        if u not in seen:
            seen.add(u)
            uniq.append(u)
    return uniq


def page_preview_images(url):
    """og:image / twitter:image / JSON-LD image from a public page (upstream detail page etc.)."""
    if not url or not url.startswith("http"):
        return []
    code, body, final = http_get(url, timeout=20)
    if code != 200 or not body:
        return []
    out = []
    og = absolutize(meta_content(body, ["og:image", "og:image:url", "twitter:image", "twitter:image:src"]), final)
    if og:
        out.append(og)
    for b in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)<\/script>', body, re.S):
        try:
            d = json.loads(b)
        except Exception:
            continue
        ds = d if isinstance(d, list) else [d]
        for x in ds:
            if not isinstance(x, dict):
                continue
            imgs = x.get("image") or []
            if isinstance(imgs, str):
                imgs = [imgs]
            for i in imgs:
                if isinstance(i, dict):
                    i = i.get("url", "")
                if isinstance(i, str) and i:
                    out.append(absolutize(i, final))
    m = re.match(r"(https://astra-games\.ycombinator\.com/g/[A-Za-z0-9_-]+)", url)
    if m:
        out.insert(0, m.group(1) + "/card.png")
    # prefer real covers over thumbnails
    out = sorted(dict.fromkeys(out), key=lambda u: (0 if "/covers/" in u or "-cover." in u or "card.png" in u else 1))
    return out


def fallback_cover(slug, e, play_url, workdir, notes):
    """Find a real cover when capture/play-page media failed.
    Order: upstream_cover -> source post/page (X via fxtwitter, upstream detail og:image) -> play URL og:image."""
    raw_dir = os.path.join(workdir, "fallback")
    os.makedirs(raw_dir, exist_ok=True)
    candidates = []
    up = (e.get("upstream_cover") or "").strip()
    if up:
        candidates.append(("upstream_cover", up))
    source = (e.get("source") or "").strip()
    page = (e.get("upstream_page") or "").strip()
    for s in (source, page):
        if not s:
            continue
        if re.search(r"(?:x|twitter)\.com/[^/]+/status/\d+", s):
            for u in x_status_media(s):
                candidates.append(("x post media", u))
        else:
            for u in page_preview_images(s):
                candidates.append(("source page preview", u))
    for u in page_preview_images(play_url):
        candidates.append(("play page preview", u))
    tried = set()
    for i, (why, u) in enumerate(candidates):
        if u in tried:
            continue
        tried.add(u)
        local = save_cover_candidate(u, os.path.join(raw_dir, "cand-%d.bin" % i))
        if not local:
            continue
        w = to_webp(local, os.path.join(workdir, slug + "-fb.webp"), max_width=960)
        if w:
            notes.append("cover fallback: %s (%s)" % (why, u[:120]))
            return w
    notes.append("cover fallback: none of %d candidates usable" % len(tried))
    return ""



def build_media(slug, name, play_url, html, final_url, workdir, entry=None):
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
        if is_github_card_url(u):
            media["notes"].append("rejected GitHub repository preview card: " + u[:100])
            continue
        ip = os.path.join(raw_dir, "source-img-%d.bin" % i)
        ok, ctype = http_download(u, ip, timeout=30, max_bytes=15 * 1024 * 1024)
        if ok:
            try:
                from PIL import Image
                im = Image.open(ip)
                if im.width >= 320 and im.height >= 180:
                    if looks_like_github_card(ip):
                        media["notes"].append("rejected GitHub repository preview card: " + u[:100])
                        continue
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
    if cap.get("blocked"):
        media["notes"].append("play page blocked the capture (%s)" % str(cap.get("reason", ""))[:60])
    if not media["cover"]:
        fb = fallback_cover(slug, entry or {}, play_url, workdir, media["notes"])
        if fb:
            media["cover"] = fb
            if fb not in media["screenshots"]:
                media["screenshots"] = [fb] + media["screenshots"]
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


def replace_title(text, old, new):
    """Replace an exact original title inside generated text."""
    if isinstance(text, str) and old and new and old != new:
        return text.replace(old, new)
    return text


# --- title cleanup
_MODEL_VERSION = r"\d+(?:[.\-]\d+)*"

_MODEL_NAME = (
    r"(?:"
    r"claude(?:[ \-]+(?:code|opus|sonnet|haiku|fable|mythos))?(?:[ \-]+(?:opus|sonnet|haiku|fable|mythos))?(?:[ \-]+" + _MODEL_VERSION + r")?"
    r"|(?:opus|sonnet|haiku|fable|mythos)[ \-]+" + _MODEL_VERSION +
    r"|(?:openai[ \-]+)?(?:chatgpt|gpt)(?:[ \-]*" + _MODEL_VERSION + r")?(?:[ \-]+(?:astra|sol|terra|luna|codex|mini|nano|pro|turbo))*"
    r"|gpt[ \-]*" + _MODEL_VERSION + r"o"
    r"|astra"
    r"|(?:google[ \-]+)?gemini(?:[ \-]+" + _MODEL_VERSION + r")?(?:[ \-]+(?:pro|flash|ultra|neon|carbon|argon|hydrogen|lite|" + _MODEL_VERSION + r"))*"
    r"|gemini[ \-]+" + _MODEL_VERSION + r"(?:[ \-]+(?:pro|flash|ultra|neon|carbon|argon|hydrogen|lite|high))*"
    r"|codex|cursor|deepseek(?:[ \-]?[vr]?" + _MODEL_VERSION + r")?"
    r"|grok(?:[ \-]+" + _MODEL_VERSION + r")?"
    r"|glm(?:[ \-]*" + _MODEL_VERSION + r")?"
    r"|kimi(?:[ \-]?k?" + _MODEL_VERSION + r")?"
    r"|qwen(?:[ \-]*" + _MODEL_VERSION + r")?"
    r")"
)
_ONE_MODEL_RE = re.compile(
    r"(?:(?:made|built|created|generated)[ \t]+(?:with|by|using)[ \t]+|by[ \t]+|with[ \t]+|using[ \t]+|使用[ \t]*|用[ \t]*)?"
    + _MODEL_NAME +
    r"(?:[ \t]+(?:max|high|xhigh|ultra|medium|low|thinking|preview))?"
    r"(?:[ \t]*\((?:max|high|xhigh|ultra|medium|low|thinking)\))?"
    r"(?:[ \t]*(?:build|edition|version|版|版本)|[ \t]*(?:制作|製作|打造|生成|做的))?",
    re.I | re.X,
)
_PLATFORM_RE = re.compile(
    r"网页版|網頁版|网页游戏|網頁遊戲|在线版|線上版|浏览器版|瀏覽器版|浏览器游戏|瀏覽器遊戲|"
    r"web[ \t]+version|web[ \t]+edition|browser[ \t]+version|browser[ \t]+edition|"
    r"web[ \t]+game|browser[ \t]+game|free[ \t]+browser[ \t]+game|play[ \t]+online|html5[ \t]+version",
    re.I | re.X,
)


def _single_model_tag(text):
    text = text.strip()
    if not text:
        return False
    if _ONE_MODEL_RE.fullmatch(text):
        return True
    # combinations such as "Codex - GPT-6.2 Astra Max"
    parts = re.split(r"[ \t]+-[ \t]+", text)
    if len(parts) == 2 and all(_ONE_MODEL_RE.fullmatch(p.strip()) for p in parts):
        return True
    return False


def _is_model_tag(text):
    parts = re.split(r"[ \t]*[;；+][ \t]*|[ \t]+(?:&|and|/)[ \t]+", text.strip())
    return bool(parts) and all(_single_model_tag(p) for p in parts)


_TITLE_SEP_RE = re.compile(r"[ \t]*[·•|｜][ \t]*|[ \t]+[—–-][ \t]+|[ \t]*[—–][ \t]+|[ \t]+[—–][ \t]*")


def clean_title(title):
    """Remove only trailing, explicitly separated model credits and platform tags.
    Real subtitles and model names that are part of the game's name are kept."""
    original = str(title or "")
    t = original.strip()
    for _ in range(6):
        before = t
        # Parenthesized or bracketed trailing tag.
        m = re.search(r"[ \t]*[（(\[【]([^（）()\[\]【】]*(?:\([^()]*\)[^（）()\[\]【】]*)?)[）)\]】]$", t)
        if m and m.start() > 0:
            inner = m.group(1).strip()
            if _is_model_tag(inner) or _PLATFORM_RE.fullmatch(inner):
                t = t[:m.start()].rstrip()
                continue
            inner_parts = re.split(r"[ \t]*[·•][ \t]*", inner)
            if len(inner_parts) == 2 and inner_parts[0].strip() and _is_model_tag(inner_parts[1]):
                closing = t[-1]
                lead = t[m.start():m.start(1)]
                t = t[:m.start()] + lead + inner_parts[0].strip() + closing
                continue
        seps = list(_TITLE_SEP_RE.finditer(t))
        if seps:
            last = seps[-1]
            head = t[:last.start()].rstrip()
            tail = t[last.end():].strip()
            if head:
                if _is_model_tag(tail) or _PLATFORM_RE.fullmatch(tail):
                    t = head
                else:
                    # A genre/platform label before a removed model credit, e.g. "浏览器 FPS".
                    if original != t and re.fullmatch(r"(?:浏览器|瀏覽器)(?:[ \t]*[A-Za-z0-9]+)?(?:游戏|遊戲)?", tail):
                        t = head
        if t == before or not t:
            break
    return t or original

AGGREGATOR_GITHUB_OWNERS = {
    "chloemflowers", "ygx2378", "fengyiqicoder", "vibefin", "aigameshq",
    "momozi1996", "jiachengliu", "ummydev", "jackchen-me", "xianyu110",
}
_AUTHOR_CACHE = {}


def _valid_author(a):
    a = str(a or "").strip()
    if not a:
        return ""
    if a.lower() in ("unknown maker", "unknown", "unknown author", "anonymous", "none", "null",
                     "n/a", "na", "-", "?", "未知", "未知作者", "匿名", "无名", "無名"):
        return ""
    # Some collected records put genre notes into the author field.
    if len(a) > 80 or "\n" in a or re.search(r"https?://|游戏/可玩原型|遊戲/可玩原型", a, re.I):
        return ""
    return a


def _github_repo(url):
    try:
        p = urlparse(str(url or ""))
    except ValueError:
        return None
    h = (p.hostname or "").lower()
    parts = [unquote(x) for x in p.path.split("/") if x]
    if h in ("github.com", "www.github.com"):
        if len(parts) >= 2 and parts[0].lower() not in (
                "topics", "orgs", "features", "marketplace", "collections", "users", "sponsors", "settings", "apps"):
            repo = (parts[0], re.sub(r"\.git$", "", parts[1]))
        else:
            return None
    elif h.endswith(".github.io") and len(h.split(".")) == 3:
        owner = h.split(".")[0]
        repo = (owner, parts[0] if parts else owner + ".github.io")
    else:
        return None
    if repo[0].lower() in AGGREGATOR_GITHUB_OWNERS or repo[1].lower().startswith("awesome"):
        return None
    return repo


def _x_post(url):
    try:
        p = urlparse(str(url or ""))
    except ValueError:
        return None
    if (p.hostname or "").lower() not in ("x.com", "www.x.com", "twitter.com", "www.twitter.com", "mobile.twitter.com"):
        return None
    m = re.match(r"/([^/]+)/status(?:es)?/(\d+)", p.path)
    return (m.group(1), m.group(2)) if m else None


def _author_json(url):
    if url in _AUTHOR_CACHE:
        return _AUTHOR_CACHE[url]
    data = None
    try:
        code, body, _ = http_get(url, timeout=10, max_bytes=1000000)
        if code == 200 and body:
            data = json.loads(body)
    except Exception:
        data = None
    _AUTHOR_CACHE[url] = data
    return data


def x_author(url):
    post = _x_post(url)
    if not post:
        return None
    user, tid = post
    d = _author_json("https://api.fxtwitter.com/%s/status/%s" % (quote(user, safe=""), tid))
    name = handle = ""
    text = ""
    if isinstance(d, dict) and isinstance(d.get("tweet"), dict):
        t = d["tweet"]
        a = t.get("author") or {}
        name, handle, text = a.get("name") or "", a.get("screen_name") or "", t.get("text") or ""
    if not handle:
        d = _author_json("https://api.vxtwitter.com/%s/status/%s" % (quote(user, safe=""), tid))
        if isinstance(d, dict) and d.get("user_screen_name"):
            name, handle, text = d.get("user_name") or "", d.get("user_screen_name") or "", d.get("text") or ""
    if not handle or not re.fullmatch(r"[A-Za-z0-9_]{1,30}", str(handle)):
        return None
    # A post that only reshares someone else's game should not be credited as its creator.
    if re.search(r"(?:made|built|created|developed) by @|(?:作者是|作者为|作者為)\s*@", text, re.I):
        mentions = re.findall(r"(?:(?:made|built|created|developed) by|(?:作者是|作者为|作者為))\s*@([A-Za-z0-9_]+)", text, re.I)
        if any(m.lower() != str(handle).lower() for m in mentions):
            return {"third_party": True}
    return {"author": handle, "author_handle": handle, "author_url": "https://x.com/" + handle}


def github_author(repo):
    if not repo:
        return None
    owner, name = repo
    d = _author_json("https://api.github.com/repos/%s/%s" % (quote(owner, safe=""), quote(name, safe="")))
    if not isinstance(d, dict):
        d = None
    if d and d.get("full_name"):
        if d.get("fork"):
            # Attribute a published fork only to its recorded original repository.
            parent = d.get("parent") or {}
            login = ((parent.get("owner") or {}).get("login") or "")
            if login:
                return {"author": login, "author_handle": login, "author_url": "https://github.com/" + login}
            return None
        login = ((d.get("owner") or {}).get("login") or "")
        if login and login.lower() not in AGGREGATOR_GITHUB_OWNERS:
            return {"author": login, "author_handle": login, "author_url": "https://github.com/" + login}
    return None


def github_author_from_record(repo):
    """Use GitHub's recorded owner URL when its API is unavailable or rate-limited."""
    if not repo:
        return None
    owner = repo[0]
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})*", owner):
        return None
    api = "https://api.github.com/repos/%s/%s" % (quote(repo[0], safe=""), quote(repo[1], safe=""))
    d = _AUTHOR_CACHE.get(api)
    if isinstance(d, dict) and d.get("full_name"):
        return None  # GitHub answered; do not override a fork or excluded owner.
    return {"author": owner, "author_handle": owner, "author_url": "https://github.com/" + owner}


def resolve_author(e):
    empty = {"author": "", "author_handle": "", "author_url": ""}
    raw = _valid_author(e.get("author"))
    sources = [str(e.get(k) or "") for k in ("source", "upstream_page", "url")]
    xurl = next((u for u in sources if _x_post(u)), "")
    ghurl = next((u for u in [sources[0], sources[2], sources[1]] if _github_repo(u)), "")
    ghinfo = _github_repo(ghurl) if ghurl else None

    handle = _valid_author(e.get("author_handle")).lstrip("@")
    author_url = str(e.get("author_url") or "").strip()
    if author_url and not re.match(r"https?://", author_url, re.I):
        author_url = ""

    x = None
    if xurl and not raw:
        x = x_author(xurl)
    if x and x.get("third_party"):
        x = None

    if raw:
        name = raw[1:] if re.fullmatch(r"@[A-Za-z0-9_]{1,30}", raw) else raw
        if not author_url and x:
            candidates = {name.lstrip("@").lower(), handle.lower()} - {""}
            if x["author_handle"].lower() in candidates:
                handle = x["author_handle"]
                author_url = x["author_url"]
        if not author_url and xurl:
            xu = _x_post(xurl)
            if xu and re.fullmatch(r"[A-Za-z0-9_]{1,30}", xu[0]):
                if name.lstrip("@").lower() == xu[0].lower():
                    handle = xu[0]
                    author_url = "https://x.com/" + xu[0]
        if not author_url and ghinfo and name.lstrip("@").lower() == ghinfo[0].lower():
            handle = ghinfo[0]
            author_url = "https://github.com/" + ghinfo[0]
        if not author_url and re.fullmatch(r"@[A-Za-z0-9_]{1,30}", raw) and xurl:
            xu = _x_post(xurl)
            if xu and xu[0].lower() == name.lower():
                handle = xu[0]
                author_url = "https://x.com/" + xu[0]
        return {"author": name, "author_handle": handle or name, "author_url": author_url}

    if x:
        return dict(x)
    # GitHub Pages identifies the account that publishes the game, even if the API is rate-limited.
    for u in [sources[0], sources[2], sources[1]]:
        repo = _github_repo(u)
        if repo:
            found = github_author(repo) or github_author_from_record(repo)
            if found:
                return found
    return empty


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


# ---------------------------------------------------------------- related cards
def load_catalog():
    """slug -> {"name", "thumb", "tags"} from standalone NorGamer (read-only)."""
    cat = {}
    pages = site_game_pages()
    published = [p for p in pages.values() if p.get("status") == "published"]
    published.sort(key=lambda p: (p.get("sort_popular") if p.get("sort_popular") is not None else 999999, p["slug"]))
    for p in published:
        try:
            tags = json.loads(p.get("tags_json") or "[]")
        except Exception:
            tags = []
        cat[p["slug"]] = {"name": p.get("title_en") or p["slug"], "tags": tags,
                          "thumb": p.get("thumb_url") or ""}
    return cat, [p["slug"] for p in published]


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
# ---------------------------------------------------------------- standalone NorGamer API
class NorGamerError(Exception):
    pass


MCPError = NorGamerError


def norgamer_api(method, path, payload=None, file_path=None, timeout=90, retries=3):
    """Authenticated request to the standalone NorGamer worker."""
    url = NORGAMER_URL + path
    last = ""
    for attempt in range(retries):
        fd, out_path = tempfile.mkstemp(prefix="ng-response-")
        os.close(fd)
        body_path = None
        try:
            args = ["curl", "-sS", "--max-time", str(timeout), "-X", method,
                    "-H", "@-", "-H", "Accept: application/json",
                    "-A", "NorGamer-Sync/4.0", "-o", out_path, "-w", "%{http_code}"]
            if file_path is not None:
                args += ["-H", "Content-Type: application/octet-stream", "--data-binary", "@" + file_path]
            elif payload is not None:
                fd, body_path = tempfile.mkstemp(prefix="ng-request-", suffix=".json")
                with os.fdopen(fd, "w", encoding="utf-8") as f:
                    json.dump(payload, f, ensure_ascii=False)
                args += ["-H", "Content-Type: application/json", "--data-binary", "@" + body_path]
            args.append(url)
            # Pass the credential through stdin so it does not appear in the process list.
            r = subprocess.run(args, input="Authorization: Bearer " + SYNC_TOKEN + "\n",
                               capture_output=True, text=True, errors="replace", timeout=timeout + 15)
            code = int(r.stdout.strip()) if (r.stdout or "").strip().isdigit() else 0
            with open(out_path, encoding="utf-8", errors="replace") as f:
                text = f.read()
            try:
                data = json.loads(text)
            except Exception:
                data = None
            if 200 <= code < 300 and isinstance(data, dict) and data.get("ok") is True:
                return data
            detail = data.get("error") if isinstance(data, dict) else (r.stderr or text)[:200]
            last = "%s %s -> HTTP %s: %s" % (method, path.split("?")[0], code, str(detail)[:300])
            if code and code not in (408, 409, 429) and code < 500:
                raise NorGamerError(last)
        except (subprocess.TimeoutExpired, OSError) as ex:
            last = str(ex)[:200]
        finally:
            for p in (out_path, body_path):
                if p and os.path.exists(p):
                    os.unlink(p)
        if attempt < retries - 1:
            time.sleep(2 + attempt * 3)
    raise NorGamerError(last)


def norm_media(u):
    if not u or not isinstance(u, str):
        return ""
    u = u.strip()
    if u.startswith("/_a/"):
        return IMG_CDN + u[4:]
    if u.startswith("/s4m0/"):
        return IMG_CDN + u[6:]
    return u


MODEL_PATTERNS = [
    ("claude-5-1", r"claude[ _-]?(?:(?:fable|opus|sonnet|haiku|code)[ _-]?)?5[._ -]1|(?:fable|opus|sonnet|haiku)[ _-]?5[._ -]1(?!\d)"),
    ("gpt-6-3-astra", r"(?<![\w])(?:gpt[ _-]?6[._ -]?3(?:[ _-]?astra)?|astra[ _-]?6[._ -]?3)(?!\d)"),
    ("claude-fable-5-2", r"claude[ _-]?(?:fable|sonnet|opus)?[ _-]?5[._ -]2"),
    ("claude-opus-5-5", r"claude[ _-]?opus[ _-]?5[._ -]5"),
    ("claude-opus-5-6", r"claude[ _-]?opus[ _-]?5[._ -]6(?!\d)"),
    ("gemini", r"\bgemini\b"),
    ("codex", r"\bcodex\b"),
    ("chatgpt", r"\bchatgpt\b"),
]


# Which NorGamer "made with" topic this repository is about. Used only when the upstream
# record does not name a model and the record comes from a source dedicated to that model.
REPO_MODEL = "gpt-6-3-astra" if "astra" in os.path.basename(REPO_ROOT).lower() else (
    "claude-fable-5-2" if "fable" in os.path.basename(REPO_ROOT).lower() else "")

# Sources whose every entry is curated for this repo's model (no per-entry model field).
REPO_MODEL_SOURCES = {
    "gpt-6-3-astra": {"flowith-ai", "momozi1996", "fengyiqicoder", "jackchen-me", "vibegamer.io",
                      "neongamewall.com", "astra-games.ycombinator.com"},
    # The Fable repo also mirrors multi-model lists (ygx2378, VibeFin/awesome-opus-5.5-games),
    # so only lists dedicated to Claude Fable 5.2 imply that model.
    "claude-fable-5-2": {"fengyiqicoder", "xianyu110", "ummydev", "neongamewall.com"},
}

MADE_WITH_RULES = [
    ("gpt-6-3-astra", r"gpt[ _-]?6[._ -]?3(?!\d)|astra[ _-]?6[._ -]?3|6[._ -]?3[ _-]?astra"),
    ("claude-fable-5-2", r"fable[ _-]?5[._ -]?2"),
    ("claude-opus-5-5", r"opus[ _-]?5[._ -]?5(?!\d)"),
    ("claude-opus-5-6", r"opus[ _-]?5[._ -]?6(?!\d)"),
    ("claude-5-1", r"claude[ _-]?(?:(?:fable|opus|sonnet|haiku|code)[ _-]?)?5[._ -]?1(?!\d)|fable[ _-]?5[._ -]?1(?!\d)"),
    ("gemini", r"\bgemini\b"),
    ("codex", r"\bcodex\b"),
]

_VIBEFIN_MODELS = None


def vibefin_models():
    """play-url key -> made_with tag in VibeFin/awesome-opus-5.5-games (mixed Opus 5.5 / Sonnet 5.5 / Astra list)."""
    global _VIBEFIN_MODELS
    if _VIBEFIN_MODELS is not None:
        return _VIBEFIN_MODELS
    _VIBEFIN_MODELS = {}
    code, body, _ = http_get("https://raw.githubusercontent.com/VibeFin/awesome-opus-5.5-games/main/data/grokgames.json",
                             timeout=30, max_bytes=8000000)
    if code == 200 and body:
        try:
            data = json.loads(body)
            games = data.get("games", []) if isinstance(data, dict) else data
            tag_map = {"opus-5.5": "claude-opus-5-5", "opus-5.6": "claude-opus-5-6", "astra": "gpt-6-3-astra"}
            for g in games or []:
                if not isinstance(g, dict):
                    continue
                key = norm_url(str(g.get("play_url") or ""))
                if key:
                    _VIBEFIN_MODELS[key] = tag_map.get(str(g.get("made_with") or "").strip().lower(), "")
        except Exception:
            pass
    return _VIBEFIN_MODELS


def made_with_from_model(model):
    found = []
    for slug, pattern in MADE_WITH_RULES:
        if re.search(pattern, model, re.I) and slug not in found:
            found.append(slug)
    return found


def resolve_made_with(e, detected):
    """Return the made_with value for a new game.
    1. The upstream record's own model field wins (mapped to existing NorGamer topic slugs;
       models without a topic, e.g. Claude Sonnet 5.5, stay empty).
    2. Otherwise VibeFin entries use that list's per-game made_with tag.
    3. Otherwise, only sources dedicated to this repo's model imply the repo model."""
    model = str(e.get("model") or "").strip()
    if model:
        mapped = made_with_from_model(model)
        # keep anything the page text already proved (e.g. codex) as well
        for d in detected:
            if d not in mapped and d in ("codex",):
                mapped.append(d)
        return ",".join(mapped)
    upstream = str(e.get("upstream") or "").strip().lower()
    if upstream == "vibefin":
        return vibefin_models().get(norm_url(e.get("url") or ""), "")
    if detected:
        return ",".join(detected)
    if REPO_MODEL and upstream in REPO_MODEL_SOURCES.get(REPO_MODEL, set()):
        return REPO_MODEL
    return ""


def game_payload(slug, e, pages):
    en, zh, zt = pages
    ce, cz, ct = en["content"], zh["content"], zt["content"]
    title = ce.get("name") or slug
    tz = cz.get("name") or title
    he = ce.get("headline") or ""
    hz = cz.get("headline") or he
    media = []
    video = ""
    for m in ce.get("media") or []:
        item = dict(m)
        for k in ("src", "thumb", "poster", "hd_video", "clip", "video"):
            if isinstance(item.get(k), str) and item[k]:
                item[k] = norm_media(item[k])
        if not video and m.get("video"):
            video = item.get("src") or ""
        media.append(item)
    cover = norm_media(ce.get("cover") or "")
    if is_placeholder_url(cover):
        cover = ""
    hd = norm_media(ce.get("hd_video") or "")
    text = " ".join([str(e.get("model") or ""), he, en.get("body") or ""])
    models = [name for name, pattern in MODEL_PATTERNS if re.search(pattern, text, re.I)]
    made_with = resolve_made_with(e, models)
    tags = []
    for t in ce.get("tags") or []:
        tag = t.get("name") if isinstance(t, dict) else t
        if tag:
            tags.append(str(tag))
    tm = time.gmtime(time.time() + 8 * 3600)
    date = ce.get("date") or (time.strftime("%b ", tm) + str(tm.tm_mday) + time.strftime(", %Y", tm))
    return {
        "slug": slug,
        "title_en": title, "title_zh": tz, "title_zh_hant": ct.get("name") or tz,
        "headline_en": he, "headline_zh": hz, "headline_zh_hant": ct.get("headline") or hz,
        "description_en": en.get("description") or he,
        "description_zh": zh.get("description") or hz,
        "description_zh_hant": zt.get("description") or ct.get("headline") or hz,
        "body_en": en.get("body") or "",
        "body_zh": zh.get("body") or en.get("body") or "",
        "body_zh_hant": zt.get("body") or zh.get("body") or en.get("body") or "",
        "play_url": ce["play"], "play_host": ce.get("play_host") or host_of(ce["play"]),
        "cover_url": cover, "thumb_url": cover,
        "video_480_url": video or hd, "video_720_url": hd,
        "media_json": json.dumps(media, ensure_ascii=False),
        "author": ce.get("maker") or "", "author_handle": ce.get("handle") or "",
        "author_url": ce.get("author_url") or "",
        "made_with": made_with, "works_on": ce.get("works") or "Desktop",
        "tags_json": json.dumps(tags, ensure_ascii=False),
        "sensitive": 1 if any(m.get("sensitive") for m in media) else 0,
        "status": "published", "published_date": date,
    }


def upload_file(path, name, note):
    if DRY_RUN:
        return "(dry-run not uploaded) " + name
    d = norgamer_api("POST", "/api/admin/media/upload?name=" + quote(name), file_path=path, timeout=180)
    url = norm_media(d.get("url", ""))
    if not url.startswith(IMG_CDN):
        raise NorGamerError("media upload returned an unexpected URL")
    return url


# ---------------------------------------------------------------- page payloads
def build_pages(slug, e, media_urls, embed, related, tr):
    if "author_handle" not in e:
        e = prepare_entry(e)
    name = clean_title(e["name"])
    headline, desc, body = english_texts(e)
    media = []
    shots = media_urls.get("screenshots", [])
    if media_urls.get("video"):
        poster = shots[0] if shots else media_urls.get("cover", "")
        media.append({"video": True, "src": media_urls["video"], "poster": poster, "thumb": poster,
                      "alt": name + " gameplay clip", "sensitive": False})
    for i, s in enumerate(shots):
        media.append({"src": s, "thumb": s, "alt": "%s screenshot %d" % (name, i + 1), "sensitive": False})
    author = clean_author(e.get("author"))
    content = {
        "view": "game", "slug": slug, "name": name, "headline": headline,
        "maker": author, "handle": (e.get("author_handle") or author) if author else "",
        "author_url": (e.get("author_url") or "") if author else "",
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
        translated_name = t.get("name") or name
        c["name"] = clean_title(translated_name)
        c["headline"] = clean_repeated_title(t["headline"], translated_name, c["name"])
        c["translation_of"] = "/game/" + slug
        pages.append({
            "site": SITE, "path": prefix + "/game/" + slug, "kind": "page", "template": template,
            "title": c["name"] + suffix,
            "description": replace_title(t["description"], translated_name, c["name"]),
            "content": c, "body": replace_title(t["body"], translated_name, c["name"]), "status": "ready",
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
    play_urls = {norm_url(u) for u in play_urls if u}
    play_urls.discard("")
    return imported_path, url_path, imported, play_urls


def save_state(imported_path, url_path, imported, play_urls):
    if DRY_RUN:
        return
    json.dump(sorted(imported), open(imported_path, "w"), ensure_ascii=False, indent=1)
    json.dump(sorted(play_urls), open(url_path, "w"), ensure_ascii=False, indent=0)


def site_game_pages():
    """All games in standalone NorGamer, including hidden ones, to avoid recreating removed games."""
    global _SITE_GAMES
    if _SITE_GAMES is not None:
        return _SITE_GAMES
    en = {}
    offset = 0
    while True:
        d = norgamer_api("GET", "/api/admin/games/sync?limit=1000&offset=%d" % offset, timeout=120)
        for p in d.get("items") or []:
            en[p["slug"]] = p
        if not d.get("has_more"):
            break
        nxt = int(d.get("next_offset", offset))
        if nxt <= offset:
            raise NorGamerError("game listing pagination did not advance")
        offset = nxt
    _SITE_GAMES = en
    return en


def prepare_entry(e):
    """Clean display metadata without changing the slug or the upstream directory record."""
    e = dict(e)
    e["name"] = clean_title(e["name"])
    info = resolve_author(e)
    e.update(info)
    return e


def clean_repeated_title(text, old, new):
    if not isinstance(text, str):
        return text
    text = replace_title(text, old, new)
    return clean_title(text)


def process_game(slug, e, cat, popular, fallback, summary, rebuilding=False):
    e = prepare_entry(e)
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
        media = build_media(slug, name, url, html if st == 200 else "", final_url, workdir, entry=e)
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
        game = game_payload(slug, e, pages)
        if not DRY_RUN:
            existing = site_game_pages().get(slug) if rebuilding else None
            if existing:
                # Rebuilding an existing game preserves moderation and ranking decisions.
                game.pop("status", None)
                game.pop("published_date", None)
                previous = norgamer_api("GET", "/api/admin/games/sync?slug=" + quote(slug, safe=""))["game"]
                if not game["cover_url"] and (previous.get("cover_url") or previous.get("thumb_url")):
                    for k in ("cover_url", "thumb_url", "video_480_url", "video_720_url", "media_json"):
                        game.pop(k, None)
                elif not game["video_480_url"] and not game["video_720_url"] and (
                        previous.get("video_480_url") or previous.get("video_720_url")):
                    for k in ("video_480_url", "video_720_url", "media_json"):
                        game.pop(k, None)
                if not game["made_with"]:
                    game.pop("made_with", None)
                # A rebuild must not erase an author that was previously verified.
                if not game.get("author") and clean_author(previous.get("author")):
                    for k in ("author", "author_handle", "author_url"):
                        game.pop(k, None)
                result = norgamer_api("POST", "/api/admin/games/upsert", {"game": game})
            else:
                result = norgamer_api("POST", "/api/admin/games/upsert", {"game": game, "on_conflict": "skip"})
            actions = result.get("results") or []
            if not actions or actions[0].get("slug") != slug:
                raise NorGamerError("unexpected upsert response for " + slug)
            if actions[0].get("action") != "skipped":
                written = [p["path"] for p in pages]
            else:
                log("  = %s already exists on NorGamer; skipped" % slug)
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
        d = norgamer_api("GET", "/api/admin/games/sync?slug=" + quote(slug, safe=""))
        g = d.get("game") or {}
        try:
            tags = json.loads(g.get("tags_json") or "[]")
        except Exception:
            tags = []
        c = {"name": g.get("title_en") or slug, "play": g.get("play_url") or "",
             "maker": g.get("author") or "", "tags": [{"name": t} for t in tags]}
        play = c["play"]
        for e in entries:
            if play and norm_url(e.get("url", "")) == norm_url(play):
                return dict(e, url=play), c
        return {"name": c["name"], "url": play, "author": c["maker"],
                "genre_hint": ", ".join(str(t) for t in tags)}, c
    for e in entries:
        if slugify(e.get("name", ""), e.get("url", "")) == slug:
            return dict(e), None
    return None, None


def main():
    if len(sys.argv) >= 5 and sys.argv[1] == "--capture-worker":
        _capture_worker(sys.argv[2], sys.argv[3], sys.argv[4])
        return
    if not SYNC_TOKEN:
        log("ERROR: NORGAMER_ADMIN_TOKEN not set")
        sys.exit(1)
    src = os.path.join(REPO_ROOT, "directory", "directory.json")
    if not os.path.exists(src):
        log("ERROR: %s not found" % src)
        sys.exit(1)
    entries = json.load(open(src)).get("entries", [])
    log("NorGamer sync v4 | dry_run=%s | max_new=%d | backfill=%s | llm=%s" % (
        DRY_RUN, MAX_NEW, ",".join(BACKFILL_SLUGS) or "-",
        "configured" if (LLM_API_KEY and LLM_BASE_URL) else "off (offline dictionary)"))
    log("directory.json has %d games" % len(entries))

    imported_path, url_path, imported, play_urls = load_state()
    en_pages = site_game_pages()
    existing_slugs = set(en_pages.keys())
    # Every play URL already on NorGamer (published or hidden, including manually added games)
    # blocks a second insert under a different slug.
    site_play_urls = {}
    for s, p in en_pages.items():
        k = norm_url(p.get("play_url") or "")
        if k and (k not in site_play_urls or p.get("status") == "published"):
            site_play_urls[k] = s
    log("NorGamer has %d game pages | tracked %d | %d distinct play URLs on site" % (
        len(existing_slugs), len(imported), len(site_play_urls)))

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
            item, tr = process_game(slug, e, cat, popular, fallback, summary, rebuilding=True)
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
        if nu and nu in site_play_urls and site_play_urls[nu] != base:
            if not DRY_RUN:
                imported.add(nn)
                play_urls.add(nu)
            summary["skipped_existing_play_url"] = summary.get("skipped_existing_play_url", 0) + 1
            log("  = %s: play URL already on NorGamer as /game/%s; skipped" % (name, site_play_urls[nu]))
            continue
        if not DRY_RUN:
            if nn in imported:
                continue
            if nu and nu in play_urls:
                imported.add(nn)
                continue
        if base in existing_slugs:
            if not DRY_RUN:
                imported.add(nn)
                if nu:
                    play_urls.add(nu)
            summary["skipped_existing_slug"] += 1
            continue
        try:
            st, html, _ = http_get(url, timeout=15)
            if st != 200 or not is_playable(html):
                # chatgpt.site hosts often answer datacenter IPs with a Cloudflare 403 although the
                # game is live; entries come from curated directories, so keep them and rely on
                # cover fallbacks instead of silently dropping the game.
                if not (host.endswith(".chatgpt.site") and st in (403, 429, 503)):
                    summary["skipped_unplayable"] = summary.get("skipped_unplayable", 0) + 1
                    continue
                summary["cloudflare_blocked_kept"] = summary.get("cloudflare_blocked_kept", 0) + 1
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
                site_play_urls[nu] = base
            save_state(imported_path, url_path, imported, play_urls)
        i18n_new[base] = {"n": [tr["zh"].get("name") or name, tr["zh-Hant"].get("name") or name],
                          "h": [tr["zh"]["headline"], tr["zh-Hant"]["headline"]]}
        time.sleep(0.3)

    save_state(imported_path, url_path, imported, play_urls)

    log("DONE: %s %d new games. Total tracked: %d" % ("would add" if DRY_RUN else "added", added, len(imported)))
    log("SUMMARY " + json.dumps(summary, ensure_ascii=False))
    if summary["failed"]:
        sys.exit(1)


if __name__ == "__main__":
    main()

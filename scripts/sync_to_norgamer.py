#!/usr/bin/env python3
"""GitHub Action: sync newly collected games from this repo's directory.json to NorGamer.

Reads NORGAMER_MCP_TOKEN from env. Idempotent via norgamer-imported.json + site page list.
Uses curl (not urllib) because the MCP gateway blocks Python urllib.
"""
import json, os, re, subprocess, sys, time, unicodedata
from urllib.parse import urlparse, urljoin

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MCP = "https://gefeisites.maynor1024.live/mcp"
TOKEN = os.environ.get("NORGAMER_MCP_TOKEN", "")
SITE = "norgamer.com"
MAX_NEW = int(os.environ.get("MAX_NEW", "20"))
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/125.0 Safari/537.36"


def curl(args, timeout=30):
    return subprocess.run(["curl", "-sL"] + args + ["-m", str(timeout)],
                          capture_output=True, text=True, errors="ignore",
                          timeout=timeout + 10)


def mcp(tool, args, timeout=60, retries=3):
    p = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                    "params": {"name": tool, "arguments": args}})
    for attempt in range(retries):
        try:
            r = curl([MCP, "-H", "Authorization: Bearer " + TOKEN,
                      "-H", "Content-Type: application/json",
                      "-H", "Accept: application/json, text/event-stream",
                      "-d", p], timeout=timeout)
            out = r.stdout
            lines = [l[5:].strip() for l in out.splitlines() if l.startswith("data:")]
            blob = "\n".join(lines) if lines else out
            d = json.loads(blob)
            t = d["result"]["content"][0]["text"]
            try: return json.loads(t)
            except Exception: return {"raw": t}
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(1 + attempt)
    return {}


def slugify(name, url=""):
    import hashlib
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii").lower()
    s = re.sub(r'[^a-z0-9\s-]', '', s)
    s = re.sub(r'[-\s]+', '-', s).strip('-')
    if not s and url:
        # Non-Latin titles: derive a readable ASCII slug from the play URL path
        seg = urlparse(url).path.rstrip("/").split("/")[-1]
        s = re.sub(r'[^a-z0-9\s-]', '', unicodedata.normalize("NFKD", seg).encode("ascii", "ignore").decode().lower())
        s = re.sub(r'[-\s]+', '-', s).strip('-')
    return s[:55] or ("game-" + hashlib.sha1(name.encode("utf-8")).hexdigest()[:8])


def http_get(url, timeout=15):
    r = curl(["-A", UA, "-w", "\n__HTTP_CODE__%{http_code}", url], timeout=timeout)
    out = r.stdout or ""
    code = 0
    if "__HTTP_CODE__" in out:
        body, c = out.rsplit("\n__HTTP_CODE__", 1)
        try: code = int(c.strip())
        except Exception: code = 0
    else:
        body = out
    return code, body


def og_image(html, page_url):
    m = re.search(r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)["\']', html, re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image["\']', html, re.I)
    if not m: return ""
    u = m.group(1).strip()
    return urljoin(page_url, u) if u.startswith("/") else u


def is_playable(html):
    low = html.lower()
    if re.search(r'<title>[^<]*(login|sign in|404|not found|documentation|blog)', low):
        return False
    has_canvas = bool(re.search(r'<canvas|webgl|getcontext', low))
    signals = sum(1 for p in [r'<script', r'game', r'play', r'requestanimationframe'] if re.search(p, low))
    return has_canvas or signals >= 3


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
    if not hint: return []
    tags = []
    for part in re.split(r'[、,，/]', hint):
        key = part.strip().lower()
        if key in GENRE_MAP:
            tags.append({"name": GENRE_MAP[key][0], "href": GENRE_MAP[key][1]})
    return tags[:5]


def make_headline(e):
    parts = []
    if e.get("model"): parts.append("Built with " + e["model"])
    if e.get("author"): parts.append("by " + e["author"])
    if e.get("genre_hint"): parts.append("— " + str(e["genre_hint"]).replace("、", ", "))
    return ". ".join(parts)[:200]


def norm_url(u):
    try:
        p = urlparse(u.strip())
        if not p.netloc: return ""
        h = p.netloc.lower().replace("www.", "")
        path = p.path.rstrip("/").lower()
        q = p.query.lower()
        return h + path + ("?" + q if q and len(q) < 60 else "")
    except Exception:
        return ""


def norm_name(n):
    return re.sub(r'[^\w]', '', unicodedata.normalize("NFKC", str(n)).lower())


def main():
    if not TOKEN:
        print("ERROR: NORGAMER_MCP_TOKEN not set"); sys.exit(1)

    src = os.path.join(REPO_ROOT, "directory", "directory.json")
    if not os.path.exists(src):
        print(f"ERROR: {src} not found"); sys.exit(1)
    d = json.load(open(src))
    entries = d.get("entries", [])
    print(f"directory.json has {len(entries)} games", flush=True)

    imp_path = os.path.join(REPO_ROOT, "norgamer-imported.json")
    try: imported = {norm_name(x) for x in json.load(open(imp_path))}
    except Exception: imported = set()

    # URL-level dedup seed (prevents -2 duplicate game pages when titles collide)
    url_path = os.path.join(REPO_ROOT, "norgamer-play-urls.json")
    try: play_urls = set(json.load(open(url_path)))
    except Exception: play_urls = set()

    # Authoritative existing page list from engine (also includes draft pages)
    g = mcp("get_site", {"site": SITE}, timeout=60)
    existing_slugs = {p.get("path", "").replace("/game/", "") for p in g.get("pages", [])
                      if isinstance(p, dict) and p.get("path", "").startswith("/game/")}
    print(f"NorGamer has {len(existing_slugs)} game pages | tracked {len(imported)}", flush=True)

    added = 0
    for e in entries:
        if added >= MAX_NEW: break
        name = e.get("name", ""); url = e.get("url", "")
        if not name or not url.startswith("http"): continue
        # skip non-playable hosts
        host = urlparse(url).netloc.lower().replace("www.", "")
        if any(host == b or host.endswith("." + b) for b in
               ("github.com", "x.com", "twitter.com", "claude.ai", "chatgpt.com",
                "docs.google.com", "youtube.com", "t.co", "notion.so")):
            continue
        nn = norm_name(name)
        if nn in imported: continue
        nu = norm_url(url)
        if nu and nu in play_urls:
            imported.add(nn)
            continue
        base = slugify(name, url)
        slug = base; n = 2
        while slug in existing_slugs:
            slug = f"{base}-{n}"; n += 1
        if slug != base:
            print(f"  (slug collision: {base} -> {slug})", flush=True)

        # verify live & actually a game
        try:
            st, html = http_get(url, 15)
            if st != 200 or not is_playable(html):
                continue
        except Exception:
            continue

        img = og_image(html, url)
        cover = ""
        if img:
            try:
                a = mcp("asset_put", {"site": SITE, "name": slug + ".img", "url": img,
                                      "note": "Auto-sync cover: " + name[:60]}, timeout=60)
                cover = a.get("url", "")
            except Exception:
                pass
        if not cover:
            continue

        author = e.get("author", "") or "unknown maker"
        headline = make_headline(e)
        content = {
            "view": "game", "slug": slug, "name": name, "headline": headline,
            "maker": author, "handle": author, "author_url": "", "cover": cover, "media": [],
            "views": "0", "plays": "0", "likes": "0", "play": url, "play_host": host,
            "works": "Desktop", "date": "", "tags": parse_genres(e.get("genre_hint", "")),
            "related": [], "image": cover, "image_alt": name + " screenshot",
            "source": e.get("source", ""), "upstream": e.get("upstream", ""),
        }
        try:
            r = mcp("page_upsert", {
                "site": SITE, "path": "/game/" + slug, "kind": "page",
                "template": "game.html", "title": name + " – Play Online | NorGamer",
                "description": headline + ". Play " + name + " free in your browser.",
                "content": content, "status": "ready",
            }, timeout=60)
            if r.get("path") or r.get("revision") or r.get("id"):
                added += 1
                imported.add(nn)
                existing_slugs.add(slug)
                if nu: play_urls.add(nu)
                print(f"  + {name} -> /game/{slug}", flush=True)
                json.dump(sorted(imported), open(imp_path, "w"), ensure_ascii=False, indent=1)
                json.dump(sorted(play_urls), open(url_path, "w"), ensure_ascii=False, indent=0)
        except Exception as ex:
            print(f"  ! {name}: {str(ex)[:80]}", flush=True)
        time.sleep(0.3)

    json.dump(sorted(imported), open(imp_path, "w"), ensure_ascii=False, indent=1)
    print(f"DONE: added {added} new games. Total tracked: {len(imported)}", flush=True)
    if added:
        print("NOTE: run check+publish on NorGamer to make these pages live.", flush=True)


if __name__ == "__main__":
    main()

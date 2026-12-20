#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Claude Fable 5.2 游戏自动收录脚本
=================================================
每天由 GitHub Actions 调用，从 GitHub 搜索"由 Claude Fable 5.2 制作的单文件 HTML 游戏"，
下载候选 -> 零外链/离线可玩筛选 -> 内容 hash 去重 -> 追加到 games/ -> 重建门户页。

设计原则：
- 增量：已收录游戏的 hash + 已扫描过的仓库记录在 games/manifest.json，不重复下载。
- 稳健：单个失败不影响整体；API 限流自动退避；不覆盖已有游戏文件。
- 可离线：只收录零外部资源依赖的纯 HTML（双击即玩）。

环境变量：
- GITHUB_TOKEN : 用于 GitHub API（Actions 里由 secrets.GITHUB_TOKEN 注入）。
- MAX_NEW      : 每次运行最多新增游戏数（默认 25，防止单次跑太久）。
- MAX_REPOS    : 每次最多扫描候选仓库数（默认 60）。
- DRY_RUN=1    : 只分析不写入文件（本地测试用）。
"""
import os
import re
import io
import sys
import json
import time
import hashlib
import base64
import urllib.request
import urllib.error
import urllib.parse
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAMES = os.path.join(ROOT, "games")
MANIFEST = os.path.join(GAMES, "manifest.json")
PORTAL = os.path.join(GAMES, "index.html")
LOG = []

TOKEN = os.environ.get("GITHUB_TOKEN", "")
MAX_NEW = int(os.environ.get("MAX_NEW", "25"))
MAX_REPOS = int(os.environ.get("MAX_REPOS", "60"))
DRY_RUN = os.environ.get("DRY_RUN", "0") == "1"
UA = {"User-Agent": "fable-game-collector/1.0", "Accept": "application/vnd.github+json"}
if TOKEN:
    UA["Authorization"] = f"token {TOKEN}"


def log(msg):
    line = f"[{datetime.now().strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    LOG.append(line)


def api(url, raw=False, retries=3, timeout=35):
    """GitHub API 请求。raw=True 时返回 bytes，否则返回解析后的 JSON。"""
    headers = dict(UA)
    if raw:
        headers["Accept"] = "application/vnd.github.raw"
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
            if raw:
                return data
            return json.loads(data.decode("utf-8"))
        except urllib.error.HTTPError as e:
            code = e.code
            if code in (403, 429):
                wait = 20 * (i + 1)
                log(f"  API 限流 HTTP {code}，等待 {wait}s ...")
                time.sleep(wait)
                continue
            if code == 404 or code == 409:
                return None
            if i == retries - 1:
                log(f"  API HTTP {code}: {url[:90]}")
                return None
            time.sleep(3)
        except Exception as e:
            if i == retries - 1:
                log(f"  API 错误: {str(e)[:80]}")
                return None
            time.sleep(3)
    return None


# ---------- 搜索候选仓库 ----------
QUERIES = [
    "claude-fable-5-2 game in:name,description",
    "fable-5-2 game in:name,description",
    "fable game in:name,description stars:>0",
    "fable 游戏 in:name,description",
    "claude fable 5.2 html game in:name,description",
    "fable one-shot game in:name,description",
    "fable arcade in:name,description",
    "claude-fable-5-2 in:name,description single file html",
]


def search_repos():
    found = {}
    for q in QUERIES:
        url = ("https://api.github.com/search/repositories?q="
               + urllib.parse.quote(q)
               + "&sort=updated&order=desc&per_page=40")
        data = api(url)
        if not data or "items" not in data:
            continue
        for it in data["items"]:
            fn = it.get("full_name")
            if fn and fn not in found:
                found[fn] = {"full_name": fn, "pushed_at": it.get("pushed_at", "")}
        time.sleep(2)
    # 按最近推送排序
    items = sorted(found.values(), key=lambda x: x.get("pushed_at", ""), reverse=True)
    return [x["full_name"] for x in items[:MAX_REPOS]]


# ---------- 筛选规则 ----------
CDN = re.compile(
    r'(https?:)?//(cdnjs|cdn\.jsdelivr|unpkg|ajax\.googleapis|cdn\.cloudflare|'
    r'code\.jquery|fonts\.googleapis|fonts\.gstatic|esm\.sh|threejs\.org|'
    r'raw\.githubusercontent|pagead2\.googlesyndication|googletagmanager)', re.I)
EXT_RES = re.compile(
    r'(?:src|href)\s*=\s*[\'\"](https?:)?//|import\s+.*from\s+[\'\"]https?:|fetch\([\'\"]https?:', re.I)
GAME_SIGNAL = re.compile(
    r'<canvas|requestAnimationFrame|gameLoop|addEventListener\([\'\"]keydown|onkeydown|'
    r'<audio|new Audio|score\s*=|player\.\w|createElement\([\'\"]canvas', re.I)
NOISE = re.compile(
    r'javadoc|/docs?/|how-to|howto|manual|journey|ranking|assessment|package-|'
    r'allclasses|allpackages|class-use|game-cost|game-engine|player-manual|'
    r'node_modules|/tools?/|/template|/api/|/assets?/|/dist/|\.min\.html|'
    r'browser-smoke|privacy|terms|license|changelog|contribut|/styles?/|/css/|/fonts?/|'
    r'/blog/|/posts?/|/tags?/', re.I)


def is_offline_game(html, path):
    """判定是否为可离线玩的真实游戏。"""
    if NOISE.search(path):
        return False
    if len(html) < 8000:
        return False
    if EXT_RES.search(html):       # 有外部资源依赖 -> 不收
        return False
    return bool(GAME_SIGNAL.search(html)) or len(html) >= 20000


def classify(name, path):
    n = (name + " " + path).lower()
    rules = [
        ('沙盒建造', ['minecraft','eaglercraft','voxel','sandbox','craft']),
        ('益智解谜', ['tetris','puzzle','chess','sudoku','maze','2048','solitaire','match']),
        ('射击战斗', ['shooter','fps','shmup','strike','war','tank','battle','space','invader','frontline','zombie']),
        ('竞速驾驶', ['race','racing','bike','car','drive','skyrace','pinkbike','dash']),
        ('街机休闲', ['ninja','fruit','slice','doge','clicker','idle','arcade','platform','jumper']),
        ('3D 场景', ['3d','three','水晶球','雪景','场景','world','island','村','溪谷','海风','稻田']),
        ('角色冒险', ['adventure','rpg','quest','vanguard','ascension','wake','frostwake']),
    ]
    for cat, kws in rules:
        if any(k in n for k in kws):
            return cat
    return '其他小游戏'


def game_name(path, repo=""):
    base = os.path.basename(path)
    name = re.sub(r'\.html?$', '', base, flags=re.I)
    name = re.sub(r'[_-]+', ' ', name).strip()
    if not name or name.lower() in ("index", "main", "game", "src"):
        # index.html 用仓库名，更可读
        repo_name = repo.split("/")[-1] if repo else ""
        repo_name = re.sub(r'[-_]+', ' ', repo_name).strip()
        name = repo_name or name or "Untitled"
    return name[:60]


# ---------- manifest ----------
def load_manifest():
    if os.path.exists(MANIFEST):
        return json.load(open(MANIFEST, encoding="utf-8"))
    return {"updated": "", "total": 0, "games": [], "scanned_repos": []}


def save_manifest(m):
    m["updated"] = datetime.now().strftime("%Y-%m-%d")
    m["total"] = len(m["games"])
    json.dump(m, open(MANIFEST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


# ---------- 抓取单仓库 ----------
def scan_repo(repo, existing_hashes, existing_sources):
    """返回可新增的游戏列表 [(repo, path, html_bytes)]，并标记仓库已扫描。"""
    new = []
    tree = api(f"https://api.github.com/repos/{repo}/git/trees/HEAD?recursive=1")
    if not tree or "tree" not in tree:
        # 试 main 分支
        tree = api(f"https://api.github.com/repos/{repo}/git/trees/main?recursive=1")
    if not tree or "tree" not in tree:
        return new

    cands = []
    for t in tree["tree"]:
        p = t.get("path", "")
        if not re.search(r'\.html?$', p, re.I):
            continue
        if t.get("type") != "blob":
            continue
        sz = t.get("size", 0) or 0
        if sz < 8000 or sz > 8 * 1024 * 1024:   # 8KB~8MB
            continue
        # swissmarley/webgames 只要 Fable 5.2 目录
        if repo == "swissmarley/webgames" and "fable" not in p.lower():
            continue
        cands.append(p)
    cands = cands[:12]  # 每仓库最多尝试 12 个，防止单仓库占用过多

    for p in cands:
        if len(new) >= MAX_NEW:
            break
        src_key = f"{repo}::{p}"
        if src_key in existing_sources:
            continue
        enc = urllib.parse.quote(p, safe="/")
        data = api(f"https://api.github.com/repos/{repo}/contents/{enc}", raw=True)
        if not data or len(data) < 8000:
            continue
        try:
            html = data.decode("utf-8", "ignore")
        except Exception:
            continue
        h = hashlib.md5(data).hexdigest()
        if h in existing_hashes:
            existing_sources.add(src_key)
            continue
        if not is_offline_game(html, p):
            continue
        existing_hashes.add(h)
        existing_sources.add(src_key)
        new.append((repo, p, data, h))
        time.sleep(0.5)
    return new


# ---------- 门户生成 ----------
def build_portal(games):
    from collections import Counter
    cats = Counter(g.get("cat", "其他小游戏") for g in games)
    cards = []
    for g in games:
        name = html_escape(g["name"])
        cat = html_escape(g["cat"])
        src = html_escape(g.get("source", f"https://github.com/{g['repo']}"))
        repo = html_escape(g["repo"])
        size = g.get("size", 0) / 1024 / 1024
        src_attr = html_escape(g.get("file", ""), True)
        cards.append(
            f'<div class="card" data-cat="{cat}" '
            f"onclick=\"play('{src_attr}',{g['id']},'{name}','{cat}','{src}')\">"
            f'<div class="thumb"><span class="ico">🎮</span>'
            f'<span class="playhint">▶ 点击试玩</span></div><div class="body">'
            f'<div class="title">{g["id"]}. {name}</div>'
            f'<div class="meta"><span class="tag">{cat}</span>'
            f'<span class="size">{size:.1f}MB</span></div>'
            f'<div class="src">Claude Fable 5.2 制作 · '
            f'<a href="{src}" target="_blank" onclick="event.stopPropagation()">{repo}</a>'
            f'</div></div></div>')
    cat_btns = "".join(
        f'<button class="filter" onclick="setFilter(\'{html_escape(c)}\',this)">'
        f'{html_escape(c)} <b>{n}</b></button>'
        for c, n in sorted(cats.items(), key=lambda x: -x[1]))
    n = len(games)
    return f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Claude Fable 5.2 游戏库 · {n} 款离线即玩</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;background:#0d1117;color:#e6edf3;line-height:1.5}}
header{{background:linear-gradient(135deg,#1f6feb,#8957e5 50%,#db61a2);padding:38px 24px 30px;text-align:center}}
header h1{{font-size:30px;margin-bottom:8px;text-shadow:0 2px 8px rgba(0,0,0,.3)}}
header p{{opacity:.92;font-size:15px}}
.stats{{display:flex;gap:18px;justify-content:center;margin-top:18px;flex-wrap:wrap}}
.stat{{background:rgba(255,255,255,.15);padding:8px 18px;border-radius:20px;font-size:14px}}
.bar{{position:sticky;top:0;z-index:10;background:#161b22;border-bottom:1px solid #30363d;padding:14px 20px;display:flex;gap:8px;flex-wrap:wrap;justify-content:center}}
.filter{{background:#21262d;color:#c9d1d9;border:1px solid #30363d;padding:7px 14px;border-radius:18px;cursor:pointer;font-size:13px}}
.filter:hover{{background:#30363d}}.filter.active{{background:#1f6feb;border-color:#1f6feb;color:#fff}}
.filter b{{opacity:.7;font-weight:400;margin-left:3px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px;padding:24px;max-width:1400px;margin:0 auto}}
.card{{background:#161b22;border:1px solid #30363d;border-radius:12px;overflow:hidden;cursor:pointer;transition:transform .2s,border-color .2s}}
.card:hover{{transform:translateY(-4px);border-color:#1f6feb}}
.thumb{{height:110px;background:linear-gradient(135deg,#21262d,#161b22);display:flex;align-items:center;justify-content:center;position:relative}}
.ico{{font-size:44px;opacity:.8}}
.playhint{{position:absolute;bottom:8px;right:8px;background:rgba(31,111,235,.9);color:#fff;font-size:11px;padding:3px 9px;border-radius:12px}}
.body{{padding:12px}}
.title{{font-size:14px;font-weight:600;margin-bottom:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.meta{{display:flex;align-items:center;gap:8px;margin-bottom:6px}}
.tag{{background:#1f6feb22;color:#58a6ff;font-size:11px;padding:2px 8px;border-radius:10px;border:1px solid #1f6feb44}}
.size{{font-size:11px;color:#8b949e}}
.src{{font-size:11px;color:#8b949e;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.src a{{color:#58a6ff;text-decoration:none}}
footer{{text-align:center;padding:30px;color:#8b949e;font-size:13px;border-top:1px solid #30363d;margin-top:20px}}
#modal{{display:none;position:fixed;inset:0;background:rgba(0,0,0,.85);z-index:100;flex-direction:column}}
#modal.show{{display:flex}}
.mhead{{background:#161b22;padding:12px 20px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #30363d}}
.mt{{font-size:16px;font-weight:600}}.mcat{{font-size:12px;color:#8b949e;margin-left:10px}}
.close{{background:#da3633;color:#fff;border:0;padding:7px 16px;border-radius:6px;cursor:pointer;font-size:14px}}
.close:hover{{background:#f85149}}
#frame{{flex:1;border:0;width:100%;background:#fff}}
@media(max-width:600px){{.grid{{grid-template-columns:repeat(2,1fr);gap:10px;padding:12px}}header h1{{font-size:22px}}}}
</style></head><body>
<header><h1>🎮 Claude Fable 5.2 游戏库</h1>
<p>{n} 款真实 HTML 游戏 · 仓库自带 · 离线双击即玩</p>
<div class="stats"><div class="stat">🎮 {n} 款游戏</div>
<div class="stat">📂 {len(cats)} 个分类</div>
<div class="stat">⚡ 零外部依赖</div>
<div class="stat">🤖 均由 Claude Fable 5.2 制作</div></div></header>
<div class="bar"><button class="filter active" onclick="setFilter('all',this)">全部 <b>{n}</b></button>{cat_btns}</div>
<div class="grid" id="grid">
{chr(10).join(cards)}
</div>
<footer>所有游戏均为 Claude Fable 5.2 生成的单文件 HTML，从开源社区收集并保留原始出处。<br>
离线可玩：下载本仓库后双击任意游戏文件即可运行，无需联网。<br>
<span style="font-size:11px;color:#6e7681">本页由 GitHub Actions 每日自动收录更新 · 最后更新 {datetime.now().strftime('%Y-%m-%d')}</span></footer>
<div id="modal"><div class="mhead">
<div><span class="mt" id="mtitle"></span><span class="mcat" id="mcat"></span></div>
<button class="close" onclick="closePlay()">✕ 关闭</button></div>
<iframe id="frame" allowfullscreen></iframe></div>
<script>
function setFilter(c,btn){{
document.querySelectorAll('.filter').forEach(b=>b.classList.remove('active'));btn.classList.add('active');
document.querySelectorAll('.card').forEach(card=>{{card.style.display=(c==='all'||card.dataset.cat===c)?'':'none';}});}}
function play(file,id,name,cat,src){{
document.getElementById('mtitle').textContent=id+'. '+name;
document.getElementById('mcat').textContent=cat+' · 来源: '+src;
document.getElementById('frame').src=file;document.getElementById('modal').classList.add('show');}}
function closePlay(){{document.getElementById('modal').classList.remove('show');document.getElementById('frame').src='about:blank';}}
document.addEventListener('keydown',e=>{{if(e.key==='Escape')closePlay();}});
</script></body></html>'''


def html_escape(s, attr=False):
    s = str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = s.replace('"', "&quot;").replace("'", "&#39;")
    return s


# ---------- 主流程 ----------
def main():
    log("=== Claude Fable 5.2 游戏自动收录开始 ===")
    if not TOKEN:
        log("警告: 未设置 GITHUB_TOKEN，API 可能受限流影响")
    m = load_manifest()
    games = m.get("games", [])
    existing_hashes = set(g["hash"] for g in games)
    existing_sources = set(f"{g['repo']}::{g['source_path']}" for g in games)
    scanned = set(m.get("scanned_repos", []))
    # 已收录游戏的仓库视为已扫描基准（避免重复扫大仓库），但仍允许新仓库
    log(f"已有 {len(games)} 款游戏，已扫描 {len(scanned)} 个仓库")

    candidates = search_repos()
    log(f"搜索到 {len(candidates)} 个候选仓库")

    added = 0
    for repo in candidates:
        if added >= MAX_NEW:
            break
        if repo in scanned:
            continue
        # 跳过自己仓库
        if repo.lower().startswith("maynor996/") or repo.lower().startswith("xianyu110/"):
            scanned.add(repo)
            continue
        log(f"扫描 {repo} ...")
        new_items = scan_repo(repo, existing_hashes, existing_sources)
        for r, p, data, h in new_items:
            if added >= MAX_NEW:
                break
            idx = max([g.get("id", 0) for g in games], default=0) + 1
            fname = f"g{idx:03d}.html"
            if not DRY_RUN:
                with open(os.path.join(GAMES, fname), "wb") as f:
                    f.write(data)
            gname = game_name(p, r)
            games.append({
                "id": idx, "file": fname, "name": gname,
                "cat": classify(gname, p), "hash": h, "repo": r,
                "source_path": p, "source": f"https://github.com/{r}", "size": len(data),
            })
            log(f"  ✅ 新增 [{idx}] {gname[:38]} ({len(data)//1024}KB) <- {r}")
            added += 1
        scanned.add(repo)
        if new_items:
            time.sleep(1)

    m["games"] = games
    m["scanned_repos"] = sorted(scanned)

    if added > 0 and not DRY_RUN:
        save_manifest(m)
        with open(PORTAL, "w", encoding="utf-8") as f:
            f.write(build_portal(games))
        log(f"门户页已重建，共 {len(games)} 款游戏")
    elif added > 0:
        log(f"[DRY_RUN] 本可新增 {added} 款，未写入文件")
    else:
        # 即使无新增，也更新扫描记录
        save_manifest(m)

    log(f"=== 完成：新增 {added} 款，累计 {len(games)} 款 ===")
    return added


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        log(f"致命错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

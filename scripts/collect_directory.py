#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Claude Fable 5.2 社区游戏链接目录 自动收录脚本
============================================================
每天由 GitHub Actions 调用，从 PlayGamer（playgamer.headbop.live）的 17 个
分类页抓取全部社区游戏链接，解析出「游戏名 / 可玩 URL / 作者 / 出处 / 分类」，
生成 directory/directory.json + directory/index.html（社区链接目录门户）。

数据源：PlayGamer sitemap.xml 列出的 17 个 /games/<genre>/ 分类页，
每个条目为 <li data-entry="N">，含 a.project(游戏名+URL)、span.byline(作者)、
.refs a(出处)。全站 386 条目、ID 唯一。

设计原则：
- 增量稳健：单次失败不影响整体；HTTP 重试退避；只有目录内容变化才写文件。
- 保真：保留原始可玩 URL 与出处链接，不改写、不缩短。
- 可追溯：每条记录带 entry id、分类、抓取时间。

环境变量：
- GITHUB_TOKEN    : 可选，仅用于提高 GitHub API 限额（本脚本主要抓 PlayGamer，一般不需要）。
- DRY_RUN=1       : 只分析不写文件（本地测试）。
- PLAYGAMER_BASE  : 覆盖站点根地址（默认 https://playgamer.headbop.live）。
"""
import os
import re
import sys
import json
import time
import html
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta

BASE = os.environ.get("PLAYGAMER_BASE", "https://playgamer.headbop.live").rstrip("/")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "directory")
DATA = os.path.join(DIR, "directory.json")
PORTAL = os.path.join(DIR, "index.html")
DRY_RUN = os.environ.get("DRY_RUN", "0") == "1"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/122.0 Safari/537.36", "Accept-Language": "en,zh-CN;q=0.9"}

GENRE_NAMES = {
    "action": "动作 / 格斗", "arcade": "街机休闲", "creative": "创意实验", "fly": "飞行模拟",
    "horror": "恐怖惊悚", "indie": "独立游戏", "jump": "跳跃平台", "life": "生活模拟",
    "puzzle": "益智解谜", "racing": "竞速驾驶", "shooters": "射击战斗", "social": "社交互动",
    "sports": "体育竞技", "story": "叙事冒险", "strategy": "策略推演", "table": "桌面棋牌",
    "worlds": "3D 世界", "awesome-repo": "仓库收录游戏",
}


def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}", flush=True)


def fetch(url, retries=3, timeout=35):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception as e:
            if i == retries - 1:
                log(f"  fetch 失败: {url[:80]} ({str(e)[:60]})")
                return None
            time.sleep(3 * (i + 1))
    return None


def get_genres():
    """从 sitemap 提取 17 个分类页 slug。"""
    xml = fetch(f"{BASE}/sitemap.xml")
    if not xml:
        # 兜底：用内置列表
        return list(GENRE_NAMES.keys())
    slugs = re.findall(r"/games/([a-z0-9-]+)/", xml)
    seen, out = set(), []
    for s in slugs:
        if s not in seen:
            seen.add(s)
            out.append(s)
    return out or list(GENRE_NAMES.keys())


LI_RE = re.compile(r'<li\s+id="entry-(\d+)"\s+data-entry="\d+"[^>]*>(.*?)</li>', re.S)
A_RE = re.compile(r'<a[^>]*class="project"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', re.S)
BYLINE_RE = re.compile(r'<span class="byline">(.*?)</span>', re.S)
REFS_RE = re.compile(r'<div class="refs">(.*?)</div>', re.S)
HREF_RE = re.compile(r'href="([^"]+)"')
TAG_RE = re.compile(r"<[^>]+>")


def clean(s):
    return html.unescape(TAG_RE.sub("", s)).strip()


def parse_genre(slug, seen_ids):
    """解析一个分类页，返回新条目列表。"""
    page = fetch(f"{BASE}/games/{slug}/")
    if not page:
        return []
    items = []
    for m in LI_RE.finditer(page):
        eid = int(m.group(1))
        if eid in seen_ids:
            continue
        block = m.group(2)
        am = A_RE.search(block)
        if not am:
            continue
        url = html.unescape(am.group(1)).strip()
        name = clean(am.group(2)).replace("↗", "").strip()
        bm = BYLINE_RE.search(block)
        author = clean(bm.group(1)) if bm else ""
        rm = REFS_RE.search(block)
        source = ""
        if rm:
            hm = HREF_RE.search(rm.group(1))
            if hm:
                source = html.unescape(hm.group(1)).strip()
        if not url or not name:
            continue
        seen_ids.add(eid)
        items.append({
            "id": eid,
            "name": name,
            "url": url,
            "author": author,
            "source": source,
            "genre": slug,
            "genre_name": GENRE_NAMES.get(slug, slug),
        })
    return items


def build_portal(entries, updated):
    """生成社区链接目录门户 HTML。"""
    from collections import Counter
    cats = Counter(e["genre_name"] for e in entries)
    cards = []
    for e in sorted(entries, key=lambda x: x["id"]):
        name = html.escape(e["name"])
        url = html.escape(e["url"], quote=True)
        author = html.escape(e["author"] or "作者未列出")
        src = html.escape(e["source"], quote=True)
        gn = html.escape(e["genre_name"])
        src_link = (f'<a href="{src}" target="_blank" rel="noopener">出处 ↗</a>'
                    if src else '<span class="muted">出处见仓库</span>')
        cards.append(
            f'<div class="card" data-genre="{gn}">'
            f'<div class="row"><a class="title" href="{url}" target="_blank" rel="noopener">{e["id"]}. {name} ↗</a></div>'
            f'<div class="meta"><span class="tag">{gn}</span><span class="by">{author}</span>{src_link}</div>'
            f'</div>')
    btns = "".join(
        f'<button class="filter" onclick="setFilter(\'{html.escape(c)}\',this)">{html.escape(c)} <b>{n}</b></button>'
        for c, n in sorted(cats.items(), key=lambda x: -x[1]))
    n = len(entries)
    return f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Claude Fable 5.2 社区游戏链接目录 · {n} 个链接</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;background:#f6f7fb;color:#1a1d29;line-height:1.6}}
header{{background:linear-gradient(120deg,#6d5efc,#b14aff 55%,#ff6a9c);color:#fff;padding:42px 20px 34px;text-align:center}}
header h1{{font-size:30px;margin-bottom:8px}}
header p{{opacity:.95;font-size:15px}}
.stats{{display:flex;gap:14px;justify-content:center;margin-top:16px;flex-wrap:wrap}}
.stat{{background:rgba(255,255,255,.18);padding:6px 16px;border-radius:18px;font-size:13px}}
.bar{{position:sticky;top:0;z-index:9;background:#fff;border-bottom:1px solid #e6e8f0;padding:12px 16px;display:flex;gap:8px;flex-wrap:wrap;justify-content:center;box-shadow:0 2px 8px rgba(0,0,0,.04)}}
.filter{{background:#f0f1f8;color:#333;border:1px solid #e2e4ef;padding:6px 13px;border-radius:16px;cursor:pointer;font-size:13px}}
.filter:hover{{background:#e8e5ff}}.filter.active{{background:#6d5efc;color:#fff;border-color:#6d5efc}}
.filter b{{opacity:.65;font-weight:400;margin-left:3px}}
.wrap{{max-width:1100px;margin:0 auto;padding:22px 16px 60px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:12px}}
.card{{background:#fff;border:1px solid #e8e9f1;border-radius:12px;padding:14px 16px;transition:transform .15s,border-color .15s}}
.card:hover{{transform:translateY(-2px);border-color:#6d5efc}}
.title{{color:#4b3fd6;font-weight:600;font-size:14px;text-decoration:none;word-break:break-word}}
.title:hover{{text-decoration:underline}}
.meta{{display:flex;gap:8px;align-items:center;margin-top:8px;flex-wrap:wrap;font-size:12px}}
.tag{{background:#efecff;color:#5b47d6;padding:2px 8px;border-radius:9px}}
.by{{color:#888}}.meta a{{color:#c0447f;text-decoration:none}}.muted{{color:#aaa}}
footer{{text-align:center;color:#888;font-size:12px;padding:28px 16px;border-top:1px solid #e6e8f0;margin-top:24px}}
@media(max-width:600px){{.grid{{grid-template-columns:1fr}}header h1{{font-size:23px}}}}
</style></head><body>
<header><h1>🎮 Claude Fable 5.2 社区游戏链接目录</h1>
<p>来自 PlayGamer 社区 · 点开即玩 · 保留原始出处</p>
<div class="stats"><div class="stat">🔗 {n} 个链接</div><div class="stat">📂 {len(cats)} 个分类</div>
<div class="stat">🤖 每日自动更新</div></div></header>
<div class="bar"><button class="filter active" onclick="setFilter(\'all\',this)">全部 <b>{n}</b></button>{btns}</div>
<div class="wrap"><div class="grid">
{chr(10).join(cards)}
</div></div>
<footer>本目录由 GitHub Actions 每日从 PlayGamer 社区游戏链接目录自动同步 · 最后更新 {updated}<br>
所有链接归原作者所有，此处仅作社区收录与导航。</footer>
<script>
function setFilter(g,btn){{document.querySelectorAll('.filter').forEach(b=>b.classList.remove('active'));btn.classList.add('active');
document.querySelectorAll('.card').forEach(c=>{{c.style.display=(g==='all'||c.dataset.genre===g)?'':'none';}});}}
</script></body></html>'''


def main():
    log("=== 社区游戏链接目录抓取开始 ===")
    genres = get_genres()
    log(f"分类页: {len(genres)} 个")
    seen_ids = set()
    entries = []
    for slug in genres:
        got = parse_genre(slug, seen_ids)
        log(f"  {GENRE_NAMES.get(slug, slug)}: {len(got)} 条")
        entries.extend(got)
        time.sleep(0.4)
    entries.sort(key=lambda x: x["id"])
    updated = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M")
    log(f"=== 合计 {len(entries)} 个社区游戏链接 ===")

    if len(entries) < 100:
        log("条目数异常偏少，疑似抓取失败，跳过写入")
        return 0

    # 读取旧数据，比较是否有变化
    old = None
    if os.path.exists(DATA):
        try:
            old = json.load(open(DATA, encoding="utf-8"))
        except Exception:
            pass
    old_entries = old.get("entries", []) if old else []
    sig = lambda es: [(e["id"], e["url"], e["name"]) for e in es]

    if old and sig(old_entries) == sig(entries):
        log("目录无变化，无需提交")
        return 0

    if DRY_RUN:
        log(f"[DRY_RUN] 写入 {len(entries)} 条，未落盘")
        return len(entries)

    os.makedirs(DIR, exist_ok=True)
    json.dump({"updated": updated, "total": len(entries), "source": f"{BASE}/",
               "entries": entries},
              open(DATA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(PORTAL, "w", encoding="utf-8") as f:
        f.write(build_portal(entries, updated))
    log(f"已写入 directory/directory.json + directory/index.html（{len(entries)} 条）")
    return len(entries)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        log(f"致命错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Claude Fable 5.2 游戏 · 多上游仓库同步脚本
============================================================
每天由 GitHub Actions 调用，从多个上游 awesome 仓库读取游戏清单，
解析后按「可玩 URL」去重合并，生成 directory/directory.json + directory/index.html。

上游数据源（均为公开仓库/站点的原始数据，只读）：
  1. flowith-ai/awesome-claude-fable-5-2  : data/projects.json  (category=games, 372 条)
  2. momozi1996/awesome-claude-fable-5-2-games : 01-...游戏链接.md (Markdown 表格)
  3. fengyiqicoder/awesome-claude-fable-5-2 : all/games.md (HTML table, ~229)
  4. JackChen-me/awesome-claude-fable-5-2-games : README.md (Changelog 里的 agentplugins 链接)
  5. vibegamer.io : 先读 sitemap.xml 发现模型页，再读模型页结构化数据（100 款），逐条读详情页 JSON-LD 取真实直链

去重：规范化 URL（小写 host、去 utm_/ref 参数、去尾斜杠）作为 key。
字段：name / url / author / source(X原帖) / upstream / genre。

环境变量：
  GITHUB_TOKEN : 可选，提高 GitHub API 限额（读公开仓库通常不需要）。
  DRY_RUN=1    : 只分析不写文件。
"""
import os
import re
import sys
import json
import time
import html
import urllib.request
import urllib.error
import urllib.parse
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "directory")
DATA = os.path.join(DIR, "directory.json")
PORTAL = os.path.join(DIR, "index.html")
DRY_RUN = os.environ.get("DRY_RUN", "0") == "1"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
UA = {"User-Agent": "fable-upstream-sync/1.0", "Accept": "application/vnd.github.raw"}
WEB_UA = {"User-Agent": "Mozilla/5.0 (compatible; fable-upstream-sync/2.0)",
          "Accept-Language": "en-US,en;q=0.9"}
if TOKEN:
    UA["Authorization"] = "token " + TOKEN

VIBEGAMER_SITEMAP = "https://vibegamer.io/sitemap.xml"
VIBEGAMER_MODEL_FALLBACK = "https://vibegamer.io/model/gpt-fable-6-3-games"

# 上游定义：owner/repo -> 数据文件
UPSTREAMS = [
    ("flowith-ai", "awesome-claude-fable-5-2", "data/projects.json"),
    ("momozi1996", "awesome-claude-fable-5-2-games", "01-Fable 5.2-Fable 5.2-游戏链接.md"),
    ("fengyiqicoder", "awesome-claude-fable-5-2", "all/games.md"),
    ("JackChen-me", "awesome-claude-fable-5-2-games", "README.md"),
]


def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}", flush=True)


def raw(owner, repo, path, retries=3):
    # 优先用 raw.githubusercontent.com（无 API 限额、大文件不截断），
    # 分支回退 main -> master。
    for branch in ("main", "master"):
        url = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{urllib.parse.quote(path)}"
        for i in range(retries):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA["User-Agent"]})
                with urllib.request.urlopen(req, timeout=120) as r:
                    return r.read().decode("utf-8", "ignore")
            except Exception:
                if i < retries - 1:
                    time.sleep(2 * (i + 1))
                # 该分支失败，试下一个分支
    log(f"  读取失败 {owner}/{repo}/{path}")
    return None


def fetch_web(url, max_bytes=300000, retries=3):
    """读取公开网页；只取前 max_bytes 字节（结构化数据都在页首），降低站点负载。"""
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=WEB_UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read(max_bytes).decode("utf-8", "ignore")
        except Exception:
            if i < retries - 1:
                time.sleep(2 * (i + 1))
    log(f"  读取失败 {url}")
    return None


def ld_json_blocks(text):
    """提取页面里的 application/ld+json 块。"""
    out = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
        try:
            out.append(json.loads(block))
        except Exception:
            pass
    return out


def norm_url(u):
    """规范化 URL 用作去重键。"""
    if not u:
        return ""
    u = u.strip()
    try:
        p = urllib.parse.urlparse(u)
        host = p.netloc.lower().replace("www.", "")
        q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query)
             if not k.lower().startswith(("utm_", "ref", "fbclid"))]
        path = p.path.rstrip("/")
        return f"{host}{path}" + ("?" + urllib.parse.urlencode(q) if q else "")
    except Exception:
        return u.lower().rstrip("/")


def clean(s):
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s).strip()


def pick_url(*cands):
    """从候选链接里挑第一个 http(s) 链接。"""
    for c in cands:
        if c and c.startswith("http"):
            return c
    return ""


# ---------- 各上游解析器 ----------
def parse_flowith(text):
    out = []
    try:
        d = json.loads(text)
    except Exception:
        return out
    for p in d.get("projects", []):
        if p.get("category") != "games":
            continue
        links = p.get("links") or []
        # 优先 Play it / Demo / 试玩 / 演示，否则任意 http 链接
        play = ""
        for l in links:
            lab = json.dumps(l.get("label", {}), ensure_ascii=False)
            if any(k in lab for k in ("Play", "试玩", "Demo", "演示", "Live")):
                play = l.get("url", "")
                break
        if not play:
            play = pick_url(*[l.get("url", "") for l in links])
        xurl = (p.get("x") or {}).get("url", "")
        title = (p.get("title") or {}).get("zh") or (p.get("title") or {}).get("en") or p.get("id", "")
        handle = (p.get("x") or {}).get("handle", "") or (p.get("x") or {}).get("name", "")
        if not play:
            continue
        out.append({"name": clean(title), "url": play, "author": handle,
                    "source": xurl, "upstream": "flowith-ai"})
    return out


def parse_momozi(text):
    out = []
    for line in text.splitlines():
        if not line.strip().startswith("| c"):
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cols) < 9:
            continue
        # 列: id, 标题, 作者, 类型, 状态, 发布, 真实入口, 提示词, X原帖
        title_m = re.search(r"\[([^\]]+)\]", cols[1])
        name = clean(title_m.group(1)) if title_m else clean(cols[1])
        author = clean(cols[2])
        entry_m = re.search(r"\]\((https?://[^)]+)\)", cols[6])
        url = entry_m.group(1) if entry_m else ""
        src_m = re.search(r"\]\((https?://[^)]+)\)", cols[8])
        source = src_m.group(1) if src_m else ""
        genre_m = re.search(r"/\s*([^、|]+)", cols[3])
        genre = clean(genre_m.group(1)) if genre_m else ""
        if url:
            out.append({"name": name, "url": url, "author": author,
                        "source": source, "upstream": "momozi1996", "genre_hint": genre})
    return out


def parse_fengyi(text):
    out = []
    # 按 <td> 切块，每块是一个游戏卡片
    for td in re.findall(r"<td[^>]*>(.*?)</td>", text, re.S):
        am = re.search(r'<b><a href="([^"]+)"[^>]*>(.*?)</a></b>', td)
        if not am:
            continue
        url = html.unescape(am.group(1)).strip()
        name = clean(am.group(2))
        author = ""
        bm = re.search(r'<a href="https://x\.com/([^"]+)"[^>]*>@', td)
        if bm:
            author = "@" + bm.group(1)
        src = ""
        sm = re.search(r'<a href="(https://x\.com/[^"]+/status/\d+)"[^>]*>▶ Video</a>', td)
        if sm:
            src = html.unescape(sm.group(1))
        if url:
            out.append({"name": name, "url": url, "author": author,
                        "source": src, "upstream": "fengyiqicoder"})
    return out


def parse_jackchen(text):
    out = []
    # Changelog 里的 [Game Name](https://agentplugins.pro/.../slug/) 链接
    seen = set()
    for m in re.finditer(r'\[([^\]]+)\]\((https://agentplugins\.pro/ai-games/gpt-6-3-fable/[^\s)]+/?)\)', text):
        name = clean(m.group(1))
        url = m.group(2).split("?")[0]
        # 过滤导航/汇总类链接（非具体游戏页：slug 为空或含 Watch all/Submit 等）
        if url.rstrip("/").endswith("gpt-6-3-fable"):
            continue
        if any(k in name.lower() for k in ("watch all", "submit", "see all", "browse all")):
            continue
        if url in seen:
            continue
        seen.add(url)
        out.append({"name": name, "url": url, "author": "", "source": "",
                    "upstream": "JackChen-me", "upstream_site": "agentplugins.pro"})
    return out


def discover_vibegamer_model():
    """从 sitemap.xml 发现 Claude Fable 5.2 模型页，避免硬编码路径。"""
    index = fetch_web(VIBEGAMER_SITEMAP, max_bytes=200000)
    if not index:
        return VIBEGAMER_MODEL_FALLBACK
    children = re.findall(r"<loc>(https://vibegamer\.io/[^<]+\.xml)</loc>", index)
    en = next((u for u in children if u.endswith("/sitemap-en.xml")), "")
    sitemap_text = fetch_web(en, max_bytes=600000) if en else index
    if sitemap_text:
        m = re.search(r"<loc>(https://vibegamer\.io/model/gpt-fable-6-3-games)</loc>",
                      sitemap_text)
        if m:
            return m.group(1)
    return VIBEGAMER_MODEL_FALLBACK


def parse_vibegamer_index(text):
    """从模型页 CollectionPage 结构化数据里取游戏详情页列表。"""
    for d in ld_json_blocks(text):
        if d.get("@type") != "CollectionPage":
            continue
        entity = d.get("mainEntity") or {}
        if entity.get("@type") != "ItemList":
            continue
        out = []
        for it in entity.get("itemListElement", []):
            url = it.get("url", "")
            if "/game/" not in url:
                continue
            out.append({"name": clean(it.get("name", "")),
                        "detail_url": url, "upstream": "vibegamer.io"})
        return out
    return []


def parse_vibegamer_detail(text, detail_url, fallback_name=""):
    """从详情页 VideoGame 结构化数据取真实可玩直链、作者、分类。"""
    for d in ld_json_blocks(text):
        if d.get("@type") != "VideoGame":
            continue
        play = d.get("sameAs") or (d.get("potentialAction") or {}).get("target")
        if isinstance(play, dict):
            play = play.get("url") or play.get("target") or ""
        if not play or not str(play).startswith("http"):
            continue
        author = d.get("author") or {}
        author = author.get("name", "") if isinstance(author, dict) else str(author)
        genres = d.get("genre") or []
        genre = "、".join(genres) if isinstance(genres, list) else str(genres)
        return {"name": clean(d.get("name") or fallback_name), "url": play,
                "author": clean(author), "source": detail_url,
                "upstream": "vibegamer.io", "genre_hint": clean(genre)}
    return None


PARSERS = {("flowith-ai", "data/projects.json"): parse_flowith,
           ("momozi1996", "01-Fable 5.2-Fable 5.2-游戏链接.md"): parse_momozi,
           ("fengyiqicoder", "all/games.md"): parse_fengyi,
           ("JackChen-me", "README.md"): parse_jackchen}


def build_portal(entries, updated):
    from collections import Counter
    ups = Counter(e["upstream"] for e in entries)
    cards = []
    for i, e in enumerate(entries, 1):
        name = html.escape(e["name"])
        url = html.escape(e["url"], quote=True)
        author = html.escape(e.get("author") or "作者未列出")
        src = e.get("source", "")
        src_link = (f'<a href="{html.escape(src, quote=True)}" target="_blank">原帖 ↗</a>'
                    if src else "")
        up = html.escape(e["upstream"])
        cards.append(
            f'<div class="card" data-up="{up}">'
            f'<div class="ttl"><a href="{url}" target="_blank" rel="noopener">{i}. {name} ↗</a></div>'
            f'<div class="meta"><span class="up">{up}</span><span class="by">{author}</span>{src_link}</div>'
            f'</div>')
    btns = "".join(f'<button class="filter" onclick="setFilter(\'{html.escape(u)}\',this)">{html.escape(u)} <b>{n}</b></button>'
                   for u, n in sorted(ups.items(), key=lambda x: -x[1]))
    n = len(entries)
    return f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Claude Fable 5.2 游戏 · 多上游合并目录 · {n} 款</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;background:#f6f7fb;color:#1a1d29;line-height:1.6}}
header{{background:linear-gradient(120deg,#6d5efc,#b14aff 55%,#ff6a9c);color:#fff;padding:42px 20px 32px;text-align:center}}
header h1{{font-size:28px;margin-bottom:8px}}header p{{opacity:.95;font-size:15px}}
.stats{{display:flex;gap:14px;justify-content:center;margin-top:16px;flex-wrap:wrap}}
.stat{{background:rgba(255,255,255,.18);padding:6px 16px;border-radius:18px;font-size:13px}}
.bar{{position:sticky;top:0;z-index:9;background:#fff;border-bottom:1px solid #e6e8f0;padding:12px 16px;display:flex;gap:8px;flex-wrap:wrap;justify-content:center;box-shadow:0 2px 8px rgba(0,0,0,.04)}}
.filter{{background:#f0f1f8;color:#333;border:1px solid #e2e4ef;padding:6px 13px;border-radius:16px;cursor:pointer;font-size:13px}}
.filter:hover{{background:#e8e5ff}}.filter.active{{background:#6d5efc;color:#fff;border-color:#6d5efc}}
.filter b{{opacity:.65;font-weight:400;margin-left:3px}}
.wrap{{max-width:1200px;margin:0 auto;padding:22px 16px 60px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:12px}}
.card{{background:#fff;border:1px solid #e8e9f1;border-radius:12px;padding:14px 16px;transition:transform .15s,border-color .15s}}
.card:hover{{transform:translateY(-2px);border-color:#6d5efc}}
.ttl a{{color:#4b3fd6;font-weight:600;font-size:14px;text-decoration:none;word-break:break-word}}
.ttl a:hover{{text-decoration:underline}}
.meta{{display:flex;gap:8px;align-items:center;margin-top:8px;flex-wrap:wrap;font-size:12px}}
.up{{background:#efecff;color:#5b47d6;padding:2px 8px;border-radius:9px}}
.by{{color:#888}}.meta a{{color:#c0447f;text-decoration:none}}
footer{{text-align:center;color:#888;font-size:12px;padding:28px 16px;border-top:1px solid #e6e8f0;margin-top:24px}}
@media(max-width:600px){{.grid{{grid-template-columns:1fr}}header h1{{font-size:22px}}}}
</style></head><body>
<header><h1>🎮 Claude Fable 5.2 游戏 · 多上游合并目录</h1>
<p>聚合多个上游仓库与社区站点 · 按链接去重 · 点开即玩</p>
<div class="stats"><div class="stat">🎮 {n} 款</div><div class="stat">📚 {len(ups)} 个上游</div>
<div class="stat">🤖 每日自动同步</div></div></header>
<div class="bar"><button class="filter active" onclick="setFilter(\'all\',this)">全部 <b>{n}</b></button>{btns}</div>
<div class="wrap"><div class="grid">
{chr(10).join(cards)}
</div></div>
<footer>由 GitHub Actions 每日从多个上游仓库与社区站点同步合并 · 最后更新 {updated}<br>
游戏版权归原作者所有，此处仅作社区收录与导航。</footer>
<script>
function setFilter(u,btn){{document.querySelectorAll('.filter').forEach(b=>b.classList.remove('active'));btn.classList.add('active');
document.querySelectorAll('.card').forEach(c=>{{c.style.display=(u==='all'||c.dataset.up===u)?'':'none';}});}}
</script></body></html>'''


def main():
    log("=== 多上游游戏清单同步开始 ===")
    all_items = []
    src_stats = {}
    for owner, repo, path in UPSTREAMS:
        log(f"读取上游 {owner}/{repo} ...")
        text = raw(owner, repo, path)
        if not text:
            src_stats[f"{owner}/{repo}"] = 0
            continue
        parser = PARSERS.get((owner, path))
        items = parser(text) if parser else []
        src_stats[f"{owner}/{repo}"] = len(items)
        log(f"  解析 {len(items)} 条")
        all_items.extend(items)
        time.sleep(0.5)

    log("读取上游 vibegamer.io/sitemap.xml ...")
    vibe_items = []
    model_url = discover_vibegamer_model()
    log(f"  模型页：{model_url}")
    index_text = fetch_web(model_url, max_bytes=500000)
    if index_text:
        vibe_index = parse_vibegamer_index(index_text)
        log(f"  解析模型页 {len(vibe_index)} 个详情页入口")
        for i, it in enumerate(vibe_index, 1):
            detail_text = fetch_web(it["detail_url"], max_bytes=250000)
            parsed = (parse_vibegamer_detail(detail_text, it["detail_url"], it["name"])
                      if detail_text else None)
            if parsed:
                vibe_items.append(parsed)
            if i % 10 == 0:
                log(f"  已读取 {i}/{len(vibe_index)} 个详情页")
            time.sleep(0.2)
    src_stats["vibegamer.io"] = len(vibe_items)
    log(f"  解析 {len(vibe_items)} 条")
    all_items.extend(vibe_items)

    # 按规范化 URL 去重（优先保留有 source 的记录）
    dedup = {}
    for it in all_items:
        key = norm_url(it["url"])
        if not key:
            continue
        if key not in dedup or (it.get("source") and not dedup[key].get("source")):
            dedup[key] = it
    entries = list(dedup.values())
    # 上游优先排序：有 source 的靠前，再按上游顺序
    up_order = {f"{o}/{r}": i for i, (o, r, _) in enumerate(UPSTREAMS)}
    up_order["vibegamer.io"] = len(UPSTREAMS)
    entries.sort(key=lambda e: (e.get("upstream") not in up_order,
                                up_order.get(e.get("upstream"), 99), e["name"]))
    for i, e in enumerate(entries, 1):
        e["id"] = i

    updated = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M")
    log(f"=== 合并 {len(all_items)} 条，去重后 {len(entries)} 款 ===")
    log("上游统计: " + ", ".join(f"{k}={v}" for k, v in src_stats.items()))
    if len(entries) < 100:
        log("条目数异常偏少，疑似抓取失败，跳过写入")
        return 0

    old = None
    if os.path.exists(DATA):
        try:
            old = json.load(open(DATA, encoding="utf-8"))
        except Exception:
            pass
    sig = lambda es: [(e.get("name"), e.get("url")) for e in es]
    if old and sig(old.get("entries", [])) == sig(entries):
        log("目录无变化，无需提交")
        return 0
    if DRY_RUN:
        log(f"[DRY_RUN] 将写入 {len(entries)} 款，未落盘")
        return len(entries)

    os.makedirs(DIR, exist_ok=True)
    json.dump({"updated": updated, "total": len(entries), "sources": src_stats,
               "entries": entries}, open(DATA, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    with open(PORTAL, "w", encoding="utf-8") as f:
        f.write(build_portal(entries, updated))
    log(f"已写入 directory/directory.json + directory/index.html（{len(entries)} 款）")
    return len(entries)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        log(f"致命错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

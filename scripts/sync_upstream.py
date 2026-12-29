#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Claude Fable 5.2 游戏 · 多上游仓库同步脚本
============================================================
每天由 GitHub Actions 调用，从多个上游 awesome 仓库读取游戏清单，
解析后按「可玩 URL」去重合并，生成 directory/directory.json + directory/index.html。

上游数据源（均为公开仓库/站点的原始数据，只读）：
  1. fengyiqicoder/awesome-fable-5.2 : all/games.md (HTML table, ~152 款)
     —— 2026-12-22 更新：原 flowith-ai / momozi1996 / fengyiqicoder(旧名) / JackChen-me
        四个上游仓库均已 404（删除/改名/转私有），暂以仍在活跃的本仓库替代。
  2. xianyu110/awesome-fable-5.2 : data/works.json (JSON 数组, section=游戏 约 138 款)
     —— 2026-12-22 增补：自有仓库，稳定可控，含 title_zh/url/author/post。
  3. ygx2378/awesome-fable-5-2-games : data/games.csv (433 款, 跨多模型, 310 款有试玩链接)
     —— 2026-12-22 增补：结构化 CSV，试玩链接与现有源重叠少，带来大量新增。
  4. ummydev/awesome-claude-fable-games : data/games.json (145 款, 带核对信息)
  5. jiachengliu12345/awesome-code-native-3d : data/rankings.json (works 中 category=Games，约 143 款作品)
  6. vibegamer.io : 先读 sitemap.xml 动态发现含 fable 5.2 的 blog 入口页，
     从正文提取 /game/ 详情页，逐条读详情页 VideoGame JSON-LD 取真实直链（约 111 款）。

抓取失败保护：有效条目 < MIN_ENTRIES(80) 时抛异常退出（Action 变红告警），
不再静默跳过，避免上游失效却一直显示 success。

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
import csv
import io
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
# 旧 model 页 /model/gpt-fable-6-3-games 已下线；改为从 sitemap 动态发现
# 含 fable 5.2 游戏的 blog 页（如 /blog/claude-fable-5-2-games），见 discover_vibegamer_entry()
VIBEGAMER_ENTRY_FALLBACK = "https://vibegamer.io/blog/claude-fable-5-2-games"

# 上游定义：owner/repo -> 数据文件
# 2026-12-22：原 4 个上游仓库均已删除/改名/转私有（API 返回 404），
# 换为当前仍活跃、且格式兼容的仓库。解析器按 (owner, path) 匹配，见 PARSERS。
UPSTREAMS = [
    ("fengyiqicoder", "awesome-fable-5.2", "all/games.md"),
    ("xianyu110", "awesome-fable-5.2", "data/works.json"),
    ("ygx2378", "awesome-fable-5-2-games", "data/games.csv"),
    ("ummydev", "awesome-claude-fable-games", "data/games.json"),
    ("jiachengliu12345", "awesome-code-native-3d", "data/rankings.json"),
    ("VibeFin", "awesome-opus-5.5-games", "data/grokgames.json"),
    # 2026-12-22：纯 GPT 源(aigameshq/awesome-astra-games、fengyiqicoder/awesome-gpt-6.3-astra)
    # 已移至 chloemflowers/awesome-gpt-6.3-astra-game，本仓库只保留 Claude 相关源。
]

# 上游失效保护：抓到的有效条目低于该阈值即判定抓取失败，让 Action 报错退出（不再静默 success）
MIN_ENTRIES = 80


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


def parse_xianyu_works(text):
    """解析 xianyu110/awesome-fable-5.2 的 data/works.json（数组，section=游戏）。"""
    out = []
    try:
        data = json.loads(text)
    except Exception:
        return out
    if not isinstance(data, list):
        return out
    for w in data:
        if w.get("section") != "游戏":
            continue
        url = str(w.get("url") or "").strip()
        if not url.startswith("http"):
            continue
        # 优先中文标题，回退英文标题
        name = clean(str(w.get("title_zh") or w.get("title") or ""))
        author = clean(str(w.get("author") or ""))
        if author and not author.startswith("@"):
            author = "@" + author
        source = str(w.get("post") or "").strip()
        out.append({"name": name, "url": url, "author": author,
                    "source": source, "upstream": "xianyu110"})
    return out


def parse_ummydev(text):
    """解析 ummydev/awesome-claude-fable-games 的 data/games.json（145 款）。"""
    out = []
    try:
        data = json.loads(text)
    except Exception:
        return out
    if not isinstance(data, list):
        return out
    for w in data:
        if not isinstance(w, dict):
            continue
        url = str(w.get("play_url") or "").strip()
        if not url.startswith("http"):
            url = str(w.get("open_source_url") or "").strip()
        if not url.startswith("http"):
            continue
        name = clean(str(w.get("name") or w.get("slug") or ""))
        handle = str(w.get("maker_handle") or "").strip().lstrip("@")
        author = "@" + handle if handle else clean(str(w.get("maker") or ""))
        source = str(w.get("post_url") or "").strip()
        model = clean(str(w.get("model") or ""))
        out.append({"name": name, "url": url, "author": author,
                    "source": source, "upstream": "ummydev",
                    "genre_hint": clean(str(w.get("headline") or ""))[:60],
                    "model": model})
    return out


def parse_jiachengliu(text):
    """解析 jiachengliu12345/awesome-code-native-3d 的 data/rankings.json
    （works 为 dict，category=Games 的是游戏）。"""
    out = []
    try:
        data = json.loads(text)
    except Exception:
        return out
    works = data.get("works", {}) if isinstance(data, dict) else {}
    for v in works.values():
        if not isinstance(v, dict):
            continue
        if v.get("category") != "Games":
            continue
        url = str(v.get("url") or "").strip()
        if not url.startswith("http"):
            continue
        name = clean(str(v.get("name") or ""))
        creator = clean(str(v.get("creator") or ""))
        sources = v.get("sources") or []
        src = sources[0] if sources else ""
        out.append({"name": name, "url": url, "author": creator,
                    "source": str(src), "upstream": "jiachengliu"})
    return out


def parse_aigameshq(text):
    """解析 aigameshq/awesome-astra-games 的 data/games.json（338 款）。"""
    out = []
    try:
        data = json.loads(text)
    except Exception:
        return out
    if not isinstance(data, list):
        return out
    for w in data:
        if not isinstance(w, dict):
            continue
        url = str(w.get("url") or "").strip()
        if not url.startswith("http"):
            continue
        out.append({"name": clean(str(w.get("title") or "")),
                    "url": url, "author": clean(str(w.get("maker") or "")),
                    "source": str(w.get("source") or "").strip(),
                    "upstream": "aigameshq",
                    "genre_hint": clean(str(w.get("genre") or "")),
                    "model": clean(str(w.get("model") or ""))})
    return out


def parse_vibefin(text):
    """解析 VibeFin/awesome-opus-5.5-games 的 data/grokgames.json（games 数组 270 款）。"""
    out = []
    try:
        data = json.loads(text)
    except Exception:
        return out
    games = data.get("games", []) if isinstance(data, dict) else []
    for g in games:
        if not isinstance(g, dict):
            continue
        url = str(g.get("play_url") or "").strip()
        if not url.startswith("http"):
            continue
        out.append({"name": clean(str(g.get("title") or "")),
                    "url": url, "author": "",
                    "source": str(g.get("source_url") or "").strip(),
                    "upstream": "VibeFin",
                    "genre_hint": clean(str(g.get("description") or ""))[:60]})
    return out


def parse_fengyi_works(text):
    """解析 fengyiqicoder/awesome-gpt-6.3-astra 的 data/works.json 中 section=游戏。"""
    out = []
    try:
        data = json.loads(text)
    except Exception:
        return out
    if not isinstance(data, list):
        return out
    for w in data:
        if not isinstance(w, dict) or w.get("section") != "游戏":
            continue
        url = str(w.get("url") or "").strip()
        if not url.startswith("http"):
            continue
        out.append({"name": clean(str(w.get("title_zh") or w.get("title") or "")),
                    "url": url, "author": clean(str(w.get("author") or "")),
                    "source": str(w.get("post") or "").strip(),
                    "upstream": "fengyiqicoder-gpt"})
    return out


def parse_ygx_csv(text):
    """解析 ygx2378/awesome-fable-5-2-games 的 data/games.csv（433 款，跨多模型）。"""
    out = []
    try:
        rows = list(csv.DictReader(io.StringIO(text)))
    except Exception:
        return out
    for r in rows:
        # 优先试玩链接，其次作者 demo；没有可玩链接的跳过
        url = (r.get("play_url") or "").strip()
        if not url.startswith("http"):
            url = (r.get("author_demo") or "").strip()
        if not url.startswith("http"):
            continue
        name = clean(str(r.get("name") or "")) or clean(str(r.get("repo") or ""))
        repo = str(r.get("repo") or "").strip()
        author = clean(str(r.get("model") or ""))  # model 作为可筛选项写入 author 前缀
        source = f"https://github.com/{repo}" if repo and "/" in repo else ""
        # 用 category 作为 genre 线索
        out.append({"name": name, "url": url, "author": "",
                    "source": source, "upstream": "ygx2378",
                    "genre_hint": clean(str(r.get("category") or "")),
                    "model": clean(str(r.get("model") or ""))})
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
    """从 sitemap.xml 动态发现含 Claude Fable 5.2 游戏的入口页，避免硬编码死路径。

    原逻辑找 /model/gpt-fable-6-3-games，该页已下线（404）。
    现从各语言 sitemap 分片里筛 fable 5.2 的 blog 页；这类页面正文里
    内嵌了大量 /game/ 详情页链接，可从 HTML 正则提取（见 main 中的 vibe 流程）。
    """
    index = fetch_web(VIBEGAMER_SITEMAP, max_bytes=200000)
    candidates = []
    if index:
        children = re.findall(r"<loc>(https://vibegamer\.io/[^<]+\.xml)</loc>", index)
        # 优先英文分片，再抓其余分片以获得完整候选
        ordered = [u for u in children if u.endswith("sitemap-en.xml")]
        ordered += [u for u in children if u not in ordered]
        for sm in ordered:
            text = fetch_web(sm, max_bytes=6000000)
            if not text:
                continue
            pages = re.findall(r"<loc>(https://vibegamer\.io/(?:[a-z-]+/)?blog/[^<]*fable-5-2[^<]*)</loc>",
                               text, re.I)
            for p in pages:
                if re.match(r"https://vibegamer\.io/blog/", p) and p not in candidates:
                    candidates.append(p)
    # 打分：聚合页优先，排除对比/介绍/发布类文章（这些页没有游戏列表）
    def score(u):
        s = 0
        if re.search(r"fable-5-2-games$", u):
            s += 100           # /blog/claude-fable-5-2-games，实测 111 款
        if re.search(r"fable-5-2-games-play-online$", u):
            s += 90
        if "games" in u:
            s += 20
        if re.search(r"(vs-|what-is|release|mythos|-vs)", u):
            s -= 60
        return s
    candidates.sort(key=lambda u: -score(u))
    log(f"  候选 fable 5.2 入口页(top3): {candidates[:3] or '无'}")
    return candidates if candidates else [VIBEGAMER_ENTRY_FALLBACK]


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
                "upstream": "vibegamer.io", "genre_hint": clean(genre),
                "upstream_cover": vibegamer_detail_cover(d)}
    return None


PARSERS = {("flowith-ai", "data/projects.json"): parse_flowith,
           ("momozi1996", "01-Fable 5.2-Fable 5.2-游戏链接.md"): parse_momozi,
           ("fengyiqicoder", "all/games.md"): parse_fengyi,
           ("xianyu110", "data/works.json"): parse_xianyu_works,
           ("ygx2378", "data/games.csv"): parse_ygx_csv,
           ("ummydev", "data/games.json"): parse_ummydev,
           ("jiachengliu12345", "data/rankings.json"): parse_jiachengliu,
           ("VibeFin", "data/grokgames.json"): parse_vibefin,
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



# ---------- 新增发现源（2026-12-29）----------
# 1) vibegamer.io 公开网格接口 /api/grid：模型页结构化数据只列前 100 款，
#    页面上的「Show more」按钮实际调用该接口，可翻完该模型的全部游戏（Astra 实测 178 款）。
# 2) Neon Gamewall（neongamewall.com）：sitemap 列出全部 /game/ 页面，详情页 VideoGame JSON-LD
#    给出真实试玩直链、作者、X 原帖和 1200x675 封面；按页面「AI BUILD CREDIT」判断所用模型。
# 3) YC Astra Games（astra-games.ycombinator.com，仅 Astra 仓库）：?kind=games&sort=new 列表页
#    内嵌 JSON，直接给出 playUrl、作者、X 原帖；封面用稳定的 /g/<slug>/card.png。
import concurrent.futures

NEON_SITEMAP = "https://neongamewall.com/sitemap.xml"
YC_ASTRA_LIST = "https://astra-games.ycombinator.com/?kind=games&sort=new"
BROWSER_UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                            "(KHTML, like Gecko) Chrome/125.0 Safari/537.36",
              "Accept-Language": "en-US,en;q=0.9"}
NON_PLAY_HOSTS = re.compile(r"(^|\.)(x\.com|twitter\.com|github\.com|neongamewall\.com|youtube\.com|youtu\.be|"
                            r"vibegamer\.io)$")
MODEL_CREDIT_RE = {
    "astra": re.compile(r"GPT[- ]?6\.3(?!\d)|Astra\s*6\.3|6\.3\s*Astra", re.I),
    "fable": re.compile(r"Fable\s*5\.2", re.I),
}


def fetch_browser(url, max_bytes=4000000, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=BROWSER_UA)
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read(max_bytes).decode("utf-8", "ignore")
        except Exception:
            if i < retries - 1:
                time.sleep(2 * (i + 1))
    log(f"  读取失败 {url}")
    return None


def fetch_many(urls, workers=6, getter=None):
    getter = getter or fetch_web
    out = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(getter, u): u for u in urls}
        for f in concurrent.futures.as_completed(futs):
            try:
                out[futs[f]] = f.result()
            except Exception:
                out[futs[f]] = None
    return out


def _is_videogame(d):
    t = d.get("@type") if isinstance(d, dict) else None
    return t == "VideoGame" or (isinstance(t, list) and "VideoGame" in t)


def _host(u):
    try:
        return urllib.parse.urlparse(u).netloc.lower()
    except Exception:
        return ""


def pick_play_url(cands):
    for c in cands:
        if isinstance(c, str) and c.startswith("http") and not NON_PLAY_HOSTS.search(_host(c)):
            return c.strip()
    return ""


def yc_card_url(page_url):
    m = re.match(r"https://astra-games\.ycombinator\.com/g/([A-Za-z0-9_-]+)", page_url or "")
    return f"https://astra-games.ycombinator.com/g/{m.group(1)}/card.png" if m else ""


def resolve_directory_link(url):
    """目录页（YC Astra Games 详情页）不是游戏本体：解析出其中的 playUrl。"""
    if "astra-games.ycombinator.com/g/" not in url:
        return url, ""
    text = fetch_browser(url)
    cover = yc_card_url(url)
    if text:
        for pj in _data_page_json(text):
            item = ((pj.get("props") or {}).get("game") or {}).get("item") or {}
            play = item.get("playUrl") or ""
            if isinstance(play, str) and play.startswith("http") and not NON_PLAY_HOSTS.search(_host(play)):
                return play, cover
    return "", cover


def _data_page_json(text):
    out = []
    for m in re.finditer(r'data-page="([^"]*)"', text):
        try:
            out.append(json.loads(html.unescape(m.group(1))))
        except Exception:
            pass
    return out


def vibegamer_detail_cover(d):
    imgs = d.get("image") or []
    if isinstance(imgs, str):
        imgs = [imgs]
    imgs = [i for i in imgs if isinstance(i, str) and i.startswith("http")]
    for pref in ("-cover.", "-thumb."):
        for i in imgs:
            if pref in i:
                return i
    return imgs[0] if imgs else ""


def collect_vibegamer_grid(key):
    """通过 /api/grid 翻页拿某模型的全部游戏卡片（slug + thumbnailUrl）。"""
    cards, offset, total = [], 0, None
    while offset < 2000:
        url = ("https://vibegamer.io/api/grid?kind=model&key=%s&locale=en&offset=%d"
               % (urllib.parse.quote(key), offset))
        text = fetch_web(url, max_bytes=2000000)
        if not text:
            break
        try:
            data = json.loads(text)
        except Exception:
            break
        batch = data.get("cards") or []
        total = data.get("total", total)
        if not batch:
            break
        cards.extend(batch)
        offset += len(batch)
        if total is not None and offset >= int(total):
            break
        time.sleep(0.3)
    seen, out = set(), []
    for c in cards:
        slug = c.get("slug")
        if slug and slug not in seen:
            seen.add(slug)
            out.append(c)
    log(f"  /api/grid {key}: {len(out)} 张卡片（total={total}）")
    return out


def collect_vibegamer_details(index):
    """并发读取 vibegamer 详情页，返回带 upstream_cover 的条目。index: [{detail_url,name,cover?}]"""
    texts = fetch_many([it["detail_url"] for it in index], workers=6)
    items = []
    for it in index:
        text = texts.get(it["detail_url"])
        parsed = parse_vibegamer_detail(text, it["detail_url"], it.get("name", "")) if text else None
        if parsed:
            if not parsed.get("upstream_cover") and it.get("cover"):
                parsed["upstream_cover"] = it["cover"]
            items.append(parsed)
    return items


def collect_neon_gamewall(model):
    """Neon Gamewall：sitemap -> 全部游戏页 -> 按 AI BUILD CREDIT 过滤模型。"""
    sm = fetch_browser(NEON_SITEMAP, max_bytes=5000000)
    if not sm:
        return []
    pages = sorted(set(re.findall(r"<loc>\s*(https://neongamewall\.com/game/[^<\s/]+)\s*</loc>", sm)))
    log(f"  Neon Gamewall sitemap：{len(pages)} 个游戏页")
    texts = fetch_many(pages, workers=8, getter=fetch_browser)
    rx = MODEL_CREDIT_RE[model]
    out = []
    for page in pages:
        text = texts.get(page)
        if not text:
            continue
        vg = None
        for b in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)<\/script>', text, re.S):
            try:
                d = json.loads(b)
            except Exception:
                continue
            if _is_videogame(d):
                vg = d
                break
        if not vg:
            continue
        body = re.sub(r"<script.*?<\/script>", "", text, flags=re.S)
        body = html.unescape(re.sub(r"<[^>]+>", " ", body))
        body = re.sub(r"\s+", " ", body)
        m = re.search(r"AI BUILD CREDIT(.{0,400}?)(?:ON THE WALL SINCE|$)", body)
        credit = m.group(1) if m else ""
        if not rx.search(credit):
            continue
        same = vg.get("sameAs") or []
        if isinstance(same, str):
            same = [same]
        offers = vg.get("offers") if isinstance(vg.get("offers"), dict) else {}
        play = pick_play_url([offers.get("url", "")] + list(same))
        cover = ""
        imgs = vg.get("image") or []
        if isinstance(imgs, str):
            imgs = [imgs]
        for pref in ("/covers/", "/thumbs/"):
            cover = next((i for i in imgs if isinstance(i, str) and pref in i), "")
            if cover:
                break
        if not play:
            continue
        resolved, yc_cover = resolve_directory_link(play)
        if not resolved:
            continue
        if resolved != play:
            cover = cover or yc_cover
        play = resolved
        xpost = next((s for s in same if isinstance(s, str) and re.search(r"(x|twitter)\.com/.+/status/\d+", s)), "")
        author = vg.get("creator") or vg.get("author") or {}
        author = author.get("name", "") if isinstance(author, dict) else str(author)
        genres = vg.get("genre") or ""
        genre = "、".join(genres) if isinstance(genres, list) else str(genres)
        out.append({"name": clean(str(vg.get("name") or "")), "url": play, "author": clean(author),
                    "source": xpost or page, "upstream": "neongamewall.com",
                    "genre_hint": clean(genre), "upstream_cover": cover,
                    "upstream_page": page})
    return out


def collect_yc_astra():
    """YC Astra Games 最新游戏列表（仅 kind=game 且有 playUrl 的条目）。"""
    text = fetch_browser(YC_ASTRA_LIST)
    if not text:
        return []
    items = []
    for pj in _data_page_json(text):
        items = (pj.get("props") or {}).get("items") or []
        if items:
            break
    out = []
    for it in items:
        if not isinstance(it, dict) or it.get("kind") != "game":
            continue
        play = it.get("playUrl") or ""
        if not isinstance(play, str) or not play.startswith("http") or NON_PLAY_HOSTS.search(_host(play)):
            continue
        page = "https://astra-games.ycombinator.com" + str(it.get("pagePath") or "")
        xpost = it.get("xPostUrl") or ""
        out.append({"name": clean(str(it.get("title") or "")), "url": play,
                    "author": clean(str(it.get("makerName") or it.get("creatorName") or "")),
                    "source": xpost if isinstance(xpost, str) and xpost.startswith("http") else page,
                    "upstream": "astra-games.ycombinator.com",
                    "genre_hint": "", "model": "GPT-6.3 Astra",
                    "upstream_cover": yc_card_url(page), "upstream_page": page})
    return out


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

    log("读取上游 vibegamer.io（从 sitemap 动态发现入口）...")
    vibe_items = []
    entry_urls = discover_vibegamer_model()
    vibe_index = []
    chosen_entry = ""
    for entry_url in entry_urls[:6]:
        log(f"  尝试入口页：{entry_url}")
        index_text = fetch_web(entry_url, max_bytes=3000000)
        if not index_text:
            continue
        # 优先用 CollectionPage 的 ItemList（旧 model 页），否则从正文正则抓 /game/ 链接（新 blog 页）
        idx = parse_vibegamer_index(index_text)
        if not idx:
            game_urls = sorted(set(re.findall(
                r"https://vibegamer\.io/game/[a-z0-9._-]+", index_text, re.I)))
            idx = [{"name": "", "detail_url": u, "upstream": "vibegamer.io"}
                   for u in game_urls]
        if len(idx) >= 20:
            vibe_index, chosen_entry = idx, entry_url
            log(f"  选定入口 {entry_url}，提取 {len(idx)} 个详情页入口")
            break
        log(f"  该页仅 {len(idx)} 个游戏入口，跳过")
    log(f"  最终入口：{chosen_entry or '无'}，共 {len(vibe_index)} 个详情页")
    vibe_items = collect_vibegamer_details(vibe_index)
    src_stats["vibegamer.io"] = len(vibe_items)
    log(f"  解析 {len(vibe_items)} 条")
    all_items.extend(vibe_items)

    log("读取上游 neongamewall.com ...")
    neon_items = collect_neon_gamewall("fable")
    src_stats["neongamewall.com"] = len(neon_items)
    log(f"  解析 {len(neon_items)} 条")
    all_items.extend(neon_items)

    # 按规范化 URL 去重（优先保留有 source 的记录）
    dedup = {}
    for it in all_items:
        key = norm_url(it["url"])
        if not key:
            continue
        prev = dedup.get(key)
        if prev is None:
            dedup[key] = it
            continue
        if it.get("source") and not prev.get("source"):
            # 换成带 source 的记录，但保留已有封面
            if prev.get("upstream_cover") and not it.get("upstream_cover"):
                it["upstream_cover"] = prev["upstream_cover"]
            dedup[key] = it
        elif it.get("upstream_cover") and not prev.get("upstream_cover"):
            prev["upstream_cover"] = it["upstream_cover"]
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
    if len(entries) < MIN_ENTRIES:
        log(f"致命：条目数仅 {len(entries)}（< {MIN_ENTRIES}），疑似上游抓取失败，终止且不写入")
        raise RuntimeError(f"upstream fetch failed: only {len(entries)} entries")

    old = None
    if os.path.exists(DATA):
        try:
            old = json.load(open(DATA, encoding="utf-8"))
        except Exception:
            pass
    sig = lambda es: [(e.get("name"), e.get("url"), e.get("upstream_cover") or "") for e in es]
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

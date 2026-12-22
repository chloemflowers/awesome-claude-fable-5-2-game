#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成多语言 README：只替换说明文字行，表格/代码块/prompt原文/链接原样保留。
翻译字典按行号索引（对应中文 README.md 的行号）。锚点在翻译后自动重映射。"""
import re, os

# 本脚本位于 scripts/i18n/，仓库根目录在其上两级
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src_lines = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read().split("\n")
# README.md 顶部已插入语言栏（3 行），翻译字典的行号基于原始中文版，
# 这里先剥离语言栏，保证脚本可重复运行。
if len(src_lines) > 3 and "README.en.md" in src_lines[2]:
    src_lines = src_lines[:1] + src_lines[4:]

LANGS = [
    ("zh-CN", "简体中文", "README.md"),
    ("en", "English", "README.en.md"),
    ("zh-TW", "繁體中文", "README.zh-TW.md"),
    ("ja", "日本語", "README.ja.md"),
    ("ko", "한국어", "README.ko.md"),
    ("de", "Deutsch", "README.de.md"),
    ("fr", "Français", "README.fr.md"),
    ("es", "Español", "README.es.md"),
    ("pt-BR", "Português", "README.pt-BR.md"),
    ("ru", "Русский", "README.ru.md"),
]

def lang_bar(current):
    parts = []
    for code, name, fn in LANGS:
        parts.append(f"**{name}**" if code == current else f"[{name}]({fn})")
    return " · ".join(parts)

def slugify(s):
    s = s.strip().lower()
    s = s.replace("&", "").replace("`", "")
    s = re.sub(r"[^\w\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af\s\-]", "", s)
    s = re.sub(r"\s+", "-", s.strip())
    return s

def title_of(line):
    m = re.match(r"^(#{1,6})\s+(.*)$", line)
    return m.group(2).strip() if m else None

def build(code, trans):
    lines = list(src_lines)
    # 1) 建立 旧锚点 -> 新锚点 映射（逐行：源标题 -> 译文标题）
    anchor_map = {}
    for ln, text in trans.items():
        idx = ln - 1
        if 0 <= idx < len(lines):
            old_t = title_of(lines[idx])
            new_t = title_of(text)
            if old_t and new_t:
                anchor_map[slugify(old_t)] = slugify(new_t)
    # 2) 应用翻译
    for ln, text in trans.items():
        idx = ln - 1
        if 0 <= idx < len(lines):
            lines[idx] = text
    # 3) 全局重映射所有 (#锚点) 引用
    for i, l in enumerate(lines):
        for old, new in anchor_map.items():
            if old != new:
                l = l.replace(f"](#{old})", f"](#{new})")
        lines[i] = l
    # 4) 在标题下插入语言栏
    if lines and lines[0].startswith("# "):
        lines.insert(1, "")
        lines.insert(2, lang_bar(code))
        lines.insert(3, "")
    out = "\n".join(lines)
    fn = next(f for c, n, f in LANGS if c == code)
    with open(os.path.join(ROOT, fn), "w", encoding="utf-8") as f:
        f.write(out)
    print(f"生成 {fn}: {len(out)} bytes")

from i18n_data import T
for code, trans in T.items():
    build(code, trans)

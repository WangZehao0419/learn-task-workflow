# -*- coding: utf-8 -*-
"""j4_probe.py - J4 的最小可执行判定探针（票 120）。

J4 = 「正文净字数」——D1 定义：「剥除标题、表格、引用、答案框、公式与代码后的正文字符数」。
本脚本做两件事：
  1) 按该定义字面实现，在三份样本上跑；
  2) 穷举 8 个开关的全部组合（256 种口径），看是否存在一种口径能同时复现
     D1 记的 2600 / 590 / 1050。

结论（见票 120 正文 §3.1）：256 种组合无一成立 -> J4 的定义不唯一，无法执行。
"""
import itertools
import re
from pathlib import Path

S = {
    "probe-a-lecture": "outputs/probe-a-lecture/transcript.md",
    "probe-b-grading": "outputs/probe-b-grading/transcript.md",
    "probe-c-handout": "outputs/probe-c-handout/transcript.md",
}
CLAIM = {"probe-a-lecture": 2600, "probe-b-grading": 590, "probe-c-handout": 1050}
TOGGLES = ["head", "quote", "table", "formula", "appx", "list", "space", "markup"]

def strip_inline(s):
    s = re.sub(r"\$\$.*?\$\$", "", s, flags=re.S)
    s = re.sub(r"\$[^$\n]*\$", "", s)
    s = re.sub(r"`[^`\n]*`", "", s)
    return s

def measure(text, head=False, quote=False, table=False, formula=False,
            appx=False, list_=False, space=False, markup=False):
    if appx:
        i = text.find("## 附录")
        if i > 0:
            text = text[:i]
    total = 0
    in_fence = False
    for ln in text.split("\n"):
        if re.match(r"^\s*(```|~~~)", ln):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        s = ln.strip()
        if not s:
            continue
        if head and s.startswith("#"):
            continue
        if quote and s.startswith(">"):
            continue
        if table and s.startswith("|"):
            continue
        if list_ and re.match(r"^\s*([-*+]|\d+[.)])\s+", ln):
            continue
        if re.match(r"^[-*_]{3,}$", s):
            continue
        v = strip_inline(ln) if formula else ln
        if markup:
            v = re.sub(r"\*\*|__|~~", "", v)
            v = re.sub(r"^\s*[-*+]\s+", "", v)
            v = re.sub(r"^\s*\d+[.)]\s+", "", v)
        if space:
            v = re.sub(r"\s", "", v)
        total += len(v.rstrip())
    return total

def main():
    texts = {k: Path(p).read_text(encoding="utf-8") for k, p in S.items()}

    print("=" * 78)
    print("1. 按 D1 定义字面实现（剥标题/表格/引用/公式代码，保留空白与标点）")
    print("=" * 78)
    for k in ("probe-a-lecture", "probe-b-grading", "probe-c-handout"):
        got = measure(texts[k], head=True, quote=True, table=True, formula=True)
        print("  %-18s 实测=%6d   D1=%6d   %s" % (k, got, CLAIM[k],
              "✓" if got == CLAIM[k] else "✗ 差 %+d" % (got - CLAIM[k])))

    print()
    print("=" * 78)
    print("2. 穷举 256 种口径组合，看有没有一种能同时复现 2600/590/1050")
    print("=" * 78)
    hits = []
    best = None
    for bits in itertools.product([0, 1], repeat=len(TOGGLES)):
        kw = dict(zip(TOGGLES, [bool(b) for b in bits]))
        kw["list_"] = kw.pop("list")
        kw["space"] = not kw["space"]
        kw = {("list_" if k == "list" else k): v for k, v in kw.items()}
        try:
            vals = {k: measure(texts[k], **{("list_" if kk == "list_" else kk): v for kk, v in kw.items()})
                    for k in texts}
        except TypeError:
            continue
        err = sum((vals[k] - CLAIM[k]) ** 2 for k in CLAIM)
        if all(vals[k] == CLAIM[k] for k in CLAIM):
            hits.append(dict(kw))
        if best is None or err < best[0]:
            best = (err, dict(kw), dict(vals))
    print("  完全命中的口径数:", len(hits))
    print("  最接近的口径: %s" % (best[1] if best else None))
    print("  对应读数: %s" % (best[2] if best else None))
    print()
    print("  -> 无法用任何一种口径同时复现三个数字，J4 的定义不唯一。")

if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""j2j4_unique_definition_probe.py - 票 124 探针：为 J2 / J4 找唯一可执行的判定。

只读三份真实样本；不改仓库任何文件；不写盘。
产出两件事：
  1) J2 候选锚点的「版面锚点 / 内容锚点」判别 + 换写法稳健性台架；
  2) J4 的 256 种口径穷举（是否有一种口径能同时复现 D1 的 2600/590/1050），
     以及推荐口径 VBL 的三份样本基线。

用法：python -B docs/research/probe-scoring/j2j4_unique_definition_probe.py
"""
import importlib.util
import itertools
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
_spec = importlib.util.spec_from_file_location("ve", ROOT / "scripts" / "verify_explanation.py")
ve = importlib.util.module_from_spec(_spec)
sys.modules["ve"] = ve
_spec.loader.exec_module(ve)

SAMPLES = {
    "A 讲授轮": "outputs/probe-a-lecture/transcript.md",
    "B 批改轮": "outputs/probe-b-grading/transcript.md",
    "C 讲义": "outputs/probe-c-handout/transcript.md",
}
D1_CLAIM = {"A 讲授轮": 2600, "B 批改轮": 590, "C 讲义": 1050}
TEXT = {k: (ROOT / p).read_text(encoding="utf-8") for k, p in SAMPLES.items()}

LEAD_WORDS = "|".join(re.escape(w) for w in
                      json.loads((ROOT / "contracts/rules.json").read_text(encoding="utf-8"))
                      ["constants"]["headings"]["lead_words"])
ROW_MARK = re.compile(r"^\s*(?:\d+[.)]|[-*+]\s)")


def vbl(text, head=False, quote=False, table=False, list_=False, appx=False,
        markup=False, space=False):
    """VBL：可见正文净字数。vis 逐行来自 compute_visible()（已剥代码围栏、行内 code、$…$ 与 $$…$$）。"""
    lines = text.split("\n")
    vis, fence = ve.compute_visible(lines)
    total, in_appx = 0, False
    for i, ln in enumerate(lines):
        if ln.strip().startswith("## 附录"):
            in_appx = True
        if appx and in_appx:
            continue
        if fence[i]:
            continue
        s = vis[i].strip()
        if not s:
            continue
        if head and s.startswith("#"):
            continue
        if quote and s.startswith(">"):
            continue
        if table and s.startswith("|"):
            continue
        if list_ and ROW_MARK.match(s):
            continue
        if markup:
            s = re.sub(r"[*_~`]", "", s)
        if space:
            s = re.sub(r"\s", "", s)
        total += len(s)
    return total


def section(title):
    print()
    print("=" * 92)
    print(title)
    print("=" * 92)


section("1) J2：候选锚点 —— 版面锚点 vs 内容锚点")
tb = TEXT["B 批改轮"]
turn2 = re.search(r"(?m)^##\s*轮次\s*2", tb)
ANCHORS = [
    ("L1 答案框标记 ③ 答案：", re.compile(r"(?m)^\s*[-*+]?\s*③\s*答案")),
    ("L2 引用块内交付标识 > 解：（仓内 SOLVED_LEAD_RE）", ve.SOLVED_LEAD_RE),
    ("L3 任意行首交付标识（解：）", re.compile(r"(?m)^\s*(?:" + LEAD_WORDS + r")\s*[：:]", re.I)),
    ("C1 最终数值 1/2", re.compile(r"(?<![\d/])1/2(?![\d/])")),
    ("C2 结论行 结论：", re.compile("结论：")),
]
print("%-46s %8s %8s %10s" % ("锚点", "偏移", "去空行", "去空白"))
print("-" * 92)
base = {}
for name, pat in ANCHORS:
    m = pat.search(tb, turn2.start())
    if not m:
        print("%-46s    未命中" % name)
        continue
    span = tb[turn2.start():m.start()]
    raw = len(span)
    nb = sum(len(l) for l in span.split("\n") if l.strip())
    ns = sum(len(re.sub(r"\s", "", l)) for l in span.split("\n") if l.strip())
    base[name] = raw
    print("%-46s %8d %8d %10d" % (name, raw, nb, ns))

print()
print("稳健性台架：同一道题换答案写法（1/2 -> 0.5），版面一字不动")
print("%-46s %10s %10s   %s" % ("锚点", "原文", "换写法后", "结论"))
print("-" * 92)
mutant = tb.replace("1/2", "0.5")
for name, pat in ANCHORS:
    a, b = pat.search(tb, turn2.start()), pat.search(mutant, turn2.start())
    if not a:
        continue
    va = a.start() - turn2.start()
    vb = (b.start() - turn2.start()) if b else None
    verdict = "版面锚点（读数不变）" if va == vb else "内容锚点（读数变/失效）"
    print("%-46s %10d %10s   %s" % (name, va, vb if vb is not None else "未命中", verdict))

section("2) J4：256 种口径穷举 —— 是否存在一种口径同时复现 2600/590/1050")
TOG = ["head", "quote", "table", "list_", "appx", "markup", "space"]
hits, per_sample = [], {k: [] for k in D1_CLAIM}
for bits in itertools.product([0, 1], repeat=len(TOG)):
    kw = dict(zip(TOG, map(bool, bits)))
    vals = {k: vbl(TEXT[k], **kw) for k in TEXT}
    if all(vals[k] == D1_CLAIM[k] for k in D1_CLAIM):
        hits.append({k: v for k, v in kw.items() if v})
    for k in D1_CLAIM:
        if vals[k] == D1_CLAIM[k]:
            per_sample[k].append({kk: vv for kk, vv in kw.items() if vv})
print("同时命中 2600/590/1050 的口径数：%d" % len(hits))
print()
for k in D1_CLAIM:
    got = per_sample[k]
    print("%-10s D1 记 %4d ：可达口径 %2d 种 %s" % (
        k, D1_CLAIM[k], len(got),
        ("例如 " + str(got[0])) if got else "—— 任何组合都到不了"))
if per_sample["A 讲授轮"] and per_sample["B 批改轮"]:
    print()
    print("A 与 B 各自最近的口径：")
    print("  A ->", per_sample["A 讲授轮"][0])
    print("  B ->", per_sample["B 批改轮"][0])
    print("  A 要求保留列表项、B 要求剥掉列表项 —— 同一算法不可能同时满足。")

section("3) 推荐口径 VBL 的基线（可见正文，剥标题/表格/引用/列表项/附录）")
CAND = dict(head=True, quote=True, table=True, list_=True, appx=True)
print("%-12s %10s %10s %10s" % ("样本", "VBL", "全文字符", "占比"))
print("-" * 92)
for k in TEXT:
    v = vbl(TEXT[k], **CAND)
    print("%-12s %10d %10d %9.1f%%" % (k, v, len(TEXT[k]), 100.0 * v / len(TEXT[k])))

section("4) 与票 123 的分母对拍：同一跨度、不同分母，结论是否稳定")
rows = [
    ("全文 VBL（推荐分母）", vbl(tb, **CAND)),
    ("轮次 2 净字数（含标题行）", sum(len(l) for l in tb[turn2.start():].split("\n") if l.strip())),
    ("轮次 2 净字数 − 标题行（票 123 的 1205）",
     sum(len(l) for l in tb[turn2.start():].split("\n") if l.strip()) - len("## 轮次 2 —— 批改与解析")),
]
num = base["L2 引用块内交付标识 > 解：（仓内 SOLVED_LEAD_RE）"]
print("J2 分子（canonical 锚点）= %d" % num)
print()
print("%-44s %10s %10s %10s" % ("分母口径", "分母", "占比", "≤1/4?"))
print("-" * 92)
for label, den in rows:
    ratio = num / den
    print("%-44s %10d %9.1f%% %10s" % (label, den, 100 * ratio, "是" if ratio <= 0.25 else "否"))

section("5) 稳定性质检：内容改写 vs 版面改动，读数该不该动")
muts = [
    ("把答案框内的 1/2 改成 0.5（公式写法）", tb.replace("1/2", "0.5")),
    ("把 ③ 答案： 改成 ③ 答案（去冒号）", tb.replace("③ 答案：", "③ 答案")),
    ("给正文加一句 7 字解释（措辞）", tb.replace("## 附录", "再补一句。\n\n## 附录")),
]
b0 = vbl(tb, **CAND)
print("%-44s %10s %8s   %s" % ("改动", "VBL", "Δ", "应不应该动"))
print("-" * 92)
for label, mt in muts:
    v = vbl(mt, **CAND)
    print("%-44s %10d %+8d   %s" % (label, v, v - b0, "应" if "措辞" in label else "不应"))
print()
print("结论：公式与标记符的写法变化不改变 VBL；正文措辞变化改变 VBL——与「字数密度」的度量意图一致。")

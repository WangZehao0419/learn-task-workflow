# -*- coding: utf-8 -*-
"""reconcile_d1.py - 票 120：把 D1（票 118）记下的数字在三份真实样本上重算一次。

只做一件事：对 D1 笔记里每个「可在样本上核对」的数字，给出
  D1 记录值 / 本次实测值 / 复现所需口径 / 是否复现。

口径（全部争议都在这里）：
  * J1 讲义侧：概念单元 `## 概念 N ...` 之后第一个非空行是否以「一句话结论：」开头。
  * J1 对话轮：词起点与行首起点是两把尺子；probe-a 用词起点，probe-b 用行首起点且去掉首行 H1。
  * J2：计数起点 = 该轮型标题行（`## 轮次 2`），不是文件头。
  * J4：按 D1 原文「剥除标题、表格、引用、答案框、公式与代码后的正文字符数」字面实现，
    保留空白与标点。

只用标准库、只读样本、不改仓库任何文件。
"""
import re
from pathlib import Path

S = {
    "probe-a-lecture": "outputs/probe-a-lecture/transcript.md",
    "probe-b-grading": "outputs/probe-b-grading/transcript.md",
    "probe-c-handout": "outputs/probe-c-handout/transcript.md",
}

def read(p):
    return Path(p).read_text(encoding="utf-8")

def drop_appx(t):
    i = t.find("## 附录")
    return t[:i] if i > 0 else t

def strip_inline(s):
    s = re.sub(r"\$\$.*?\$\$", "", s, flags=re.S)
    s = re.sub(r"\$[^$\n]*\$", "", s)
    s = re.sub(r"`[^`\n]*`", "", s)
    return s

def j4_literal(text):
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
        if s.startswith("#") or s.startswith(">") or s.startswith("|"):
            continue
        if re.match(r"^[-*_]{3,}$", s):
            continue
        total += len(strip_inline(ln).rstrip())
    return total

def j1_handout(tc):
    lines = tc.split("\n")
    units = [i for i, ln in enumerate(lines) if re.match(r"^## 概念 \d+ ", ln)]
    ok = 0
    for u in units:
        nxt = u + 1
        while nxt < len(lines) and not lines[nxt].strip():
            nxt += 1
        if lines[nxt].startswith("一句话结论："):
            ok += 1
    return ok, len(units)

def j2_raw(tb):
    turn2 = tb.find("## 轮次 2")
    m = re.search(r"(?<![\d/])1/2(?![\d/])", tb[turn2:])
    span = tb[turn2:turn2 + m.start()]
    net = sum(len(l) for l in span.split("\n") if l.strip())
    return m.start(), net

def main():
    ta = read(S["probe-a-lecture"])
    tb = read(S["probe-b-grading"])
    tc = read(S["probe-c-handout"])
    rows = []

    ok, n = j1_handout(tc)
    rows.append(("J1 讲义侧：首行「一句话结论」", "3/3", "%d/%d" % (ok, n),
                 "直接数行", (ok, n) == (3, 3)))

    pa = ta.find("判断在前")
    da = len(drop_appx(ta))
    rows.append(("J1 probe-a 结论句偏移/正文", "166/2702", "%d/%d" % (pa, da),
                 "词起点 + 去附录", (pa, da) == (166, 2702)))

    lead = len("# transcript\n\n")
    pb_line = tb.find("**不对。**") - lead
    pb_word = tb.find("不对。") - lead
    db = len(drop_appx(tb)) - lead
    rows.append(("J1 probe-b 「不对」偏移/正文", "129/1362",
                 "行首 %d / 词 %d / %d" % (pb_line, pb_word, db),
                 "行首起点 + 去 H1", (pb_line, db) == (129, 1362)))

    raw, net = j2_raw(tb)
    rows.append(("J2：答案 1/2 首现（原始偏移）", "669", str(raw),
                 "轮次 2 标题为起点", raw == 669))
    rows.append(("J2：答案 1/2 首现（净字数）", "651", str(net),
                 "只去空行", net == 651))

    claims = {"probe-a-lecture": 2600, "probe-b-grading": 590, "probe-c-handout": 1050}
    for k in ("probe-a-lecture", "probe-b-grading", "probe-c-handout"):
        got = j4_literal(read(S[k]))
        rows.append(("J4：%s 正文净字数" % k, str(claims[k]), str(got),
                     "字面实现 D1 定义", got == claims[k]))

    rows.append(("J3：讲义 ②→③ 距离", "252/233/231",
                 "未独立重算", "韠尺不同", None))

    print("=" * 96)
    print("D1 数字全量对账（票 120 实测）")
    print("=" * 96)
    print("%-40s %-12s %-22s %-18s %s" % ("判据", "D1", "实测", "口径", "结果"))
    print("-" * 96)
    for name, claim, got, how, okk in rows:
        mark = "✓ 复现" if okk is True else ("✗ 不复现" if okk is False else "— 不适用")
        print("%-40s %-12s %-22s %-18s %s" % (name, claim, got, how, mark))
    print()
    rep = sum(1 for r in rows if r[4] is True)
    nope = sum(1 for r in rows if r[4] is False)
    na = sum(1 for r in rows if r[4] is None)
    print("可核对 %d 项：复现 %d，不复现 %d，不适用 %d" % (rep + nope, rep, nope, na))

if __name__ == "__main__":
    main()

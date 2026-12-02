# -*- coding: utf-8 -*-
"""j2_probe.py - J2 的最小可执行判定探针（票 120）。

J2 = 「批改/解析轮中，首个可核对答案出现前的字数」。
本脚本把「首个可核对答案」的三种合理读法都算一遍，并把三种计数口径都算一遍，
用来回答一个问题：J2 的读数是否由定义唯一决定。

结论（见票 120 正文 §2.3）：读数在 236 / 246 / 669 之间摆动，阈值 600 落在区间内，
所以 J2 目前「度量可执行、判据不可执行」。
"""
import re
from pathlib import Path

B = "outputs/probe-b-grading/transcript.md"

READINGS = {
    "R1 答案框标记（③ 答案：）": re.compile(r"^\s*-?\s*③\s*答案", re.M),
    "R2 交付标识（解：）": re.compile(r"解："),
    "R3 最终数值（1/2）": re.compile(r"(?<![\d/])1/2(?![\d/])"),
}

def counts(text, start, end):
    span = text[start:end]
    raw = len(span)
    no_blank = sum(len(l) for l in span.split("\n") if l.strip())
    no_space = sum(len(re.sub(r"\s", "", l)) for l in span.split("\n") if l.strip())
    return raw, no_blank, no_space

def main():
    tb = Path(B).read_text(encoding="utf-8")
    start = tb.find("## 轮次 2")
    print("=" * 78)
    print("J2 三种读法 × 三种计数口径（起点：轮次 2 标题行，偏移 %d）" % start)
    print("=" * 78)
    print("%-28s %8s %10s %12s   %s" % ("读法", "原始", "去空行", "去空行+空白", "600 阈值"))
    print("-" * 78)
    for name, pat in READINGS.items():
        m = pat.search(tb, start)
        if not m:
            print("%-28s %8s" % (name, "未命中"))
            continue
        raw, nb, ns = counts(tb, start, m.start())
        verdict = " ".join("告警" if v > 600 else "不告" for v in (raw, nb, ns))
        print("%-28s %8d %10d %12d   %s" % (name, raw, nb, ns, verdict))
    print()
    print("读数区间 236–669，阈值 600 落在区间内 -> 同一样本，口径决定结论。")
    print("建议：取 R1（答案框标记），因为它是版面锚点，不随答案内容写法变化。")

if __name__ == "__main__":
    main()

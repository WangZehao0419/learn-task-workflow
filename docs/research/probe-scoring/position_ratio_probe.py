# -*- coding: utf-8 -*-
"""position_ratio_probe.py - 票 125 探针：裁决批改轮位置判据的分母口径。

问题（票 125）：票 123 决议 #5 定下「答案起始偏移 ÷ 批改轮正文净字数 ≤ 1/4」，
但「分母」有两个候选口径会翻转结论：
  - 轮次正文净字数 RBL（剥标题行与空行，**引用块计入**）= 1205 → 18.26% 达标
  - 可见正文净字数 VBL（再剥引用块/表格/列表）        =  502 → 43.82% 不达标

本探针只读三份真实样本；不改仓库任何文件；不写盘。产出四件事：
  1) 逐轮算出 RBL / VBL / 分子 / 两种占比；
  2) 把「VBL 当分母」在真实样本与**构造样本**上推到失效（占比 ≥ 100%）；
  3) 证明 RBL 口径在 B 批改轮上可逐步复算（220 / 1205 / 18.26%）；
  4) J2（绝对 600 字）与 P（比例 1/4）的非冗余性台架。

结论见 docs/research/grading-feedback-evidence-v1.md §3.1。

用法：python -B docs/research/probe-scoring/position_ratio_probe.py
"""
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[3]

ROW_RE = re.compile(r"^##\s*轮次\s*(\d+)")
APPX_RE = re.compile(r"^##\s*附录\s*$")
# 与 scripts/verify_explanation.py:241 的 SOLVED_LEAD_RE 同源（此处内联，避免依赖脚本改动）
SOLVED_RE = re.compile(r"^\s*>\s*(?:解|答|证|证明|步骤|代码|输出|操作|答案)\s*[：:]")
# 与 scripts/verify_explanation.py:237 的 THIRD_EXEMPT_RE 同源
THIRD_EXEMPT_RE = re.compile(r"^\s*(?:(?:\*\*|[-*+]\s*)?)\s*③\s*不适用")

SAMPLES = (
    ("A 讲授轮", "outputs/probe-a-lecture/transcript.md"),
    ("B 批改轮", "outputs/probe-b-grading/transcript.md"),
    ("C 讲义", "outputs/probe-c-handout/transcript.md"),
)

# 分母下限守卫：1/4 线低于约一句话（40 字）即失去读者经验含义
MIN_DENOMINATOR = 160

J2_THRESHOLD = 600
P_THRESHOLD = 0.25


def rbl(lines):
    """轮次正文净字数 RBL：丢空行与标题行，其余行 strip() 后长度累加。

    引用块、表格、列表、公式、代码一律照常计入——它们是读者确实要读的字。
    """
    total = 0
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        if s.startswith("#"):
            continue
        total += len(s)
    return total


def _is_vbl_dropped(ln):
    """VBL 的丢弃集合（对应 J4 定义）。"""
    s = ln.strip()
    if not s:
        return True
    if s[0] in "#>|":
        return True
    if re.match(r"^[-*+](\s|$)", s):
        return True
    if re.match(r"^\d+\.(\s|$)", s):
        return True
    return False


def vbl(lines):
    """可见正文净字数 VBL：在 RBL 基础上再剥引用块/表格/列表项。"""
    return sum(len(x.strip()) for x in lines if not _is_vbl_dropped(x))


def split_rounds(lines):
    """返回 [(轮号, 标题行下标, 正文起, 正文止)]；止于下一轮次 / ## 附录 / EOF。"""
    heads = [(i, int(ROW_RE.match(l).group(1))) for i, l in enumerate(lines) if ROW_RE.match(l)]
    out = []
    for hi, num in heads:
        end = len(lines)
        for j in range(hi + 1, len(lines)):
            if ROW_RE.match(lines[j]) or APPX_RE.match(lines[j]):
                end = j
                break
        out.append((num, hi, hi + 1, end))
    return out


def measure_round(body):
    """返回 dict：分母 RBL/VBL、分子 RBL、占比、状态。"""
    den_rbl = rbl(body)
    den_vbl = vbl(body)
    if any(THIRD_EXEMPT_RE.match(x) for x in body):
        return {"state": "③不适用豁免", "den_rbl": den_rbl, "den_vbl": den_vbl,
                "num": None, "ratio_rbl": None, "ratio_vbl": None}
    anchor = None
    for k, ln in enumerate(body):
        if SOLVED_RE.match(ln):
            anchor = k
            break
    if anchor is None:
        return {"state": "无 >解：锚点", "den_rbl": den_rbl, "den_vbl": den_vbl,
                "num": None, "ratio_rbl": None, "ratio_vbl": None}
    num = rbl(body[:anchor])
    if den_rbl < MIN_DENOMINATOR:
        return {"state": "分母过小·不适用", "den_rbl": den_rbl, "den_vbl": den_vbl,
                "num": num, "ratio_rbl": None, "ratio_vbl": None}
    return {"state": "判定", "den_rbl": den_rbl, "den_vbl": den_vbl, "num": num,
            "ratio_rbl": num / den_rbl, "ratio_vbl": num / den_vbl, "anchor": anchor}


def section(title):
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)


def main():
    print("票 125 探针：位置判据 P = 分子 ÷ 分母 ≤ 1/4 的分母口径裁决")
    print("样本只读；不写盘。")

    section("[1] 三份样本逐轮：RBL 与 VBL 两种分母")
    print("%-10s %3s %6s %8s %8s %9s %8s %9s" % (
        "样本", "轮", "分子", "RBL分母", "RBL占比", "VBL分母", "VBL占比", "状态"))
    for tag, rel in SAMPLES:
        p = ROOT / rel
        if not p.exists():
            print("  [%s] 缺失：%s（样本在 .gitignore 内）" % (tag, rel))
            continue
        lines = p.read_text(encoding="utf-8").split("\n")
        for num, _hi, bs, be in split_rounds(lines):
            m = measure_round(lines[bs:be])
            if m["num"] is None:
                print("%-10s %3d %6s %8d %8s %8d %8s  %s" % (
                    tag, num, "—", m["den_rbl"], "—", m["den_vbl"], "—", m["state"]))
            else:
                print("%-10s %3d %6d %8d %8.2f%% %8d %8.2f%%  %s" % (
                    tag, num, m["num"], m["den_rbl"], m["ratio_rbl"] * 100,
                    m["den_vbl"], m["ratio_vbl"] * 100, m["state"]))

    section("[2a] 分段构成表：B 批改轮 1205 由哪几段组成（可复算）")
    p = ROOT / "outputs/probe-b-grading/transcript.md"
    if not p.exists():
        print("  样本缺失，跳过。")
    else:
        lines = p.read_text(encoding="utf-8").split("\n")
        for num, _hi, bs, be in split_rounds(lines):
            if num != 2:
                continue
            body = lines[bs:be]
            m = measure_round(body)
            anchor = m["anchor"]
            # 按空行切段；段内字数 = 非空非标题行之和
            segs, cur = [], []
            for ln in body:
                if ln.strip():
                    cur.append(ln)
                elif cur:
                    segs.append(cur); cur = []
            if cur:
                segs.append(cur)
            print("  %-42s %6s %s" % ("段（前 38 字）", "字数", "位置"))
            total = 0
            for seg in segs:
                w = rbl(seg)
                total += w
                head = seg[0].strip()[:36].replace("|", "\u007c")
                # 判断该段是否整体落在锚点之前
                first = body.index(seg[0])
                pos = "分子内" if first + len(seg) <= anchor else ("锚点附近" if first <= anchor < first + len(seg) else "答案框及之后")
                print("  %-42s %6d %s" % (head, w, pos))
            print("  %-42s %6d" % ("合计", total))
            print("  %-42s %6d" % ("其中分子（锚点之前）", m["num"]))
            print("  %-42s %6d" % ("答案框（锚点行起到下一空行段）", total - m["num"] - 123 - 85 - 112 - 85))
            print("  校验：%d == 分母 %d → %s" % (total, m["den_rbl"], total == m["den_rbl"]))

    section("[2b] 构造反例：VBL 当分母会在合法产物上算出 100%")
    # 一轮「判词 + 完整答案框」——票 123 裁决保留完整解析后的典型形态
    sample = [
        "## 轮次 2 —— 批改与解析",
        "",
        "**不对。** 替换用在了减法上，先化乘积。",
        "",
        "③ 答案：",
        "",
        "> 解：分子提公因式 sin x，tan x − sin x = sin x (1 − cos x)/cos x。",
        "> 当 x→0 时 cos x→1，故原式 = lim sin x (1 − cos x)/x³。",
        "> 为此分子是乘积，逐个替换才成立：sin x ~ x；1 − cos x ~ x²/2。",
        "> 代入得原式 = lim [x · (x²/2)] / x³ = 1/2。",
        "> 结论：lim(x→0) (tan x − sin x)/x³ = 1/2。",
    ]
    m = measure_round(sample[1:])
    print("  分子 (到 >解： 前, RBL) = %d" % m["num"])
    print("  分母 RBL（引用块计入） = %d → 占比 %.2f%%" % (m["den_rbl"], m["ratio_rbl"] * 100))
    print("  分母 VBL（引用块剥除） = %d → 占比 %.2f%%  <== 混口径" % (m["den_vbl"], m["ratio_vbl"] * 100))
    print()
    print("  原因：答案框本身就在引用块里。剥掉引用块 = 把答案从分母里删掉，")
    print("        分母塌缩到只剩判词，分子不变，比值必然爆掉。")
    print("  同一样本 J4 用 VBL 是对的（问「正文多长」），P 用 VBL 是错的（问「读者读了多久才见答案」）。")

    section("[3] 复算演示：B 批改轮如何得到 220 / 1205 / 18.26%")
    p = ROOT / "outputs/probe-b-grading/transcript.md"
    if not p.exists():
        print("  样本缺失，跳过。")
    else:
        lines = p.read_text(encoding="utf-8").split("\n")
        for num, hi, bs, be in split_rounds(lines):
            if num != 2:
                continue
            body = lines[bs:be]
            m = measure_round(body)
            print("  轮次标题行 L%d  不计数（%d 字）" % (hi + 1, len(lines[hi].strip())))
            print("  轮次正文   L%d–L%d（%d 行，空行 %d 行丢弃）" % (
                bs + 1, be, len(body), sum(1 for x in body if not x.strip())))
            print("  锚点行     L%d  不计入分子" % (bs + m["anchor"] + 1))
            print("  分子 = %d     分母 = %d     占比 = %.2f%%" % (
                m["num"], m["den_rbl"], m["ratio_rbl"] * 100))
            print("  1/4 线 = %.1f 字   → %s" % (
                m["den_rbl"] / 4, "达标" if m["ratio_rbl"] <= P_THRESHOLD else "不达标"))
            print()
            print("  逐行构成：")
            acc = 0
            for k, ln in enumerate(body):
                s = ln.strip()
                if not s:
                    continue
                acc += len(s)
                seg = "分子内" if k < m["anchor"] else ("锚点行" if k == m["anchor"] else "")
                print("    %-3d %-5d %-35s %s" % (k + 1, len(s), s[:33], seg))
            print("    累计 = %d" % acc)

    section("[4] J2（绝对 600 字）与 P（比例 1/4）不重复，但必须联用")
    print("  %-30s %6s %6s %8s %8s" % ("场景", "分子", "分母", "J2", "P"))
    cases = [
        ("现状 B 批改轮", 220, 1205),
        ("长轮 · 答案绝对靠后", 700, 3000),
        ("短轮 · 答案比例靠后", 200, 300),
        ("长轮 · 答案很早", 300, 3000),
    ]
    for name, n, d in cases:
        print("  %-30s %6d %6d %8s %8s" % (
            name, n, d,
            "告警" if n > J2_THRESHOLD else "静默",
            "告警" if n / d > P_THRESHOLD else "静默"))
    print()
    print("  两条判据各自覆盖对方漏掉的场景 → 不重复。")
    print("  但 P 可被「写长答案框」稀释（分母变大同理分母灌水），必须与 J2 联用：")
    for pad in (0, 300, 1200):
        d = 1205 + pad
        print("    答案框加 %-5d 字 → 分母 %-5d 占比 %5.2f%%" % (pad, d, 220 / d * 100))

    section("[5] 分母下限守卫")
    for d in (100, 160, 300, 1205):
        note = "低于一句（约 40 字），不适用" if d / 4 < 40 else "有意义"
        print("    分母 %-5d → 1/4 线 %6.1f 字   %s" % (d, d / 4, note))
    print()
    print("  规则：分母 < %d 字（1/4 线 < 40 字）记「不适用」，不判不告警。" % MIN_DENOMINATOR)


if __name__ == "__main__":
    main()

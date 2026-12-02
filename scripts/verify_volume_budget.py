#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""册首导读句机检（只读、零网络、幂等、stdlib-only）。

    E-VOLUME-NO-INTRO   加载路由目标册的第 3 行不是「> …时读本册。」导读句

**2026-12-02：删除 E-VOLUME-OVERSIZE 单册字节上限判据**（维护者指令）。理由不是
「上限不合理」，而是它与本仓的维护方式冲突：每加一条条款都要先腾空间，任何一次增改
都会先撞闸，结果是被逼在「删规则」与「不修」之间选，而删规则比越过 35,000 更伤。
字节上限作为纪律已删除；它原本要防的东西仍然真实存在，只是不再由闸口拦停。

**已知代价（照实写）**：宿主单次读取有上限，一册超过它会被静默截断——读者以为读完了
整册，实际只读到一半，缺的那一半不会报错。原上限 35,000 B 取的是宿主上限的一半。
现在没有闸口守着这条线。需要时用一条命令自查：

    python -B scripts/verify_volume_budget.py --sizes

它打印 references/ 下每册字节数并按大小排序，不判红、不影响退出码。

为什么导读句仍要机检：加载路由表按「动作 → 一册」组织，而「这一册什么时候该读」写在
册顶第 3 行（第 1 行标题、第 2 行空行）。导读句缺失时，路由表把读者送到册前，读者
却不知道这一册管不管他现在要做的事——只能整册通读，或干脆不读。这是静默的失准，
且它不随册体大小改变，与已删除的字节上限无关。

范围口径：导读句只对加载路由表里出现的目标生效。学科群切片（subjects-*.md）与
学科包（disciplines/*.md）由 references/subjects-index.md「学科层扇出表」按需扇出，
扇出表本身已带「何时读」一栏（票 95 的 verify_subject_fanout.py 已咬住）。重复要求
册顶导读句只会把同一条信息在两处各写一次，反而更难判断谁对。

用法：
    python -B scripts/verify_volume_budget.py            # 检查导读句
    python -B scripts/verify_volume_budget.py --selftest # 自测 + 真实树
    python -B scripts/verify_volume_budget.py --sizes    # 打印各册字节数（不判红）
退出码：0 全合规；1 路由目标缺导读句；2 未测（根不可用）；3 用法错误。
"""
from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rule_contract import skill_root  # noqa: E402
import ltw_exit  # noqa: E402  三态退出码唯一定义处（票 106）

BT = chr(96)
REFS = "references"
INTRO_SUFFIX = "时读本册"
ROUTE_HEAD = "## 加载路由"
ROUTE_NEXT = "## 调度协议"
ROUTE_PTR_RE = re.compile(BT + r"(references/[^" + BT + r"]+?\.md)" + BT)


def all_volumes(root: Path):
    """references/ 下全部 .md（含 disciplines），用于 --sizes 自查。"""
    base = root / REFS
    if not base.is_dir():
        return []
    out = sorted(p for p in base.rglob("*.md") if p.is_file())
    return [p.relative_to(root) for p in out]


def route_targets(root: Path):
    """加载路由表里出现的 references 目标集合。表缺失返回 None。"""
    path = root / "SKILL.md"
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    i = text.find(ROUTE_HEAD)
    if i < 0:
        return None
    j = text.find(ROUTE_NEXT, i + len(ROUTE_HEAD))
    sec = text[i:j] if j > 0 else text[i:]
    return set(ROUTE_PTR_RE.findall(sec))


def intro_ok(text: str) -> bool:
    """第 3 行必须是非空 blockquote，且含「时读本册」条件句。

    允许句末标点（。）；不接受「读本册」「本册」这类缺「时」的写法——缺了「时」，
    读者拿到的是「读这一册」，不是「什么时候读这一册」，条件语义丢失。
    """
    lines = text.splitlines()
    if len(lines) < 3:
        return False
    third = lines[2].strip()
    if not third.startswith(">"):
        return False
    body = third.lstrip("> ").strip()
    if not body:
        return False
    # 导读句后面允许再接一句补充说明（现有册有三种写法：以「时读本册。」收尾、
    # 以「时读本册」不收尾、以及「时读本册；<补充说明>」）。判据是「含『时读本册』」
    # 这个条件句式，不是「整行必须止于此」——后者会把合法写法判红。
    return INTRO_SUFFIX in body


def check(root: Path):
    """返回 (no_intro, n_volumes, n_route)。字节上限已删除，不再返回 oversize。"""
    no_intro = []
    vols = all_volumes(root)

    targets = route_targets(root)
    if targets is None:
        no_intro.append(("SKILL.md", "找不到「%s」表——路由表缺失，导读句无从判定" % ROUTE_HEAD))
        return no_intro, len(vols), 0

    for rel in sorted(targets):
        path = root / rel
        if not path.is_file():
            no_intro.append((rel, "路由表指向的文件不存在"))
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            no_intro.append((rel, "不可读：%s" % exc))
            continue
        if not intro_ok(text):
            lines = text.splitlines()
            third = lines[2] if len(lines) >= 3 else "（无第 3 行）"
            no_intro.append((rel, "第 3 行不是导读句：%r" % third.strip()[:60]))
    return no_intro, len(vols), len(targets)


def volume_sizes(root: Path):
    """按字节降序返回 [(rel, bytes)]，供 --sizes 自查。读不到的文件跳过。"""
    rows = []
    for rel in all_volumes(root):
        try:
            rows.append((str(rel), len((root / rel).read_bytes())))
        except OSError:
            continue
    rows.sort(key=lambda x: -x[1])
    return rows


def _selftest() -> int:
    """内置用例：正例 + 缺导读句 + 导读句写错 + 无字节上限这一条。"""
    failures = []
    route = ("## 加载路由\n\n| 做什么 | 读 |\n|---|---|\n| 做甲事 | "
             + BT + "references/a.md" + BT + " |\n\n## 调度协议\n")

    def case(name, files, expect_ok):
        data = {"SKILL.md": route}
        data.update(files)
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for rel, body in data.items():
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(body.encode("utf-8"))
            nointro, _n, _r = check(root)
            ok = not nointro
            if ok != expect_ok:
                failures.append("%s：期望 ok=%s，实得 ok=%s（nointro=%s）"
                                % (name, expect_ok, ok, nointro))

    good = "# 册名\n\n> 要做某事时读本册。\n\n正文\n"
    case("路由目标有导读句", {"references/a.md": good}, True)
    case("路由目标缺导读句", {"references/a.md": "# 册名\n\n正文直接开始\n"}, False)
    case("第 3 行非 blockquote", {"references/a.md": "# 册名\n\n要做某事时读本册。\n"}, False)
    case("导读句缺「时」", {"references/a.md": "# 册名\n\n> 要做事就读本册。\n"}, False)
    case("空 blockquote", {"references/a.md": "# 册名\n\n>\n正文\n"}, False)
    case("路由目标指向不存在的文件", {}, False)
    case("非路由册不要求导读句",
         {"references/other.md": "# 别的册\n\n\n正文\n", "references/a.md": good}, True)
    # 字节上限已删除的回归证明：一册远超旧 35,000 也不再判红。
    case("超大册不再拦停（旧 E-VOLUME-OVERSIZE 已删）",
         {"references/a.md": good + "x" * 40000}, True)

    for f in failures:
        print("FAIL " + f)
    print("%s 册首导读句：%d 个用例" % ("PASS" if not failures else "FAIL", 8))
    return 0 if not failures else 1


def main(argv=None) -> int:
    ap = ltw_exit.UsageParser(description="册首导读句机检（字节上限已于 2026-12-02 删除）")
    ap.add_argument("--selftest", action="store_true", help="跑内置用例再检查真实树")
    ap.add_argument("--root", default=None, help="技能根（默认脚本所在仓库）")
    ap.add_argument("--sizes", action="store_true",
                    help="打印各册字节数（降序，不判红、不影响退出码）")
    args = ap.parse_args(argv)

    if args.selftest:
        rc = _selftest()
        if rc:
            return rc

    root = Path(args.root) if args.root else skill_root()
    rc_root = ltw_exit.require_root(root)
    if rc_root is not None:
        return rc_root

    if args.sizes:
        for rel, n in volume_sizes(root):
            print("%7d B  %s" % (n, rel))
        return ltw_exit.EXIT_OK

    nointro, total, nroute = check(root)
    rc = ltw_exit.EXIT_OK
    for rel, why in nointro:
        print("FAIL [E-VOLUME-NO-INTRO] %s :: %s" % (rel, why))
        rc = ltw_exit.EXIT_VIOLATION
    if rc == ltw_exit.EXIT_OK:
        print("PASS 册首导读句：加载路由 %d 个目标齐备（%d 册；字节上限已删除，不判）"
              % (nroute, total))
    return rc


if __name__ == "__main__":
    sys.exit(main())

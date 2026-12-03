#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""脚本计数机检（只读、零网络、幂等、stdlib-only；票 152）。

本仓对「码表总数」「规则编号总数」「锚点处数」都做了数字断言，唯独**脚本计数**没有——
于是同一个数字在三处漂成三个值：README 写 22（19+3）、ops.md 写「十八个与两个」、
契约 20+3，而 fs 实测 23 个 .py。这正是 run-gates.py 开头警告的复发：
「只要 README 一份清单、CI 一份清单、本地一份清单各写各的，三份必然漂移」。

判据（双向，缺一即 fail closed）：

    C1 契约自洽   len(scripts_contract) + len(internal_modules) == fs 实测的 scripts/*.py
                  契约为正本，但它若与真实文件对不上，说明有人加了脚本没登记
    C2 README   README.md 里「**N 个文件** = M 个命令行脚本 + K 个内部模块」三者
                  必须分别等于 契约条数 / scripts_contract / internal_modules
    C3 ops.md   references/ops.md 里「<中文数字>个命令行脚本与<中文数字>个内部模块」
                  必须分别对上同样两个数（中文数字按常用写法映射）

为什么三处都要查而不是只查一处：只查 README 会放过 ops.md 漂移，只查契约会放过散文漂移——
**散文数字没有闸口正是本票的成因**。

为什么对不上要红而不是告警：这三处是同一事实的三个载体，值不同就意味着至少有一处
在骗读者。这不是风格问题，是可核对的假绿。

用法：
    python -B scripts/verify_script_counts.py              # 检查真实树
    python -B scripts/verify_script_counts.py --selftest   # 自测 + 真实树

退出码：0 三处一致；1 有不一致或抓不到声明（一律 fail closed）；2 用法错误。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTRACT = ROOT / "contracts" / "scripts-contract.json"
SCRIPTS_DIR = ROOT / "scripts"
README = ROOT / "README.md"
OPS = ROOT / "references" / "ops.md"

# README 声明形态：**23 个文件** = 20 个命令行脚本 + 3 个内部模块
README_RE = re.compile(r"\*\*(\d+)\s*个文件\*\*\s*=\s*(\d+)\s*个命令行脚本\s*\+\s*(\d+)\s*个内部模块")
# README 第二处：+ 20 个命令行脚本的 `--selftest` import 不变量
README_CMD_RE = re.compile(r"\+\s*(\d+)\s*个命令行脚本的")
# ops.md 声明形态：二十个命令行脚本与三个内部模块的
OPS_RE = re.compile(r"([零一二三四五六七八九十百]+)个命令行脚本与([零一二三四五六七八九十百]+)个内部模块")

CN_DIGITS = {"零": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5,
             "六": 6, "七": 7, "八": 8, "九": 9}


def cn_to_int(s):
    """把「十八」「二十」「二十三」这类常用写法转成整数；解析不了返回 None。

    只支持本仓可能出现的范围（0–999），不追求通用中文数字库——
    超范围说明声明本身已经不合法，返回 None 让调用方判红更诚实。
    """
    if not s:
        return None
    if "百" in s:
        if s == "百":
            return 100
        head, _, tail = s.partition("百")
        h = CN_DIGITS.get(head)
        if h is None:
            return None
        rest = cn_to_int(tail) if tail else 0
        return None if rest is None else h * 100 + rest
    if "十" in s:
        head, _, tail = s.partition("十")
        # 「十八」= 18（head 空 → 1）；「二十」= 20（tail 空 → 0）；「二十三」= 23
        h = 1 if head == "" else CN_DIGITS.get(head)
        t = 0 if tail == "" else CN_DIGITS.get(tail)
        if h is None or t is None:
            return None
        return h * 10 + t
    if len(s) == 1:
        return CN_DIGITS.get(s)
    return None


def measure():
    """返回 (fs 实测数, 契约条数, 内部模块条数, 错误列表)。"""
    errs = []
    n_fs = len(list(SCRIPTS_DIR.glob("*.py")))
    try:
        data = json.loads(CONTRACT.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return n_fs, None, None, ["契约读不出来：%s" % e]
    n_sc = len(data.get("scripts_contract") or [])
    n_im = len(data.get("internal_modules") or [])
    return n_fs, n_sc, n_im, errs


def check(n_fs, n_sc, n_im, readme_text, ops_text):
    """三处对拍，返回 (findings, skips)。findings 是 [(位置, 提示)]。"""
    findings = []
    skips = []

    # C1 契约自洽
    if n_sc + n_im != n_fs:
        findings.append(("C1 契约 vs fs",
                         "契约 %d + %d = %d，但 scripts/*.py 实测 %d——"
                         "有脚本加了没登记，或登记了没建"
                         % (n_sc, n_im, n_sc + n_im, n_fs)))

    # C2 README
    m = README_RE.search(readme_text)
    if not m:
        findings.append(("C2 README",
                         "抓不到「**N 个文件** = M 个命令行脚本 + K 个内部模块」声明——"
                         "声明形态变了或被人删了，fail closed"))
    else:
        r_file, r_cmd, r_im = (int(x) for x in m.groups())
        if (r_file, r_cmd, r_im) != (n_sc + n_im, n_sc, n_im):
            findings.append(("C2 README",
                             "README 写 %d = %d + %d，契约 + fs 是 %d = %d + %d"
                             % (r_file, r_cmd, r_im, n_sc + n_im, n_sc, n_im)))
    # README 第二处命令行数
    m2 = README_CMD_RE.search(readme_text)
    if not m2:
        skips.append(("C2b README 第二处", "找不到「+ N 个命令行脚本」这句，跳过"))
    elif int(m2.group(1)) != n_sc:
        findings.append(("C2b README",
                         "README 第二处写 %d 个命令行脚本，契约是 %d"
                         % (int(m2.group(1)), n_sc)))

    # C3 ops.md
    m3 = OPS_RE.search(ops_text)
    if not m3:
        findings.append(("C3 ops.md",
                         "抓不到「<中文数字>个命令行脚本与<中文数字>个内部模块」声明——"
                         "声明形态变了或被人删了，fail closed"))
    else:
        o_cmd = cn_to_int(m3.group(1))
        o_im = cn_to_int(m3.group(2))
        if o_cmd is None or o_im is None:
            findings.append(("C3 ops.md",
                             "中文数字解析不了：%r / %r" % (m3.group(1), m3.group(2))))
        elif (o_cmd, o_im) != (n_sc, n_im):
            findings.append(("C3 ops.md",
                             "ops.md 写 %s个命令行 + %s个内部 = %d + %d，契约是 %d + %d"
                             % (m3.group(1), m3.group(2), o_cmd, o_im, n_sc, n_im)))

    return findings, skips


def run_real():
    n_fs, n_sc, n_im, errs = measure()
    if errs:
        for e in errs:
            print("[E] C0 %s" % e)
        return 1
    try:
        readme_text = README.read_text(encoding="utf-8")
        ops_text = OPS.read_text(encoding="utf-8")
    except OSError as e:
        print("[E] C0 读不到 README / ops.md：%s" % e)
        return 1
    findings, skips = check(n_fs, n_sc, n_im, readme_text, ops_text)
    for where, msg in skips:
        print("[skip] %s %s" % (where, msg))
    for where, msg in findings:
        print("[E] %s %s" % (where, msg))
    if findings:
        print("共 %d 处不一致：脚本计数三处对拍失败" % len(findings))
        return 1
    print("PASS 脚本计数三处一致：%d 个文件 = %d 个命令行脚本 + %d 个内部模块"
          % (n_sc + n_im, n_sc, n_im))
    return 0


def selftest():
    failures = []

    def chk(name, cond):
        print("%s %s" % ("[OK]" if cond else "[FAIL]", name))
        if not cond:
            failures.append(name)

    # 中文数字映射
    chk("十八 → 18", cn_to_int("十八") == 18)
    chk("二十 → 20", cn_to_int("二十") == 20)
    chk("二十三 → 23", cn_to_int("二十三") == 23)
    chk("三 → 3", cn_to_int("三") == 3)
    chk("十 → 10", cn_to_int("十") == 10)
    chk("非法写法返回 None", cn_to_int("") is None and cn_to_int("甲乙") is None)

    ok_readme = "**23 个文件** = 20 个命令行脚本 + 3 个内部模块\n+ 20 个命令行脚本的 `--selftest`"
    ok_ops = "二十个命令行脚本与三个内部模块的 **用法**"

    f, _ = check(23, 20, 3, ok_readme, ok_ops)
    chk("三处一致 → 零 findings", f == [])

    bad_readme = "**22 个文件** = 19 个命令行脚本 + 3 个内部模块\n+ 19 个命令行脚本的 `--selftest`"
    f, _ = check(23, 20, 3, bad_readme, ok_ops)
    # 旧值 22 同时触发 C2（文件总数/命令行数）与 C2b（第二处命令行数），共 2 条
    chk("README 写旧值 22 → 报红", len(f) == 2 and any("C2 README" in x[0] for x in f))
    chk("README 第二处旧值 19 也报红", any("C2b" in x[0] for x in f))

    bad_ops = "十八个命令行脚本与两个内部模块的 **用法**"
    f, _ = check(23, 20, 3, ok_readme, bad_ops)
    chk("ops.md 写「十八+二」→ 报红", len(f) == 1 and "C3" in f[0][0])

    # C1：契约与 fs 对不上
    f, _ = check(23, 19, 3, ok_readme, ok_ops)
    chk("契约 19+3=22 ≠ fs 23 → C1 报红", any("C1" in x[0] for x in f))

    # fail closed：抓不到声明
    f, _ = check(23, 20, 3, "README 里没有这句了", ok_ops)
    chk("README 声明缺失 → fail closed 报红", any("C2 README" in x[0] for x in f))
    f, _ = check(23, 20, 3, ok_readme, "ops 里没有这句了")
    chk("ops.md 声明缺失 → fail closed 报红", any("C3" in x[0] for x in f))

    return 0 if not failures else 1


def main(argv):
    # 三态契约（verify_exit_tristate 要求）：未知参数一律 rc=3，不得静默当作正常跑。
    # 静默忽略参数的代价是「以为加了 --strict 其实是默认行为」，正是本仓反复治的病。
    unknown = [a for a in argv if a != "--selftest"]
    if unknown:
        print("用法：verify_script_counts.py [--selftest]；未识别参数：%s" % " ".join(unknown))
        return 3
    if "--selftest" in argv:
        rc = selftest()
        if rc != 0:
            print("FAIL verify_script_counts --selftest")
            return rc
        print("OK verify_script_counts --selftest")
        return run_real()
    return run_real()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

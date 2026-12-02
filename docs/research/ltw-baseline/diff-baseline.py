#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""逐文件差异比对器：把当前工作树与冻结基线（票 #20）逐文件对账。

用途
----
三批 cutover 每一批前后都要证明「教学语义零改动、无计划外变更」。本工具是
该证明的可执行载体，不写进 scripts/（那会触发脚本三重登记与升版），只作
维护侧过程资产使用。

基线来源
--------
baseline-manifest.tsv —— 由 `git ls-tree -r -z --long baseline/v9.19.2-pre-redo`
逐 blob 取 sha256 生成，164 行，覆盖 9.19.2 全部入库文件。

用法
----
    python docs/research/ltw-baseline/diff-baseline.py                # 全量报告
    python docs/research/ltw-baseline/diff-baseline.py --cluster      # 按强耦合簇分组
    python docs/research/ltw-baseline/diff-baseline.py --semantic     # 只看教学语义面
    python docs/research/ltw-baseline/diff-baseline.py --strict       # 有计划外变更则 exit 1
    python docs/research/ltw-baseline/diff-baseline.py --json         # 机器可读

退出码
------
0 = 报告完成（--strict 下无计划外变更）
1 = --strict 下存在计划外变更
2 = 基线清单缺失或损坏

口径
----
- 「教学语义面」= references/**.md + SKILL.md + contracts/rules.json。
  这一面的任何改动都必须在票里显式说明理由，否则视为语义漂移嫌疑。
- 「结构面」= scripts/ + evals/ + 其余根文件。改动需与本批票面一致。
- 排除：.git/ __pycache__/ outputs/ docs/research/ .audit-tmp*/ .idea/ 等本地目录。

行尾归一（重要，实测陷阱）
--------------------------
本仓库没有 .gitattributes、也没有 core.autocrlf；但 Windows 工作树里 142 个文件是
CRLF，而 git blob 是 LF。git 的 stat 缓存按 size 命中，把这种差异**伪装成干净**
（`git status` 空、`git diff` 空），一旦 touch 就冒出 36 行假增删。

因此本工具在计算哈希前统一做 CRLF→LF 归一，否则会把 142 个「内容其实相同、
只是行尾不同」的文件误报成修改。若某批真的要改行尾，--report-eol 会把这类文件
单独列出，避免与真实内容改动混在一起。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from collections import defaultdict

BASELINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "baseline-manifest.tsv")

# 强耦合簇定义（来自 coupling-analysis.md 的实测互指矩阵，非票面照抄）
CLUSTERS = {
    "A-工作流/判分/讲授/数据/运维": {"workflow", "assessment", "teaching", "data", "ops"},
    "B-讲义流水线/版面排印": {"handout", "layout"},
    "C-学科群/variant": {"subjects", "disciplines"},
    "D-路由": {"routing"},
}

SEMANTIC_PREFIXES = ("references/",)
SEMANTIC_EXACT = {"SKILL.md", "contracts/rules.json"}

EXCLUDE_DIRS = {
    ".git", "__pycache__", "outputs", ".idea", ".trae", ".workbuddy", ".codex",
    ".zcode", ".screenshots", "review_inputs",
}
EXCLUDE_PREFIXES = (".audit-tmp",)
# docs/ 下只有 docs/agents/ 入库（协作约定）；其余是本地留存的过程文档
EXCLUDE_PATH_PREFIXES = ("docs/research/", "docs/specs/")
EXCLUDE_PATH_RE = ("docs/audit-", "docs/design-", "docs/resolution-")


def domain_of(path: str) -> str:
    parts = path.split("/")
    if path.startswith("references/") and len(parts) > 2:
        return parts[1]
    return "(non-reference)"


def cluster_of(path: str) -> str:
    d = domain_of(path)
    for name, doms in CLUSTERS.items():
        if d in doms:
            return name
    return "(outside-clusters)"


def is_semantic(path: str) -> bool:
    return path in SEMANTIC_EXACT or path.startswith(SEMANTIC_PREFIXES)


def load_baseline() -> dict[str, dict]:
    if not os.path.isfile(BASELINE):
        print(f"E-BASELINE-MISSING: {BASELINE}", file=sys.stderr)
        sys.exit(2)
    rows: dict[str, dict] = {}
    with open(BASELINE, encoding="utf-8") as f:
        header = f.readline().rstrip("\n").split("\t")
        if header[:4] != ["path", "bytes", "lines", "sha256"]:
            print(f"E-BASELINE-INVALID: unexpected header {header}", file=sys.stderr)
            sys.exit(2)
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            parts = line.split("\t")
            if len(parts) < 4:
                print(f"E-BASELINE-INVALID: short row {line!r}", file=sys.stderr)
                sys.exit(2)
            path, nbytes, nlines, sha = parts[0], int(parts[1]), int(parts[2]), parts[3]
            rows[path] = {"bytes": nbytes, "lines": nlines, "sha256": sha}
    if not rows:
        print("E-BASELINE-INVALID: empty manifest", file=sys.stderr)
        sys.exit(2)
    return rows


def normalize_eol(blob: bytes) -> bytes:
    """CRLF → LF 归一。基线 blob 一律是 LF，工作树在 Windows 上多为 CRLF。"""
    return blob.replace(b"\r\n", b"\n")


def content_hash(blob: bytes) -> str:
    return hashlib.sha256(normalize_eol(blob)).hexdigest()


def walk(root: str) -> tuple[dict[str, dict], list[str]]:
    """返回 (path -> 元数据, 纯行尾差异文件列表)。"""
    out: dict[str, dict] = {}
    eol_only: list[str] = []
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = os.path.relpath(dirpath, root).replace("\\", "/")
        if rel_dir == ".":
            rel_dir = ""
        dirnames[:] = [
            d for d in dirnames
            if d not in EXCLUDE_DIRS and not d.startswith(EXCLUDE_PREFIXES)
        ]
        for fn in filenames:
            rel = f"{rel_dir}/{fn}" if rel_dir else fn
            if any(rel.startswith(p) for p in EXCLUDE_PREFIXES):
                continue
            if any(rel.startswith(p) for p in EXCLUDE_PATH_PREFIXES):
                continue
            if any(rel.startswith(p) for p in EXCLUDE_PATH_RE):
                continue
            if rel.endswith((".pyc", ".pyo")):
                continue
            full = os.path.join(dirpath, fn)
            try:
                with open(full, "rb") as f:
                    blob = f.read()
            except OSError as e:
                print(f"W-READ-FAIL {rel}: {e}", file=sys.stderr)
                continue
            norm = normalize_eol(blob)
            if blob != norm:
                eol_only.append(rel)
            out[rel] = {
                "bytes": len(norm),
                "lines": norm.count(b"\n"),
                "sha256": hashlib.sha256(norm).hexdigest(),
                "raw_sha256": hashlib.sha256(blob).hexdigest(),
            }
    return out, eol_only


def compare(root: str) -> dict:
    base = load_baseline()
    cur, eol_only = walk(root)

    added = sorted(set(cur) - set(base))
    removed = sorted(set(base) - set(cur))
    modified = sorted(
        p for p in (set(cur) & set(base)) if cur[p]["sha256"] != base[p]["sha256"]
    )
    unchanged = sorted(
        p for p in (set(cur) & set(base)) if cur[p]["sha256"] == base[p]["sha256"]
    )

    detail = []
    for p in modified:
        detail.append({
            "path": p,
            "cluster": cluster_of(p),
            "semantic": is_semantic(p),
            "bytes_delta": cur[p]["bytes"] - base[p]["bytes"],
            "lines_delta": cur[p]["lines"] - base[p]["lines"],
        })

    return {
        "baseline_files": len(base),
        "current_files": len(cur),
        "added": added,
        "removed": removed,
        "modified": modified,
        "unchanged_count": len(unchanged),
        "modified_detail": detail,
        "semantic_touched": sorted(p for p in added + removed + modified if is_semantic(p)),
        "structural_touched": sorted(p for p in added + removed + modified if not is_semantic(p)),
        "eol_only_count": len(eol_only),
        "eol_only": sorted(eol_only),
    }


def print_report(rep: dict, group_by_cluster: bool, semantic_only: bool,
                 args_report_eol: bool = False) -> None:
    print("=" * 78)
    print("逐文件差异比对（对照 baseline/v9.19.2-pre-redo）")
    print("=" * 78)
    print(f"基线文件数 : {rep['baseline_files']}")
    print(f"当前文件数 : {rep['current_files']}")
    print(f"未变       : {rep['unchanged_count']}")
    print(f"新增 {len(rep['added'])} / 删除 {len(rep['removed'])} / 修改 {len(rep['modified'])}")
    print(f"纯行尾差异（CRLF↔LF，内容相同）: {rep['eol_only_count']}  ← 不计入修改")
    print()

    if semantic_only:
        print("--- 教学语义面（references/**.md + SKILL.md + contracts/rules.json）---")
        if rep["semantic_touched"]:
            for p in rep["semantic_touched"]:
                print(f"  ! {p}")
            print(f"  → 共 {len(rep['semantic_touched'])} 处语义面变更，必须在票面逐条说明理由")
        else:
            print("  OK 零改动")
        print()
        return

    for label, key in (("新增", "added"), ("删除", "removed")):
        items = rep[key]
        print(f"--- {label} ({len(items)}) ---")
        if group_by_cluster:
            buckets: dict[str, list[str]] = defaultdict(list)
            for p in items:
                buckets[cluster_of(p)].append(p)
            for c in sorted(buckets):
                print(f"  [{c}] {len(buckets[c])}")
                for p in buckets[c]:
                    print(f"      {p}")
        else:
            for p in items:
                print(f"  {p}")
        print()

    print(f"--- 修改 ({len(rep['modified'])}) ---")
    if rep["modified_detail"]:
        if group_by_cluster:
            buckets2: dict[str, list[dict]] = defaultdict(list)
            for d in rep["modified_detail"]:
                buckets2[d["cluster"]].append(d)
            for c in sorted(buckets2):
                print(f"  [{c}] {len(buckets2[c])}")
                for d in buckets2[c]:
                    flag = "SEM" if d["semantic"] else "str"
                    print(f"      {flag} {d['path']}  ({d['lines_delta']:+d} 行 / {d['bytes_delta']:+d} B)")
        else:
            for d in rep["modified_detail"]:
                flag = "SEM" if d["semantic"] else "str"
                print(f"  {flag} {d['path']}  ({d['lines_delta']:+d} 行 / {d['bytes_delta']:+d} B)")
    else:
        print("  (无)")
    print()

    print("--- 教学语义面小结 ---")
    if rep["semantic_touched"]:
        for p in rep["semantic_touched"]:
            print(f"  ! {p}")
        print(f"  → 共 {len(rep['semantic_touched'])} 处，必须在票面逐条说明理由")
    else:
        print("  OK 零改动：教学语义面与基线完全一致")

    if args_report_eol and rep["eol_only"]:
        print()
        print(f"--- 纯行尾差异清单（{rep['eol_only_count']}）---")
        for p in rep["eol_only"]:
            print(f"  CRLF {p}")


def _force_utf8_stdout() -> None:
    """Windows 控制台默认 GBK，会因 ↔ → 等字符抛 UnicodeEncodeError。"""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def rebuild_manifest(tag: str, dest: str) -> int:
    """从 git tag 重建基线清单。

    基线清单本身是派生数据：真正的权威是 tag 指向的 commit。清单丢了、换了机器、
    或怀疑被改过，都可以用本命令从 tag 重建一份逐字节相同的清单。

    口径必须与首次生成一致：按 LF 归一后算 sha256，git_blob 列存原始 blob。
    """
    try:
        raw = subprocess.run(
            ["git", "ls-tree", "-r", "-z", "--long", tag],
            capture_output=True, check=True,
        ).stdout
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"E-TAG-UNREADABLE: {tag}: {e}", file=sys.stderr)
        return 2

    rows = []
    for rec in raw.split(b"\0"):
        if not rec:
            continue
        meta, path = rec.split(b"\t", 1)
        parts = meta.decode().split()
        if len(parts) < 4:
            continue
        _mode, typ, sha, _size = parts[0], parts[1], parts[2], parts[3]
        if typ != "blob":
            continue
        p = path.decode("utf-8")
        blob = subprocess.run(
            ["git", "cat-file", "blob", sha], capture_output=True, check=True
        ).stdout
        norm = normalize_eol(blob)
        rows.append((p, len(norm), norm.count(b"\n"), hashlib.sha256(norm).hexdigest(), sha))
    rows.sort()

    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write("path\tbytes\tlines\tsha256\tgit_blob\n")
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")

    print(f"清单已重建: {dest}")
    print(f"  来源 tag : {tag}")
    print(f"  行数     : {len(rows)}")
    return 0


def main() -> int:
    _force_utf8_stdout()
    ap = argparse.ArgumentParser(description="逐文件差异比对（对照冻结基线）")
    ap.add_argument("--root", default=os.getcwd(), help="要比对的工作树根（默认当前目录）")
    ap.add_argument("--cluster", action="store_true", help="按强耦合簇分组显示")
    ap.add_argument("--semantic", action="store_true", help="只看教学语义面")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--strict", action="store_true",
                    help="存在任何差异即 exit 1（用于「无计划外变更」闸口）")
    ap.add_argument("--allow", action="append", default=[],
                    help="--strict 下允许变更的路径前缀（可多次指定）")
    ap.add_argument("--report-eol", action="store_true",
                    help="额外列出纯行尾差异（CRLF）文件，便于核对打包影响")
    ap.add_argument("--rebuild-manifest", metavar="DEST",
                    help="从 --tag 重建基线清单到 DEST（清单丢失或换机时用）")
    ap.add_argument("--tag", default="baseline/v9.19.2-pre-redo",
                    help="重建清单所用的 git tag")
    args = ap.parse_args()

    if args.rebuild_manifest:
        return rebuild_manifest(args.tag, args.rebuild_manifest)

    rep = compare(args.root)

    if args.json:
        print(json.dumps(rep, ensure_ascii=False, indent=2))
    else:
        print_report(rep, args.cluster, args.semantic, args.report_eol)

    if args.strict:
        touched = rep["added"] + rep["removed"] + rep["modified"]
        unexpected = [p for p in touched if not any(p.startswith(a) for a in args.allow)]
        if unexpected:
            print(f"\nSTRICT FAIL: {len(unexpected)} 处计划外变更", file=sys.stderr)
            for p in unexpected:
                print(f"  {p}", file=sys.stderr)
            return 1
        print(f"\nSTRICT OK: {len(touched)} 处变更全部落在允许清单内")
    return 0


if __name__ == "__main__":
    sys.exit(main())

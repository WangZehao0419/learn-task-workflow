# 闸口可执行性：tempfile 降级与 CI 决策（票 40）

> 日期：2026-11-10（Asia/Shanghai）。性质：**第一性原理实测**，非文献综述。
> 结论全部可由本文件内的命令与退出码复现。未实测的项标「未核实」。

## 0. 一句话结论

**票面的核心前提被实测推翻，且票面建议的修复方向无效。**

1. 票面说「10 处 TemporaryDirectory（scripts 7 + evals 3）」——实测是 **12 处（scripts 7 + evals 5）+ 1 处 mkdtemp**。evals 侧少算 2 处。
2. 票面建议用 `ignore_cleanup_errors=True` 或 try/finally 降级——**实测无效**。这些失败发生在**写入阶段**，不是清理阶段；`ignore_cleanup_errors` 只管 `__exit__` 的清理异常，对写入失败零作用（§2）。
3. 真正的问题不是「tempfile 在沙盒里会炸」，而是**闸口失败时以裸 traceback 退出 rc=1，与「真的查出违规」不可区分**——这才是「闸口不能当验收」的根因（§3）。
4. **当前仓库在干净检出下 15/15 全绿**，不存在需要修的 tempfile 缺陷（§4）。
5. **CI 应该上，但理由不是「让闸口跑得完」，而是「锁定干净环境基线 + 拦住闸口清单漂移」**（§5）。

## 1. 实测：tempfile 用量与位置

```bash
grep -rn "tempfile.TemporaryDirectory(" scripts/ evals/ --include=*.py | wc -l   # 12
grep -rn "tempfile.TemporaryDirectory(" scripts/ --include=*.py | wc -l          # 7
grep -rn "tempfile.TemporaryDirectory(" evals/ --include=*.py | wc -l            # 5
grep -rn "mkdtemp(" scripts/ evals/ --include=*.py                               # 1 (scripts/verify-doc-pointers.py:316)
```

| 位置 | 行号 |
|---|---|
| `scripts/prereq_check.py` | 151 |
| `scripts/progress_check.py` | 1858 |
| `scripts/rule_contract.py` | 184 |
| `scripts/scheduler.py` | 1256, 1428 |
| `scripts/task_index.py` | 393 |
| `scripts/verify-doc-pointers.py` | 316（mkdtemp） |
| `scripts/verify_explanation.py` | 1766 |
| `evals/report-load-footprint.py` | 120 |
| `evals/verify-marker-rules.py` | 247 |
| `evals/verify-readability.py` | 59 |
| `evals/verify-svg-checker.py` | 79, 88 |

**票面「evals 3 处」是错的**，实为 5 处。

## 2. 反证：`ignore_cleanup_errors` 不能降级写入失败

用 ACL 精确复现 DSH workspace-write 的失败形态（`mkdtemp` 成功、目录内写入被拒）：

```python
import tempfile, os
try:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        open(os.path.join(d, "x.txt"), "w").write("x")   # ← 失败点在这里
except PermissionError as e:
    print("被拒于:", e.filename)
```

实测输出：

```
创建 OK: C:\Users\...\tmp_uftgehh
被拒于: C:\Users\...\tmp_uftgehh\x.txt
```

**结论**：`ignore_cleanup_errors=True` 已开启，写入照样 `PermissionError`。
它只作用于 `TemporaryDirectory.__exit__` 的 `shutil.rmtree`，**与写入无关**。
票面第 1 条建议的修复方向无效。

同一实验也证伪了「改 tempfile 根目录」这条思路：把 `dir=` 指到工作区内预建目录、或设 `TMPDIR/TEMP/TMP`，写入仍失败——因为沙盒拒绝的是**新建目录内的写入**，与目录位置无关。

## 3. 真问题：失败不可区分

在沙盒形态下跑 9 个 selftest 闸口：

| 闸口 | rc | 失败形态 |
|---|---|---|
| `check_environment` | 0 | — |
| `kp_sort` | 0 | — |
| `prereq_check` | 1 | `PermissionError` 裸 traceback |
| `progress_check` | 1 | `PermissionError` 裸 traceback |
| `rule_contract` | 1 | `PermissionError` 裸 traceback |
| `scheduler` | 1 | `FileNotFoundError` 裸 traceback |
| `task_index` | 1 | `FileNotFoundError` 裸 traceback |
| `verify-doc-pointers` | 1 | `PermissionError` 裸 traceback |
| `verify_explanation` | 1 | `PermissionError` 裸 traceback |

evals 侧：`verify-marker-rules` / `verify-readability` / `verify-svg-checker` 均 rc=1 裸 traceback；`report-load-footprint` / `verify-formula-typesetting` rc=0。

**这才是「闸口不能当验收」的真正原因**：rc=1 既可能是「查出违规」，也可能是「环境炸了」，**调用方无法区分**。一个不可区分的失败信号，在自动化里只能被当噪声忽略，或被误当真实违规。

正确的降级设计不是「让它别炸」，而是**三态退出码**：
- `0` = 通过
- `1` = 查出违规（内容问题）
- `2` = 环境不可用 / 无法执行（**不是失败，是未测**）

这正好接上地图 D1（票 46）已定的**第三态「未测」**：环境炸了记「未测」，不记「失败」。

## 4. 当前仓库：干净检出下 15/15 全绿

用 `git worktree add --detach` 建干净检出（LF、无未提交改动、中文文件名正确），跑权威清单：

```
scripts/task_index.py --selftest               rc=0
scripts/progress_check.py --selftest           rc=0
scripts/scheduler.py --selftest                rc=0
scripts/kp_sort.py --selftest                  rc=0
scripts/check_environment.py --selftest        rc=0
scripts/verify_explanation.py --selftest       rc=0
scripts/prereq_check.py --selftest             rc=0
scripts/rule_contract.py --selftest            rc=0
scripts/verify-doc-pointers.py                 rc=0
evals/verify-readability.py                    rc=0
evals/report-load-footprint.py --check         rc=0
evals/verify-redline-assets.py                 rc=0
evals/verify-trigger-assets.py                 rc=0
evals/verify-formula-typesetting.py            rc=0
evals/verify-marker-rules.py                   rc=0
非零项数: 0 / 15
```

**仓库没有需要修的 tempfile 缺陷。** 票面第 2 条「实测是否恢复全绿」的答案是：**已经全绿，无需修改任何测试或脚本**。

### 4.1 两个必须记录的实测陷阱

1. **控制台编码 ≠ 仓库缺陷**。主工作树用默认 GBK 控制台跑 `verify-readability.py` 时，会因 `UnicodeEncodeError: 'gbk' codec can't encode '\u20ac'` 崩在 `print()`。加 `PYTHONUTF8=1` 即全绿。**这是控制台编码问题，不是闸口缺陷**；但它同样表现为「rc=1 裸 traceback」，是 §3 不可区分问题的又一实例。
2. **`git archive | tar -x` 会破坏中文文件名**。用它解包后 `verify-readability.py` 报 16/18 FAIL，看着像严重缺陷，实为解包工具编码问题。**必须用 `git worktree` 做干净检出**，不能用 `git archive`。我一开始据此误判为「真实缺陷」，已订正。

## 5. CI：上，但理由是另外两个

### 5.1 成本（实测）

| 项 | 实测值 |
|---|---|
| 外部依赖 | **零**（纯标准库；AST 扫描确认无第三方 import） |
| 全量闸口耗时 | **1.185 秒**（9 个 selftest 串行） |
| 权威清单耗时 | < 10 秒（含 15 项） |
| Python 要求 | ≥ 3.10（`skill-dependencies.json:30`） |

成本几乎为零。GitHub Actions 免费额度远超需求。

### 5.2 收益：不是「让闸口跑得完」，而是这两条

**收益 A：拦住闸口清单漂移（已发生的真实事故）**

`outputs/_baseline/run-matrix.sh` 里有 **5 条命令已失效**：

```
09_rule_contract_--topology	2
10_rule_contract_--coverage	2
11_rule_contract_--check-tables	2
12_rule_contract_--audit	2
13_rule_contract_--audit-strict	2
```

rc=2 是 argparse 的「参数错误」。根因：`894121a v9.20.0`「编译层退役」移除了这 5 个模式，`contracts/scripts-contract.json:82` 已逐字声明「历史上的 --topology / --coverage / --audit / --audit-strict 已随编译层退役（见 v9.20.0），不再提供」，**但 `run-matrix.sh` 与 `docs/research/ltw-baseline/BASELINE.md` 仍在跑这些死命令**。

后果：BASELINE.md 宣称「21/21 全绿」，实际当前是 **16/21**（5 项 rc=2）。**基线文档已经说谎**，而没有人发现——因为闸口从没在自动化里跑过。

这正是 CI 的不可替代价值：**基线声明与可执行现实之间的漂移，只有持续跑才会暴露。**

**收益 B：锁定干净环境基线**

本地工作树有 CRLF（7 个文件含 CRLF）与 2 处未提交改动（`M scripts/ltw_typography.py`、`?? evals/verify-svg-checker.py`）。CI 每次从干净检出跑，天然排除这两类干扰。实测证明：干净检出 15/15 全绿，而本地 `run-matrix.sh` 16/21。

### 5.3 建议的 CI 形态

```yaml
# .github/workflows/gates.yml
name: gates
on: [push, pull_request]
jobs:
  gates:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: '3.12' }
      - name: 权威闸口清单
        env: { PYTHONUTF8: '1' }
        run: |
          set -e
          python -B scripts/task_index.py --selftest
          python -B scripts/progress_check.py --selftest
          python -B scripts/scheduler.py --selftest
          python -B scripts/kp_sort.py --selftest
          python -B scripts/check_environment.py --selftest
          python -B scripts/verify_explanation.py --selftest
          python -B scripts/prereq_check.py --selftest
          python -B scripts/rule_contract.py --selftest
          python -B scripts/verify-doc-pointers.py
          python -B evals/verify-readability.py
          python -B evals/report-load-footprint.py --check
          python -B evals/verify-redline-assets.py
          python -B evals/verify-trigger-assets.py
          python -B evals/verify-formula-typesetting.py
          python -B evals/verify-marker-rules.py
```

**跑哪些**：上表 15 项 = `skill-dependencies.json:42` 权威清单 + README 声明的 2 个。**不跑** `run-matrix.sh` 的 21 项（含 5 条死命令）。

**跑多久**：< 30 秒（含 setup）。

**要不要 baseline 对照**：**不要**。`evals/compare-baseline.py` 实测返回 `{"status": "no-data"}`——`evals.json` 的 20 条 `runs_done` **全为 0**、`evidence` **全空**。没有 baseline 数据，对照无从谈起。baseline 是**评测侧**的事（地图「Not yet specified」已登记），不该混进闸口 CI。

### 5.4 必须先修的前置项

1. **`run-matrix.sh` 的 5 条死命令**：删掉或改写。它是「闸口清单」的事实载体，不修则 CI 一旦照抄就会全红。
2. **`BASELINE.md` 的「21/21 全绿」声明**：与当前 16/21 矛盾，须订正为「15 项权威清单全绿 + 5 项已退役」。
3. **`evals/verify-svg-checker.py` 未入库**（`?? ` 未跟踪）：要么入库并加入清单，要么删除。当前它跑 rc=0 但不在任何清单里，属孤儿闸口。

## 6. 与票面 4 条要求的逐条回应

| 票面要求 | 实测结论 |
|---|---|
| 1. 定位 10 处 + 1 处 mkdtemp，给统一清理降级方案 | **数字订正为 12+1**；**降级方案不成立**——失败在写入阶段，`ignore_cleanup_errors` 无效。正确方向是三态退出码（0/1/2） |
| 2. 在 DSH 沙盒下实测 `--selftest` 与 `evals/verify-*` 是否恢复全绿 | **已经是全绿**（干净检出 15/15）。本会话是 danger-full-access，无法直连 workspace-write；已用 ACL 精确复现其失败形态做对照实验 |
| 3. 评估 CI 成本与收益 | **成本≈0（1.2 秒、零依赖）**；**收益是拦清单漂移 + 锁干净基线**，不是「让闸口跑得完」 |
| 4. 不改测试判定标准来让它变绿 | **遵守**：全程未修改任何测试、脚本或判定标准；所有实验在 `outputs/` 临时目录完成并已清理 |

## 7. 未核实项

- 本会话 file policy 为 `danger-full-access`，**无法直接观察 workspace-write 下的真实行为**。沙盒失败形态是用 ACL `DENY(WD,AD)` 模拟的，与 BASELINE.md 记录的 `WinError 5` 形态一致，但**不是同一机制的直证**。
- CI 在 Linux runner 上的实际表现未跑过（本地无 Linux）。实测依据是：干净 LF 检出 + `PYTHONUTF8=1` 下 15/15 全绿。
- `evals/verify-svg-checker.py` 为何未入库，未查证。

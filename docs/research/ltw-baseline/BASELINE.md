# 冻结基线：重做前快照与旧版评测底座（票 #20）

> 状态：**已完成**。日期：2026-11-08（Asia/Shanghai）。
> 父规格：#19（保持 OPEN，本票不关闭、不修改）。
> 本文件是**维护侧过程资产**，随 `docs/research/` 一起不入库（见 `.gitignore` 第 21 行）；入库的只有 tag 与分支本身。

## 0. 一句话结论

重做前基线已冻结为可回滚的 tag + 独立工作树 + 内容寻址快照；**教学语义面 164/164 文件零改动**；
行为机检在正常终端 **21/21 全绿**；此前记录的「六个沙盒 tempfile 非零」经复跑修正为**九个**，
且归因为**执行环境边界（DSH 沙盒）**，不是仓库回归。

## 1. 交付物清单

| # | 交付物 | 位置 | 可核验方式 |
|---|---|---|---|
| 1 | 基线 tag（可回滚锚点） | `baseline/v9.19.2-pre-redo` → commit `725e852` | `git rev-parse baseline/v9.19.2-pre-redo^{commit}` |
| 2 | 独立工作树（重做隔离区） | `D:/me/ltw-redo`，分支 `redo/teaching-product-first` | `git worktree list` |
| 3 | 旧版技能产物快照 | `snapshots/ltw-v9.19.2-pre-redo.tar.gz`（496,033 B / 182 条目） | `tar -tzf` + sha256 见 §6 |
| 4 | 逐文件基线清单 | `baseline-manifest.tsv`（164 行，含 sha256） | 表头 + 行数 |
| 5 | 逐文件差异比对器 | `diff-baseline.py` | `--strict` 在干净树 exit 0 |
| 6 | 行为机检基线日志 | `machine-check-normal-terminal.log`（21 项全 0） | 见 §3 |
| 7 | 耦合实测矩阵 | `coupling-analysis.md` | 见 §5 |

**主分支可发布性**：`master` 停在 `725e852`，工作树干净（`git status` 空），
重做全部在 `D:/me/ltw-redo` 进行；集成票 #29 通过前 master 不接受重做改动。

## 2. 旧版快照（供 baseline 评测与回滚）

```bash
# 回滚到重做前可发布态
git checkout baseline/v9.19.2-pre-redo

# 或从快照解包一份独立副本（不碰任何工作树）
tar -xzf docs/research/ltw-baseline/snapshots/ltw-v9.19.2-pre-redo.tar.gz -C /some/dir
```

快照只含**分发包内容**（SKILL.md / references / contracts / scripts / evals / 根文件），
不含 `.git`、`docs/`、本地 IDE 目录——即「学员真正拿到的那一份」。
打包要求的两项已核验在包内：`contracts/rules.json`、`scripts/rule_contract.py`。

用途：
- **baseline 评测**：票 #28 用它跑 with-skill vs 旧版的通过率/耗时/token delta；
- **回滚**：任一批次炸了，主分支不动，直接退回 tag。

## 3. 行为机检基线（正常终端 21/21 全绿）

| # | 检查项 | 退出码 |
|---|---|---|
| 01 | `task_index.py --selftest` | 0 |
| 02 | `progress_check.py --selftest` | 0 |
| 03 | `scheduler.py --selftest` | 0 |
| 04 | `kp_sort.py --selftest` | 0 |
| 05 | `check_environment.py --selftest` | 0 |
| 06 | `verify_explanation.py --selftest` | 0 |
| 07 | `prereq_check.py --selftest` | 0 |
| 08 | `rule_contract.py --selftest` | 0 |
| 09 | `rule_contract.py --topology` | 0 |
| 10 | `rule_contract.py --coverage --strict-pointers` | 0 |
| 11 | `rule_contract.py --check-tables` | 0 |
| 12 | `rule_contract.py --audit` | 0 |
| 13 | `rule_contract.py --audit-strict` | 0 |
| 14 | `evals/verify-formula-typesetting.py` | 0 |
| 15 | `evals/verify-marker-rules.py` | 0 |
| 16 | `evals/verify-readability.py` | 0 |
| 17 | `evals/report-load-footprint.py` | 0 |
| 18 | `evals/report-load-footprint.py --selftest` | 0 |
| 19 | `evals/report-load-footprint.py --check` | 0 |
| 20 | `check_environment.py`（status=ready） | 0 |
| 21 | `git diff --check` | 0 |

复跑命令：`bash outputs/_baseline/run-matrix.sh`（脚本见仓库外 `outputs/`，不入库）。

### 3.1 沙盒 tempfile 非零的真实归因（不伪装全绿）

规格正文写的是「六个脚本自测因沙盒拒绝返回非零」。本次实测**修正为九个**：

| 期间 | file policy | 非零项 | 失败形态 |
|---|---|---|---|
| 会话早期 | `workspace-write` | **9 / 21** | 全部 `PermissionError: [WinError 5]`，路径均含 `dsh-<id>\tmpXXXX` |
| 切换后 | `danger-full-access` | **0 / 21** | 全绿 |

九个非零项：`task_index` / `progress_check` / `scheduler` / `verify_explanation` / `prereq_check` /
`rule_contract --selftest` / `verify-marker-rules` / `verify-readability` / `report-load-footprint --selftest`。

**归因证据链**（三步收敛，非原地打转）：

1. 沙盒允许 Python 写**已存在的目录**，拒绝写**进程运行时新建的 tempfile 目录**。
   定向实验：`mkdtemp(dir=<workspace>)` 能建目录，但在其内 `open(...,'w')` 报 `[Errno 13]`；
   同样条件下普通 `mkdir -p` + shell 重定向成功 → 排除「路径不可写」。
2. 把 `TMPDIR/TEMP/TMP` 指到工作区内仍复现 → 排除「系统 Temp 路径被拒」。
3. 切换 file policy 后**零代码改动**下 21/21 全绿，且工作树内容 sha256 与基线 164/164 一致
   → 唯一变量是沙盒策略。

**结论**：执行环境边界，不是仓库回归。**未修改任何测试/评分/契约**来让它变绿。

## 4. 逐文件差异比对方法

### 4.1 方法

比对器把当前工作树与 `baseline-manifest.tsv`（164 个 blob 的 sha256）逐文件对账，输出
新增 / 删除 / 修改 / 未变四类，并把变更分成两个面：

- **教学语义面**：`references/**.md` + `SKILL.md` + `contracts/rules.json`
  —— 这一面任何改动必须在票面逐条说明理由，否则视为语义漂移嫌疑；
- **结构面**：`scripts/` + `evals/` + 其余根文件 —— 改动需与本批票面一致。

### 4.2 行尾归一（实测陷阱，必读）

本仓库**没有** `.gitattributes`、也**没有** `core.autocrlf`，但：

| 层面 | 行尾事实 |
|---|---|
| **工作树**（磁盘上的文件） | **142 个入库文件是 CRLF**（全部入库文件里，无混合行尾） |
| **blob**（git 里存的内容） | **只有 `.gitignore` 1 个是 CRLF**，其余 163 个都是 LF |

也就是说：工作树是 CRLF、仓库里存的是 LF，两边不一致。git 的 stat 缓存按 size 命中，
把这种差异**伪装成干净**——`git status` 空、`git diff` 空；一旦 `touch`，立刻冒出 36 行假增删。

所以比对器在算哈希前统一做 **CRLF→LF 归一**，否则会把 142 个「内容其实相同」的文件误报成修改。
这不是理论风险——本工具第一版就踩了这个坑（误报 142 处），已修正并做反向测试。

### 4.2b tar 清单也是 CRLF（同一类陷阱的第二处）

Windows 上是 `bsdtar 3.7.7`，`tar -tzf` 输出清单时行尾是 **CRLF**。所以：

```bash
tar -tzf x.tar.gz | grep -E 'contracts/rules\.json$'   # ✗ 永远 0，$ 锚点匹配不到 \r
tar -tzf x.tar.gz | tr -d '\r' | grep -E 'contracts/rules\.json$'   # ✓
```

本票自查时就被它骗过一次（误报「打包必需项 0/2」，实际 2/2）。
核对包内容优先用 `python -c "import tarfile..."`，或先 `tr -d '\r'`。

### 4.3 用法

```bash
python docs/research/ltw-baseline/diff-baseline.py                # 全量报告
python docs/research/ltw-baseline/diff-baseline.py --cluster      # 按强耦合簇分组
python docs/research/ltw-baseline/diff-baseline.py --semantic     # 只看教学语义面
python docs/research/ltw-baseline/diff-baseline.py --report-eol   # 附带纯行尾差异清单
python docs/research/ltw-baseline/diff-baseline.py --strict --allow references/foo/
```

退出码：`0` 报告完成（`--strict` 下无计划外变更）、`1` 有计划外变更、`2` 基线清单缺失/损坏。

### 4.5 清单是派生数据，可从 tag 重建

`baseline-manifest.tsv` 不是权威——**权威是 tag 指向的 commit**。清单丢了、换了机器、
或怀疑被改过，一条命令重建，产物逐字节相同：

```bash
python docs/research/ltw-baseline/diff-baseline.py --rebuild-manifest baseline-manifest.tsv
# 清单已重建: baseline-manifest.tsv
#   来源 tag : baseline/v9.19.2-pre-redo
#   行数     : 164
```

已验证：重建产物与原清单 sha256 均为 `0a83c899…c3740`，逐字节一致。

### 4.4 自身验证（不做反向测试的检测器等于没有）

| 测试 | 期望 | 实测 |
|---|---|---|
| 干净树全量比对 | 0 新增 / 0 删除 / 0 修改 | 164/164 未变 ✅ |
| 干净树 `--strict` | exit 0 | exit 0 ✅ |
| 注入一处语义改动后 `--semantic` | 点名该文件 | 命中 `references/workflow/s3-block.md` ✅ |
| 注入后 `--strict` | exit 1 | exit 1 ✅ |
| 注入后 `--strict --allow references/workflow/` | exit 0 | exit 0 ✅ |
| 还原后 | 回到零改动 | 零改动 ✅ |

## 5. 三批 cutover 的强耦合簇与悬空风险

详见 `coupling-analysis.md`（含实测互指矩阵）。要点：

- 票面把批次二拆成三张票（#23 工作流簇 / #24 讲义簇 / #25 学科簇），但**实测这三簇并不闭合**：
  跨簇引用共 **100 条**，其中 `handout→teaching` 12 条、`teaching→handout` 10 条、
  `handout→assessment` 9 条、`subjects→assessment` 9 条。
- 因此「任一批单独合并都不产生悬空指针」这个前提**不成立**；正确做法是每批只做「同簇合并 +
  跨簇指针原样保留（指向尚未合并的旧分册）」，直到 #26 统一收口。这条必须在 #23/#24/#25 的
  执行时显式遵守，否则会出现指向已删分册的死链。

## 6. 快照校验值

```
文件    : snapshots/ltw-v9.19.2-pre-redo.tar.gz
大小    : 496,033 B
条目数  : 182
sha256  : 7bc0a3d10b8d153347f593e1baedce31703876b5a084ca7be6520f84c9a4925b
```

⚠️ 重建快照会因 gzip 内嵌时间戳而改变整体 sha256。**权威校验以逐文件为准**：
`baseline-manifest.tsv` 里 164 个 blob 的 sha256 才是「内容有没有变」的判据，
tarball 的整体哈希只用于核对本次交付这一份文件本身。

基线清单校验：

```
文件    : baseline-manifest.tsv
行数    : 165（含表头）
覆盖    : 164 个入库 blob
口径    : bytes/lines 为 CRLF→LF 归一后的值；git_blob 列是原始提交 blob
```

## 7. canonical 词使用核对

本基线记录统一使用规格 #19 锁定的五个 canonical 词，退役词汇不出现：

| canonical 词 | 在本文件中的用法 |
|---|---|
| 索引机检 | §3 表中 `--topology / --coverage / --check-tables / --audit*` 这一组（结构自洽检查） |
| 行为机检 | §3 表中八个 `--selftest` + 讲义/标记/可读性/加载足迹脚本（业务行为检查） |
| 正本册 | §5 中合并后的规则载体（批次二产物） |
| variant 包 | §5 中学科内容包（批次二产物） |
| 教学红线 | §5 与共同准入中的十一条学员可见红线 |

## 8. 与票面验收项的对照

| 验收项 | 状态 | 证据 |
|---|---|---|
| 独立工作树/分支建立，主分支在集成票通过前保持可发布 | ✅ | §1 表 #1/#2；`git worktree list`；master 干净 |
| 冻结结构闸口与行为机检输出作为基线（含六个沙盒 tempfile 非零的真实归因，不伪装全绿） | ✅ | §3 全表 + §3.1（修正为九个并归因） |
| 旧版技能产物打快照并留档，供 baseline 评测与回滚 | ✅ | §2 + §6 |
| 记录三批 cutover 的强耦合簇清单与逐文件差异比对方法 | ✅ | §5 + `coupling-analysis.md`；§4 + `diff-baseline.py` |
| 基线记录使用 canonical 词 | ✅ | §7 |

## 9. 遗留与交接

- **未做的事**：本票不碰任何运行时文件；`master` 与 `D:/me/ltw-redo` 内容完全一致（164/164）。
- **交给下一票**：#21（红线判据内联）可直接在 `D:/me/ltw-redo` 开工。
- **必须带着走的约束**：§4.2 的行尾陷阱、§5 的跨簇 100 条引用——这两条不写进后续票，
  合并时一定会踩。
- **风险**：快照是 gzip，重建会产生不同 sha256；以 `baseline-manifest.tsv` 的逐文件 sha256 为准，
  不要只比 tarball 整体哈希。

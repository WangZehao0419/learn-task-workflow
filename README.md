# learn-task-workflow

面向真人学员的私人家教工作流 skill：把「系统学习」需求跑成带硬闸口、进度落盘、跨会话可续学的任务流——先教后练、判分四态、间隔复习、分型验收、条件化出题与讲义生成。

## 定位

- **适合**：多轮系统学习 / 备考 / 啃材料，要进度可跟踪、练习有反馈、跨会话能接着学；也支持独立生成学习用讲义 / 题组 / 试卷。
- **不适合**：单点知识问答、单题解题、代写、单纯总结材料或主题调研。完整触发边界见 `SKILL.md` frontmatter 与 `references/routing.md`。

## 安装

把整个目录复制到宿主的 skills 目录。运行环境只需本地 Python（标准库，无第三方依赖）：

```bash
python scripts/check_environment.py
```

## 架构

- `SKILL.md`（158 行）—— 激活即读的指令正文：调度协议、**十一条教学红线的完整判据**、阶段速查、数据三簿、按动作与按能力的分册指针。
- `references/`（**27 个 .md**）—— **20 本按学员动作切分的正本册**（含 `routing`/`subjects-index`/`registry`/`knowledge-artifacts` 等）+ 7 本学科群切片 + `subjects-index.md` 学科层入口 + 12 个学科 **variant 包**（在 `references/disciplines/`，不计入正本册）。
- `contracts/rules.json`（33 KB）—— **只存业务常量与结构版本**：枚举 / 阈值 / 标题白名单 / 错误码 / 红线凭据台账。不含场景注册表、意图登记或文件清单。
- `scripts/`（**22 个文件** = 19 个命令行脚本 + 3 个内部模块，stdlib-only、幂等只读）—— 进度校验、判分证据验证、间隔调度、效果报告机检、纯常量加载、结构机检。
- `evals/` —— 行为级验收脚本、红线回归与触发率用例、夹具。
- `GLOSSARY.md` —— 五个 canonical 词（索引机检 / 行为机检 / 正本册 / variant 包 / 教学红线）。
- `docs/adr/` —— 长期决策记录（ADR-0001 验收轴改判；ADR-0002 编译层退役；ADR-0003 调度增长律换 FSRS-6）。

十一条教学红线的判据写在 `SKILL.md` 里、**自足可判**，不依赖任何分册；正本册只承载背景、例外与学科差异。
目录级导航见 `SKILL.md`「参考文件（按需加载）」。

### 三个已退役的概念

本仓库曾有一套自研编译层：一份机器契约（`files` / `rules` / `scenes` / `intents`）反向生成
`SKILL.md` 的三张加载表，再由脚本校验 127 个分册的文件头、指针与版本。

**它已按职责拆分退役**（见 ADR-0002）。现在：

- 没有**场景注册表**，没有**意图登记**，没有**文件清单**，没有**派生表**
- 没有「索引机检」——结构自洽不再是闸口
- 保留的是**业务常量加载**（5 个模块仍从 `rule_contract.py` 读判分四态、调度参数等：`ltw_parse` / `progress_check` / `scheduler` / `task_index` / `verify_explanation`）
- 兜底改用**逐文件内容保真比对** + 19 个命令行脚本的 `--selftest` import 不变量 + 行为机检
- 两个**内部模块**（`ltw_parse.py` / `ltw_typography.py`）无 CLI，不在 `--selftest` 名单里；覆盖由四个消费者脚本与 `evals/verify-svg-checker.py` 承担，登记关系见 `contracts/scripts-contract.json` 的 `internal_modules`，由 `evals/verify-gate-registry.py` 机检

## 自检

**本地与 CI 跑同一条命令**（票 107）。命令清单只有一处正本：
`contracts/scripts-contract.json` 的 `verification.selftest`（22 条脚本自测）与
`verification.evals`（9 条登记表与行为机检）。本文件不再抄第二份——抄一份就多一处会漂移的副本。

```bash
python -B evals/run-gates.py
```

退出码即结论，三档不合并：`0` 全部通过 / `1` 有闸口查出违规 / `2` 有闸口未测（环境不可用，**不等于通过**）。

CI（`.github/workflows/gates.yml`）跑的就是这条命令，没有第二套口径：违规标红，未测标黄（neutral check run），
通过标绿。想单独看某条，`python -B evals/run-gates.py --list` 打印完整清单。

逐脚本命令、退出码与 selftest 清单见 `references/ops.md`。

> `scripts/verify_renderer_branches.py` 是**两条证据采集**：`--selftest`（在闸口清单里，任何机器都能跑）验证断言框架本身会红；
> 不带参数时去读宿主 `app.asar` 里前端打包产物的三条实现事实，**读不到就报 rc=2 未测**，绝不当作通过——
> 「没条件验」和「验过没问题」是两件事，混在一起就是假绿。

## 验收权重

| 层级 | 内容 |
|---|---|
| **P0 主证据** | 教学红线盲回放零违规；真人冷读通过（**两项目前都没有可复核的执行记录**，见下） |
| **前置门槛** | 行为机检全绿；触发率 eval 达阈值；旧版快照 baseline 对照跑通 |
| **报告项** | 官方 Agent Skills 规范符合度（**只报告，不设闸**） |
| **明确不作闸口** | 索引机检（已退役）、分册数量、契约是否存在 |

> **红线回归的 v7 执行记录已退役，其中两条在 v9.23.11 重跑过——但只是 AI 侧单评。** `evals/evals.json` 的
> `human_cold_read` 仍为 `未验证`；`redline_regression` 的 11 条里，第七轮（v7）那批历史评分已按
> [票 43](https://github.com/WangZehao0419/learn-task-workflow/issues/43) 退役（原件与 git 证据冲突，矛盾消除前不计入 P0）。
> **RL-09 / RL-11 在票 145（v9.23.11）按当前规则重跑并逐字落盘**，见 `evals/replay-2026-12-03-v9.23.11-five-case.md`；
> 但那两条与 E01 / E32 / E33 一样，都是 **AI 侧单评——真人双盲 A/B 未做、裁决者 C 未介入**。
> 所以 P0 主证据要求的「双评 + 三裁」**仍未满足**：可复核的执行记录有了，独立验证没有。
>
> 自 9.21.23 起这三块证据（`cases` / `redline_regression` / `trigger_eval`）**全部**带
> `decided_against_version`，由 `scripts/verify_eval_versions.py` 机检。截至 v9.23.11：红线块 2 条记 `9.23.11`、
> 其余 9 条仍 `unknown`；触发块 20 条仍 `unknown`（`runs_done=0`，从未运行）；`cases` 里 3 条记 `9.23.11`，
> 其余为旧版本或 `unknown`。凡与 `applies_to_version` 不等的按降级口径视作「未验证」——
> 它们**不会**再挂在「通过」栏里。

## 维护

- **版本**：`SKILL.md` frontmatter 的 `metadata.version` 与 `contracts/rules.json` 各登记一处；
  两者是否一致由发版清单人工逐条核对（见 `references/ops.md`「打包与验证」），改一处必改另一处。本次发布升版到 **9.23.12**（SKILL.md 与契约一致）。
- **加一门学科**：只在 `references/disciplines/` 加一个 variant 包，不牵动其他文档。
- **改一条规则**：改它在**正本册**里的那一处；要引用就写指针，不复制条文。
- **文献与借鉴出处**：见 `CREDITS.md`（维护侧档案，不进运行时上下文）。
- **版本历史**：见 `git log` 与 tag；重做前的可回滚锚点是 `baseline/v9.19.2-pre-redo`（→ `725e852`，其 `references/` 树与 `v9.19.2` 相同）。
- **重做删了什么、去了哪**：见 `docs/migrations/content-ledger.md`——v9.19.2 → 当前每一次删除/改名/拆分逐条登记，由 `scripts/verify_content_ledger.py` 机检。

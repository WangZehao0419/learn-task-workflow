# D2 文档集切分：实测底稿（票 39）

> 日期：2026-11-10（Asia/Shanghai）。全部数字由本会话实测复算，命令与出处随行标注。
> 本文件是 `docs/research/` 下的过程资产，按 `.gitignore` 不入库。
> 用途：为 [决策：文档集切分](https://github.com/WangZehao0419/learn-task-workflow/issues/39) 提供可复核的事实底座。

## 0. 一句话结论

**成本函数既不是「册数」也不是「字符数」，是「执行一个动作时必须同时驻留的字节数 ÷ 宿主单次读取上限」。**
本宿主单次读取上限实测为 **51,200 字节（50 KiB）**——这是一个物理约束，不是估算。
按此复算，今天最贵的动作是 S4 复习与清债：**432,020 字节 = 8.4 次读**；而**全仓任一 H2 小节最大只有 22,589 字节**，
即「每一节都读得进一次调用，但 5 本册里只有 3 本整册读得进去」。**缺陷在加载指令的粒度，不在册数。**

## 1. 体量复算（订正票面首行）

| 口径 | 实测 | 票面/地图记 | 判定 |
|---|---:|---:|---|
| `references/` 文件数 | **27** | 27 | 一致 |
| 顶层正本册（不含 `disciplines/`） | **15** | 15 | 一致 |
| 顶层 15 册字符 | **213,249** | 212,915 | 差 334，量级一致 |
| 全部 27 个文件字符 | **239,670** | 「21.3 万」 | **票面把「27 个文件」和「顶层 15 册字符」拼在一句里，是范畴错误** |
| 全部 27 个文件 UTF-8 字节 | **562,603** | 未记 | 新增 |
| 顶层 15 册字节 | **496,054** | 未记 | 新增 |
| `disciplines/` 12 包字节 | **66,549** | 未记 | 新增 |

token 估算沿用票面比率 `161,817 / 239,236 = 0.6764`：全量 ≈ **162,111 tokens**。
**该比率本身是粗估**（见 `docs/research/teaching-agent-ecosystem-v2.md` §七.5：CJK 1 字 ≈ 1 token 未用真实 tokenizer 校准，误差 ±30%），
因此本文件一律**以字节给硬指标、以 token 只作对照**。

## 2. 宿主单次读取上限：50 KiB（实测，非引用）

用合成文件二分探测（`outputs/_tmp_probe/t39/probe/`，临时件）：

| 文件字节 | 读回行 | 是否完整 |
|---:|---:|---|
| 46,001 | 461/461 | 完整 |
| 48,001 | 481/481 | 完整 |
| 50,001 | 501/501 | 完整 |
| 50,501 | 506/506 | 完整 |
| 51,001 | 511/511 | 完整 |
| 51,301 | 512/514 | **截断，恰好返回 51,180 字节** |
| 52,001 | 512/521 | **截断，同样 51,180 字节** |
| 60,001 | 512/601 | **截断，同样 51,180 字节** |
| 80,001 | 512/801 | **截断，同样 51,180 字节** |

真文件交叉验证（`Read` 一次调用，`limit=2000`）：

| 文件 | 字节 | 读回 | 判定 |
|---|---:|---:|---|
| `references/data.md` | 45,416 | 394/395 行 | 完整 |
| `references/ops.md` | 43,858 | 377/378 行 | 完整 |
| `references/assessment.md` | 36,475 | 258/259 行 | 完整 |
| `references/routing.md` | 20,176 | 159/160 行 | 完整 |
| `references/teaching.md` | 55,608 | 384/417 行（51,194 B） | **截断** |
| `references/workflow.md` | 64,328 | 271/313 行（50,943 B） | **截断** |
| `references/handout-layout.md` | 138,743 | 533/1,334 行（51,080 B） | **截断** |

**订正前序笔记**：`docs/research/teaching-agent-ecosystem-v2.md` §七.6 记录「20,759 字符触发、22,263 字符未触发，
真实阈值在二者之间」——那个区间是**字符**口径，把字节上限换算错了量纲。实测边界是 **51,180 ≤ 阈值 ≤ 51,200 字节**，
与字符数无关：同样 ~21,300 字符，`data.md`（2.13 字节/字）读得进，`workflow.md`（2.39 字节/字）读不进。

**由此得到本仓的换算常数**：中文正文 ≈ 2.1–2.4 字节/字符，故 **50 KiB ≈ 21,300–24,000 个汉字**；
官方建议的 SKILL.md 5,000 tokens ≈ **11,500–12,000 字节**（按同一比率）。

## 3. 单册：字节与「需读次数」

| 册 | 行 | 字符 | 字节 | H2 节数 | 最大节字节 | 需读次数 | 单次读得进？ |
|---|---:|---:|---:|---:|---:|---:|---|
| `handout-layout.md` | 1,333 | 58,407 | **138,743** | 29 | 22,589 | **2.7** | 否 |
| `workflow.md` | 312 | 26,888 | **64,328** | 13 | 14,291 | **1.3** | 否 |
| `teaching.md` | 416 | 22,679 | **55,608** | 16 | 10,159 | **1.1** | 否 |
| `data.md` | 394 | 21,336 | 45,416 | 29 | 7,240 | 0.9 | 是 |
| `ops.md` | 377 | 22,683 | 43,858 | 8 | 13,127 | 0.9 | 是 |
| `assessment.md` | 258 | 15,959 | 36,475 | 13 | 6,139 | 0.7 | 是 |
| `routing.md` | 159 | 9,106 | 20,176 | 3 | 12,144 | 0.4 | 是 |
| `subjects-common.md` | 61 | 2,033 | 4,760 | 0 | — | 0.1 | 是 |

**关键一行**：7 本核心册共 113 个 H2 节，**最大一节 22,589 字节，全部 < 51,200**。
即：**任何一节都能一次读完；整册读不完的只有 3 本（handout-layout / workflow / teaching）。**

## 4. 逐动作成本（按 `SKILL.md:88-121` 两张表展开，字节口径）

| 动作 | 文件数 | 字符 | 字节 | 需读次数 |
|---|---:|---:|---:|---:|
| S4 复习与清债 | 13 | 181,560 | **432,020** | **8.4** |
| S3 讲授（六拍、逐目推进） | 10 | 142,232 | **345,369** | **6.7** |
| S3 出题 | 11 | 133,336 | **322,276** | **6.3** |
| S3 判分与热身 | 4 | 123,933 | **295,154** | **5.8** |
| S5 结课 | 5 | 124,623 | **289,722** | **5.7** |
| S3 写讲义 / 改讲义 | 8 | 92,665 | 225,433 | 4.4 |
| S3 节末收尾 | 4 | 86,862 | 201,827 | 3.9 |
| S0 接料建档 / S1 诊断摸底 / S2 计划确认 | 10 | 84,515 | 201,194 | 3.9 |
| S3 深讲概念 / 换风格重讲 | 2 | 81,086 | 194,351 | 3.8 |
| 要输出公式 / 讲义导出 / P1–P2 / 答案框 | 1 | 58,407 | 138,743 | 2.7 |
| 任何落盘 / 续学 | 2 | 44,019 | 89,274 | 1.7 |
| 已认到具体学科 | 12 | 26,321 | 66,549 | 1.3 |
| 排期要定学习段节律 | 1 | 26,888 | 64,328 | 1.3 |
| 判断该不该进陪学流程 | 1 | 9,106 | 20,176 | 0.4 |

复算方式：`SKILL.md` 两张表里的指针 → 展开 `{group}`/`{discipline}` → 去重 → 对存在文件求和字节。
与 `evals/report-load-footprint.py` 的输出同源（该脚本按字符计数，S4 = 181,560 字符，与本表一致）。

**票面「S4 一行要读 7 册、粗估 10.2 万 tokens」复算为 122,800 tokens**（181,560 字符 × 0.6764），
量级一致；差异来自 v9.20.x 增量。**但要读的是 13 个文件（7 册 + 6 个学科切片），不是 7 个。**

## 5. 指针拓扑：8 本核心册构成**一个强连通分量**

以反引号 `.md` 指针为边，按册聚合作强连通分析：

    SCC = { assessment, data, handout-layout, ops, routing, subjects-common, teaching, workflow }

**即：8 本核心正本册两两互为上下游，任何「按能力域切册 + 册间零互指」的方案在这里都不可达。**
跨册带锚点指针实测 **200 条**（不含自指），分布：

| 源册 | 跨册锚点指针 |
|---|---:|
| `workflow.md` | 51 |
| `handout-layout.md` | 48 |
| `teaching.md` | 36 |
| `assessment.md` | 22 |
| `ops.md` | 22 |
| `data.md` | 14 |
| `routing.md` | 10 |
| `subjects-common.md` | 2 |
| 其余（学科包/学科切片） | 19 |

被指向最多的目标：`assessment.md` 96 次、`teaching.md` 70 次、`workflow.md` 66 次、`data.md` 47 次。

**票面 Q3「现 324 处 references/ 指针、占 4.8% 的行」已过时**：
实测反引号 `.md` 指针 **430 处**（其中 228 处带「小节名」锚点），落在 **309 / 5,357 行 = 5.77%**。
（`scripts/verify-doc-pointers.py` 独立复算：229 个锚点、0 error、0 warning，退出码 0。）

**这条 SCC 直接推翻了「压册数到 8–10」这个问法的一半**：把 8 本并成更少的册，
能消掉跨册指针，但那一册会变成 496,054 字节 = **9.7 次读**，比现在更难读全。

## 6. 规则编号与错误码（票面 Q4 的前提核对）

| 项 | 票面说法 | 实测 | 判定 |
|---|---|---|---|
| 规则编号 | 5 套（R/T/F/SR/CR）共 57 个 id | **R 19 + T 10 + F 9 + SR 10 + CR 9 = 57** | **精确一致** |
| 错误码 | 117 个 | `contracts/rules.json` 的 `constants.errors` 登记 **E 58 + W 58 = 116** | **差 1** |
| 文档内出现 | — | E 58 + W 59 = 117；多出的那个是 `W-READER-`，**是 15 个 `W-READER-*` 字面量的公共前缀**，不是错误码 | 所以 **116 才对** |
| 速查表现状 | 「要不要收敛成总表」 | `references/ops.md`「错误码速查表」**已经存在且 100% 覆盖 116 个**，只占 **6,445 字节** | **票面问法已过时——总表早就有，问题是它挂在哪本册** |

## 7. SKILL.md 自身

| 指标 | 实测 | 官方建议 | 判定 |
|---|---:|---:|---|
| 行数 | 144 | < 500 | 合规 |
| 字节 | 22,378 | — | — |
| 字符 | 10,564 | — | — |
| 估算 tokens（比率口径） | ~7,145 | < 5,000 | **超 43%** |

各 H2 节字节：十一条红线 8,367（最大）· 加载分册 3,444 · 调度协议 2,208 · 执行约束 1,832 · 参考文件 1,626。
**红线一节的判据自足，是这张票的既有约束（不可拆），单节 8,367 字节在预算内，不构成切分压力。**

## 8. 已查阅范围（本会话）

- 票 39 全文 + 2 条既有结论评论；地图 33 的 Destination / Notes；上游 D1（票 46）全文与决议。
- 下游票 48（上下文预算）、52（结构骨架）、42（红线重写）的票面，用于划清边界。
- 仓内既有笔记（复用，未重查结论）：
  - `docs/research/teaching-agent-ecosystem-v2.md`：官方 <500 行 / <5,000 tokens / 引用一层 / description ≤1024 全部有效；L3「取回来」是真正失守点；截断区间按字符记（见 §2 订正）。
  - `docs/research/architecture-redo-regression-risk.md`：旧 127 册结构的耦合矩阵与机器闸口清单。
  - `docs/research/ltw-baseline/coupling-analysis.md`：旧结构「簇并不闭合，簇间仍有 100 条引用」——与本次 SCC 结论同向。
  - `docs/specs/tickets-draft/04-*.md`、`05-*.md`：v9 之前的合并预案（按能力域合并），已被本次 SCC 数据反驳为不充分。
- 代码与契约：`SKILL.md`、`references/*.md`、`contracts/rules.json`、`scripts/verify-doc-pointers.py`、`evals/report-load-footprint.py`。

**为什么既有笔记不足以回答本票**：四份笔记测的都是**已退役的 127 册结构**，且截断阈值记的是字符不是字节；
本次需要的「27 文件字节台账 + 逐动作字节成本 + 跨册指针图 + 50 KiB 实测上限」四项在既有笔记里都没有。

## 9. 未核实（不推测补全）

1. 真实 tokenizer 未跑；所有 token 数字是比率外推，误差 ±30%。
2. 50 KiB 上限是**本宿主 DSH 的实测值**，不等于其他宿主的预算；官方文档只说「10–30K 字符」这个更宽的范围。
3. `disciplines/` 12 包的逐包字节未逐行列（合计 66,549 字节已知）。
4. 每动作「必须同时驻留哪些小节」需要判断，本文件只给**整册口径**的成本上界，未给最小必读集。

## 10. 联网复核（2026-11-10 第一手抓取）：官方规则与本仓现状

上一轮我把「册间零互指」当成可放弃的洁癖。**联网核对后这个判断错了**——它是官方规则的直接推论。

### 10.1 官方 three-level 模型（agentskills.io/specification，逐字）

> 1. Metadata (~100 tokens): the `name` and `description` fields are loaded at startup for all skills
> 2. Instructions (< 5000 tokens recommended): The full `SKILL.md` body is loaded when the skill is activated
> 3. Resources (as needed): Files ... are loaded only when required
>
> Keep your main `SKILL.md` under 500 lines. Move detailed reference material to separate files.
>
> ### File references
> Keep file references one level deep from `SKILL.md`. Avoid deeply nested reference chains.
>
> ### `references/`
> Keep individual reference files focused. Agents load these on demand, so **smaller files mean less use of context**.

### 10.2 官方 best-practices 说明「二层引用为什么会坏」（platform.claude.com，逐字）

> Claude might partially read files when they're referenced from other referenced files. When encountering nested references, Claude might use commands such as `head -100` to preview content rather than reading entire files, **resulting in incomplete information**.
>
> Keep references one level deep from `SKILL.md`. **All reference files should link directly from `SKILL.md`** to ensure Claude reads complete files when needed.
>
> For reference files longer than 100 lines, include a table of contents at the top.

### 10.3 社区实证（paladini.io 第 5 章，逐字）

> ### The one-level-deep rule
> Link directly from SKILL.md to each reference file, and stop there. Reference files should not link to further reference files: agents that follow a chain of three links often read partially and act on half the information. **If a reference file is getting too big, split it sideways into sibling files the SKILL.md links individually** — with a stated condition for reading each.
>
> ### Anti-patterns
> - **The nesting doll**: SKILL.md → references/a.md → references/a-details.md → … Agents partially read chains. Keep it one level deep.
> - **The unrouter reference**: A reference linked with no *when to read* condition either always loads (you've hidden the problem, not solved it) or never loads.
> - **Premature splitting**: A skill with six reference files, each 30 lines, is worse than one 180-line body — now every activation may need six reads. Split when content is large and conditional, not for tidiness.

「split it sideways into sibling files the SKILL.md links individually」——**这正是本票要的形态**：册之间不互相指，全部从 SKILL.md 并列扇出。

### 10.4 同时加载数的实证上限（agentengineermaster.com，2026-04，逐字）

> TL;DR: Progressive disclosure works only when most skill invocations load **0–2 reference files**. At 20 reference files, a complex query triggers **6–8 simultaneous loads**. The resulting context density leaves insufficient attention budget for the SKILL.md instructions that govern behavior.
> Fix it with an audit: consolidate always-loaded files into SKILL.md, evaluate rarely-loaded ones for removal, and delete anything that never loads.
> A file loaded on every invocation is operating like part of SKILL.md — it should probably be folded into the skill body.

### 10.5 官方大技能的实际形态（GitHub API 实测，anthropics/skills）

| 技能 | 结构 | 单册最大 | reference 数 |
|---|---|---:|---:|
| `pdf` | SKILL.md 8,058 + forms.md 11,854 + reference.md 16,692 | 16,692 B | 2 |
| `docx` | SKILL.md 6,897 + scripts/ | — | 0 |
| `pptx` | SKILL.md 20,782 + scripts/ | — | 0 |
| `xlsx` | SKILL.md 8,584 + scripts/ | — | 0 |
| `mcp-builder` | SKILL.md 11,129 + **5 个 reference**（evaluation / best_practices / node / node_v2 / python） | **35,171 B** | 5 |
| `skill-creator` | SKILL.md 33,168 + 1 个 reference + agents/ + assets/ | 12,061 B | 1 |

**两条可用于本仓的实测边界**：
1. 官方最大单册 **35,171 字节**，远低于本宿主 51,200 上限——**没有任何官方技能靠「接近上限」工作**。
2. 官方最大 reference 数 **5 个**（mcp-builder），不是 20+；社区实测 20 个文件会让一次查询触发 6–8 个同时加载。

### 10.6 由此订正上一轮的三条结论

| 上一轮说法 | 复核后 | 性质 |
|---|---|---|
| 「册间零互指在数学上不可达，正式放弃」 | **条件说错了**：不可达只在「按能力域切、保留 27 册结构」这个前提下成立。官方规则恰恰要求零互指；本仓 `workflow.md` 46 处、`handout-layout.md` 44 处、`teaching.md` 40 处册内 `references/` 指针，**就是官方点名的「nested reference chain」失效模式**。 | **实质错误，撤回** |
| 「15 册」 | 册数是派生量，本身不是结论；官方最大 reference 数实测 5 个，本仓若切 15 册，**与社区实证的 0–2 同时加载相冲突**，需按「动作包」重新推导。 | 需重算 |
| 「单册 ≤ 50,000 字节」 | 官方最大单册 35,171 字节，本宿主上限 51,200。50,000 是「读得进」，35,000 才是「官方实际做法」。 | 需补一条更紧的线 |


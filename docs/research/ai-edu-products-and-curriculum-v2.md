# AI 教育产品的成熟架构与学科教学法、课程标准（v2：可迁移性矩阵 + 可执行验收草案）

- **调研日期**：2026-11-10
- **上游**：v1 `docs/research/ai-edu-products-and-curriculum.md`（401 行，74 个 DOI 逐个 Crossref 解析 0 错误）——**文献检索不重做**，本文件只补票 44「重做协议」点名的四项，并修正 v1 的实质性错误。
- **票**：GitHub issue #44（研究：AI 教育产品的成熟架构与学科教学法、课程标准）重做为 v2
- **用途**：给下游决策票 **D4（学员模型：掌握语义从哪来）** 与 **D3/D7（验收轴与度量口径）** 提供可直接照做的判据与改动清单。
- **证据标注**：`[v1 已核]` / `[一手：URL 或 文件:行号]` / `[实测：命令 + 输出摘要]` / `[推导：本文件自己算的，非文献]` / `[未核实]`。
- **环境**：Windows，MSYS bash，Python 3.13.5 `[实测：python --version → Python 3.13.5]`。

---

## 0. 与 v1 的关系

### 0.1 直接复用、不重做的结论（v1 已核，本文件不再论证）

| # | 结论 | 出处 |
|---|---|---|
| R1 | KST 的可用产物是**两张清单**（「已会」/「现在能学」= outer fringe），不是分数 | v1 §1.2、§6，ALEKS 原理白皮书 `[v1 已核]` |
| R2 | prompt agent 能做 **model tracing**（逐步跟随 + buggy rule），做不了 **knowledge tracing**（概率估计） | v1 §1.3、§6 `[v1 已核]` |
| R3 | FSRS 唯一免费资产是**默认参数**，不是 optimizer | v1 §2、§2.1 `[v1 已核]` |
| R4 | DKT / DKVMN / SAKT 在单学员冷启动下不可用 | v1 §6，Bhattacharjee & Wayllace 2025 `[v1 已核]` |
| R5 | IRT / DINA 在单学员场景属伪需求 | v1 §6 `[v1 已核]` |
| R6 | 学习风格无证据基础；Hattie 排序被统计学者直指方法错误；成长型思维总效应弱 | v1 §7，Pashler 2008 / Bergeron 2017 / Sisk 2018 `[v1 已核]` |
| R7 | 松鼠 AI / 洋葱学园 / 作业帮无同行评审或官方技术文档 → 不作技术依据 | v1 §1.5 `[v1 已核]` |
| R8 | 课程标准能落地的只有「验收口径」一层，不是教学法 | v1 §3 `[v1 已核]` |

### 0.2 v2 修正 v1 的四处

| # | v1 说法 | v2 结论 | 证据 |
|---|---|---|---|
| **M1** | 「ALEKS 的 KST **不靠统计拟合**」 | **错。** ALEKS 官方自述同时依赖 KST（结构）与机器学习（数十亿交互数据、26 年训练）。**可迁移的只有「状态空间 + 两张清单」这个输出形态，选题器本身不可迁移** | `[一手：https://www.aleks.com/about_aleks 原文三句]` ① "ALEKS artificial intelligence is developed using billions of data points from student interactions accumulated over 26 years of successful learning by millions of students." ② "The ALEKS machine has been trained to efficiently identify the exact topics each individual student has mastered, and which ones they are ready to learn, based on their answers to a small number of questions chosen by ALEKS based on their responses to all previous questions." ③ "ALEKS intelligence uses machine learning based on Knowledge Space Theory to efficiently develop and maintain a detailed map of …" |
| **M2** | 「20–30 题即可定位知识状态」当作可抄 | **不可抄。** ALEKS 的 Knowledge Check 是 `adaptive, open-response, and no more than 30 questions`；而它自称状态空间是 `trillions of feasible knowledge states`。二者自洽的唯一解释是**每题携带远超 1 bit 的信息**（开放作答的错误形态）+ 训练出来的选题器。本技能两者都没有 | `[一手：https://www.aleks.com/resources/ALEKS_Knowledge_Checks_Overview_for_Students.pdf]`；`[推导：见 §1.3]` |
| **M3** | 「教材四层梯度（例题→练习→习题→复习题）」标未核实 | **仍未核实**，但**不再需要**：可执行的部分不在「四层」，在「同一母题的三题组 + 撤架时机」，见 §4.1 | `[未核实]` |
| **M4** | 「Kumon 微阶梯」标未核实 | **已核**：官方页可读到 `comfortable starting point`、`just-right level`、`self-learning`、`students learn by doing the worksheets independently without being taught`、`when they get stuck they look at the hints and examples incorporated in the worksheets`。**可迁移的是「起点必须在学员能独立完成的水平」，不是「无限细」** | `[一手：https://www.kumon.com/about-kumon/kumon-method（经检索摘要取原文句，直连 403 Cloudflare）]` |

### 0.3 仍然未核实的（继承，不假装已解决）

- 中国课标「学业质量水平 2/4 ↔ 合格考/等级考」的原文对应（仍未读到课标原书）。
- 课标「了解/理解/掌握/运用」行为动词层级的原文表述（v1 已标未核，本文件沿用未核）。
- Anki 手册 optimizer 原句「requires several reviews」——本次抓取 `docs.ankiweb.net/deck-options.html` 未取到该句，**沿用 v1 标注，本次未复核**。
- IB Diploma 官方 subject brief 评估权重。
- NIE 2015 CPA 溯源论文全文。

---

## 1. 第一性原理：单学员、小样本的硬约束

> 这一节是本文件的地基。它不引用任何文献，只用信息论算一件事：**在「一个学员 + 每节 ≤6 题」的条件下，哪些模型在数学上就没有资格被使用。**

### 1.1 三个不可谈判的量

`[一手：contracts/rules.json:75-84]` 给出本技能的题量预算：`self_test=2`、`exercise_group_min/max=2/3`、`unit_check_max=1`、`core_total_max=6`。

所以「一节」可用于诊断的题量上限是 **6 题**（`core_total_max`）。这是设计约束，不是可调参数。

### 1.2 一道题能带多少信息

设学员对某 KP 的真实状态 X ∈ {未掌握, 已掌握}，先验 0.5；作答结果 Y ∈ {对, 错}；`guess` = 未掌握却答对的概率，`slip` = 已掌握却答错的概率。单题互信息：

```
I(Y;X) = H(Y) − H(Y|X),  H(Y) = h(0.5·(1−slip) + 0.5·guess),  H(Y|X) = 0.5·h(slip) + 0.5·h(guess)
```

`[推导：本文件计算，h 为二元熵]` 取 slip=0.10：

| 题型 | guess | 每题信息量 | 6 题合计 | 能区分的状态数 |
|---|---|---|---|---|
| 判断 / 二选一 | 0.50 | 0.147 bits | 0.88 bits | 1.8 |
| 4 选 1 | 0.25 | 0.344 bits | 2.06 bits | 4.2 |
| 5 选 1 | 0.20 | 0.397 bits | 2.38 bits | 5.2 |
| 填空 / 短答 | 0.05 | 0.620 bits | 3.72 bits | 13.2 |
| 开放作答 | 0.01 | 0.719 bits | 4.31 bits | 19.9 |

**推论 1（对出题的直接约束）**：用 4 选 1 做掌握判定，6 题只能区分 **4 个状态**。这就是为什么本技能的「防猜测选项」「零提示」规则是对的——但仅靠这些规则**不足以**让选择题承担掌握判定。**掌握判定必须走开放作答/解答题，选择题只能做热身与判定题（考「何时用」）。**

**推论 2（对判分精度的约束）**：slip 从 0.10 涨到 0.20，开放作答的信息量从 0.719 掉到 0.572 bits（−20%）。**判分歧义直接吃掉诊断力**——「部分对」若判得含糊，等于把 6 题降成 4.8 题。

### 1.3 前置图把状态空间压掉多少

KST 的状态不是 2^n 全平铺，而是**前置闭包下的 order ideal**（前置全会才可能本身会）。`[推导：本文件枚举计算]` n=8 时：

| 前置形状 | 可行状态数 | 需要的 bits | 开放作答需几题（6 题预算） |
|---|---|---|---|
| 全平铺（无前置） | 256 | 8.00 | **12 题 → 超预算** |
| 两条 4 链并行 | 25 | 4.64 | 7 题 → 略超 |
| 二叉（根+2+4） | 46 | 5.52 | 8 题 → 超预算 |
| 2×4 网格 | 15 | 3.91 | 6 题 → 刚好 |
| 单链 | 9 | 3.17 | 5 题 → OK |

**推论 3（本文件最重要的一条）**：**前置图不是「可选的知识组织装饰」，它是「6 题预算能否定位状态」的前提条件。** 前置图越密，同样 6 题的诊断力越强；前置图平铺，6 题在数学上就定位不了这一节。

这直接回答了 v1 留下的问题「KP 前置图要不要做」：**要做，而且优先级高于任何调度器改动**——因为不做，后面所有「掌握判定」都建立在一个定位不了的样本上。

### 1.4 为什么 ALEKS 能用 30 题而我们只能 6 题

`[一手：ALEKS 学生说明 PDF]`：Knowledge Check 是 `adaptive, open-response, and no more than 30 questions`；`[一手：aleks.com/about_aleks]`：状态空间是 `trillions of feasible knowledge states`。

`[推导]` `log2(1e12) ≈ 39.9 bits`。30 道二值题的信息上限是 30 bits **且必须每题恰好 1 bit**——现实中不可能。所以 ALEKS 的 30 题必然靠两件事补足：**开放作答的错误形态**（>1 bit/题）与**训练出来的自适应选题器**（选信息量最大的下一题）。

本技能两样都没有：没有学员历史可训练选题器，也没有题库参数标定。**所以「抄 ALEKS 的 20–30 题定位」是不可实现的；能抄的只有它的输出形态与状态空间约束。**

---

## 2. 机制可迁移性矩阵（重做协议要求 1）

### 2.1 判定口径（三级，必须先钉死）

- **可抄·结构**：能落成本仓的字段、脚本、判据，且不依赖跨学员数据。
- **可抄·话术**：能落成模型的行为约束（提示词/规则），但没有机器可判的形态。
- **不可迁移**：依赖本技能拿不到的东西（跨学员数据、训练好的模型、题目参数标定、宿主级能力）。

### 2.2 逐产品拆解

#### 2.2.1 Khanmigo

| 机制 | 一手证据 | 判定 | 本技能能否实现 |
|---|---|---|---|
| 「首轮不给最终答案」 | 官网原句 `doesn't just give answers … guides learners to find the answer themselves` `[v1 已核]` | **可抄·结构** | **已实现**：红线 4（不代答） |
| 「生成锚定已审核内容」 | 官方视频页 `use an actual Khan Academy exercise, or an actual Khan Academy video` `[v1 部分核实]` | **可抄·结构** | **可实现但未实现**：需给题加 `item_id`/`unverified` 标记，生成题不得进判分。当前 `references/assessment.md:82` 只要求「记来源锚点」，没有「未审核题不得进判分」的机器判据 |

**不可迁移的产品优势**：Khan Academy 的已审核题库与视频库。本技能没有题库，所有题都是现场生成——**这正是它必须给生成题打 `unverified` 标记的原因**。

#### 2.2.2 ALEKS / KST

| 机制 | 一手证据 | 判定 | 本技能能否实现 |
|---|---|---|---|
| 知识状态 = 可行状态集合中的一点 | `space of trillions of feasible knowledge states` `[一手]` | **可抄·结构** | **部分已实现**：`references/data.md:53-55` 已有 `前置：` 列，`scripts/kp_sort.py` 已能拓扑排序与检环。**但没有任何脚本消费前置边去做状态推断**——前置边目前只用于排序，不用于判定 |
| 输出两张清单（已会 / 现在能学） | `What the student can do` / `What the student is ready to learn` `[v1 已核]` | **可抄·结构** | **未实现**：`grep -rn -F 'fringe' references/ scripts/ SKILL.md contracts/` 零命中；`已会` 虽有 68 处命中（`grep -rn -F '已会' references/ scripts/ SKILL.md` 按文件分布：handout-layout 23 / progress_check 13 / verify_explanation 7 / ltw_parse 6 / teaching 6 / workflow 4 / data 3 / kp_sort 2 / assessment 2 / prereq_check 1 / routing 1），但全部是**输入侧标注或支持级判定**（`references/data.md:84` 的摸底标注、`references/handout-layout.md:679` 的 L3 支持级），**没有任何一处是「判分后产出两张清单」这个输出物**。 |
| 前置图由专家回答**成对蕴含问题**推出 | `Suppose that a student is not capable of solving problem p. Could this student nevertheless solve problem p′?` `[v1 已核]` | **可抄·结构** | **未实现**：这是**前置边怎么来的**唯一可操作方法，本仓只规定「前置列填 KP 编号」，没规定「怎么问出这条边」 |
| 20–30 题定位万亿状态 | 见 §1.4 | **不可迁移** | 无选题器、无跨学员数据 |

**不可迁移的产品优势**：数十亿交互数据训练的选题器 + 26 年积累的题库。**v1 把这条误判为「可抄」，是本轮最需要修正的一条。**

#### 2.2.3 Carnegie Learning / Cognitive Tutor

| 机制 | 一手证据 | 判定 | 本技能能否实现 |
|---|---|---|---|
| **model tracing**：沿学员自己的解题路径逐步跟随，含 buggy production | Koedinger 原文 `[v1 已核]` | **可抄·话术** | **已部分实现**：`references/teaching.md:197-206` 的错因六分类（未教/遗忘/误解/过度泛化/技巧性…）就是 buggy rule 的弱化版；但没有「沿步骤逐步跟随」的结构化判分（当前按得分点整体判） |
| **knowledge tracing**：每条 production 的掌握概率 | 同上 | **不可迁移** | 单学员无标定，见 §1.2 |

#### 2.2.4 Duolingo

| 机制 | 一手证据 | 判定 | 本技能能否实现 |
|---|---|---|---|
| HLR：半衰期回归 | ACL 2016 论文 `[v1 已核]` | **不可迁移** | 需大量学员数据；2026 workshop 论文已指出其特征集过小 `[v1 已核]` |
| Birdbrain：同时建模「学员能力」与「题目难度」 | 官方白皮书 `[v1 已核]` | **可抄·结构（双向分离）** | **已实现**：本仓 S/D 双参数就是「记忆强度 × 材料难度」的同类分离。**这是 v1 已抓到、但没点明的一条** |
| 每天 10 亿+ 练习训练 | 白皮书自述 `[v1 已核]` | **不可迁移** | — |

#### 2.2.5 Anki / FSRS

| 机制 | 一手证据 | 判定 | 本技能能否实现 |
|---|---|---|---|
| DSR 三变量 + 21 默认参数 | `[一手：https://raw.githubusercontent.com/wiki/open-spaced-repetition/awesome-fsrs/The-Algorithm.md → FSRS-6 默认参数数组]` | **可抄·结构** | **可实现**：见 §6 的完整替换规格与实测差异 |
| optimizer 个性化拟合 | `[一手：fsrs4anki tutorial.md → "400 in Anki 24.04, 1000 in older versions"]` | **不可迁移** | 私人家教首月达不到 400 条复习 |
| 同会话重复抑制（同日重复答对不涨 S） | Anki 的 learning steps 机制 `[v1 已核]` | **可抄·结构** | **已实现但只覆盖 elapsed=0**，见 §6.3 的实测缺陷 |

#### 2.2.6 中国厂商（松鼠 AI / 洋葱 / 作业帮）

`[v1 已核]` 无同行评审或官方技术文档 → **整列不可迁移**，不作依据。本次复核未推翻该结论。

### 2.3 矩阵汇总（给 D4 直接用）

| 机制 | 判定 | 本技能状态 | 建议动作 |
|---|---|---|---|
| 不代答 | 可抄·结构 | 已实现 | 保持 |
| 生成题标 unverified、不进判分 | 可抄·结构 | **未实现** | 加字段 + 一条 eval |
| KP 前置图 | 可抄·结构 | 半实现（有字段、无消费） | **最高优先级**，见 §1.3 |
| outer fringe（已会 / 现在能学） | 可抄·结构 | **未实现** | 加一个只读子命令 |
| 成对蕴含问题生成前置边 | 可抄·结构 | **未实现** | 写进 S2 步骤 |
| model tracing（逐步跟随） | 可抄·话术 | 半实现（错因分类） | 可选增强 |
| 能力 × 难度双向分离 | 可抄·结构 | 已实现（S/D） | 保持 |
| FSRS 默认参数 | 可抄·结构 | 未实现（自研） | 见 §6 |
| FSRS optimizer | 不可迁移 | — | **明确不写** |
| KT / IRT / DINA / HLR / Birdbrain 模型 | 不可迁移 | — | **明确不写** |

---

## 3. 课程标准 → 验收项草案（重做协议要求 2）

### 3.1 中国课标：可操作化的只有两层

`[一手：http://www.moe.gov.cn/jyb_xwfb/gzdt_gzdt/s5987/202204/t20220421_620068.html]` 原文：

> 各门课程基于培养目标，将党的教育方针具体化细化为学生核心素养发展要求……结合课程内容，**依据核心素养发展水平，提出学业质量标准**……通过**增加学业要求、教学提示、评价案例**等，增强了指导性。

`[一手：http://www.moe.gov.cn/srcsite/A26/s8001/202006/t20200603_462199.html]` 原文：

> 普通高中课程方案以及思想政治、语文、历史和生物学课程标准修订涉及前言及正文部分，**其它学科课程标准修订仅涉及前言部分**。

**两条推论**：
1. 2022 义教课标可操作化的只有**「学业质量标准」这一层**（水平描述语），核心素养本身不可直接判定。
2. 2017 高中课标 2020 修订对多数科目**只改前言**——所以「2020 修订版」在教学内容上与 2017 版一致，引用时不必区分版本，但**必须写明引用的是哪一版**。

**不能推出的**：课标没有给「几道题算过」。任何把课标直接映射成 `a/b` 通过线的做法都是本技能的工程取舍，不是课标要求。

### 3.2 国际标准：只有 AP blueprint 是可直接抄的矩阵

`[一手：https://apcentral.collegeboard.org/courses/ap-physics-1]` 实际页面结构（本次逐字抓取）：

**表 A：单元 × 考试权重**

| Unit | Exam Weighting (Multiple-Choice Section) |
|---|---|
| Unit 1: Kinematics | 10%–15% |
| Unit 2: Force and Translational Dynamics | 18%–23% |
| Unit 3: Work, Energy, and Power | 18%–23% |
| Unit 4: Linear Momentum | 10%–15% |
| Unit 5: Torque and Rotational Dynamics | 10%–15% |
| Unit 6: Energy and Momentum of Rotating Systems | 5%–8% |
| Unit 7: Oscillations | 5%–8% |
| Unit 8: Fluids | 10%–15% |

**表 B：技能（science practice × skill）× 题型 × 权重**

| Practice / Skill | MCQ 权重 | FRQ 权重 |
|---|---|---|
| 1.A Create diagrams, tables, charts, or schematics | N/A | 20%–35% |
| 1.B Create quantitative graphs | N/A | （同属 Practice 1 区间） |
| 2.A Derive a symbolic expression | 15%–20% | 30%–40% |
| 2.B Calculate or estimate an unknown quantity | 20%–25% | （同属 Practice 2 区间） |
| 2.C Compare physical quantities | 10%–15% | — |
| 2.D Predict new values | 10%–15% | — |
| 3.A Create experimental procedures | N/A | 35%–45% |
| 3.B Apply a law/definition/model to make a claim | 20%–25% | — |
| 3.C Justify or support a claim using evidence | 5%–10% | — |

**这是 blueprint 最可抄的形态：不是知识点清单，而是「技能 × 题型 × 权重区间」的矩阵，且权重是区间不是点值。** 区间的作用是给命题留自由度，同时让「实际分布是否偏离蓝图」可判定。

**CEFR / ACTFL / NGSS 的定位**（`[一手：NGSS three-dimensional-learning 页可读；CEFR/ACTFL 官方页仅得导航骨架]`）：三者的水平用**描述语**写，不给权重。它们只能提供「水平刻度的措辞」，不能提供「考什么、占多少分」。**所以：蓝图容器抄 AP，水平措辞抄 CEFR/课标。**

### 3.3 AP 蓝图模板（可填，直接给 S5 用）

```markdown
## 结课蓝图（能力—任务—评分点）
- 目标程度：<取自 progress.md「目标程度」>
- 达标线：<a/b，写进文件头「目标线：a/b」>

### 表 A 覆盖权重
| 章/节（KP 组） | 目标权重区间 | 实际题数 | 实际占比 | 是否在区间 |
|---|---|---|---|---|
| 第 1 章（KP-01-*） | 20%–30% |  |  |  |

### 表 B 技能 × 题型 × 权重
| 技能（取自本节「关键能力」C1–C3） | 题型（解答/判定/迁移/复述） | 目标权重区间 | 实际占比 | 是否在区间 |
|---|---|---|---|---|
| C1 <能力名> | 解答 | 30%–40% |  |  |

### 表 C KP → 评分点映射（机器可判的核心）
| KP | 题号 | 评分点（可独立判 0/1） | 分值 | 目标档位 L1–L4 |
|---|---|---|---|---|
| KP-03-08 | 题 2 | 「先判定适用条件再代入」这步 | 2 | L3 |
```

**自检规则（4 条，全部可机检）**：
1. **权重区间归一化**：表 A 各区间下界之和 ≤ 100% ≤ 上界之和；不满足 → 蓝图非法。
   `[实测：拿 AP Physics 1 的表 A 验算]` 下界和 = 10+18+18+10+10+5+5+10 = **86**；上界和 = 15+23+23+15+15+8+8+15 = **122**；86 ≤ 100 ≤ 122 → 通过。这条规则不是拍脑袋，是**在真实 blueprint 上验算过的**。
2. **实际分布落在区间内**：每行「实际占比」∈ 该行区间；越界 → 报偏差，不静默。
3. **每个纳入 KP 至少 1 个评分点**：表 C 的 KP 集合 ⊇ 课程体系纳入目行集合（`状态 ∈ {未讲, 已讲}`）。
4. **评分点不是题面**：表 C 的「评分点」列必须描述一个可独立判 0/1 的步骤或断言，不能写「题 2 考 KP-03-08」。

### 3.4 四档水平映射（修正 v1）

v1 §3.3 的四档表是**工程化产物**，不是任何官方分级。v2 保留它，但把「判据」从「学员产出必须满足」改成**「证据形式绑定」**——因为只有证据形式是机器可判的：

| 档位 | 唯一允许的证据形式 | 判 0/1 的判据 | 不能推出什么 |
|---|---|---|---|
| L1 识记 | 填空 / 指认 / 配对 | 与答案键逐字或同义匹配 | 不能推出「会用」 |
| L2 理解 | 用自己的话解释（转写） | 覆盖 ≥N 个关键点且无事实性错误 | 不能推出「能迁移」 |
| L3 应用 | 解答题（含步骤） | 每个评分点独立判 0/1，合计达线 | 不能推出「会判定何时用」 |
| L4 分析/迁移 | 变式题 / 错因诊断 | 骨架不变（skeleton_id 相同）且结论正确；或指出具名误区 | 不能推出「长期保持」 |

**关键纪律**：**混档给分是当前最容易出的问题**——用 L3 的题证明 L1 的掌握，既浪费题也没信息量。表 C 的 `目标档位` 列就是防这个。

---

## 4. 题组设计规则（重做协议要求 3）

> v1 只描述了「例题—练习—复习」「Kumon 微阶梯」「CPA 序列」三个现象。本节把它们压成**可执行的题组字段与判定规则**。

### 4.1 例题—练习—复习 → 「同母题三题组 + 撤架时机」

**已核的事实**：
- `[一手：Kumon]` `when they get stuck they look at the hints and examples incorporated in the worksheets` —— 例子是**嵌在练习题里的**，不是单独一章。
- `[v1 已核]` 示范先行 / 工作样例有实证；但**不能推出「第二次必撤示例」**（`references/ops.md:160` 已写这条边界）。
- `[一手：本仓 references/teaching.md:326-336]` 已实现「完整工作样例 → 补全示例 → 独立题 → 迁移题」的渐撤，且按**本项技能的独立成功证据**撤，不按出现次数。

**可执行规则（三条）**：
1. **一组的定义**：同一 `skeleton_id`（母题）下的 3 题 = 一组。第 1 题必须是**完整工作样例**（全部步骤 + 最终答案），第 2 题挖空关键步（重建型），第 3 题独立解。
2. **撤架判据**：第 1 题不需要「先做题」——它是示范。第 2、3 题是否给支架，看**本项技能**的独立成功证据（已有规则），不看这是第几次遇到。
3. **不同 `skeleton_id` 不算变式**：只有同母题才叫「变式」，否则是新题。这条把 v1 的「变式真变」从主观判断变成可 diff 的字段。

### 4.2 Kumon 微阶梯 → 「起点必须在能独立完成的水平」

**已核的原文**：`comfortable starting point that is suitable for each student's level of ability, without taking their age or grade level into consideration`；`students learn by doing the worksheets independently without being taught`。

**可迁移的**：**起点校准**——新 KP 的首练题必须落在「学员当前能独立完成」的难度，而不是「课程名义进度」对应的难度。
**不可迁移的**：无限细的阶梯（Kumon 的教材是几十年编出来的），以及「不教、只做」的模式（本技能的红线要求先教后练）。

**可执行规则**：
- 新 KP 首练题的难度档 = 该 KP 在 S1 摸底中「已会」或伺服 >90% 的档位；无摸底证据时取最低档。
- 本仓 `references/assessment.md:119-132` 的难度伺服（>90% 加难 / 70–90% 保持 / <70% 降难）已覆盖「运行中的调节」，**缺的是「首次进入时的起点」**。

### 4.3 CPA 序列 → 「表征字段」，不是「三阶段流程」

**已核的原文**：`[一手：https://nel.moe.edu.sg/…/using-concrete-pictorial-abstract--cpa--approach]` `The Concrete-Pictorial-Abstract (CPA) approach provides a structure for planning learning experiences that use physical and visual aids … progresses from using concrete and familiar materials to pictorial representations and then to abstract symbolic representations.`

**可迁移的**：**同一 KP 至少两种表征，且要求互译**（`references/subjects-math.md:131-133` 已有「图 → 表 → 式」优先级，但只对数学群生效，且不是字段）。
**不可迁移的**：「必须走实物→图→符号」的固定顺序——这是低龄数学的经验，成人/进阶学员按专长反转可跳步（`references/teaching.md:336` 已有该原则）。

**可执行规则**：题组内同一 KP 至少出现 2 种表征；至少 1 题要求**互译**（把文字翻成图 / 把图写成式）。这条只对「确有多种表征」的 KP 生效，纯文本概念不硬加。

### 4.4 题组 schema 草案（5 字段 + 判定）

`[一手：本仓 references/assessment.md:15-63 的题组模板当前只有 题面/关键能力/作答与判分/复述清单/参考答案 五个区块]`

**先说一个命名陷阱（实测）**：`tier` 这个词**已经被占用**——`references/handout-layout.md:726` 用它表示**讲义单元的支持级**（【本节最小必需】/【选学·后期必用】/【参照】），并由 `scripts/verify_explanation.py` 的 `W-NO-TIER`（`references/ops.md:144`）机检。所以题组的梯度字段**不能叫 `tier`**，否则两个语义撞车。本文件改用 `ladder`。

| 字段 | 取值 | 判定规则（可机检） |
|---|---|---|
| `ladder` | 同型巩固 / 微变 / 变形 / 综合 | 组内覆盖 ≥3 档且按此序排列；`综合` 档必须跨 ≥2 个 KP |
| `repr` | 实物 / 图 / 符号 / 文字 | 同 KP ≥2 种；至少 1 题标「互译」 |
| `variation` | 无 / 条件变 / 结论变 / 情境变 | `变形` 档 ≥1 条非「无」；同组内**一次只变一维**（对齐 R43） |
| `skeleton_id` | 母题编号 | 同组内相同才叫「变式」；不同 → 视为新题，不计入变式证据 |
| `target_level` | L1–L4 | 与 §3.4 的证据形式绑定；题面形式与档位不符 → 判不合格 |

**为什么是这五个而不是更多**：每一个都对应一条**已有的、但当前无法判定的规则**——`ladder` 对应「递进」、`repr` 对应 CPA、`variation` 对应 R43「一次一维」、`skeleton_id` 对应「变式真变」、`target_level` 对应「混档给分」。**加字段不是为了更全，是为了让五条已有规则从「口头要求」变成「可 diff」。**

**命名纪律（给实现者的提醒）**：加字段前先 `grep` 全仓确认不撞已有 token。本轮就撞了 `tier` 一个；`repr` / `variation` / `skeleton_id` / `target_level` 在 `references/` `scripts/` `contracts/` 均零命中（`grep -rn -E 'repr|variation|skeleton_id|target_level'`），可安全启用。

---

## 5. 明确不做什么（重做协议要求 4）

> 每条都给「为什么做不到」，不给「暂不考虑」。

| # | 不做什么 | 为什么做不到 | 证据 |
|---|---|---|---|
| N1 | **IRT**（项目反应理论） | 题目参数与能力参数需同时估计，需跨学员样本；单学员下参数不可识别 | `[v1 已核]` §6；`[推导]` §1.2 |
| N2 | **BKT / DKT / DKVMN / SAKT** | 需在大量历史学员上训练；新学员冷启动显著劣化 | `[v1 已核]` Bhattacharjee & Wayllace 2025 |
| N3 | **DINA 等 Q 矩阵认知诊断** | 需跨学员标定题目参数；单学员下等价于手工 Q 矩阵 + 规则 | `[v1 已核]` §6 |
| N4 | **FSRS optimizer** | 官方教程写明 400 条（Anki 24.04）/ 1000 条（更早）复习才可拟合；私人家教首月达不到 | `[一手：fsrs4anki tutorial.md 原文]` |
| N5 | **输出「你有 73% 概率掌握」** | 单学员场景下该数字从未被校准；BKT 参数会语义退化 | `[v1 已核]` Doroudi & Brunskill 2017 |
| N6 | **学习风格适配** | 无证据基础 | `[v1 已核]` Pashler 2008 |
| N7 | **「20–30 题定位万亿状态」** | 无选题器、无跨学员训练数据；数学上需 >1 bit/题 | `[推导]` §1.4 |
| N8 | **自适应选题（CAT）** | 需题目难度/区分度标定；本技能题库是现场生成的 | `[推导]` 同上 |
| N9 | **跨会话「能力雷达图」数值** | 几十道题的样本，置信区间比图形本身大 | `[v1 已核]` §6.1 |
| N10 | **主动触达（复访/推送）** | 是宿主调度能力，prompt 型 skill 无代码在会话间运行 | 地图 #33「Out of scope」已判 |
| N11 | **抄 ALEKS 的「almost always correct」断言** | 那是产品自述，无独立复现 | `[一手：aleks.com/about_aleks 原句，产品自述]` |

---

## 6. 实测发现：本仓调度器与 FSRS-6 的真实差异

> 这一节不是文献结论，是**用本仓脚本真跑出来的**。它给 D4（要不要换 FSRS）提供决策依据。
>
> **可复现**：FSRS-6 一侧的计算脚本是 `docs/research/fsrs_lite_probe.py`（一次性探针，与 `docs/research/` 同被 .gitignore 忽略）。它与 py-fsrs 6.3.2 的 `fsrs/scheduler.py` 逐函数对照过：`_DECAY = −parameters[20]`、`_FACTOR = 0.9**(1/_DECAY) − 1`、`_initial_difficulty`、`_next_difficulty`（含 linear damping 与 mean reversion）、`_next_recall_stability`、`_next_forget_stability`（取 long-term 与 short-term 的 **min**）、`_short_term_stability`、`_clamp_difficulty/stability`。**唯一已知的结构差异**：本探针对 mean reversion 的目标值 `D₀(4)` 先夹到 [1,10] 再参与加权，py-fsrs 用未夹的 −4.7716；`[实测：逐值比对，D 偏差恒为 5.77e-03]`——不影响任何结论，但如实记录。`[实测：5 组序列逐点比对，S 偏差 ≤5.00e-04（来自探针输出的 3 位小数取整），D 偏差 ≤4.75e-04（取整后）]`

### 6.1 两套算法的结构差异

| 维度 | 本仓 `scripts/scheduler.py` | FSRS-6 |
|---|---|---|
| 公式来源 | 自研 `[一手：scripts/scheduler.py:48-60 公式契约]` | `[一手：awesome-fsrs wiki The-Algorithm.md]` |
| 状态变量 | S（天）+ D（1–5，0.5 粒度） | S（天）+ D（1–10，连续） |
| 「R」的语义 | `elapsed/S` 夹在 [0.25, 2.0] 的**相对时间** `[一手：scripts/scheduler.py:203-205]` | `(1+factor·t/S)^(−w20)` 的**回忆概率** |
| 失败档 | `S' = max(1.0, S·0.3)`，与 elapsed 无关 | 由 D、S、R 共同决定（post-lapse stability） |
| 间隔上限 | 365 天 | 默认 36500 天 |
| 舍入 | `int(x+0.5)` 四舍五入 `[一手：scripts/scheduler.py:59]` | Python `round()`（银行家舍入） |
| 常数 | 契约 `contracts/rules.json:159-184` | 21 个默认参数（公开、可复现） |

### 6.2 同一复习序列下的分叉（实测）

`[实测：依次调用 `python -B scripts/scheduler.py next-interval …`，每次都在到期日复习、grade=good；FSRS-6 用默认参数、desired_retention=0.9 计算]`

| 复习日 | 本仓 S | 本仓间隔 | FSRS S | FSRS 间隔 |
|---|---|---|---|---|
| 第 0 天（新卡） | 3.00 | 3 天 | 2.31 | 2 天 |
| 第 3 天 | 6.60 | 7 天 | 13.83 | 14 天 |
| 第 17 天 | 19.60 | 20 天 | 56.93 | 57 天 |
| 第 74 天 | 58.22 | 58 天 | 196.02 | 196 天 |
| 第 270 天 | 172.91 | 173 天 | 585.46 | 585 天 |

**读法**：两者**形状相似但尺度差约 3 倍**——本仓更保守。这不是「谁对」，而是「两套参数对应不同的目标保持率」。本仓没有 `desired_retention` 这个概念，所以无法回答「我承诺的保持率是多少」。**这是换 FSRS 最实质的理由，不是精度。**

### 6.3 已复现的缺陷：连续日复习把 S 推到上限

**复现命令**（新卡起，连续 12 天每天 grade=good，`--last`/`--today` 相邻一天）：

```
python -B scripts/scheduler.py next-interval --grade good --new-card --last 2026-11-10 --today 2026-11-10
python -B scripts/scheduler.py next-interval --grade good --stability 3 --difficulty 3 --last 2026-11-10 --today 2026-11-11
…（逐日重复）
```

`[实测输出摘要]`

| 天数 | 本仓 S | 本仓下一间隔 | FSRS-6 S（同序列） | FSRS 间隔 |
|---|---|---|---|---|
| 1 | 3.00 | 3 天 | 2.31 | 2 天 |
| 2 | 5.06 | 5 天 | 7.32 | 7 天 |
| 5 | 21.61 | 22 天 | 20.63 | 21 天 |
| 8 | 92.31 | 92 天 | 36.47 | 36 天 |
| 10 | 243.01 | 243 天 | 43.95 | 44 天 |
| 11 | **365.00（撞上限）** | 365 天 | 47.61 | 48 天 |
| 12 | 365.00 | 365 天 | 51.23 | 51 天 |

**根因**：`R = clamp(elapsed/S, 0.25, 2.0)` 的**下限 0.25 是一个常数地板**。只要 `elapsed/S < 0.25`，成功档的涨幅就恒为 `grade_base × (1 + 0.35×(0.25−1)) × (1.3 − 0.1D)`；good 档在 D=3 时 = `2.2 × 0.7375 × 1.0 ≈ 1.62`，即**每次复习至少涨 62%**，与「这次复习比应复习时间早多少」无关。

**这与脚本自己的意图矛盾**：`scripts/scheduler.py:215-218` 明写「同会话重复抑制……否则一天内反复刷题会把 massed practice 误记成长期保持」，但该抑制只在 `elapsed == 0` 生效；`elapsed = 1` 且 S 较大时完全绕过。

**对照 FSRS-6**：S=100、elapsed=1 时只涨 3.2%（R=0.9985）；本仓涨 62%。FSRS 的涨幅随 `elapsed→0` 收敛到 1，本仓收敛到 1.62。

**影响面**：任何「隔天复习一遍」的学习节奏，10 天内就会把条目推到 365 天上限，此后该条目实际上退出了复习队列。**这不是理论风险，是脚本当前行为。**

### 6.4 换 FSRS 的迁移成本（给 D4 的估算）

| 项 | 现状 | 换成 FSRS-6 需要改什么 | 风险 |
|---|---|---|---|
| 状态字段 | `S`, `D`（1–5） | D 需映射到 1–10（线性 `1+(d−1)×9/4`）；已有卡需一次性换算 | 中：换算后首次复习的间隔会跳（S 语义同为「天」，可直接沿用） |
| 契约 | `contracts/rules.json:159-184` 十项常数 | 换成 21 个权重 + `desired_retention` | 低：纯常量替换 |
| 同会话抑制 | `elapsed==0` 特判 | FSRS 有 short-term stability 公式（`S' = S·e^{w17(G−3+w18)}·S^{−w19}`），但**仍建议保留显式抑制**，理由见 §6.3 | 中 |
| 舍入 | `int(x+0.5)` | 保持本仓舍入，不抄 Python `round()` | 低 |
| 失败档 | `S·0.3` | 换 post-lapse 公式（依赖 D、S、R） | 低 |
| 上限 | 365 天 | 保持 365（不要抄 36500） | 低 |
| 可解释性 | 常数是经验值 | 可声称「参数来自公开可复现的社区默认值」 | — |

**净判断（这是判断，不是文献结论）**：换 FSRS-6 的**收益是可核对性与「保持率」这个可调旋钮**，不是精度；**成本是一次 D 字段迁移 + 契约替换**。而 §6.3 的缺陷**无论换不换都要修**——因为它是「下限夹紧」的设计问题，FSRS 的公式里没有这个地板。

---

## 7. 未核实清单（不假装已解决）

- 课标「了解/理解/掌握/运用」行为动词层级的原文表述。
- 课标「学业质量水平 2/4 ↔ 合格考/等级考」的原文对应。
- Anki 手册 optimizer「requires several reviews」原句（本次抓取未取到，沿用 v1）。
- IB Diploma 官方 subject brief 的评估权重。
- NIE 2015 CPA 溯源论文全文（PDF 抓取失败）。
- CEFR Companion Volume 与 ACTFL Guidelines 的正文（官方页仅得导航骨架，只有 v1 的元数据级证据）。
- ALEKS 的「20–30 题」与「trillions of states」之间，官方没有给出选题器的任何技术细节——**本文件 §1.4 的推断是信息论推论，不是 ALEKS 的说明**。

---

## 8. 对下游票的直接影响

| 下游票 | 本文件给它的输入 |
|---|---|
| **D4 学员模型（#37）** | ① 前置图是「6 题能否定位状态」的前提（§1.3），优先级高于调度器；② outer fringe 可实现且零统计（§2.3）；③ 前置边的生成方法是「成对蕴含问题」（§2.2.2）；④ 「不做 IRT/BKT/DKT/DINA」有数学依据而不只是文献依据（§5 N1–N3）；⑤ 调度器有 §6.3 的实测缺陷，换不换 FSRS 都要修 |
| **D1 验收轴（#46）** | 蓝图矩阵可作「效果轴」的机器可读容器（§3.3），但**当前 `progress_check.py:1495` 只查「KP 编号是否出现在文件文本里」**，等于把「题面提到」当成「覆盖」——与 `references/workflow.md:309` 自己写的「仅题面提到该 KP 不算映射」冲突 |
| **D7 度量口径（#36）** | 四档证据形式绑定（§3.4）可直接当「测什么」的定义；「混档给分」是当前最易出的度量污染 |
| **D5 知识产物（#38，已关闭）** | 无冲突：本文件不涉及卡片/图的产出形态 |
| **范围封口（#41）** | §5 的 N1–N11 可直接抄进「不做什么」清单 |

---

## 9. 一句话总结

**一个 prompt 型教学 agent 在「1 个学员 + 每节 6 题」的约束下，能抄的只有四样：KST 的「前置图 + 两张清单」、model tracing 的错因话术、FSRS 的默认参数、AP blueprint 的「技能 × 题型 × 权重」矩阵。** 其余——ALEKS 的 30 题选题器、KT/IRT/DINA/HLR 的概率模型、Kumon 的无限细阶梯——要么数学上不可能，要么依赖本技能拿不到的跨学员数据。而前置图不是可选项：**没有它，6 道题在信息论上定位不了这一节的状态，后面所有「掌握判定」都建在一个定位不了的样本上。**
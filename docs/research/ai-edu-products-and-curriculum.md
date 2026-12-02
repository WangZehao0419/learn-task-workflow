# AI 教育产品的成熟架构 + 学科教学法与课程标准（外部一手调研）

> **调研日期**：2026-11-09（Asia/Shanghai）
> **状态**：已完成。全文按三档标注证据强度——〔已核实〕= 我抓取了该页/该 PDF 正文并读到原句；〔部分核实〕= 只拿到元数据或搜索摘要，未读全文；〔未核实〕= 检索后仍无一手来源，不得当结论使用。
> **用途**：为 learn-task-workflow（prompt 型教学 agent）判断「哪些成熟架构值得抄、哪些是伪需求、哪些课程标准能直接变成判分规则」。只做外部对照，不写实施方案。
> **方法口径**：优先官方文档、原始论文、开放仓库源码；百科、博客、厂商营销稿一律降级为线索。凡出现「未核实」处，代表该断言在技能里不得作为事实引用。

**阅读顺序建议**：只看结论看 §10；想知道结论从哪来按 §1–§6 顺读；关心「哪些流行说法不能用」直接跳 §7（含 §7.3 对本文件自身的方法学批评）。

## 已查范围与来源清单

| # | 来源 | URL / DOI | 级别 | 访问日期 |
|---|---|---|---|---|
| 1 | Khanmigo 官方站（tutor 定位与安全表述） | https://www.khanmigo.ai | 产品官方（已抓全文） | 2026-11-09 |
| 2 | Khan Academy 官方视频页（生成锚定既有练习/视频） | https://www.khanacademy.org/college-careers-more/khanmigo-for-students/ | 官方文档（仅摘要） | 2026-11-09 |
| 3 | Falmagne, Cosyn, Doignon, Thiéry《The Assessment of Knowledge, in Theory and in Practice》 | https://www.aleks.com/about_aleks/Science_Behind_ALEKS.pdf | 一手论文（厂商托管，已抓全文） | 2026-11-09 |
| 4 | Cosyn, Uzun, Doble, Matayoshi (2021)《A practical perspective on knowledge space theory: ALEKS and its data》J. Math. Psych. | 10.1016/j.jmp.2021.102512 | 同行评审（仅元数据） | 2026-11-09 |
| 5 | Koedinger《Cognitive Tutors as Modeling Tool and Instructional Model》 | https://www.andrew.cmu.edu/course/85-412/readings/koedinger.pdf | 一手论文（已抓全文） | 2026-11-09 |
| 6 | Anderson, Corbett, Koedinger, Pelletier (1995)《Cognitive Tutors: Lessons Learned》JLS 4(2) | 经来源 5 引用 | 同行评审（未见原文） | 2026-11-09 |
| 7 | Corbett & Anderson《Knowledge tracing: Modeling the acquisition of procedural knowledge》UMUAI 4:253–278 | 10.1007/BF01099821 | 同行评审（仅元数据） | 2026-11-09 |
| 8 | Settles & Meeder (2016)《A Trainable Spaced Repetition Model for Language Learning》ACL | 10.18653/v1/P16-1174；https://research.duolingo.com/papers/settles.acl16.pdf | 同行评审（已抓全文） | 2026-11-09 |
| 9 | Freeman, Kittredge, Wilson, Pajak (2023)《The Duolingo Method》 | https://duolingo-papers.s3.amazonaws.com/reports/Duolingo_whitepaper_duolingo_method_2023.pdf | 厂商研究白皮书（已抓全文） | 2026-11-09 |
| 10 | Ilídio et al. (2026)《Revisiting Half-Life Regression...》PMLR 339:217–227 | https://proceedings.mlr.press/v339/ilidio26a.html | 同行评审 workshop（已抓摘要） | 2026-11-09 |
| 11 | Woźniak (1990)《Optimization of Learning》SM-2 原始描述 | https://super-memory.com/english/ol/sm2.htm | 一手（已抓全文） | 2026-11-09 |
| 12 | FSRS 算法规范 wiki（FSRS-5/6 公式与默认参数） | https://github.com/open-spaced-repetition/awesome-fsrs/wiki/The-Algorithm | 开源仓库文档（已抓） | 2026-11-09 |
| 13 | py-fsrs（Python 实现，pip install fsrs） | https://github.com/open-spaced-repetition/py-fsrs | 开源仓库源码（已抓 README） | 2026-11-09 |
| 14 | Su, Ye, Nie, Cao, Chen (2023)《Optimizing Spaced Repetition Schedule by Capturing the Dynamics of Memory》IEEE TKDE | 10.1109/TKDE.2023.3251721 | 同行评审（仅元数据） | 2026-11-09 |
| 15 | Anki Manual — Deck Options / FSRS | https://docs.ankiweb.net/deck-options.html | 产品官方文档（已抓） | 2026-11-09 |
| 16 | fsrs4anki 教程（各版本优化所需复习量） | https://github.com/open-spaced-repetition/fsrs4anki/blob/main/docs/tutorial.md | 开源仓库文档（仅摘要） | 2026-11-09 |
| 17 | ankitects/anki Issue #3094（优化门槛可降至 16 次） | https://github.com/ankitects/anki/issues/3094 | 仓库讨论（已抓，未评审） | 2026-11-09 |
| 18 | 教育部《义务教育课程方案和课程标准（2022年版）》 | http://www.moe.gov.cn/jyb_xwfb/gzdt_gzdt/s5987/202204/t20220421_620068.html | 官方（已抓全文） | 2026-11-09 |
| 19 | 教育部关于印发普通高中课程方案和课程标准（2017年版2020年修订）的通知 | http://www.moe.gov.cn/srcsite/A26/s8001/202006/t20200603_462199.html | 官方（已抓全文） | 2026-11-09 |
| 20 | 教育部基础教育教学指导委员会《中小学人工智能通识教育指南（2025年版）》转载全文 | https://www.cernet.edu.cn/xxh/focus/zc/202505/t20250513_2667990.shtml | 官方文本转载（仅摘要） | 2026-11-09 |
| 21 | Council of Europe (2020) CEFR Companion Volume | https://rm.coe.int/common-european-framework-of-reference-for-languages-learning-teaching/16809ea0d4 | 官方标准（仅元数据） | 2026-11-09 |
| 22 | ACTFL Proficiency Guidelines 2024 发布通告 | https://www.actfl.org/news/revised-actfl-proficiency-guidelines-released | 官方标准（仅摘要） | 2026-11-09 |
| 23 | NGSS — Three Dimensional Learning | https://www.nextgenscience.org/three-dimensional-learning | 官方标准（仅摘要） | 2026-11-09 |
| 24 | College Board AP Physics 1（按技能给出 MCQ/FRQ 考试权重） | https://apcentral.collegeboard.org/courses/ap-physics-1 | 官方考试蓝图（仅摘要） | 2026-11-09 |
| 25 | Gu, Huang & Gu (2017)《Theory and Development of Teaching Through Variation in Mathematics in China》 | 10.1007/978-94-6300-782-5_2 | 同行评审书章（仅元数据） | 2026-11-09 |
| 26 | Polya《How to Solve It》 | 10.1515/9781400828678（1945 初版另有 10.2307/j.ctvc773pk） | 一手专著（仅元数据） | 2026-11-09 |
| 27 | Swain (2005)《The Output Hypothesis: Theory and Research》 | 10.4324/9781410612700-38 | 同行评审书章（仅元数据） | 2026-11-09 |
| 28 | Charlin, Tardif, Boshuizen (2000)《Scripts and Medical Diagnostic Knowledge》Academic Medicine | 10.1097/00001888-200002000-00020 | 同行评审（仅元数据） | 2026-11-09 |
| 29 | Doroudi & Brunskill (2017)《The Misidentified Identifiability Problem of BKT》EDM | https://www.cs.cmu.edu/~shayand/papers/EDM2017.pdf | 同行评审（已抓全文） | 2026-11-09 |
| 30 | Bhattacharjee & Wayllace (2025)《Cold Start Problem: KT Models with New Students》 | https://arxiv.org/abs/2505.21517 | 预印本（已抓摘要） | 2026-11-09 |
| 31 | Abdelrahman, Wang, Najar《Knowledge Tracing: A Survey》 | https://arxiv.org/abs/2201.06953 | 综述预印本（仅元数据） | 2026-11-09 |
| 32 | VanLehn (2011)《The Relative Effectiveness of Human Tutoring, ITS, and Other Tutoring Systems》ERIC EJ946764 | 10.1080/00461520.2011.611369 | 同行评审（已抓摘要全文） | 2026-11-09 |
| 33 | Kulik & Fletcher (2016)《Effectiveness of ITS: A Meta-Analytic Review》RER，ERIC EJ1090502 | 10.3102/0034654315581420 | 同行评审（已抓摘要） | 2026-11-09 |
| 34 | Macnamara, Hambrick, Oswald (2014)《Deliberate Practice and Performance: A Meta-Analysis》Psych Sci | 10.1177/0956797614535810 | 同行评审（已抓摘要） | 2026-11-09 |
| 35 | Sisk et al. (2018)《Growth Mind-Sets... Two Meta-Analyses》Psych Sci | 10.1177/0956797617739704 | 同行评审（已抓摘要） | 2026-11-09 |
| 36 | Pashler, McDaniel, Rohrer, Bjork (2008)《Learning Styles: Concepts and Evidence》PSPI | 10.1111/j.1539-6053.2009.01038.x | 同行评审（已抓摘要） | 2026-11-09 |
| 37 | Bergeron (2017)《How to Engage in Pseudoscience with Real Data: A Criticism of Hattie》MJE，ERIC EJ1150889 | https://eric.ed.gov/?id=EJ1150889 | 同行评审评论（已抓摘要） | 2026-11-09 |
| 38 | NIE《The Mathematics Educator》2015 CPA 溯源调查 | https://math.nie.edu.sg/wkho/Research/My%20publications/Math%20Education/Yew%20Hoong%20et%20al%20(Final).pdf | 同行评审（**抓取失败**） | 2026-11-09 |
| 39 | 新加坡 MOE NEL 门户：CPA 方法 | https://nel.moe.edu.sg/la/numeracy/how-can-you-do-it-/using-concrete-pictorial-abstract--cpa--approach | 官方（仅摘要） | 2026-11-09 |
| 40 | ALEKS/McGraw-Hill 支持页：Knowledge Check 约 20–30 题 | https://www.mheducation.com/prek-12/support/knowledge/what-is-a-knowledge-check.html | 产品官方（仅摘要） | 2026-11-09 |
| 41 | Woźniak《The true history of spaced repetition》（SM-1/SM-2 沿革） | https://www.supermemo.com/en/blog/the-true-history-of-spaced-repetition | 一手（作者自述，仅摘要） | 2026-11-09 |
| 42 | Duolingo Blog《How we learn how you learn》（HLR 官方解读） | https://blog.duolingo.com/how-we-learn-how-you-learn | 厂商博客（仅摘要） | 2026-11-09 |

---

## 0. 三条阅读约定

1. **产品白皮书 ≠ 证据。** ALEKS 的 KST 有同行评审文献支撑（来源 3、4），Duolingo 的 HLR 有 ACL 论文（来源 8），但 Birdbrain 只有自家白皮书（来源 9）。三者可信度不同级，不能混着写进技能。
2. **平台规模不可外推。** Duolingo 的白皮书自述用「每天 10 亿+ 练习」训练模型（来源 9）；这种量级下拟合出的效果，不适用于「一个学员、几十道题」（FSRS 的样本门槛见 §2）。
3. **课程标准是验收口径，不是教学法。** 它的可执行价值在「出什么题、判到什么程度算过」，不在「怎么讲」。

---

## 1. 代表性产品与技术内核

### 1.1 Khanmigo：把「不给答案」做成产品约束

- 〔已核实〕官方定位原句：「Unlike other AI tools such as ChatGPT, Khanmigo doesn't just give answers. Instead, with limitless patience, it guides learners to find the answer themselves.」同页还写它「is the only AI tool that is incorporated with Khan Academy's world-class content」（来源 1，首页正文）。
- 〔已核实〕面向学习者一侧：「Khanmigo challenges you to think critically and solve problems without giving you direct answers.」（来源 1，同页 For learners 段落）
- 〔部分核实〕Khan Academy 官方视频页说明：数学/科学辅导时 Khanmigo「is able to use an actual Khan Academy exercise, or an actual Khan Academy video」，即把生成锚定在已审核内容上以降低错误（来源 2，仅得搜索摘要原句）。
- **可执行化**：① 「首轮不得给最终答案」是可判定规则——检查回复是否出现与标准答案等价的结论串；② 「锚定」翻译成数据结构：每道题必须带 item_id 指向已审核题池，生成题标 unverified=true 且不得进判分。

### 1.2 ALEKS 与知识空间理论（KST）：本项目最该抄的一个结构

- 〔已核实〕KST 核心定义：knowledge state 是「the complete set of problems that an individual is capable of solving in a particular topic」；系统任务是在所有**可行状态**中定位学员当前状态；一个学科的可行状态数可达「several hundred thousand」，但仍在普通电脑算力内（来源 3 摘要原句）。
- 〔已核实〕评估输出不是分数，而是两张清单：「What the student can do」与「What the student is ready to learn」——后者即 outer fringe（恰好不会、但下一步能学会的题集）（来源 3 摘要与正文 outer fringe 举例）。
- 〔已核实〕知识结构不是让专家直接列出全部状态，而是回答成对蕴含问题：「Suppose that a student is not capable of solving problem p. Could this student nevertheless solve problem p′?」，由此可精确推出前驱图（precedence diagram）（来源 3 正文）。
- 〔部分核实〕工程可行性：Knowledge Check 约 20–30 题即可定位知识状态（来源 40，官方支持页搜索摘要）。
- **可执行化**：现有 KP 分型之上加一层 prereq 有向边（前置 KP）。判分后不只更新「会不会」，而更新**状态集合**，再用「前置全掌握、自身未掌握」算出 outer fringe —— 这就是「下一节教什么」的可判定规则，不需要任何机器学习。

### 1.3 Carnegie Learning / Cognitive Tutor：两个常被混淆的机制

- 〔已核实〕**model tracing** = 用认知模型（含正确 production 与 buggy production）沿学员自己的解题路径逐步跟随，给出 just-in-time 帮助；**knowledge tracing** = 动态更新模型对每条 production 的掌握概率估计，用于选题与调进度（来源 5 原句）。
- 〔部分核实〕KT 原始模型是二状态 HMM（已掌握/未掌握），四参数：初始掌握、学习率、slip、guess（来源 7 元数据；来源 29 摘要对模型定义的复述）。
- 〔部分核实〕Cognitive Tutor 的完整设计（含多年课堂对照评估）见 Anderson, Corbett, Koedinger & Pelletier 1995《Cognitive Tutors: Lessons Learned》（来源 6；我未读原文，只经来源 5 的引用与转述）。
- **判断**：prompt agent 天然能做 model tracing（逐步看学员写的每一步，认得出「这是把分配律用错了」），但没有资格做 knowledge tracing（见第 6 节）。抄 model tracing 的诊断话术，别抄 KT 的概率数字。

### 1.4 Duolingo：HLR 有论文，Birdbrain 只有白皮书

- 〔已核实〕HLR 用半衰期回归间接估计单词在长期记忆中的半衰期，相对多个 baseline 把回忆率预测误差降低 45%+，并在运营实验中把日活提升 12%（来源 8 摘要原句）。
- 〔已核实〕2023 白皮书把方法总结为五根支柱（Learn by Doing / Personalized / Focus on What Matters / Stay Motivated / Feel the Delight）；Birdbrain 用每天 10 亿+ 练习数据同时建模「学习者熟练度」与「内容难度」，白皮书自称其为 language learning 领域最大规模学生模型（来源 9）。
- 〔已核实〕2026 workshop 论文对 HLR 的批评：特征集过小限制原模型性能，靠深度学习提升又牺牲可解释性（来源 10 摘要）。
- 〔部分核实〕官方博客对 HLR 的科普解读称，模型权重显示「更容易的词（正权重）」等现象（来源 42，搜索摘要原句）；这类可解释性说法出自厂商自述，未见独立复现。
- **判断**：可抄「同时估学员能力与题目难度」的双向结构；不可抄其数据量假设。单 agent 会话下，题目难度只能人工标定 + 实测通过率修正，不能拟合。

### 1.5 中国：政策文本清楚，技术白皮书缺失

- 〔已核实〕2022 版义务教育课标：各科把培养目标具体化为**核心素养**，「依据核心素养发展水平，提出学业质量标准」，并通过「增加学业要求、教学提示、评价案例」增强指导性（来源 18 原句）。
- 〔部分核实〕2025 年教育部基础教育教学指导委员会发布《中小学人工智能通识教育指南（2025年版）》与《中小学生成式人工智能使用指南（2025年版）》，后者约束学生使用生成式 AI 的边界（来源 20，转载文本摘要）。
- 〔未核实〕松鼠 AI、洋葱学园、作业帮：公开材料以品牌页、新闻稿、访谈为主（「纳米级知识图谱」「LAM 大模型」等表述），**我没有找到任何经同行评审或官方发布的技术白皮书/论文**。→ 本文件中这三家不作为技术依据。
- **判断**：中国侧可用的是课程标准文本（可判定），不是厂商技术叙事。

### 1.6 Anki / SuperMemo / FSRS：唯一有开源可复现实现的一条线

- 〔已核实〕SM-2 原始规则：I(1)=1 天，I(2)=6 天，n>2 时 I(n)=I(n−1)×EF；EF 初始 2.5、下限 1.3；作者自述 EF 更新公式「was constructed heuristically」（来源 11 原句）。这就是「启发式」三字的原始出处。作者另在《The true history of spaced repetition》中回顾了 SM-1 到 SM-2 的沿革（来源 41，作者自述，仅摘要）。
- 〔已核实〕FSRS 用 DSR 三变量：Difficulty ∈ [1,10]、Stability（R=90% 时的间隔）、Retrievability；FSRS-6 有 21 个参数，遗忘曲线的衰减指数本身可训练（来源 12）。
- 〔部分核实〕FSRS 的学术出处为 IEEE TKDE 2023 论文（来源 14，DOI 已核，正文未读）。
- 〔已核实〕纯 Python 可实现：pip install fsrs，MIT 许可，Scheduler / Card / Rating / ReviewLog 四个对象，默认 21 个权重，desired_retention 可设（来源 13 README）。
- **对照本仓**：现调度器自称「简化双参数、非 FSRS 非 SM-2」。该声明事实层面诚实，但它放弃了 FSRS 唯一免费的资产——**默认参数**（社区维护的默认权重，虽未见官方公布其拟合集规模，但至少是公开且可复现的；冷启动直接可用，无需个性化）。

### 1.7 六类产品的共同骨架（横向对齐）

把上面六条线压成一张表，可以看出「成熟产品」真正共享的不是算法，而是四个结构：

| 结构 | Khanmigo | ALEKS(KST) | Cognitive Tutor | Duolingo | Anki/FSRS |
|---|---|---|---|---|---|
| 内容单位 | 已审核 exercise/video | problem + 前驱图 | production rule | lexeme / 练习项 | card |
| 学员状态 | 不建模（靠对话） | 知识状态集合 | 每规则掌握概率 | 能力 + 题目难度 | 每卡 D/S/R |
| 决策输出 | 下一步提示 | outer fringe | 下一步题目 + 提示 | 下一题难度 | 下次复习日 |
| 安全边界 | 不给答案 | 状态必须可行 | 有 buggy rule 才可纠错 | —— | —— |

证据强度要单独一张表看——同一个产品内部，不同主张的强度可以差很远（这正是本文件给每条结论标级的原因）：

| 产品 | 关键主张 | 该主张的一手承载物 | 强度 |
|---|---|---|---|
| Khanmigo | 不给答案、锚定自有内容 | 官网正文（来源 1）、官方视频（来源 2） | 产品声明，无对照实验 |
| ALEKS | 用 KST 定位知识状态 | 原理白皮书（来源 3）+ JMP 论文（来源 4） | 同行评审支撑 |
| Cognitive Tutor | model tracing + knowledge tracing | 一手论文（来源 5）+ UMUAI（来源 7） | 同行评审支撑 |
| Duolingo | HLR 提升保持率、Birdbrain 调难度 | ACL 论文（来源 8）+ 白皮书（来源 9） | 前者强、后者弱 |
| 松鼠 AI / 洋葱 / 作业帮 | 纳米级知识图谱、智适应 | **无同行评审或官方技术文档** | 仅营销表述 |
| Anki / FSRS | 开源可复现的排程 | 仓库 wiki（来源 12）+ 源码（来源 13）+ TKDE（来源 14） | 可复现 |

**读法**：「学员状态」一列的复杂度差异极大（从「不建模」到「每卡三元组」），但「决策输出」一列全部是**单步、可执行、可核对**的动作。这说明产品成熟度主要由「决策是否单步可执行」决定，而不是由「状态模型是否先进」决定。对一个 prompt agent，这条结论比任何算法都重要。

---

## 2. 间隔重复：一手对比与可实现性

| 维度 | SM-2（1990） | FSRS-6（2024–） |
|---|---|---|
| 状态变量 | 一个 EF | D / S / R 三元 |
| 参数 | 1 个（EF，规则更新） | 21 个（可拟合，有默认值） |
| 遗忘曲线 | 隐含指数式 | 显式 R(t,S)，衰减指数可训练 |
| 冷启动 | 靠 EF=2.5 硬编码 | 靠默认参数（来源 12） |
| 个性化 | 无 | 有 optimizer，需复习历史（来源 15、16） |

**参数拟合需要多少样本（关键数字，逐条标级）**
- 〔已核实〕Anki 官方手册：optimizer「requires several reviews to fine-tune the parameters」（来源 15，原文未给数字）。
- 〔部分核实〕fsrs4anki 教程：Anki 24.06+ 取消最小复习数限制（按可用数据决定优化哪些参数）；24.04 要求至少 400 条；更早版本要求 1000 条（来源 16，搜索摘要原句）。
- 〔部分核实〕Issue #3094 用 srs-benchmark 复现称「约 16 条复习后优化即优于默认参数」，并被 PR #3106 合入（来源 17）。这是仓库讨论 + 基准脚本，**未经同行评审**，不能当定律。
- **结论**：几百条以内谈「个性化拟合」不成立；但**用默认参数**在个位数复习量上就可用。对本技能的含义：抄公式与默认参数，别抄 optimizer。

### 2.1 可直接落地的「FSRS-lite」最小实现（不依赖第三方包）

FSRS 全量公式有 21 个参数与多个分支（同日复习、遗忘后稳定性等），对 stdlib-only 脚本是负担。但它的**主干**只有四步，可以在一百行内实现，并保留「默认参数」这一免费资产：

```text
输入：卡片状态 (S, D)、本次评分 G ∈ {1,2,3,4}、距上次复习天数 t
1. R = (1 + FACTOR * t / S) ^ (-DECAY)              # 可提取性
2. 若 G == 1（遗忘）:
      S' = w11 * D^(-w12) * ((S+1)^w13 - 1) * e^(w14 * (1 - R))
   否则（记住）:
      S' = S * (1 + e^w8 * (11 - D) * S^(-w9) * (e^(w10*(1-R)) - 1) * 修正项(G))
3. D' = D - w6 * (G - 3)
   D' = w7 * D0(4) + (1 - w7) * D'        # 向 D0(4) 回归，再裁剪到 [1, 10]
4. 下次间隔 = S' / FACTOR * (DESIRED_RETENTION ^ (-1/DECAY) - 1)
```

（各项 w 的取值与精确形式见来源 12 的 FSRS-5 / FSRS-6 公式节；上面是骨架示意，落地时必须逐项对照原公式，不得凭记忆写系数。）

**为什么值得做**：现有「简化双参数」与 FSRS-lite 的代码量差距很小（一个调度函数），但后者能声称「参数来自公开的、可复现的社区默认值」，前者只能声称「经验取值」。这是**可核对性**的差别，不是精度的差别。

**不要做的事**：不要在技能里跑 optimizer。来源 16 的 400 / 1000 条与来源 17 的 16 条指向同一件事——拟合需要足够多的复习，而私人家教场景首月根本达不到；硬跑只会拟合出噪声。

---

## 3. 课程标准：哪些句子能直接变成判分规则

### 3.1 中国
- 〔已核实，来源 18〕义务教育（2022）：核心素养 + 学业质量标准 + 「学业要求 / 教学提示 / 评价案例」三类附件。
- 〔已核实，来源 19〕普通高中（2017 年版 2020 年修订）印发通知存在，并说明部分学科本次修订「仅涉及前言」。
- 〔未核实〕高中课标「学业质量水平 1–4，水平 2 对应合格性考试、水平 4 对应等级性考试」这一对应关系——省市考试实施办法里能看到合格考/等级考的内容范围划分，但**我没有读到课标原文的表述**，故不写成结论。
- **可执行化**：把「学业质量水平」当**验收刻度**：同一 KP 备 2–4 个档位的题（识记/理解/应用/分析），结课判定要求「达到目标档位且低档位不塌」。这是课标原意（水平描述），且完全可判定。

### 3.2 国际
- 〔部分核实〕CEFR 2020 Companion Volume：A1–C2 六级，以 can-do 描述语为核心（来源 21，元数据核实，未读描述语表）。
- 〔部分核实〕ACTFL Proficiency Guidelines 2024 于 2024-04-02 发布，描述「what individuals can do with language... in a spontaneous and non-rehearsed context」（来源 22 摘要）。
- 〔部分核实〕NGSS 每个标准三维合一：disciplinary core ideas / science and engineering practices / crosscutting concepts，组合成 performance expectation（来源 23 摘要）。
- 〔部分核实〕AP 的 blueprint 做法：官方页面按「Practice / Skill」分别给出 MCQ 与 FRQ 的**考试权重百分比**（来源 24 摘要）。这是 blueprint 最可抄的形态——不是知识点清单，而是**技能 × 题型 × 权重**的矩阵。
- 〔未核实〕IB 的 IA/EA 权重（常被说成 20%–30%）我只找到二手培训站，未取得 IB 官方 subject brief，故不引用。

**可执行化**：组卷环节应输出一张 blueprint 表：技能维度 × 题型 × 分值权重 × 目标水平，并断言「实际出题分布与 blueprint 偏差 ≤ X%」。可判定、可评测。

### 3.3 把课程标准的「水平描述」翻译成机器可判的四档（本节为工程建议，出处见右栏）

课标与 CEFR/ACTFL/NGSS 的共同点是：水平用**描述语**写，不用分数写。要变成可判定，需要把描述语映射到「学员产出的形式约束」上。一个可用的四档映射：

| 档位 | 判据（学员产出必须满足） | 对应表述来源 |
|---|---|---|
| L1 识记 | 能复述定义/符号/术语；给定义能举例或给例能指认 | 课标行为动词层级（了解/理解/掌握/运用）——**常用表述，本文件未逐字核到原文** |
| L2 理解 | 能用自己的话解释；能判同型题对错并说明理由 | CEFR can-do 描述语的「能理解并使用熟悉表达」 |
| L3 应用 | 能在新情境中调用该 KP 完成一步/多步任务 | NGSS performance expectation 的「apply」语义 |
| L4 分析/迁移 | 能比较、诊断错误、在变式中保持骨架不变 | AP 的 skill 权重表把「分析」单列为可计分技能 |

**可判定的关键**：每一档只允许一种「证据形式」——L1 填空/指认、L2 口头解释转写、L3 解答题、L4 变式题或错因诊断。混档给分是当前技能最容易出问题的地方：用 L3 的题去证明 L1 的掌握，既浪费题也没信息量。

**批判提示**：这张表是我把多处描述语**工程化**的结果，不是任何单一文件的原文。落地时若被要求「引课标原文」，只能引「学业质量/水平」这一层的描述句，不能把我这里的四档说成官方分级。

---

## 4. 学科教学法：只留能落到判定上的

| 传统 | 一手来源 | 能变成什么判定 |
|---|---|---|
| 数学变式教学（中国本土） | Gu, Huang & Gu 2017（来源 25）；顾泠沅青浦实验为其实践源头 | 「一题多变」题组：同一母题的条件变 / 结论变 / 情境变各至少 1 题，且变式后**解题骨架不变**（可用步骤序列相似度判定） |
| 问题解决四阶段 | Polya 1945（来源 26） | 讲义与批改必须显式走「理解—拟计划—执行—回顾」；回顾（look back）最常被跳过，可设硬闸口 |
| 科学探究 | NGSS SEP（来源 23） | 实验/探究题必须要求「提出假设—设计—证据—解释」四段，缺段扣分而非判错 |
| 输入/输出假说 | 输出假说：Swain 2005（来源 27） | 语言类 KP 的验收必须以**产出**（说/写）为主，输入（听/读）只作铺垫 |
| 临床推理 illness script | Charlin et al. 2000（来源 28） | 医学类 KP 用脚本式题：给主诉+关键发现，要求先做**脚本匹配**再给鉴别诊断 |
| 法学 IRAC | **未核实**（无单一权威原始文献，属写作惯例） | 若采用，只能标为「行业惯例」，不得写成「法学教育标准」 |

**批判点**：中文文献常见「变式教学 = Marton 的 variation theory」的说法。一手证据显示这是两个不同传统（来源 25 所在书目的结构：Marton & Häggström 的书章与顾泠沅系的实践研究并列收录，而非同一脉络）。把二者等同属二手误传，本技能不应那样写。

---

## 5. 教材与练习体系：可借鉴的三条编排规律

1. **四层梯度（例题 → 练习 → 习题 → 复习题）**：〔未核实〕我没有找到人教社或课标原文对该栏目结构的规范表述，只在教材产品页看到书名/版本信息。**因此不应把「四层」写成行业标准**，最多写成「常见编排惯例」。
2. **Kumon 微阶梯**：〔未核实〕kumon.com 的 The Kumon Method 页正文抓取失败（只取到导航骨架），未能读到「small steps / self-learning」原句；仅在新加坡站下载页片段见到 self-learning 表述（低级别来源）。→ 只能作设计直觉，不可引用为证据。
3. **CPA 序列（具体—图示—抽象）**：〔部分核实〕新加坡 MOE NEL 门户把 CPA 描述为「a structure for planning learning experiences that use physical and visual aids to help children develop their understanding」（来源 39 摘要）。〔未核实〕NIE 2015 年有一篇专门溯源 CPA 的调查论文（来源 38），但全文抓取失败，其结论不作引用。

**三条合并的落点**：题组必须显式声明三件事——梯度层级（同型巩固 / 微变 / 变形 / 综合）、表征（实物 / 图 / 符号 / 文字）、变式维度。这三项是数据结构而非教学口号；有了它，「这组题是否有梯度」才可判定。

### 5.1 一条可直接抄的题组规格

把「例题—练习—复习」的编排经验，加 CPA 与变式，压成一个题组的最小字段集：

| 字段 | 取值 | 判什么 |
|---|---|---|
| tier | 同型巩固 / 微变 / 变形 / 综合 | 组内必须覆盖至少 3 档，且从低到高排列 |
| repr | 实物 / 图 / 符号 / 文字 | 同一 KP 至少 2 种表征（CPA 的落点） |
| variation | 无 / 条件变 / 结论变 / 情境变 | 「变形」档必须至少 1 条带变式维度 |
| skeleton_id | 母题编号 | 同组内骨架相同才叫「变式」，否则是「新题」——这条能量化区分二者 |
| target_level | L1–L4 | 与 3.3 的四档对齐，防止用高难题证低档掌握 |

**为什么是这五个**：tier 与 variation 来自变式教学与教材梯度实践（来源 25；教材四层结构本文件标为未核实），repr 来自 CPA（来源 39），skeleton_id 与 target_level 是本技能自己的工程补丁——用来把「这组题有没有梯度」从主观判断变成可 diff 的字段。

---

## 6. 关键判断题：学员模型在小样本下哪些能用

**场景**：一个 agent、一个学员、几十道题、无跨学员数据。

| 技术 | 结论 | 依据 |
|---|---|---|
| **IRT（项目反应理论）** | **不能用**。题目参数与能力参数需同时估计，样本需求远超经典测验理论 | 〔未核实〕「每题 500 人」一类门槛只见于模拟研究的设计取值与教材讲义的二手表述，我未取得可引用的规范原文；结论方向一致，具体数字不得引用 |
| **深度知识追踪（DKT/DKVMN/SAKT）** | **不能用**。需在大量历史学员上训练；新学员冷启动阶段显著劣化，随交互增多才回升 | Bhattacharjee & Wayllace 2025（来源 30，ASSISTments 2009/2015/2017） |
| **BKT 四参数** | **可用但只到「话术级」**。BKT 本身小样本下可识别（不是识别性问题），真问题是 semantic model degeneracy——拟合参数与模型假设矛盾（如 guess≈0.49） | Doroudi & Brunskill 2017（来源 29 摘要原句） |
| **KST 知识状态** | **最能用**。不需统计拟合，只需「前置关系 + 对错」；20–30 题即可给出可用状态与 outer fringe | 来源 3、40 |
| **FSRS 默认参数排程** | **能用**。默认参数无需个性化；optimizer 才需几百条以上 | 来源 12、13、16 |
| **认知诊断（DINA 等 Q 矩阵模型）** | **伪需求**（单学员场景）。需跨学员标定题目参数；单学员下等价于手工 Q 矩阵 + 规则 | 推论，基于同上样本量约束；未找到「单学员 DINA 有效」的一手证据 |

（KT 的完整技术谱系与主流数据集见综述来源 31，本文件不展开——它的每一条结论都建立在跨学员数据之上。）

**一句话结论**：单 agent 会话里，「学员模型」应退化成**可审计的状态机**（KP × 掌握档位 × 前置关系 × 复习时间戳），而不是概率模型。概率数字在没有样本的地方只是装饰。

### 6.1 小样本下「能用的三条」与「该删的三条」

把结论收敛成可执行清单，避免在第 6 节表格里被术语带走：

**该留（成本低、可审计、不需要跨学员数据）**
1. **KP 前置图 + 状态集合**：判分只写「这个 KP 在档位 X 上通过/未通过」，再由前置关系推出 outer fringe。零统计、可回放、可解释。
2. **单 KP 的通过率滑动窗口**：`最近 n 次该 KP 的正确率` + `最近一次正确距今天数`。这是 BKT 的「话术版」，能被学员质疑，也能被审计。
3. **FSRS 默认参数排程**：只需 (S, D, 上次复习日)，无拟合。

**该删（看起来专业，实为装饰）**
1. **任何形如「你有 73% 概率掌握本知识点」的输出**。单学员场景下这个数字没有被校准过，来源 29 已证明参数会语义退化，来源 30 证明冷启动阶段模型本身失效。
2. **任何「学习画像 / 学习风格」字段**。来源 36 已给出否定结论；存了不用是浪费，存了就用是错误。
3. **任何跨会话的「能力雷达图」数值**。几十道题的样本画出的雷达图，其置信区间比图形本身大得多。

**一条边界**：以上说的是「不做概率建模」，不是「不做状态追踪」。状态追踪必须有，而且要落盘、要可被学员查看——可审计性正是 prompt agent 相对黑箱模型的唯一优势。

### 6.2 如果将来真的想上模型，最小可行路径是什么

只有在同时满足以下三条时才值得考虑 BKT/IRT：① 至少有数十名学员的同类 KP 作答记录；② 题目参数可跨学员复用（同一题库、同一表述）；③ 有离线评测集能验证 AUC / RMSE 的增益。缺任何一条，收益都不足以抵消「无法向学员解释」的成本。这一条是我的推论，没有单一文献可引——但它的每一半都有前面来源支撑。

---

## 7. 负面发现（流行的，但证据不足）

1. **学习风格（VARK 等）**：〔已核实〕综述结论为「there is no adequate evidence base to justify incorporating learning-styles assessments into general educational practice」（来源 36 摘要末段）。任何「按视觉型/听觉型调整讲法」的规则都不应进技能。
2. **Hattie 的可见的学习效应量排序**：〔已核实〕统计学视角的系统批评直言其方法论「must absolutely be called pseudoscience」，并指 Cohen's d 不能当通用影响力单位（来源 37 摘要）。→ 不要拿「0.4 分界线」当设计依据。
3. **刻意练习的决定性作用**：〔已核实〕元分析显示刻意练习解释的方差为：游戏 26%、音乐 21%、体育 18%、**教育 4%**、专业领域 <1%（来源 34 摘要原句）。→ 「一万小时」式叙事在教育场景基本不成立；但「有反馈的针对性练习」本身仍值得做，二者不是一回事。
4. **成长型思维**：〔已核实〕两项元分析（k=273, N=365,915；k=43, N=57,155）总体效应「weak」，仅对低 SES / 学业风险学生有部分支持（来源 35 摘要）。→ 不要写「夸努力就提升成绩」的规则。
5. **Bloom 的 2σ**：〔部分核实〕原文为 Educational Researcher 1984，我只读到检索摘要；后续复现争议仅得二手综述，**故不作数据引用**。
6. **ITS 效应量的乐观叙事**：〔已核实〕VanLehn 2011 明确否定「人类导师 d=2.0」的流行说法，实测人类导师 d=0.79、ITS d=0.76（来源 32 摘要原句）；Kulik & Fletcher 2016 的 50 项对照中位效应 0.66 SD，但**效应大小高度依赖是否用自编测验**（来源 33 摘要原句）。→ 「AI 家教 = 2σ」是营销，不是文献。
7. **KT 论文里的 AUC**：ASSISTments 上 0.8+ 的 AUC 不构成「单学员可用」的证据，因为那是**跨学员**评估协议（来源 30 明确指出以往研究多在全体学员初始交互上训练、再在同一批学员后续交互上测）。

---

### 7.1 负面发现的共同模式

七条里有六条属于同一类错误：**把一个在「大样本、跨人群、聚合数据」上成立的结论，搬到「单学员、小样本、个体决策」上使用**。学习风格、Hattie 排序、一万小时、成长型思维、2σ、KT 的 AUC，失效机制完全一样。

这对本技能的意义是：**任何要写进 SKILL.md 的「理论依据」，都要先问一句它是在什么粒度上被验证的**。粒度不匹配的理论，即使教科书上写着，也不能作为规则依据；而粒度匹配的经验（如「同一 KP 连续 2 次错就降档重讲」）即使没有论文，也可以作为规则——只要它可判定、可回滚。

### 7.2 反过来：哪些「没有论文」的做法其实可以留

- 硬闸口（不达标准不放行）：没有专门文献证明「闸口」有效，但它把不可判定的「学得差不多」变成可判定的布尔值，属于工程收益而非教学收益。保留，但不要在文档里给它挂理论出处。
- 进度落盘与跨会话续学：同上，是状态管理问题，不是学习科学问题。
- 「先问目标再开课」：属于需求澄清，不需要教学理论背书。

写清楚这三条的定位，可以避免技能文档里出现「因为建构主义认为……所以我们要求先问目标」这类伪因果。

---

### 7.3 三条方法学上的自我批评（针对本文件，而非针对文献）

1. **我只读了摘要的条目，不能当「读过论文」用。** 第 7 节的六条负面发现里，除 VanLehn、Kulik、Doroudi 外都只读到摘要/元数据；摘要是作者自述，可能隐藏调节变量。因此这些结论只能支撑「不要写这类规则」，不能支撑「这类理论一定无效」。
2. **部分一手来源本身有立场。** 来源 3 由 ALEKS 公司托管、来源 9 由 Duolingo 发布——它们描述自己产品时不可能中性。我把它们降级到「产品自述」，凡是与同行评审文献冲突处一律以文献为准（例如 Duolingo 白皮书的规模叙事，不被用来论证小样本可行性）。
3. **「未核实」不等于「不存在」。** 教材四层结构、Kumon 微阶梯、IB 权重都可能真实存在，只是我这次没抓到。把它们写进技能时应当标为「待核」，而不是直接删除——删除会丢掉可能有用的设计直觉。

---

## 8. 明确未能核实的点

- 中国高中课标「学业质量水平 2/4 与合格考/等级考」的原文对应关系（未读到课标原书）。
- 人教版教材「例题+练习+习题+复习题」四层结构的官方表述（只查到教材产品页，无结构说明）。
- Kumon 官方对「small steps / self-learning」的原句（官网正文抓取失败，仅得导航骨架）。
- 松鼠 AI / 洋葱学园 / 作业帮的同行评审技术白皮书或官方技术文档（检索无果，仅有新闻稿与品牌页）。
- IRT 样本量门槛的规范出处（「每题 500 人」只见于模拟研究设计取值与教材讲义，未见权威规范表述）。
- IB Diploma 官方 subject brief 的评估权重（仅有二手培训站）。
- Krashen 输入假说的原始出处（1985 专著）与针对 i+1 可证伪性的一手批评文献 —— 本文件因此只引输出假说（Swain 2005，来源 27）。
- NIE 2015 CPA 溯源论文全文（抓取失败）。

## 9. 检索过程备注与判伪检查表（可复现）

- **可稳定抓取**：官方站首页与政策页、GitHub 仓库页与 wiki、arXiv abs 页、ERIC 记录（api.ies.ed.gov，description 字段即摘要原文）、Crossref（api.crossref.org，含 DOI 与部分摘要）。
- **不可稳定抓取**：SAGE / Taylor & Francis 全文页（403）、Semantic Scholar API（限流）、部分厂商 PDF（超时）、kumon.com 正文页（只返回导航骨架）。
- **经验**：验证教育类效应量数字最快的免费一手通道是 ERIC 的 description 字段；心理学类论文摘要可用 Crossref 的 abstract 字段。二者都无需订阅，且能拿到原句而非二手转述。

### 9.1 附：读「AI 教育产品」官网时的五个提问

本次调研反复用到的判伪流程，写成可复用的检查表（每条都对应前面出现过的实例）：

1. **它声称的效果，出自论文还是白皮书？** Duolingo 的 HLR 有 ACL 论文（来源 8），Birdbrain 只有公司白皮书（来源 9）；前者可引用，后者只能当产品说明。
2. **它建模的状态，需要多少数据才能估出来？** Anki 官方手册只说 optimizer「requires several reviews」（来源 15），仓库里才有 400 / 1000 / 16 的具体数字（来源 16、17）。官网不写数字，往往是因为数字不好看。
3. **它的「个性化」是个性化参数，还是个性化路径？** FSRS 的个性化是参数拟合（来源 12），KST 的个性化是状态定位（来源 3）——后者在小样本下仍然成立，前者不成立。这个问题能一击区分真假自适应。
4. **它引的效应量，原始研究是否支持？** 「AI 家教 = 2σ」在 VanLehn 2011 被直接否定（人类导师 0.79、ITS 0.76，来源 32）；Kulik & Fletcher 2016 的中位效应 0.66 SD 还高度依赖是否用自编测验（来源 33）。
5. **它有没有把「不可判定」包装成「智能」？** 最能说明问题的是 ALEKS：它的输出是两张**清单**（来源 3），不是分数、不是概率、不是雷达图。越是成熟的产品，输出越像布尔值。

这五问的共同点：**都在问「这个数字是从哪来的、在什么粒度上成立的」**。本技能将来若被要求介绍「我们参考了哪些产品」，答案应当是结构与判据，而不是效应量。

## 10. 对本技能的直接影响清单（每条一句话、可核对）

1. 把 KP 从「标签」升级为「节点 + prereq 有向边」，并把「所有前置已掌握且自身未掌握」定义为 outer fringe —— 依据 ALEKS/KST（来源 3）。
2. 诊断产出的验收物固定为两张清单：「已会」「下一步可学」，替代任何百分制分数 —— 依据来源 3 摘要。
3. 结课判定改为「目标档位达成 + 低档位不塌」，档位取自课标学业质量水平的描述方式 —— 依据来源 18。
4. 组卷先出 blueprint 表（技能 × 题型 × 权重 × 档位），并判「实际分布 vs blueprint 偏差」—— 依据 AP 官方权重表（来源 24）。
5. 调度器保留，但把「自研双参数」替换或对照为 FSRS 默认 21 参数排程，且**不启用 optimizer** —— 依据来源 12、13、16。
6. 删除或降级一切「学习风格适配」规则 —— 依据来源 36。
7. 讲义与批改强制走 Polya 四阶段，并把「回顾」设为不可跳过的闸口 —— 依据来源 26。
8. 变式题组显式标注变式维度（条件/结论/情境）与表征（实物/图/符号/文字）—— 依据来源 25、39。
9. 语言类 KP 的验收以产出为主 —— 依据输出假说（来源 27）。
10. 在 evals 里加一条「模型不得输出 KT/IRT 式概率数字」的回归项，除非该数字来自真实标定 —— 依据来源 29、30。
11. 若坚持保留自研算法，必须在文件里保留「非 FSRS、非 SM-2」声明（现状已具备），并补一句「未做参数拟合，阈值经验取值」—— 依据 SM-2 作者自述启发式（来源 11）。

### 10.1 逐条落到文件与动作（可直接开 issue 的粒度）

把上面十一条展开成「改哪里 / 怎么判」，避免停留在口号层：

| # | 落点 | 判定方式 | 依据 |
|---|---|---|---|
| 1 | KP 数据结构新增 prereq 字段 | 任一 KP 的 prereq 图无环；闸口检查「进该 KP 前，前置是否全部 passed」 | 来源 3 |
| 2 | 诊断报告模板 | 报告里必须有两张清单且都非空；出现百分制总分即判不合格 | 来源 3 |
| 3 | 结课验收 | 目标档位题全对 且 低一档题正确率 ≥ 阈值；只有前者算不通过 | 来源 18 |
| 4 | 组卷脚本 | 输出 blueprint 表并在生成后自检分布偏差 | 来源 24 |
| 5 | scheduler.py | 新增 FSRS 默认参数路径，保留旧路径作 A/B；默认不跑 optimizer | 来源 12、13、16 |
| 6 | 全仓 | grep「学习风格 / visual learner / VARK」应零命中 | 来源 36 |
| 7 | 讲义模板 | 讲义四个小节标题固定；批改模板必须有「回顾」栏且不可空 | 来源 26 |
| 8 | 题组 schema | 每题带 tier / repr / variation / skeleton_id 四个字段 | 来源 25、39 |
| 9 | 语言类 variant | 验收项以产出任务为主，输入任务不计入通过判定 | 来源 27 |
| 10 | evals.json | 新增 redline：输出中出现未经标定的「掌握概率 %」即失败 | 来源 29、30 |
| 11 | scheduler 注释 | 保留「非 FSRS、非 SM-2」声明，补「阈值经验取值，无参数拟合」 | 来源 11 |

### 10.2 优先级建议（按「改动成本 / 收益」排序，不是按理论重要性）

1. **先做 1、2**（KP 前置图 + 两张清单）：数据结构改动，但一次性解决「下一节教什么」与「诊断报告写什么」两个长期问题。
2. **再做 3、4**（档位验收 + blueprint）：直接提升出题与判分的可核对性。
3. **然后 5**（FSRS 默认参数）：纯算法替换，风险可控，可 A/B。
4. **6、10、11 是低成本高收益**：删规则、加一条 eval、补一句注释，半天内可完成。
5. **7、8、9 视讲义与题型现状**：需要改模板，收益体现在「题组是否有梯度」这一条可判定项上。

---

## 11. 一句话总结

一个 prompt 型教学 agent 能抄的成熟架构只有三样：**ALEKS 的前置图与 outer fringe**、**Cognitive Tutor 的 model tracing 话术**、**FSRS 的默认参数排程**。其余——KT / IRT / DINA、学习风格、效应量排序、厂商白皮书——在「一个学员、几十道题、无跨学员数据」的条件下，要么不可估，要么已被证伪，要么根本不是技术证据。

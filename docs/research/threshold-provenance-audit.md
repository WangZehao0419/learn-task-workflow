# 判据硬数字溯源审计（threshold provenance audit）

> **审计日期**：2026-11-10（Asia/Shanghai）
> **审计对象**：`learn-task-workflow` v9.20.3 中所有被写成「精确数字 / 阈值」的判据，逐个回答「有没有一手来源」。
> **前置底稿**：`docs/research/instructional-design-learning-science-executable.md`（v1，已核 55 条来源 / 74 个 DOI）。本文件**只补 v1 标「未核实」的、以及 v1 漏掉的**；v1 已核过的不重查。
> **口径**：三档判定——**有据**（一手来源明确支持该数字）/ **有据但被外推**（一手来源支持某个结论，但不支持本仓库用的这个数字或这个用法）/ **无据-自定**（找不到一手来源支持该数字，或来源根本不谈数量）。另设 **未核实**（本轮没拿到原文，不猜）。
> **检索工具**：Tavily advanced search + extract、Exa search + fetch。**未取得全文的论文在正文与文末均显式标注**。
> **禁止项**：本文件不写任何未经打开的页码、卷期、效应量。查不到的写「查不到」。

---

## 一、总表

| 数字/阈值 | 出现位置（文件:行） | 声称的来源 | 一手来源是否支持 | 判定 |
|---|---|---|---|---|
| **连续 2 次独立正确 → 撤完整解** | `references/handout-layout.md:692`（L1→L2）、`:696`（L3 保持）；`CREDITS.md:118`、`:208`；`references/teaching.md:335` | Kalyuga, Ayres, Chandler & Sweller (2003) 专长逆转效应；v1 第十节第 5 条把「连续 2 次」直接挂到该文 | **否**。2003 是综述，讲的是「教学技术与专长水平的交互」，不是每学员阈值；支架渐撤文献的操作形态是**持续诊断评估**，不是「2 次」 | **有据但被外推**（方向）+ **无据-自定**（数字 2） |
| **独立正确率 ≥70–80% 即撤样例** | `references/teaching.md:40`；`CREDITS.md:118`；`references/subjects-math.md:158`（七到八成） | 同上，挂 Kalyuga | **否**。70–80% 在任何一份取得的渐撤文献里都不作为撤除阈值出现 | **无据-自定** |
| **伺服 >90% 才跳样例 / 升 L3** | `references/teaching.md:336`；`references/handout-layout.md:693`、`:710` | 同上，挂「专长反转」 | **否**。同一机制在仓库里出现第三个数 | **无据-自定** |
| **掌握线 80–90%（不低于 80%、不高于 90%）** | `CREDITS.md:217` | Kulik, Kulik & Bangert-Drowns (1990) 元分析「纳入线 ≥70%」+「现代实践综述」 | **部分**。综述级来源（Winget & Persky 2023, PMC10159400）确有「不低于 80%、不高于 90%，仅安全攸关任务更高」的原话；但那是**综述转述**，非一手实验；Kulik 1990 的「≥70% 纳入线」本轮未打开原文 | **有据（综述级，非一手实验）** |
| **PSI（Keller）用某个统一掌握阈值** | 仓库未直接写 PSI 阈值，但 `CREDITS.md:217` 以「掌握学习惯例」统称 | 暗示 PSI / Bloom 有统一阈值 | **否**。PSI 综述原文：「reaching some mastery criterion (e.g., 80%, 85%, 90%, or 95% correct)」——**各家自定，无统一数** | **无据-自定**（「统一阈值」这一说法） |
| **ALEKS 掌握阈值 90%** | 仓库未点名 ALEKS 阈值，`CREDITS.md:243` 仅引 ALEKS 前置结构 | — | **是，但性质不同**。ALEKS 官方讲师手册：「Mastery Level（90% is the default setting unless changed by the instructor）」——**厂商默认值，可改，不是实验结论**；且它指「objective 内已掌握 topic 的百分比」，不是「连续 N 次正确」 | **有据但被外推**（官方默认 ≠ 教学定律） |
| **≥1 个正例 + ≥1 个非例或边界例** | `references/teaching.md:113`（设计红线）；`references/handout-layout.md:559`、`:739` | 未标来源；`CREDITS.md:225` 把「无反例则无概念」标为「社区实践帖，非实验」 | **方向有据，数量无据**。Tennyson & Cocchiarella (1986, RER 56(1) 40–71) 的「rational set」指**按概念难度与变异度定例数**，不是「1 个」；Klausmeier & Feldman (1975, JEP) 显示「定义 + rational set」优于只有定义 | **有据但被外推**（例/非例有效）+ **无据-自定**（「1 个」这个下限） |
| **正例/非例的效应量** | 仓库未写效应量 | — | 本轮**未取到**同行评审的元分析合并值；仅取到一篇会议稿（Cook 2025，1,229 人，负例 +21~25 个百分点，**未经同行评审**） | **未核实** |
| **4±1 组块** | `CREDITS.md:191`（「Miller 1956 / Cowan 2001 → 节点 ≤7±2 设计经验值、列表 ≤7 项」） | Cowan (2001) BBS 24(1) 87–114 | **数字是，用法否**。Cowan 摘要原文：「a single, central capacity limit averaging about four chunks」，且明确列出**四个边界条件**（信息过载使 chunk 退化为单个刺激、阻止 recoding、容量不连续点、间接效应）才可观测 | **有据但被外推** |
| **每屏/每单元 ≤7±2 个节点、记忆 5–7 chunk、概念 5–7** | `references/handout-layout.md:277`、`:1113`、`:1190`；`CREDITS.md:191` | Miller 1956 / Cowan 2001 | **否**。Cowan 的 4 是**阻止复述条件下的存储容量**；把它变成「一屏放几个概念」是跨层次外推。仓库实际用的是 Miller 的 7±2，却把 Cowan 列为「阈值根源」 | **无据-自定** |
| **间隔 ≈ 保持期 10–20%** | v1 底稿 §4.2 与「未核实清单」第 8 条 | Cepeda et al. (2006) Psych Bull 132(3) 354–380 | **否**。已抽 Cepeda 2006 全文（augmentingcognition.com 版，136,318 字符）：**零处**出现「N% of retention interval」；该文只给「optimal ISI increases as retention interval increases」 | **无据-自定**（对 2006 的归属） |
| **间隔 ≈ 保持期 5–20%** | `CREDITS.md:204`（「Cepeda et al. 2006/2008：最优复习间隔约为测验延迟的 5%–20%」） | Cepeda 2006/2008 | **部分是**。5–20% 出自 **Cepeda et al. 2008**（Psych Science 19(11) 1095–1102）摘要：「optimum gap value was about 20% of the test delay for delays of a few weeks, falling to about 5% when delay was one year」；2006 文不含此数。**且该比例随保持期下降，不是常数** | **有据但被外推**（数字对，但被当成固定区间；归属把 2006 也算进去是错的） |
| **gates.min_ratio = 2/3、final_ratio = 4/5、restatement.keypoints = 2** | `contracts/rules.json:62–74` | 无 | **否**，契约未标任何来源 | **无据-自定** |
| **单次学习段 ≤50 分钟** | `SKILL.md:47`；`references/workflow.md:87` | 无 | **否** | **无据-自定** |
| **22:30 后不排新内容** | `SKILL.md:47` | 无 | **否** | **无据-自定** |
| **难度伺服 85%（>90% 加难 / 70–90% 保持 / <70% 降难）** | `references/assessment.md:125–127`、`:130`；`references/ops.md:164` | Wilson et al. (2019) Nat Commun：最优错误率 15.87% ≈ 85% 正确率 | **数字是，适用域否**。Wilson 原文限定在**二分类任务 + 随机梯度下降学习算法**（含神经网络与动物学习模型）；仓库已自行标「启发式参数，非普适定律」✓ | **有据但被外推**（已被仓库自己标注） |
| **「Rosenshine 课堂研究 ~82% 成功率呼应」** | `references/assessment.md:130`；`CREDITS.md:206` | Rosenshine (2012) | 本轮**未在 Rosenshine 原文中找到 82%** 的表述 | **未核实** |
| **滚动窗口 ~7 题** | `references/assessment.md:123` | 无 | **否** | **无据-自定** |
| **cw 阈值：信心 ≥4 且判错** | `references/data.md:380`、`:386`；`references/assessment.md:201` | 无 | **否**（5 点量表取 4 为「高信心」是工程切分） | **无据-自定** |
| **排产产能 = 过去 14 天实测日均 × 0.8** | `references/workflow.md:73` | 无 | **否** | **无据-自定** |
| **连续 2 天未达最小可行日 → 干预；15 分钟达标线** | `SKILL.md:52`；`references/workflow.md:80–81` | 无 | **否** | **无据-自定** |
| **材料阈值 ≥40 页 / 目录 ≥60 条** | `references/workflow.md:99` | 无 | **否** | **无据-自定** |
| **单课程初期节数 ≤12** | `references/workflow.md:128` | 无 | **否** | **无据-自定** |
| **每周 ≥3 次、固定时段** | `references/workflow.md:163` | 无 | **否** | **无据-自定** |
| **逾期 >2 天停新清债；每日配额 ≤5 条 + 45 分钟时间盒** | `references/workflow.md:288–289` | 无 | **否** | **无据-自定** |
| **同一综合测验连续 3 次未达线 → 回炉** | `references/workflow.md:308` | 无 | **否** | **无据-自定** |
| **结课后第 1 / 7 / 30 天复习** | `references/workflow.md:310` | 无（且与 `CREDITS.md:259` 明确拒绝「固定 1/2/4/7/15 天艾宾浩斯表」自相矛盾） | **否** | **无据-自定** |
| **提示阶梯 5 级；同梯连续 2 次无效降一梯；累计第 2 次答错兜底** | `references/teaching.md:234`、`:239`、`:242` | 无 | **否** | **无据-自定** |
| **≤10 秒可判定检查（每步）；先写 1 步 30–60 秒** | `references/teaching.md:107`、`:236` | 无 | **否** | **无据-自定** |
| **单轮 250 字锚点** | `references/ops.md:169` | 无（仓库自标「工程约定」✓） | **否**，但仓库已诚实标注 | **无据-自定（已自标）** |
| **S/D 调度常数（1.4/2.2/3.0；1/1.5/3/6；S≤365；D∈[1,5]）** | `contracts/rules.json:159–184` | `CREDITS.md:205` 与 Anki/FSRS 对照，标「参数选择」 | **否**（与主流同向，非文献常数） | **无据-自定（已自标）** |
| **S 分档徽章 3 / 13 / 14 / 89 / 90 天** | `references/routing.md:37` | 无 | **否** | **无据-自定** |
| **生词率 >5% 不宜泛读；95% / 98% 覆盖门槛** | `references/subjects-language.md:33`；`references/disciplines/english.md:41`、`:28–30` | 未标来源（学术上对应 Nation 的词汇覆盖研究） | 本轮**未打开原文核对** | **未核实**（但这是全仓库最可能真有一手来源的一条） |
| **关键能力 1–3 项；子技能 3–7 个；④/⑤ ≤3 句；正文 ≤120 字** | `references/handout-layout.md:198`、`:312`、`:285`；`references/data.md:234` | 无 | **否** | **无据-自定** |
| **L3 检索 3–5 题；题组 2–3 道；每节核心 ≤6 题** | `references/assessment.md:151`；`contracts/rules.json:75–84` | 无 | **否** | **无据-自定** |

**总表计数**：27 行判为「无据-自定」或其数字部分无据，6 行「有据但被外推」，2 行「有据（综述级）」，3 行「未核实」。**没有一条核心教学判据的数字部分能被一手实验直接支持。**

---

## 二、逐项判定：为什么无据，以及该怎么写

### 2.1 「连续 2 次独立正确 → 撤完整解」——**数字无据，且仓库内部有三个互斥阈值**

**出现位置**：`references/handout-layout.md:692`（L1→L2 要「连续 2 次独立成功」）、`:696`（L3 保持要「连续 2 次跨会话独立成功」）、`CREDITS.md:118`（「独立正确率 ≥70–80% 即撤指导」）、`:208`、`references/teaching.md:335`（「不按出现次数硬撤」）、`:40`（「≥70–80% 即停发完整样例」）、`:336`（「伺服持续 >90%」可跳样例）、`references/subjects-math.md:158`（「七到八成」）。

**查证过程与结果**：

1. Kalyuga, Ayres, Chandler & Sweller (2003), *The Expertise Reversal Effect*, Educational Psychologist 38(1) 23–31。摘要与首页已取得（UOW Research Online 检索片段 + Exa 全文抓取）：该文自述是「review the empirical literature on the interaction between instructional techniques and levels of learner experience」，结论是**群体层面**的「Design A 对新手优、专长提高后 Design B 可反超」。**它谈的是组间交互，不是「某学员连续答对几次后撤支架」这种个体判据。**
   - **边界声明**：该文全文 PDF 本轮**未完整取得**（UOW 直链返回 0 字节，Tavily extract 失败，Exa 只回首页与摘要）。因此「该文正文里绝无『2 次』字样」这句我**不下**——标为未核实。但可确认的是：**摘要、首页、以及下文第 2 点的整章渐撤文献，都没有给出「2 次」这种判据形态。**
2. Sweller, Ayres & Kalyuga (2011) *Cognitive Load Theory* 第 13 章「The Guidance Fading Effect」（cogscisci.wordpress.com 全文已读）。这一章是「渐撤」最直接的一手综述，它给的**判据形态**是：
   - 「Knowing when to fade guidance **depends on accurate information concerning learner knowledge levels**.」
   - 具体方法是**快速在线专长诊断**：「a 'first-step' diagnostic assessment procedure according to which learners are presented with selected problems for a limited time and asked to indicate their first step towards solution」（Kalyuga & Sweller 2004 的做法）。
   - 并明说渐撤**没有统一时机**：「Faded worked examples can be effective for learners at specific levels of prior knowledge and not optimal for other learners」「Relatively more knowledgeable learners might benefit from more rapid transitioning procedures」。
   - 渐撤的**实现形态**是**完成题序列**（completion problems：早期全样例 → 逐步要求学员补更多步 → 最后无步骤），即**按题目序列渐进**，而不是「答对 N 次就整段撤掉」。

**判定**：「撤支架」这个**方向**有据（专长逆转 + 渐撤效应，A 级）；「连续 2 次」这个**数字**无据-自定；「≥70–80%」「>90%」这两个**替代阈值**同样无据。**三个数同时存在于同一仓库、指向同一机制，本身就证明它们不是从同一份文献抄来的**——至多一个可能有来源，实际上一个都没有。

**若保留，正确表述**：
> 支架撤除采用**表现驱动**的工程判据：本项技能出现独立成功证据即开始渐退（先补全题、再纯问题）。「连续 2 次」是**本产品的操作化阈值，非实验结论**；文献（Sweller, Ayres & Kalyuga 2011）给出的判据形态是「持续评估学员知识水平后动态撤除」，未规定次数或百分比。仓库内 `≥70–80%` 与 `>90%` 两个并行阈值须收敛为一个，并注明是工程取值。

**此结论不能推出**「专长逆转效应不存在」——该效应本身有强证据（v1 §3.1 已核）；也不能推出「2 次一定无效」，只能说**它没有实验依据**。

### 2.2 掌握学习阈值 80% / 90% / 连续 N 次——**综述级有据，一手实验无据，PSI 无统一数**

**出现位置**：`CREDITS.md:217`（「Kulik… 纳入线 ≥70%；现代实践综述：掌握线不低于 80%、不高于 90%」）、`references/ops.md:165`（S5 达标线「有掌握学习惯例支撑」）、`contracts/rules.json:62–74`（2/3、4/5、keypoints=2）。

**查证结果**：

1. **Bloom mastery learning**：Bloom (1968) *Learning for Mastery* 原文本轮**未取得**，其具体阈值标未核实。仓库引用的是「惯例」，不是 Bloom 原话。
2. **Keller PSI**：Eyre (2007) *Keller's Personalized System of Instruction*（thebehavioranalysttoday，已读）原文：「the unit mastery component requires that students … pass a test over this information by **reaching some mastery criterion (e.g., 80%, 85%, 90%, or 95% correct)**」——**PSI 本身没有统一阈值，各家课程自定**；且 PSI 的形态是「未达标就重学重考，考到过为止」，**不是「连续 N 次正确」**。
3. **ALEKS**：官方讲师手册（aleks.com，已读）：「instructors can set the Mastery Level for each Objective (**90% is the default setting unless changed by the instructor**)」。**90% 是厂商默认值，可被教师改，且统计的是 objective 内已掌握 topic 的百分比**——不是每题的连续正确次数。
4. **综述级支持**：Winget & Persky, *A Practical Review of Mastery Learning*（PMC10159400，已读）：「The literature recommends this standard be **no lower than what may constitute a B, or 80%, or no higher than 90%**, unless the task is so critical that it needs to be demonstrated at a high level (eg, patient safety).」——**这是综述对「文献」的转述，不是一手实验**，且它自己也在引二手（其 ref 4）。
5. **Kulik, Kulik & Bangert-Drowns (1990)** 的「108 项、+0.52 SD、纳入线 ≥70%」：本轮**未打开原文**，标未核实。

**判定**：「掌握线大致落在 80–90%」有**综述级**支持；「连续 N 次正确」这种**计数型**掌握判据在 Bloom / PSI / ALEKS 三家里**都没有对应物**（PSI 是「考到过为止」，ALEKS 是「topic 百分比」，Bloom 是「形成性测验 + 矫正 + 复测」）。仓库 `gates.min_ratio=2/3`、`final_ratio=4/5`、`restatement.keypoints=2` 是纯工程常量。

**若保留，正确表述**：
> 掌握线取 80–90% 区间，依据为掌握学习实践的**综述级**建议（Winget & Persky 2023 转述），**非一手实验**；PSI / ALEKS 的实际阈值由课程或教师自定（ALEKS 默认 90%），不存在跨产品的统一数。「连续 2 次独立正确」与「2/3、4/5 比例」是**本产品的判据设计**，无实验来源。

**此结论不能推出**「掌握学习无效」——Kulik 1990 元分析对掌握学习本身给的是正向效应（v1 §2.6 已述）；只说明**阈值数字**没有一手依据。

### 2.3 「≥1 个正例 + ≥1 个非例」——**方向有据，数量无据，且文献主张「数量应自适应」**

**出现位置**：`references/teaching.md:113`（教学动作层红线）、`references/handout-layout.md:559`（「出厂配齐正例 + 反例（或边界例）」）、`:739`、`:751`。

**查证结果**：

1. **Tennyson & Cocchiarella (1986)**, *An Empirically Based Instructional Design Theory for Teaching Concepts*, RER 56(1) 40–71（摘要已读，正文未取得）：理论核心是「**rational set** of examples and non-examples」——rational 指**按概念难度、变异度（divergence）与学员水平来配比例数**，不是固定「1 个」。该文参考文献里连续出现 Park & Tennyson (1980)「**Adaptive** design strategies for selecting **number** and presentation order of examples」、Tennyson & Rothen (1977)「**adaptive** design strategies for selecting **number** of instances」——**这条研究线的主张恰恰是「例数要自适应」，与「≥1 个」这个固定下限相反。**
2. **Klausmeier & Feldman (1975)**, *Effects of a definition and a varying number of examples and nonexamples on concept attainment*, JEP（摘要已读）：「a **rational set** of examples and nonexamples … performed significantly better than the controls」；「definition and **three** rational sets」优于「只有定义」。**注意：该研究用的是「rational set」与「三组 rational set」，不是「1 个正例 + 1 个非例」。**
3. **效应量**：本轮**未取到**同行评审元分析的合并值。唯一取到的量化结果是一篇会议稿（Cook, *Negative Examples in Lecture Improve Student Learning*，1,229 人，crossover，负例组高 21–25 个百分点，95% CI 17%–28%）——**未经同行评审，不能当效应量引用**。

**判定**：「例 + 非例优于只有定义」**有据**（Klausmeier 1975 直接实验；Tennyson 1986 综述）；「**≥1 个**」这个下限**无据-自定**，且方向上弱于文献主张（文献要求按概念难度配比，可能远超 1 个）。

**若保留，正确表述**：
> 每个新概念至少配 1 个正例 + 1 个非例或边界例，且先于检验题存在。**「至少 1 个」是本产品的最低工程下限，不是实验得出的最优例数**；概念教学研究（Tennyson & Cocchiarella 1986）主张例数应按概念难度与变异度自适应，本产品未实现自适应，故取保守下限。

**此结论不能推出**「1 个正例 + 1 个非例就足以掌握概念」——恰恰相反，文献提示例数不足会损害概念习得；也不能推出「例数越多越好」，Tennyson 线的主张是**匹配**而非**堆量**。

### 2.4 「4±1 组块」→「每屏/每单元 ≤7±2 个节点」——**数字有据，用法是跨层次外推，且引错了数**

**出现位置**：`CREDITS.md:191`（「Miller 1956 / Cowan 2001｜工作记忆 7±2 / 4±1 chunks——映射表『节点 ≤7±2 设计经验值』与『列表 ≤7 项』的阈值根源」）、`references/handout-layout.md:277`（「记忆 5–7 chunk；概念 5–7；程序 3–5 个决策点；设计 1–3 个案例」）、`:1113`（「一次呈现的节点 ≤7±2」）、`:1190`（「信息元素 ≤7±2」）、`:423`（「数万字符级长文远超工作记忆承载」）。

**查证结果**（Cowan 2001, BBS 24(1) 87–114，摘要已读，全文未取得）：

- 原文摘要：「a single, central capacity limit **averaging about four chunks** is implicated」——**4 是「平均约 4 个 chunk」的容量估计**。
- **关键限定**：原文紧接着说，容量极限「will be useful in analyses of information processing **only if the boundary conditions for observing them can be carefully described**」，并列出四个条件：①信息过载使 chunk 退化为单个刺激；②采取步骤**专门阻止 recoding**（阻止把刺激组合成更大的 chunk）；③容量极限造成的表现不连续；④容量的各种间接效应。**即：4 是在「阻止复述/组块化」条件下测得的存储上限，不是「一屏能放几个概念」的上限。**
- **仓库内部矛盾**：`CREDITS.md:191` 把 Cowan 的 4±1 与 Miller 的 7±2 并列作为「阈值根源」，但**实际落地的规则用的是 7±2**（`handout-layout.md:1113`、`:1190`）与 **5–7**（`:277`）。**引的是 Cowan 的 4，用的是 Miller 的 7。** 而 Miller 1956 原文自己就说 7 是「rough estimate and a rhetorical device rather than a real capacity limit」（Cowan 2001 摘要转述）。
- v1 底稿 §3.1 的批判（「4±1 是被滥用最严重的一条…应降级为写作启发式」）**没有被落进运行时文件**，`handout-layout.md:277` 仍写成硬性单元数。

**判定**：数字（4、7）**有据**；「每屏新概念 ≤N」「每单元 5–7 chunk」**无据-自定**，属跨层次外推（存储容量 → 教学呈现处方），且仓库引用的数字与使用的数字不一致。

**若保留，正确表述**：
> 讲义单元数与单屏节点数取 5–7（或 ≤7±2）是**写作启发式 / 版面工程经验值**，来源为 Miller (1956) 的工作记忆粗略估计与 Cowan (2001) 的容量上限研究，**二者测的是存储容量，不是教学呈现的最优数量，不能推出「每屏超过 N 个概念就学不会」**。Cowan 的 4 是「阻止复述条件下」的容量，不适用于有讲解、有图示、可回看的讲义场景。

**此结论不能推出**「工作记忆容量不存在」或「分组无益」——分组、分段、降低外在负荷都有独立证据（v1 §3.1 分段原则、Mayer segmenting）；只说明**具体数字 N 没有教学实验依据**。

### 2.5 间隔「最优间隔 ≈ 保持期 10–20%」——**归属错、数字错，正确数字在 2008 且非常数**

**出现位置**：v1 底稿 §4.2（「Cepeda 的最优间隔 ≈ 保持期的 10–20%，该比例是经验规律」）与「未核实清单」第 8 条；运行时 `CREDITS.md:204`（「Cepeda et al. 2006/2008：最优复习间隔约为测验延迟的 5%–20%」）。

**查证结果**：

1. **Cepeda, Pashler, Vul, Wixted & Rohrer (2006)**, *Distributed Practice in Verbal Recall Tasks*, Psych Bull 132(3) 354–380。已抽全文（augmentingcognition.com 版，136,318 字符）并做正则扫描：
   - `/\d+%\s*(of|to)?\s*(the\s*)?retention interval/` → **0 处匹配**
   - `/10\s*[–\-]\s*20%/` → **0 处匹配**
   - 全文 13 处百分号，全部是别的含义（「80% 的研究显示分散练习有益」「80% 的平均表现差异用了 <1 天的保持期」「85% 的数据来自年轻人」等）。
   - 该文关于最优间隔的结论只有定性式：「the ISI producing maximal retention **increased as retention interval increased**」「the optimal ISI will likely be **well in excess of 1 day**」。
   - **结论：2006 文不含「10–20%」也不含「5–20%」。**
2. **Cepeda, Vul, Rohrer, Wixted & Pashler (2008)**, *Spacing Effects in Learning: A Temporal Ridgeline of Optimal Retention*, Psych Science 19(11) 1095–1102。摘要已抽（mrbartonmaths 版 PDF，37,513 字符）+ PubMed 19076480 摘要，两处一致：
   - 论文摘要：「The optimum gap value was about **20% of the test delay** for delays of a few weeks, **falling to about 5% when delay was one year**.」
   - PubMed 摘要：「the optimal gap declined from about **20 to 40% of a 1-week test delay** to about **5 to 10% of a 1-year test delay**.」
   - 正文另有：「about a **20% ratio** of gap to retention interval optimi[zes]…」（并紧接着说明这个固定比例假设**与数据不符**）、「optimal gap for RI = 350 equals 23 days, which is just **7%** of the RI」。
   - **结论：数字在这里，但它是「随保持期下降的比例」，不是「10–20% 的固定区间」。**
3. 「10–20%」这个说法的来源是 **APS Observer 的科普文章**（*Temporal Spacing and Learning*，检索片段已读：「Performance was best when the ISI was **10 to 20 percent** of the retention interval (Cepeda et al., 2006)」）——**科普转述，且把 2008 的结果错挂到 2006，并把随延迟下降的比例压成一个区间。**

**判定**：**「10–20%」无据-自定（且归属错）**；**「5–20%」数字有据但被外推**（把「随保持期从 20–40% 降到 5–10% 的函数」压成固定区间；归属把 2006 也算进去是错的）。

**若保留，正确表述**：
> 复习间隔取「保持期的一个比例」，该比例**随保持期增长而下降**：保持期数周时约为其 20%（1 周保持期可到 20–40%），保持期 1 年时降到约 5–10%（Cepeda et al. 2008, Psych Science 19(11) 1095–1102）。**不存在「10–20%」这个固定区间**——该表述出自科普转述而非原文。本产品的 `scheduler.py` 采用 S/D 双参数近似，**不实现该比例函数**，故本产品**未**落实这条文献结论。

**此结论不能推出**「间隔重复无效」——分散练习优于集中是 A 级结论（Cepeda 2006 本身即支持）；也不能推出「本产品的调度算法有文献依据」——它是自研近似，`CREDITS.md:204` 已自标「工程取舍」，这点是诚实的。

### 2.6 85% 难度伺服——**数字有据但适用域完全不同（仓库已自标，此处仅确认）**

**出现位置**：`references/assessment.md:125–130`；`references/ops.md:164`；`CREDITS.md:206`。

**查证结果**：Wilson, Shenhav, Straccia & Cohen (2019), *The Eighty Five Percent Rule for optimal learning*, Nat Commun（摘要已读）：「For all of these **stochastic gradient-descent based learning algorithms**, we find that the optimal error rate for training is around **15.87%** or, conversely, that the optimal training accuracy is about **85%**.」——**限定在二分类任务 + SGD 类学习算法（神经网络、动物学习模型）**，不是课堂、不是人类学员的知识测验。

**判定**：数字有据；**适用域是机器学习/计算神经科学模型，不是教学**。仓库在 `assessment.md:130` 与 `ops.md:164` 已明确标「启发式参数，非普适定律」——**这是全仓库对数字最诚实的一处**，应作为其他条目的写法模板。

**若保留**：保持现状即可（已自标）。建议补一句「Wilson 2019 的实验对象是神经网络与动物学习模型，非人类课堂测验」。

**此结论不能推出**「85% 正确率对人类学习最优」——原文没有做人类被试的教学实验；也不能推出「70% 或 95% 更差」——该函数只在模型里成立。

### 2.7 「Rosenshine 课堂研究 ~82% 成功率」——**未核实**

**出现位置**：`references/assessment.md:130`；`CREDITS.md:206`（「Rosenshine 课堂研究 ~82% 成功率呼应」）。

**查证结果**：Rosenshine (2012) *Principles of Instruction*（American Educator 36(1) 12–19）本轮**未逐字检索**该数字。v1 底稿已核该文为 B+ 级综述，但未提 82%。

**判定**：**未核实**。若保留，须补出处（哪张表、哪项研究），否则与「85% 伺服」的呼应关系是**两个未核实数字互相印证**，不构成证据。

**此结论不能推出**「Rosenshine 支持 85% 伺服」——在该数字核实前，这层呼应只是修辞。

---

## 三、顺带扫描：references/ 里其他「看起来像实验结论、实为产品自定」的硬数字

以下为 `references/`（27 个 md，含 `disciplines/`）中所有带单位的硬数字，已剔除纯格式/排版规范（如 WCAG 对比度 4.5:1、行宽 25–40 字——这些有标准依据且仓库已自标「版式基线，非闸口」）。

| 数字 | 位置 | 性质 | 判定 |
|---|---|---|---|
| 单次学习段 ≤50 分钟；到点提示休息 10 分钟 | `workflow.md:87`；`SKILL.md:47` | 产品节律约定 | 无据-自定 |
| 22:30 后不排新内容 | `SKILL.md:47` | 产品政策（无任何睡眠文献支撑该时点） | 无据-自定 |
| 15 分钟最小可行日；连续 2 天未达才干预 | `workflow.md:80–81`；`SKILL.md:52` | 产品政策（「never-miss-twice」） | 无据-自定 |
| 过去 14 天实测日均 × 0.8 | `workflow.md:73` | 排产工程系数 | 无据-自定 |
| 材料阈值 ≥40 页 / 目录 ≥60 条；约 500 字/页 | `workflow.md:99` | 工程分诊阈值 | 无据-自定 |
| 单课程初期节数 ≤12 | `workflow.md:128` | 产品建议 | 无据-自定 |
| 每周 ≥3 次、固定时段 | `workflow.md:163` | 产品建议 | 无据-自定 |
| 续学 ≥3 天先出 1 道 30 秒回忆题；答不出 3 分钟回顾 | `ops.md:252`；`workflow.md:54` | 产品流程（`CREDITS.md:226` 已自标「工程阈值，非文献常数」✓） | 无据-自定（已自标） |
| 逾期 >2 天停新；每日配额 ≤5 条 + 45 分钟时间盒 | `workflow.md:288–289` | 产品政策 | 无据-自定 |
| 连续 3 天触发停新 → 下调产能一档 | `workflow.md:290` | 产品政策 | 无据-自定 |
| 综合测验连续 3 次未达线 → 回炉 | `workflow.md:308` | 产品政策 | 无据-自定 |
| 结课后第 1 / 7 / 30 天复习 | `workflow.md:310` | **产品政策，且与 `CREDITS.md:259` 拒绝「固定艾宾浩斯表」矛盾** | 无据-自定 + 内部矛盾 |
| 提示阶梯 5 级；同梯连续 2 次无效降梯；累计第 2 次答错兜底 | `teaching.md:234/239/242` | 产品交互设计 | 无据-自定 |
| 每步 ≤10 秒可判定检查；先写 1 步 30–60 秒 | `teaching.md:107/236` | 产品交互设计 | 无据-自定 |
| 滚动窗口 ~7 题；n<5 标样本过小 | `assessment.md:123/128` | 统计工程约定 | 无据-自定 |
| 信心 1–5 量表，≥4 记 cw | `data.md:380/386`；`assessment.md:201` | 量表切分 | 无据-自定 |
| 关键能力 1–3 项；子技能 3–7 个；机制 3–5 步 | `handout-layout.md:198/312/314` | 讲义组织启发式 | 无据-自定 |
| ④/⑤ ≤3 句；摘要 ≤3 句；线索卡 ≤7 条 | `handout-layout.md:285/750` | 版式启发式 | 无据-自定 |
| 正文/日志每条 ≤120 字；逐字引用 ≤80 字 | `data.md:234`；`teaching.md:377` | 版式启发式 | 无据-自定 |
| 记忆 5–7 chunk；概念 5–7；程序 3–5 决策点；设计 1–3 案例 | `handout-layout.md:277` | 跨层次外推自工作记忆容量 | 无据-自定（见 §2.4） |
| 一次呈现节点 ≤7±2；信息元素 ≤7±2 | `handout-layout.md:1113/1190` | 同上 | 无据-自定（见 §2.4） |
| 表格 2–4 列；列表 ≤3 层；单元格 ≤2 句；正文行长 25–40 字（上限 48） | `handout-layout.md:1219/1222/1223`；`contracts/rules.json:335–387` | 版式基线（WCAG / W3C clreq 有据，仓库已自标「参考值非闸口」✓） | 有据（标准，非实验） |
| SVG 图内文字 ≥14px；线宽 ≥1.5；对比 ≥4.5:1 / 3:1 | `handout-layout.md:1116`；`contracts/rules.json:338–339` | WCAG 标准 | 有据（标准） |
| S 分档徽章 3 / 13 / 14 / 89 / 90 天 | `routing.md:37` | 呈现层分档 | 无据-自定 |
| 生词率 >5% 不宜泛读；95% / 98% 覆盖 | `subjects-language.md:33`；`english.md:28–30/41` | **学术上对应 Nation 词汇覆盖研究，本轮未核原文** | 未核实 |
| 距考试 ≤2 周（可在 7–21 天调）；≤4 周自动切 B 档 | `workflow.md:31/90`；`teaching.md:414` | 产品政策 | 无据-自定 |
| 每题/每节题量：自测 2、题组 2–3、单元检验 ≤1、核心 ≤6、L3 复习 3–5、加练 ≤3 | `contracts/rules.json:75–84` | 产品常量 | 无据-自定 |
| 复述通过 = 覆盖 ≥2 个关键点 | `contracts/rules.json:72–74`；`assessment.md:171` | 产品常量 | 无据-自定 |
| S/D 调度常数（1.4/2.2/3.0；1/1.5/3/6；S≤365；D∈[1,5]；r 0.25–2.0） | `contracts/rules.json:159–184` | 自研算法参数（`CREDITS.md:205` 已自标「参数选择」✓） | 无据-自定（已自标） |
| 单轮 250 字锚点 | `ops.md:169` | 工程约定（已自标✓） | 无据-自定（已自标） |

**扫描结论**：`references/` 里**唯一有真正一手学术来源的硬数字**是排版/可读性那一组（WCAG / W3C clreq，属**标准**而非实验）与生词覆盖率（待核）。**所有教学判据类数字——时长、次数、题量、百分比、天数——全部是产品自定。** 值得肯定的是：`ops.md:164–170` 与 `CREDITS.md` 的「边界标注」列已经为其中一部分（85%、250 字、S/D、续学回忆）做了诚实标注，**问题在于这套标注没有覆盖撤架阈值、掌握线、4±1、间隔比例这四个最容易被下游当科学结论引用的数字。**

---

## 四、未核实清单（明写，不猜）

1. **Kalyuga et al. (2003) 全文**：UOW 直链返回 0 字节，Tavily extract 失败，Exa 只回首页 + 摘要。**该文正文里是否出现过任何「连续 N 次」式判据，本轮无法确认**。已确认的是：其摘要自述为「组间交互」综述，且渐撤的权威综述（Sweller, Ayres & Kalyuga 2011 ch.13）给的判据形态是持续诊断评估，无次数阈值。
2. **Sweller, Ayres & Kalyuga (2011) 第 13 章完整页码**：全文已读（cogscisci.wordpress.com 版 PDF 抽取），但**该 PDF 未带连续页码**，故本文件不写页码，只写章节名。
3. **Bloom (1968) *Learning for Mastery* 原文**：未取得，其具体掌握阈值（常被引为 80–90%）未逐字核对。
4. **Kulik, Kulik & Bangert-Drowns (1990) 的「108 项、+0.52 SD、纳入线 ≥70%」**：未打开原文，按 `CREDITS.md:217` 转述记录，未独立验证。
5. **Rosenshine (2012) 的「~82% 成功率」**：未在该文中定位，见 §2.7。
6. **Tennyson & Cocchiarella (1986) 正文**：仅取得摘要 + 参考文献列表（SAGE 页），「rational set」的**具体例数建议**（该文是否给出如「n 个正例 + n 个非例」的数值）**未核实**。
7. **正例/非例的元分析效应量**：未取到同行评审合并值；仅取到未经同行评审的会议稿（Cook 2025，+21~25 个百分点）。
8. **Klausmeier & Feldman (1975) 的具体效应量**：摘要只报显著性，未报 d / η²，未取到。
9. **Cowan (2001) 全文**：仅取得摘要（Cambridge Core + PubMed），四个边界条件的完整表述按摘要转述。
10. **Cepeda et al. (2006) 全文**：已抽 136,318 字符并做正则扫描（「N% of retention interval」0 处匹配），但**该抽取版可能非最终排版版**，故「2006 不含该比例」这一判断的强度为「高但非绝对」。
11. **Nation 的词汇覆盖研究（95% / 98% / 生词率 5%）**：`subjects-language.md:33` 与 `english.md:28–30` 的数字本轮**未打开原文核对**，标未核实。这是全仓库最可能真有一手来源的一条，建议下一轮优先补。
12. **`CREDITS.md:191` 所称「Miller 1956 / Cowan 2001 → 列表 ≤7 项」的映射**：Miller 1956 原文本轮未取得；Cowan 2001 摘要明确说 Miller 的 7「was meant more as a rough estimate and a rhetorical device than as a real capacity limit」——**用 7 作硬阈值与该转述直接冲突**。

---

## 五、给下游的三条硬约束

1. **不得把下列数字写成「研究表明」**：连续 2 次 / 70–80% / >90%（撤架）、2/3 与 4/5（闸口比例）、5–7 chunk 与 ≤7±2 节点（讲义单元数）、10–20%（间隔比例）、50 分钟（学习段）、85%（伺服，除非同时写明「对象是 SGD 模型」）。**此结论不能推出**这些数字「一定错」——只能说它们没有一手实验依据，改了也不会因此变得更有依据。
2. **「有据但被外推」的四条（撤架方向、例/非例、工作记忆容量、间隔比例）可以保留结论、必须改措辞**：保留机制陈述，删掉具体数字或把它标成工程取值。**此结论不能推出**「机制本身不可信」——四条机制的**方向**都有 A 级证据。
3. **仓库已有一套诚实标注机制（`ops.md:157` 三档核验状态 + `CREDITS.md:199` 边界标注列），但它漏掉了最危险的四个数字**。建议把本文件 §1 的判定直接并入 `CREDITS.md` 的边界标注列，优先级高于新增任何理论条目。**此结论不能推出**「现有标注机制无效」——它是全仓库做得最好的一处，问题只在覆盖率。

---

*本文件为证据审计，不改动任何运行时判据。凡涉及判据改动，须经真实回放与冷读验证后方可入库（口径同 v1 底稿末句）。*

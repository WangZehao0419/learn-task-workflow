# 知识组织与可视化：思维导图、知识卡片、概念图与六类 SVG 图示

- **调研日期**：2026-11-09
- **状态**：已完成一轮一手来源核查；标注「未核实」处为未取得可核对来源的断言，不得直接引用。
- **用途**：为 `learn-task-workflow` 决策「知识卡片 / 概念图 / 六类 SVG」是否升格为一等产物，并给出可判定的落地规则与字段级 schema 草案。
- **已查范围**：Crossref / Semantic Scholar 书目核验（DOI 逐条对回）、Tavily 全文抽取（PDF 与期刊页）、官方文档与源码直读（Anki、Mermaid、markmap、Graphviz、MDN、W3C）、仓库内既有实现实测（`scripts/ltw_typography.py`）。未做的是：付费墙论文全文精读（仅取摘要与可公开段落）、LLM 生成 SVG 的对照实验（无预算）。

## 来源清单

| # | 来源 | URL / DOI | 级别 | 访问日期 |
|---|---|---|---|---|
| S1 | Nesbit & Adesope (2006) *Learning With Concept and Knowledge Maps: A Meta-Analysis*, Review of Educational Research 76(3):413–448 | doi:10.3102/00346543076003413 · https://www.sfu.ca/~jcnesbit/research/NesbitAdesope2006.pdf | A 原始元分析（全文） | 2026-11-09 |
| S2 | Schroeder, Nesbit, Anguiano & Adesope (2018) *Studying and Constructing Concept Maps: a Meta-Analysis*, Educ Psychol Rev 30:431–455 | doi:10.1007/s10648-017-9403-9 | A 元分析（摘要） | 2026-11-09 |
| S3 | Anastasiou, Wirngo & Bagos (2024) *The Effectiveness of Concept Maps on Students' Achievement in Science: A Meta-Analysis*, Educ Psychol Rev 36:39 | doi:10.1007/s10648-024-09877-y | A 元分析（开放全文） | 2026-11-09 |
| S4 | Izci & Akkoc (2024) *The impact of concept maps on academic achievement: A meta-analysis*, Heliyon 10(1):e23290 | doi:10.1016/j.heliyon.2023.e23290 | A 元分析（摘要） | 2026-11-09 |
| S5 | Horton, McConney, Gallo, Woods, Senn & Hamelin (1993) *An investigation of the effectiveness of concept mapping as an instructional tool*, Science Education 77(1) | doi:10.1002/sce.3730770107 | A 原始元分析（经 S1 转述数据） | 2026-11-09 |
| S6 | Shi, Yang, Dou & Zeng (2023) *Effects of mind mapping-based instruction on student cognitive learning outcomes: a meta-analysis*, Asia Pacific Educ Rev 24(3):303–317 | doi:10.1007/s12564-022-09746-9 | A 元分析（摘要） | 2026-11-09 |
| S7 | Aljamal et al. (2025) *Efficacy of mind maps and concept maps … preclinical medical students: a systematic review*, Adv Health Sci Educ 31(2):705–725 | doi:10.1007/s10459-025-10437-4 · PMID 40553305 | A 系统综述（PubMed 摘要） | 2026-11-09 |
| S8 | Karpicke & Blunt (2011) *Retrieval Practice Produces More Learning than Elaborative Studying with Concept Mapping*, Science | doi:10.1126/science.1199327 | A 原始 RCT | 2026-11-09 |
| S9 | Dunlosky, Rawson, Marsh, Nathan & Willingham (2013) *Improving Students' Learning With Effective Learning Techniques*, PSPI 14(1) | doi:10.1177/1529100612453266 | A 综述+效用分级 | 2026-11-09 |
| S10 | Novak & Cañas (2008) *The Theory Underlying Concept Maps and How to Construct and Use Them*, IHMC CmapTools 2006-01 Rev 01-2008 | https://cmap.ihmc.us/publications/researchpapers/theoryunderlyingconceptmaps.pdf | A 理论一手（全文） | 2026-11-09 |
| S11 | Novak & Gowin (1984) *Learning How to Learn*, Cambridge UP | doi:10.1017/cbo9781139173469 | A 专著 | 2026-11-09 |
| S12 | Torre, Durning & Daley (2017) *Concept maps: Definition, structure, and scoring*, Acad Med 92 — 附录复述 Novak & Gowin 评分权重 | http://links.lww.com/ACADMED/A489 | A 二手转述一手评分式（权重数字可核对） | 2026-11-09 |
| S13 | Ruiz-Primo & Shavelson (1996) *Problems and issues in the use of concept maps in science assessment*, JRST 33(6):569–600 | doi:10.1002/(SICI)1098-2736(199608)33:6<569::AID-TEA1>3.0.CO;2-M | A 原始方法论批判 | 2026-11-09 |
| S14 | Ruiz-Primo, Schultz, Li & Shavelson (1998) *Comparison of the Reliability and Validity of Scores from Two Concept-Mapping Techniques* (ERIC ED422378) | https://files.eric.ed.gov/fulltext/ED422378.pdf | A 原始实证（全文） | 2026-11-09 |
| S15 | Wozniak (1999, updated) *Effective learning: Twenty rules of formulating knowledge*, SuperMemo | https://www.supermemo.com/en/blog/twenty-rules-of-formulating-knowledge | A 产品一手文档（作者经验，非实验） | 2026-11-09 |
| S16 | Anki Manual — Getting Started（note / card / deck / note type / 卡片状态） | https://docs.ankiweb.net/manual/getting-started.md | A 官方文档 | 2026-11-09 |
| S17 | Anki Manual — Card Generation（条件替换、空正面不生成卡） | https://docs.ankiweb.net/manual/templates/generation.md | A 官方文档 | 2026-11-09 |
| S18 | Anki Manual — Adding/Editing（字段拆分理由、重复检查、Effective Learning） | https://docs.ankiweb.net/manual/editing.md | A 官方文档 | 2026-11-09 |
| S19 | Schmidt (2018) *Niklas Luhmann's Card Index: The Fabrication of Serendipity*, Sociologica 12(1):53–60 | doi:10.6092/issn.1971-8853/8350 | A 档案研究一手 | 2026-11-09 |
| S20 | MDN — SVG `viewBox` | https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/viewBox | A 标准文档 | 2026-11-09 |
| S21 | MDN — SVG `<text>`（"does not wrap by default"） | https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/text | A 标准文档 | 2026-11-09 |
| S22 | Mermaid — Accessibility Options（accTitle/accDescr → `<title>`/`<desc>` + aria-labelledby/describedby） | https://mermaid.js.org/config/accessibility.html | A 官方文档 | 2026-11-09 |
| S23 | mermaid-cli README + npm manifest（`engines.node >=22.13.0`，peerDependency `puppeteer ^25`） | https://github.com/mermaid-js/mermaid-cli | A 官方仓库/包元数据 | 2026-11-09 |
| S24 | markmap README + `packages/cli/src/main.ts` + `packages/render/src/svg.ts`（`--svg`；`toSVGString` 输出含 `<style>`、无 `<title>/<desc>`） | https://github.com/markmap/markmap | A 官方仓库源码 | 2026-11-09 |
| S25 | Graphviz — DOT Language / Layout Engines 文档 | https://graphviz.org/doc/info/lang.html · https://graphviz.org/documentation | A 官方文档 | 2026-11-09 |
| S26 | Excalidraw README（"Export to PNG, SVG"；`.excalidraw` JSON 开放格式） | https://github.com/excalidraw/excalidraw | A 官方仓库 | 2026-11-09 |
| S27 | d3 README（"low-level approach built on web standards"，浏览器运行时库） | https://github.com/d3/d3 | A 官方仓库 | 2026-11-09 |
| S28 | Cleveland & McGill (1984) *Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods*, JASA 79(387) | doi:10.1080/01621459.1984.10478080 | A 原始实验（摘要+通行转述秩次） | 2026-11-09 |
| S29 | Ghoniem, Fekete & Castagliola (2005) *On the readability of graphs using node-link and matrix-based representations*, Information Visualization 4(2) | doi:10.1057/palgrave.ivs.9500092 | A 原始受控实验（经转述取值，全文付费） | 2026-11-09 |
| S30 | Larkin & Simon (1987) *Why a Diagram is (Sometimes) Worth Ten Thousand Words*, Cognitive Science 11(1) | doi:10.1111/j.1551-6708.1987.tb00863.x | A 原始论文 | 2026-11-09 |
| S31 | Harp & Mayer (1998) *How seductive details do their damage*, J Educ Psychol 90(3):414 | doi:10.1037/0022-0663.90.3.414 | A 原始实验 | 2026-11-09 |
| S32 | Rey (2012) *A review of research and a meta-analysis of the seductive detail effect*, Educ Res Rev 7(4) | doi:10.1016/j.edurev.2012.05.003 | A 元分析 | 2026-11-09 |
| S33 | Sundararajan & Adesope (2020) *Keep it Coherent: A Meta-Analysis of the Seductive Details Effect*, Educ Psychol Rev | doi:10.1007/s10648-020-09522-4 | A 元分析（摘要） | 2026-11-09 |
| S34 | Kalyuga, Chandler & Sweller (1999) *Managing split-attention and redundancy in multimedia instruction*, Applied Cognitive Psychology 13:351–371 | doi:10.1002/(SICI)1099-0720(199908)13:4<351::AID-ACP589>3.0.CO;2-6 | A 原始实验 | 2026-11-09 |
| S35 | Mayer, Heiser & Lonn (2001) *Cognitive constraints on multimedia learning*, J Educ Psychol 93(1):187 | doi:10.1037/0022-0663.93.1.187 | A 原始实验 | 2026-11-09 |
| S36 | Chi & Wylie (2014) *The ICAP Framework*, Educational Psychologist 49(4) | doi:10.1080/00461520.2014.965823 | A 理论框架（有实证支撑） | 2026-11-09 |
| S37 | Miller (1956) *The Magical Number Seven, Plus or Minus Two*, Psychological Review 63(2) | doi:10.1037/h0043158 | A 原始论文 | 2026-11-09 |
| S38 | Cowan (2001) *The magical number 4 in short-term memory*, Behavioral and Brain Sciences 24(1) | doi:10.1017/s0140525x01003922 | A 原始综述 | 2026-11-09 |
| S39 | Collins & Loftus (1975) *A spreading-activation theory of semantic processing*, Psychological Review 82(6) | doi:10.1037/0033-295x.82.6.407 | A 原始理论 | 2026-11-09 |
| S40 | W3C *Requirements for Chinese Text Layout 中文排版需求* | https://www.w3.org/TR/clreq/ | A 标准文档 | 2026-11-09 |
| S41 | 仓库实测：`scripts/ltw_typography.py::_svg_problems` 行为验证 | 本地执行，见 §5.3 | A 自测 | 2026-11-09 |
| S42 | Liu, Zhao, Ma & Bo (2014) *The effect of mind mapping on teaching and learning: A meta-analysis*, Standard Journal of Education and Essay 2(1):17–31 | Crossref 无 DOI 记录；经 S6 参考文献引述 | C 可信度存疑（见 §2.3） | 2026-11-09 |

## 0. 结论摘要

1. **概念图有效，但效应是条件性的、异质的，且很可能被高估。** 三个独立元分析给出 g≈0.60 / 0.78 / 1.08，跨度为两倍；S1 自己报告「大多数子集异质性显著」，并指出高效应值大量来自「对照组是讲演/讨论」的研究。
2. **思维导图的证据显著弱于概念图**，且 Buzan 的「放射性思维」缺少可检验的认知基础；中文语境里被大量当作概念图同义词，这是术语混淆。
3. **Zettelkasten 对学习成绩的因果效应：未核实。** 找不到任何对照实验。Luhmann 的「九万张卡片涌现理论」是被营销的叙事，一手档案研究（S19）给出的机制是**固定编号结构 + 关键词索引**，不是「自由链接涌现」。
4. **知识卡片是目前唯一有清晰可执行数据结构的方向**（Anki note/field/card/cloze/deck 全部有一手文档），Wozniak 的 20 条规则可直接转成可判定的写入前检查表。
5. **六类 SVG 的「六类」本身没有文献支撑**，是工程分类；但每类图背后的判据（感知任务等级、计算效率、冗余回避）有一手实证。
6. **两条负面发现**：(a) 可视化在教学里最常见的失败不是「画得丑」，而是**冗余**（图+重复文字）与**装饰性细节**，两者都有元分析支持其有害；(b) 仓库现有的 SVG 校验器**可被绕过**（实测，见 §5.3），当前对读者版 SVG 的保障是纸面约束。

---

## 1. 知识组织的既有理论与方法

### 1.1 Zettelkasten（卡片盒笔记法）

**Luhmann 的原始做法（一手）**：Schmidt (2018, S19) 基于比勒费尔德大学 Luhmann 档案的实物研究指出，卡片盒分两套（文献卡片约 15000 张、概念卡片约 90000 张），核心机制是**固定位置的编号系统**（如 `21/3d7a6`）——新卡只能插在「某张卡之后」，不允许任意位置新增。这不是「自由网络」，是**强制线性槽位 + 关键词索引**，靠编号的树状延展产生「相邻即相关」的意外发现。

**关键判据**：Zettelkasten 的可迁移内核不是「原子化卡片 + 双向链接」，而是：

- **一卡一意**（atomicity）：一张卡只承载一个可命名的思想；
- **强制归属**：新卡必须声明「它接在哪张卡后面」或「它被哪个关键词索引」，不允许孤立存在；
- **重述而非摘录**：卡片内容是用自己的话写的完整句子，不是摘抄。

**误读（必须写明）**：中文互联网流行的「Zettelkasten = 双链笔记 + 涌现知识体系」是产品化叙事。**「涌现」对学习成绩的因果效应：未核实**——检索不到任何对照实验或准实验。Schmidt 用的原话是 "fabrication of serendipity"（**制造**偶然），即结构是被设计出来逼出联想的，不是自发涌现的。

**对 prompt agent 的可执行翻译**：不做「卡片盒」，只借三条硬规则——卡片的 `claim` 字段必须是一句可判真假的话；卡片必须有 `parent_id` 或 `index_term`（不许野卡）；卡片正文禁止逐字复制讲义原文（可用字符串相似度阈值判定）。

### 1.2 概念图（Novak）

**定义（一手，S10）**：概念（concepts，圆圈/方框内的标签）+ 连线 + **连线上的连接词**（linking words）构成**命题**（proposition）。三条结构特征：层级（最一般在上）、**交叉连接**（cross-links，跨层级/跨领域的连接，Novak 认为这是创造性思维的来源）、**具体实例**（不作为概念框，单独标出）。制图必须先有 **focus question**。

**评分法（Novak & Gowin 1984，经 S12 复述的权重）**：

| 成分 | 权重 | 判定 |
|---|---|---|
| 命题（proposition） | 1 分/条 | 连接词是否构成有效陈述 |
| 层级（hierarchy） | 5 分/层 | 是否体现一般→具体的层级 |
| 交叉连接（cross-link） | 10 分/条 | 是否跨层级/跨分支且有效 |
| 实例（example） | 1 分/个 | 是否为具体事件/对象 |

S12 给出的算例：11 条命题 + 4 层 + 1 条交叉连接 = 11 + 20 + 10 = 41 分。

**这张权重表本身就是一条可执行规则**：交叉连接值 10 倍于命题，意味着**「能不能连出跨分支的关系」才是概念图的核心信号**，堆节点不加分。这与 §2 的实证互相印证。

**必须说的批判（一手，S13/S14）**：Ruiz-Primo & Shavelson (1996) 系统指出概念图评分的效度问题——「概念图」是一个伞形术语，任务、作答形式、评分系统三者任意组合都叫概念图，导致分数不可比。其 1998 年实证（S14）更直接：**construct-a-map 与 fill-in-the-map 两种技法的分数相关仅 r≈.46**（跨分数类型平均），作者结论是「两种技法测量的是相连理解（connected understanding）的**部分重叠但不等价**的方面」。换言之：**概念图分数不稳定，不能当唯一判据**。

### 1.3 思维导图（Buzan）与学术界的结论

Buzan 于 1960 年代提出 mind map，主张「放射性思维」（radiant thinking）、中心词 + 分支 + 颜色 + 图像 + 单词而非短语。**「放射性思维」的认知科学基础：未核实**——检索不到 Buzan 的理论有任何同行评审的实证支撑；它是一套设计主张，不是可检验的认知模型。

学术界的处理方式是把 mind map 当作「树状层级图的一种」，与 concept map 混在同一批元分析里（S1 标题即 "concept and knowledge maps"）。专门针对思维导图的元分析里，质量最高的一篇是 **S6（Shi et al. 2023, Asia Pacific Education Review）**，其结论方向为正，但效应受学段、学科、实施时长等调节变量强烈影响。

**术语必须分开**（本技能要写死的一条）：概念图 = **有向、带边标签、允许多父、强调交叉连接**；思维导图 = **无向树、中心辐射、边无标签**。二者不可互换，因为只有前者能承载「命题」，而命题才是可判分的单位。

### 1.4 知识图谱 / 语义网络

一手源头是 Quillian 的语义网络模型与 Collins & Loftus (1975, S39) 的扩散激活理论：语义记忆是节点网络，激活沿连线扩散并按距离衰减。**这是认知模型，不是教学法**——它解释「为什么相关概念互相 priming」，不告诉你该怎么教。

对 agent 的可执行含义只有一条：**边的语义必须被显式声明**（`rel_type`），因为「扩散」只有在边有类型时才可预测。三元组 `(head, rel, tail)` 是这套理论唯一能落成数据结构的部分；「知识图谱提升学习成绩」这个断言**未核实**（属于 §6 的营销词）。

### 1.5 Bloom 知识维与知识树

仓库已用 Anderson & Krathwohl (2001) 修订版的知识维做 KP 分型（事实/概念/程序/元认知）。这条用法是**分类学**，不是学习理论，本身不产生效应，但它是**选图型的依据**：

- 事实性知识 → 卡片（原子事实，最小信息原则）；
- 概念性知识 → 概念图（命题 + 交叉连接）；
- 程序性知识 → 流程图（步骤 + 分支）；
- 元认知知识 → 时间线 / 决策树（自我监控节点）。

这条映射是 §5 判据的来源之一：**图型由知识类型决定，不由「好看」决定。**

---

## 2. 一手实证：概念图 / 思维导图到底有没有效

**这一节是全篇最需要冷静的地方。答案不是「有效」或「无效」，而是「在特定条件下、相对特定对照、有中等效应，且异质性很大」。**

### 2.1 三个概念图元分析的数字对不上

| 元分析 | 纳入研究 | 效应量 | 关键调节 |
|---|---|---|---|
| S1 Nesbit & Adesope 2006 | 55 研究 / 5818 人 / 67 效应量 | 总 **.604**；**自己画 .819**（k=27）vs **看图 .373**（k=40） | 地区：美加 .467 / 非洲 1.446 / **台湾 -.003** |
| S2 Schroeder et al. 2018 | 见摘要 | **g+ = 0.58**；创建 0.72 > 研读 0.43 | 与前一行同向 |
| S3 Anastasiou et al. 2024（科学域） | 55 研究 / 5364 人 / 58 效应量 | **g = 0.776**（生物 .671 / 化学 .590 / 物理地学 1.040） | 低成就生、高教学指导、中等学段效应更大；**大多数子集异质性显著** |
| S4 Izci & Akkoc 2024 | 78 研究 | **d = 1.08** | 未取到调节分析细节 |

**判读**：0.60 / 0.78 / 1.08 的跨度不是「研究进步」，而是**纳入标准与对照条件不同**。S1 已经把原因写明白了：效应值最高的那批研究，对照组是「讲演或课堂讨论」，而概念图组是「小组+个人混合绘制」——**10 项混合模式研究里有 8 项对照是讲演/讨论**，S1 作者原话是 "we conjecture that many of the elevated effect sizes … are due to lower [quality of the comparison]"。

S1 还有一个必须引用的细节：概念图对**中心观点**的回忆 g=.596，对**细节**只有 .204。也就是说概念图**偏向概括，牺牲细节**。这条对教学 agent 极重要——概念图不能替代细节记忆，只能替代结构记忆。

### 2.2 Horton 1993 的 .42 是怎么来的（以及为什么不能直接引）

S5 常被引为「概念图提升 0.42 SD」。S1 转述的完整数字是：学生绘图 14 项研究均值 **.42**；教师预制图 3 项 **.59**；小组绘图 2 项 **.88**；态度效应 4 项 **1.57**。但 S1 紧接着指出：**这 18 项里有 5 项的对照组「没有提供任何有效教学」**，其余是「常规或说教式教学」。

**结论**：把 .42 当作「概念图的效应量」是**不成立的引用**。仓库若引用此数字，应改为引 S1 的分层数字。

### 2.3 思维导图：证据更薄

- S6（Shi et al. 2023）方向为正，但效应受学段/学科/时长调节，且该领域**高质量 RCT 极少**。
- S42（Liu et al. 2014）常被中文文献引为「思维导图有效」的元分析，但发表在 *Standard Journal of Education and Essay*——Crossref 无 DOI 记录、非主流索引期刊，**不能作为 A 级证据**（本文列为 C 级）。
- S7（Aljamal et al. 2025）是当前最严的一项：**只收 RCT，共 6 项**，4 项显著、**2 项无显著差异**，作者自己的结论是「总体偏好这些方法」而非「证据充分」。

**判决**：思维导图的实证基础**弱于**概念图，且两者的效应都主要来自「学生自己动手组织」这一活动，而非「图形媒介」本身。

### 2.4 决定性的对照：检索练习 vs 概念图

S8（Karpicke & Blunt 2011, Science）做了直接对比：在同一材料上，**检索练习组的延迟后测显著优于概念图组**，即使把 criterial test 设成「画概念图」也仍然如此。S9（Dunlosky et al. 2013）把 concept mapping 归为**低效用**技术（与 summarization、highlighting 同档），而 practice testing / distributed practice 为高效用。

**这条是对本仓库最重要的一句话**：概念图可以是**组织工具**（讲清结构），不能是**保持工具**（对抗遗忘）。仓库 `CREDITS.md` 第 254 行已写此判断，本次核查确认其依据成立。

### 2.5 异质性与三类必须承认的限制

1. **对照组成色**（S1 已自证）：效应值随对照质量上升而下降。
2. **地区异常**（S1）：非洲 1.446 vs 台湾 -.003——单一研究团队（Okebukola）主导、以及「概念图 vs 大班讲授」的对照差异，说明效应高度依赖当地常规教学形态。
3. **实施时长**：S3 与 S1 都显示短时干预效应更大、长期衰减——这符合「新奇效应」而非「学习迁移」，但**我没有找到直接检验该解释的研究**，此点属解读而非结论。

**未核实项**：我没有找到任何一项研究直接测量「LLM 生成概念图给学生看」的效果。S1 的「看图 .373」来自纸质/软件预制图，**不能直接外推到 LLM 生成图**。

---

## 3. 知识卡片的数据结构（Anki 一手）

### 3.1 结构（S16/S17/S18，全部官方文档）

`````````
Deck（牌组）            ← 学习调度单位
 └ Note（笔记）          ← 内容单位，一条知识
    ├ Note Type（笔记类型）= Field 集合 + Card Template 集合
    │   ├ Fields: 命名槽位（Front / Back / Text / Extra …）
    │   └ Templates: HTML + {{Field}} 占位 + 条件替换
    └ Card（卡片）        ← 调度单位，由 Template × Note 生成
`````````

关键机制（都可直接照搬为 schema 约束）：

- **Note ≠ Card**：「添加的是 note，Anki 替你生成 card」。一个 note 可生成正/反/多张卡。
- **空正面不生成卡**（S17）：模板渲染后正面为空 → 不生成。这是天然的「无效卡拦截」。
- **条件替换** `{{#Field}}…{{/Field}}` / `{{^Field}}…{{/Field}}`：字段非空/为空时渲染，可用于「只有存在追问字段时才生成追问卡」。
- **重复检查只查第一个字段**（S18）：所以第一字段应当是**唯一标识**，不能是通用题干。
- **卡片状态**：New / Learning / Review（Young < 21 天，Mature ≥ 21 天）/ Relearn。
- **Cloze**：`{{cloze:Text}}` + `{{type:cloze:Text}}` 支持填空式作答（S18 给出模板写法）；多段挖空用逗号分隔答案。

### 3.2 Wozniak 的 20 rules：哪些能变成可判定规则

S15 是一手（作者本人），但**性质是经验总结，不是实验**——这一点必须标明。其中可直接机检的：

| 规则（S15 编号） | 可判定翻译 |
|---|---|
| 1. 不理解就不学 | 卡片必须挂 `kp_id`；KP 未通过诊断不得建卡 |
| 2. 先学后记 | 卡片必须挂 `section_id`，且该节已讲授完成 |
| 4. **最小信息原则** | 单卡 `front` ≤ 1 个未知量；`answer` ≤ 1 个命题 |
| 5. **Cloze 优于问答** | 教科书式长材料默认 cloze，不默认 Q/A |
| 9. 避免集合（set） | 禁止「列出 5 个 X」型卡；必须拆成 5 张或改 cloze |
| 10. 避免枚举 | 禁止「A、B、C 分别是什么」；拆卡 |
| 12. 优化措辞 | 题干不含代词指代（"它"、"这个"）——可正则检 |
| 16. 提供语境 | 卡面必须含最小语境（学科/章节），否则孤立卡判废 |
| 18/19. 来源与日期 | `source_ref` + `created_at` 必填 |

Wozniak 自己给出的反例（S15 原文）：把「Kaleida 公司历史」写成一张长答案卡是错的；正解是拆成 5 张 cloze（金额 / 公司 / 年份 / 使命 / 结局）。**这条是「最小信息原则」最具体的一手例证。**

### 3.3 什么不该做卡片

- **需要理解结构的**（因果链、多步推导）→ 概念图 / 流程图，不是卡片；
- **需要整体判断的**（评价、设计）→ 评分量规 + 输出任务；
- **可推导的**（由定义直接推出的）→ 不建卡，属于冗余（与 S34 的 redundancy 同源）；
- **一次性的**（只在本节用到的记号约定）→ 留在讲义，不入卡。

---

## 4. SVG 生成的可执行方案

### 4.1 直接让 LLM 写 SVG：最小正确骨架

一手约束（S20/S21/W3C S40）：

`````````svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 320"
     width="640" height="320" role="img"
     aria-labelledby="t1" aria-describedby="d1">
  <title id="t1">概念图：光合作用的两阶段依赖</title>
  <desc id="d1">光反应在上，产生 ATP 与 NADPH，箭头指向下方的碳反应；碳反应返回 ADP 与 NADP+。</desc>
  <rect x="0" y="0" width="640" height="320" fill="#ffffff"/>
  <g font-family="'Noto Sans CJK SC','Source Han Sans SC','Microsoft YaHei','PingFang SC',sans-serif"
     font-size="16" fill="#1a1a1a">
    <text x="320" y="48" text-anchor="middle">光反应</text>
    <text x="320" y="120" text-anchor="middle">碳反应</text>
  </g>
  <line x1="320" y1="60" x2="320" y2="104" stroke="#333" stroke-width="2"
        marker-end="url(#arrow)"/>
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5"
            markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#333"/>
    </marker>
  </defs>
</svg>
`````````

三条硬约束及其一手依据：

1. **`viewBox` 必填**（S20）：四个数 `min-x min-y width height`，定义用户坐标系；配合 `preserveAspectRatio` 实现缩放。没有 `viewBox` 的 SVG 不能自适应容器。
2. **`<text>` 默认不换行**（S21 原文："The element does not wrap by default … needs to be styled with the `white-space` CSS property"）。**这是 LLM 写 SVG 最常见的失败**：模型以为换行符会换行，实际会溢出或渲染成一行。可行解：一行一个 `<text>`，手工算 y 步进（行高 = font-size × 1.4）；`<foreignObject>` 虽能换行但打印链兼容性差，本技能不建议。
3. **中文字体回退**：SVG 不带字体，靠宿主系统。必须给**字体栈**而非单一字体；W3C 的 clreq（S40）说明中文标点/行内规则与西文不同，但 SVG 层面只能靠字体栈 + 不依赖字距。三平台最小公共集：`'Noto Sans CJK SC', 'Source Han Sans SC', 'Microsoft YaHei', 'PingFang SC', sans-serif`。

### 4.2 Mermaid → SVG

一手（S22/S23）：`mmdc -i input.mmd -o output.svg`；无障碍写法 `accTitle:` / `accDescr:` 会渲染成 `<title>` / `<desc>` 并自动加 `aria-labelledby` / `aria-describedby`。

**但工程上有硬门槛（实测 npm 元数据）**：

- `@mermaid-js/mermaid-cli` 最新版 `12.2.0`，`engines.node >= 22.13.0`；
- `puppeteer` 是 **peerDependency `^25`**，即必须额外装一个 Chromium。

**本机实测**：`node --version` → **v16.19.0**。也就是说，**当前环境装不了最新 mermaid-cli**。若要用，得降级到旧版（旧版在 Node 16 下的行为**未核实**）或升级 Node，二选一——这是明确的工程决策点，不是「顺手加个依赖」的事。

**判词**：Mermaid 适合**流程/时序**（有向图天然匹配），不适合**数据图**（无坐标轴能力），也不适合**机制图**（无法表达力的方向与作用点）。

### 4.3 Graphviz / d3 / Excalidraw / Markmap

| 工具 | 一手事实 | 是否值得进技能 | 判词 |
|---|---|---|---|
| **Graphviz** | DOT 语言 + 多布局引擎（dot/neato/twopi/circo），`dot -Kdot -Tsvg`（S25） | 有条件 | 输出是**纯静态 SVG**，符合存档要求；但布局不可控，**概念图「层级必须反映语义」会被自动布局破坏**。只建议用于「关系图」初稿。需要本机装二进制（本机实测 `command -v dot` 为空） |
| **d3** | 官网自述 "low-level approach built on web standards"（S27），是**浏览器运行时库** | **不建议** | d3 产出的是**脚本**，不是静态 SVG。要用 d3 就得跑 headless 浏览器，等于把 mermaid-cli 的 Chromium 依赖再引一遍。技能里写 d3 只会诱发「生成一坨 JS 而不是一个 .svg 文件」 |
| **Excalidraw** | 导出 PNG/SVG；`.excalidraw` 是开放 JSON（S26） | **不建议** | 手绘风格与「教学讲义要严肃可打印」冲突；且无法脚本化生成，只能人画 |
| **Markmap** | `markmap notes.md --svg`；`toSVGString()` 输出 `<svg>` + `<style>`；**不产出 `<title>/<desc>`**（S24 源码实测） | 有条件 | markdown → 树状图，**正好匹配「章节结构总览」**。但：① 输出含内联 `<style>` 与 CSS 变量；② **无 title/desc**，需后处理注入；③ `@markmap/cli` 要求 node ≥ 18（本机 16 仍不满足） |

**统一判决**：除「LLM 直接写 SVG」外，**其余四条路都需要 Node ≥ 18 或额外二进制**，本机当前 v16.19.0 全不满足。所以技能默认路径只能是**手写 SVG**，工具链是可选增强，且必须显式声明「不满足前置条件时降级为手写」。

### 4.4 六类图的最小图式规范

「六类」没有文献依据，是工程分类；**但每类背后的判据有**（见 §5）。

| 图型 | 回答什么问题 | 必备元素 | 禁止 | 常见错误 |
|---|---|---|---|---|
| **数据图** | 变量间的量级/趋势/分布 | 坐标轴+单位、刻度、数据点/柱、轴标签 | 截断轴无标注、仅用颜色编码、3D、饼图 >5 类 | 用面积编码量级（S28：面积准确度低于长度） |
| **流程图** | 步骤顺序与分支条件 | 起止符、判定菱形、每条边的条件文字、主路径加粗 | 悬空箭头、无出口的判定、交叉线 | 把「状态」画成「步骤」；分支无互斥性 |
| **机制图** | 因果/作用方向与强度 | 箭头方向、作用点、正负号或线型区分促进/抑制 | 双向箭头表因果、无标注的粗箭头 | 把相关当因果（箭头无 source 却说「导致」） |
| **架构图** | 层/模块的包含与依赖 | 分层框、依赖箭头单向、外部边界 | 循环依赖不标注、层内混杂 | 把部署拓扑当逻辑架构（同一图混两种语义） |
| **关系图** | 实体间的连接类型与基数 | 节点标签、边标签（`rel_type`）、基数标注（1:1, 1:n） | 无标签的边、节点 >7 仍不加分组 | 节点数超预算强画（S29：>20 节点密集图应改矩阵） |
| **时间线** | 事件先后与持续时长 | 统一时间轴、刻度单位、事件点、持续段用条 | 非线性时间轴不标注、事件堆叠无错位 | 等距排布不等距时间（视觉撒谎） |

### 4.5 工程约束（可机检）

| 约束 | 判定方式 | 依据 |
|---|---|---|
| 纯静态：无 `<script>` | 子串检 `<script` | 存档/打印安全 |
| 无外部引用：无 `href="http…"` | 正则 `(?:href\|xlink:href)\s*=\s*["']https?://` | 同上 |
| **无外部样式**：`<style>` 内不得 `@import` | 正则 `@import\s+url\(` | **仓库当前未检，实测可绕过，见 §5.3** |
| `viewBox` + `role="img"` | 根元素属性检 | S20 |
| `<title>` + `<desc>` | 标签存在性检 | S22 / WAI-ARIA |
| 字号 ≥14、线宽 ≥1.5 | **须同时扫 presentational attribute 与 `style="font-size:…"` / CSS 类** | 仓库当前只扫前者 |
| 自带浅色底 | 根元素后有 `<rect fill="#fff">` 或等效 | 深色模式/打印可读 |
| 中文不溢出 | 估算 `字符数 × font-size × 0.95 ≤ 容器宽` | S21 无自动换行 |

---

## 5. 关键判断题：可视化什么时候真的有用

### 5.1 三条有实证的判据

**判据 A — 图能减少搜索与计算才算有用。** Larkin & Simon (1987, S30) 的核心论点不是「图更直观」，而是图把**信息组织成空间上相邻的簇**，让「找一条关系」从符号搜索变成知觉扫描，从而降低计算成本。**可判定翻译**：一张图若指不出「读者要找的那条关系在图上的位置」，这张图就是装饰。

**判据 B — 用感知准确度高的通道编码。** Cleveland & McGill (1984, S28) 的经典秩次：位置（共同标尺）> 位置（非对齐标尺）> 长度/方向/角度 > 面积 > 体积/曲率 > 明度/色饱和。**可判定翻译**：定量比较一律用位置或长度；**禁止用面积/颜色深浅表示量级**；颜色只用于分类，且必须配形状或文字（色觉障碍 + 黑白打印）。

**判据 C — 图优于文字只在图更「稀疏」时成立。** Ghoniem et al. (2005, S29) 的受控实验：**20 节点、低密度**时节点-链接图优于矩阵；**节点数与密度上升后，矩阵反超**。**可判定翻译**：关系图节点 ≤7 用节点-链接；7–20 必须分组；>20 改用表格/矩阵，不要硬画。

### 5.2 三条有实证的「什么时候是装饰甚至有害」

**反面 1 — 冗余（图 + 重复文字）。** Kalyuga, Chandler & Sweller (1999, S34) 的 redundancy 效应：同一信息用两种形式同时呈现且**两者都可独立理解**时，学习反而变差。**可判定翻译**：图注不得复述正文；正文与图不得说同一句话。

**反面 2 — 装饰性细节（seductive details）。** Harp & Mayer (1998, S31) 原始实验；Rey (2012, S32) 与 Sundararajan & Adesope (2020, S33) 两个元分析均确认**加入有趣但无关的细节会降低学习**。**可判定翻译**：图里不许出现「为了让图好看」的元素——装饰图标、无关配图、无信息量的渐变与阴影，全部判废。

**反面 3 — 分裂注意。** Mayer, Heiser & Lonn (2001, S35) 的 split-attention：文字与对应图形分离呈现，学习者要来回扫视，增加外在负荷。**可判定翻译**：标注贴到被标注元素旁，不用编号图例（除非 ≥3 类）。

### 5.3 本条最重要：仓库现有 SVG 校验器实测可绕过

`scripts/ltw_typography.py::_svg_problems`（第 63–88 行）只做四类检查：根元素 `viewBox` / `role="img"`、`<title>/<desc>` 存在、`<script` 与 `href="http…"`、以及**用正则抓 `font-size="N"` 与 `stroke-width="N"` 的 presentational attribute**。

我用一个**明显违规**的文件实测（S41）：

`````````svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 60" role="img" width="100" height="60">
  <title>A</title><desc>D</desc>
  <style>@import url(https://evil.example/x.css); .t{font-size:8px}</style>
  <rect x="0" y="0" width="100" height="60" fill="#fff"/>
  <text class="t" style="font-size:8px" x="6" y="24">中文标签</text>
</svg>
`````````

**结果：`PROBLEMS: []`** —— 零告警。原因有二：

1. 字号写在 `style="font-size:8px"` 或 CSS 类里，正则 `font-size\s*=\s*["']([0-9.]+)` 抓不到；
2. `<style>` 里的 `@import url(https://…)` 是**真正的外部引用**，但检查只匹配 `href="http…"`。

**这是当前「读者版 SVG 技术要求」唯一的执行保障，而它可以被一句话绕过。** 修复成本很低（加两条正则），但不修就等于这条红线只写在纸上。

### 5.4 「文字三句内能说清就不配图」这句规则本身

仓库 `handout-layout.md` 已写此规则。**它的文献依据：未核实**——找不到任何研究直接检验「三句」这个阈值。它是**工程经验值**，不是实验常数。

但它有一个可外推到文献的方向：Larkin & Simon (S30) 说的是「图在减少搜索时才有价值」，而三句以内能说清的内容，其搜索成本本来就很低——所以这条经验值**与 S30 的机制一致**，只是阈值（三句）没有出处。建议改写为「若该关系能不回看文字就说清，则不配图」，把阈值从数字改成判据。

---

## 6. 批判性小结：流行的但证据不足的

| # | 流行断言 | 实际证据状态 |
|---|---|---|
| 1 | 「Zettelkasten 能涌现知识体系」 | **未核实**。无对照实验；S19 一手档案显示其机制是**固定编号槽位 + 关键词索引**，是「制造偶遇」而非「自发涌现」 |
| 2 | 「思维导图符合大脑的放射性思维」 | **未核实**。Buzan 的主张无可检验的认知模型支撑；学术文献把 mind map 当作树状图的一种处理 |
| 3 | 「概念图提升学习成绩 0.42 SD」 | **引用不成立**。0.42 是 Horton 1993 学生绘图子集均值，且该子集 18 项中 5 项对照组无有效教学（S1 明确指出）。应改引 S1 的 .819（自己画）/ .373（看图）分层 |
| 4 | 「概念图 d=1.08，效果巨大」 | **可疑**。S4 的 1.08 与 S1 的 .604、S3 的 .776 相差近一倍；效应量随对照质量下降是已知规律 |
| 5 | 「知识图谱是 AI 教育的基础设施」 | **未核实**。语义网络（S39）是认知模型，不是教学法；「图谱提升成绩」无直接实证 |
| 6 | 「用 d3 生成教学图表」 | **工程错配**。d3 是浏览器运行时（S27），产出 JS 不是 SVG 文件；要走这条路必须先跑 headless 浏览器 |
| 7 | 「六类图」这个分类 | **无文献**。是工程分类，不是学术共识；本文只保证每类背后的**判据**有一手来源 |
| 8 | 「三句说清就不配图」 | **阈值无出处**。机制（S30）有支撑，数字（三句）是经验值 |

---

## 7. 落地建议：最小可行 schema（字段级草案）

前提：**不新增第十二条红线**。三个产物分别挂在已有结构上——卡片挂 KP，概念图挂章节，SVG 挂讲义单元。

### 7.1 知识卡片 `card`

| 字段 | 类型 | 必填 | 判定规则 | 依据 |
|---|---|---|---|---|
| `card_id` | string | ✓ | 稳定 ID，不随内容变 | S16 |
| `kp_id` | string | ✓ | 必须指向已通过诊断的 KP | S15 r1/r2 |
| `section_id` | string | ✓ | 所在小节 | S15 r16 |
| `kind` | enum `cloze` \| `qa` \| `reverse` | ✓ | 长材料默认 `cloze` | S15 r5 |
| `front` | string | ✓ | ≤1 个未知量；无代词指代；≤40 字 | S15 r4/r12 |
| `back` | string | ✓ | 单个命题 | S15 r4 |
| `cloze_text` | string | kind=cloze | `{{c1::…}}` 形式，挖空 ≤1 处/卡 | S18 |
| `context_min` | string | ✓ | 脱离讲义仍可理解的最小语境 | S15 r16 |
| `source_ref` | string | ✓ | 讲义节号或页码 | S15 r18 |
| `created_at` | date | ✓ | — | S15 r19 |
| `tags` | string[] | ✗ | 学科/难度 | S16 |

**拒建条件（全部可机检）**：`front` 含集合式提问（列出/分别是什么/以下哪些）/ 一卡多问 / 无 `source_ref` / `kp_id` 未通过诊断 / 与已有卡 `front` 相似度 > 0.85（S18 只查第一字段，故本技能须自查全字段）。

### 7.2 概念图 `concept_map`

| 字段 | 类型 | 必填 | 规则 | 依据 |
|---|---|---|---|---|
| `map_id` | string | ✓ | — | S10 |
| `focus_question` | string | ✓ | 一句话疑问句；无此字段不构图 | S10 |
| `nodes[]` | `{id, label, level, kp_ids[]}` | ✓ | `label` ≤12 字 | S10 |
| `edges[]` | `{from, to, rel_label, kind}` | ✓ | **`rel_label` 非空**，否则不成命题 | S10 |
| `edges[].kind` | enum `hier` \| `cross` \| `example` | ✓ | 直接对应评分权重 | S12 |
| `cross_link_count` | number | ✓（算得） | ≥1 才允许标注「已体现整合」 | S12（10 分权重） |
| `node_budget` | number | ✓ | ≤7 不分层；>7 必须 `groups[]` | S29 / S37 |
| `groups[]` | `{id, label, node_ids[]}` | 条件 | node>7 时必填 | S29 |
| `alt_text` | string | ✓ | 「图型：一句话结论」 | S22 |

**判分（教学用，非学术评分）**：只用两个可数指标——**有效命题数**（边有标签且两端节点语义成立）与**有效交叉连接数**。**不使用** Novak 总分，理由见 S13/S14：技法间 r≈.46，跨技法不可比。

### 7.3 SVG 图示 `figure`

| 字段 | 类型 | 必填 | 规则 | 依据 |
|---|---|---|---|---|
| `fig_id` | string | ✓ | `NN-MM`，随材料契约 | 仓库既有 |
| `diagram_type` | enum `data` \| `flow` \| `mechanism` \| `arch` \| `relation` \| `timeline` | ✓ | 决定 §4.4 必备元素清单 | 本文 |
| `brief` | `{question, nodes, read_order, conclusion}` | ✓ | 写不出 `conclusion` 则不画 | S30 |
| `question` | string | ✓ | **一图一问** | S30 |
| `conclusion` | string | ✓ | 一句话；不得复述正文 | S34 |
| `svg_path` | string | ✓ | `materials/assets/NN-MM-<name>.svg` | 仓库既有 |
| `svg_checks` | 见 §4.5 十项 | ✓ | **全部机检** | S20/S21/S22 |
| `alt` | string | ✓ | 「图型：一句话结论」 | S22 |
| `caption` | string | ✓ | 写结论，不写「如下图所示」 | S34 |
| `long_desc` | string | 条件 | 节点 >7 或流程图必填 | 仓库既有 |
| `proportion` | enum `schematic` \| `to_scale` | ✓ | `schematic` 须在图内标「示意」 | 仓库既有 |
| `node_count` | number | ✓（算得） | >7 必须 `groups[]`；>20 关系图改表格 | S29 |

**落地顺序建议**（按证据强度，不按吸引力）：

1. **卡片**（证据最扎实，数据结构最清楚，S16–S18）→ 先做；
2. **概念图**（有中等效应但需限用途，S1–S3 + S8）→ 作为「单元小结」的组织产物，**不作为复习主手段**；
3. **六类 SVG**（判据清楚但工程成本最高）→ 只对「流程图/机制图」先开，因为它们最不可能被文字替代；数据图/关系图先走表格。

---

## 8. 对本技能的直接影响清单

1. `CREDITS.md` 第 90 行的「自己画 g≈0.82 / 看图 g≈0.37」应改为 S1 的精确值 **.819 / .373**，并补一句「大多数子集异质性显著」。
2. `CREDITS.md` 若引用 Horton 1993 的 .42，必须同时写出「18 项中 5 项对照组无有效教学」（S1），否则是错误引用。
3. 应新增一条术语裁决：**概念图 ≠ 思维导图**（前者有边标签、可多父、含交叉连接；后者无向树），因为只有前者能承载可判分的「命题」（S10）。
4. 思维导图若要写进技能，只能标为「笔记/梳理形态」，**不得声称与概念图同等证据**（S6 正、S42 C 级、S7 六项 RCT 中两项无效）。
5. `handout-layout.md` 的「一次呈现节点 ≤7±2」与 SKILL 的「4±1 组块」是两套不同来源（S37 Miller vs S38 Cowan），当前并列会被读成矛盾——应显式区分「记忆容量 4±1（Cowan）」与「图节点预算 7（Miller 上界，且 >20 必须改矩阵，S29）」。
6. **`scripts/ltw_typography.py::_svg_problems` 必须打补丁**：增加 `style="font-size:N"` 与 CSS 类内字号扫描、增加 `<style>` 内 `@import` / `url(http…)` 扫描。当前实测可零告警放行 8px 字与外部样式表（S41）。
7. 「文字三句内说清就不配图」应改写为机制表述：「若该关系能不回看文字就说清，则不配图」，并注明阈值无文献出处、机制见 S30。
8. 概念图**不得**作为复习/保持手段：S8（检索练习 > 概念图，即使 criterial test 是画图）与 S9（concept mapping 低效用）已定论；`CREDITS.md` 第 254 行的判断成立，应保留。
9. 知识卡片应引入「拒建检查」：集合式提问、一卡多问、无来源、与已有卡高相似——这四条来自 Wozniak r9/r10/r18 与 Anki 的重复检查机制，全部可机检。
10. SVG 工具链先按「手写 SVG」定稿：mermaid-cli 需 Node ≥22.13 + puppeteer（S23），markmap-cli 需 Node ≥18（S24），**本机实测 Node v16.19.0，三者皆不可用**；技能里不可写「用 mermaid 生成」而不写前置条件。
11. d3 不应进入技能：它是浏览器运行时库（S27），产出 JS 而非静态 SVG，与「纯静态、可存档」直接冲突。
12. 六类图的「必备元素 / 禁止 / 常见错误」表（§4.4）可直接作为 `handout-layout.md`「4.2 图」的下位清单，其中数据图的「禁用面积编码」有 S28 直接支撑。
13. 图注与正文**不得复述**这条已有规则，其依据应补为 S34（redundancy 效应），而非仅作为版式偏好。
14. 若把概念图纳入评测，评分**不要**用 Novak 总分（S13/S14：技法间 r≈.46 不可比），改用「有效命题数 + 有效交叉连接数」两个可数指标。

---

### 附：本次未能核实的点（明确列出，勿直接引用）

1. **Zettelkasten 对学习成绩的因果效应**——无对照实验可查。
2. **Buzan「放射性思维」的认知科学依据**——无可检验的模型或实证。
3. **LLM 生成 SVG/概念图的教学效果**——零研究；S1 的「看图 .373」来自纸质/软件预制图，不可外推。
4. **Ghoniem et al. (2005) 的精确效应量**——期刊页 403，仅取到转述结论（20 节点低密度节点-链接占优，密度升高后矩阵反超）。
5. **Cleveland & McGill (1984) 的原始实验数据**——Taylor & Francis 付费墙，秩次为通行转述，未见原文表格。
6. **S4（Izci & Akkoc 2024）的调节变量分析**——仅取到摘要与 d=1.08。
7. **「三句说清就不配图」的阈值出处**——检索不到，判定为工程经验值。
8. **旧版 mermaid-cli 在 Node 16 下的行为**——未实测，`engines` 只约束最新版。
9. **「短时干预效应更大是新奇效应」这一解释**——与数据一致，但无直接检验该解释的研究。

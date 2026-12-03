# 批改轮「低信心」处置：先重讲前置 vs 只加强 elaboration（v1）

> **日期**：2026-12-03（Asia/Singapore）
> **产物性质**：主源证据核查，供批改轮体例与「信心」字段的后续裁决引用。**只出证据与落点，不做实现、不改既有文件、不动 issue。**
> **上游笔记**：`docs/research/grading-feedback-evidence-v1.md`（体例与 §1.4 的 certitude 骨架沿用该文，本文不重复其已核证据，只补它未回答的部分）。
> **证据分档**：本文按本次任务指定的口径标注——**E1 实验（含实验/元分析）/ E2 模型（理论模型、综述性论断、二手转述）/ E5 工程约定（无实验来源的取值）**。注意：`docs/research/evidence-quality-and-applicability.md` §1.1 的仓内正本口径是「E1 同场景实验 / E2 间接实验 / E3 权威规范 / E4 安全伦理 / E5 工程约定 / E6 价值选择」，与本处不同。**本文用前者，凡与正本口径冲突处以正本为准**，引用本文时请一并写明用的是哪套。

---

## 〇、结论速览

| # | 结论 | 档位 | 关键数字 | 能否直接用于本仓 |
|---|---|---|---|---|
| 1 | Kulhavy & Stock (1989) 对低 certitude **只有一句方向性预测**，没有任何幅度/时长/结构数值 | E2（模型） | 原文 p.297：「'large scale' elaborative feedback will have the greatest effect when response certitude is low」 | **能作方向**；**不能作值域**。该模型不提供可执行值域 |
| 2 | 「certitude × 反馈信息量」的**交互效应量**：**元分析检索未获**；唯一直接实验（Mory 1994）学习效果**不显著** | E1（实验，阴性） | Mory 1994：adaptive vs non-adaptive **performance 无显著差异**；仅 low-certitude 的反馈学习时间显著更长 | **能**，作阴性证据：不得声称「按信心分流已被证实有效」 |
| 3 | 低先备知识者从**高支持**教学中获益，是高信度元分析结论 | E1（元分析） | Tetzlaff et al. 2025：176 效应量 / 60 实验 / 5,924 人；低先备 **d = 0.505**，高先备 **d = −0.428** | **能作方向**：低先备给高支持有据；但**不是**「批改轮内先重讲」的直接证据 |
| 4 | 「先教关键要素（pretraining）再进入材料」有效 | E1（实验汇总，二手转引） | Mayer & Pilegard：16 项实验中 13 项支持，**中位 d = 0.75** | **只能作外推**：载体是多媒体材料，不是批改轮反馈 |
| 5 | 反馈**过厚会变差**有实验，但同领域也有「信息量与效果无关」与「信息量正向」两种元分析结论 | E1（冲突） | Kulhavy et al. 1985：复杂度与 error correctability / criterion efficiency **负相关**；Schimmel 1983（转引）：15 研究，信息量**无显著关系**；Van der Kleij 2015：EF **0.49** > KCR **0.32** > KR **0.05** | **不能**作「越短越好」的背书；**也没有任何字数阈值** |
| 6 | 低信心错误反而**更难**被纠正（与直觉相反） | E1（实验，多重复现） | Butterfield & Metcalfe 2001：high-confidence errors **most likely to be corrected** | **能**，作反向警戒：不得把「低信心＝需要更多前置」当成已证事实 |
| 7 | 按信心分流（confidence-based branching）**没有**学习效果证据；阈值**没有**教学经验值 | E1（阴性）+ E5 | Mory 1994 阴性；CBM 的 67%/80% 阈值来自 expected-value 推导，非教学效果 | **不能**作体例依据；只能用工程约定并写明 |
| 8 | **追加问**：低信心/低先备时「先补前置再给纠正性反馈」——**只有方向，没有做法** | E1（元分析/实验）但**非同构** | 低先备 d = 0.505（Tetzlaff 2025）；pretraining 中位 d = 0.75、13/16（Mayer & Pilegard）；**该时序的直接实验：检索未获** | **不能**直接落；详见 §二·一 |

**一句话**：**「只加强 elaboration」这一条能拿到正向效应量（0.49 vs 0.05；0.99 vs 0.46），「先重讲前置」只能拿到间接的「高支持对低先备更有效」（d = 0.505）与外推的 pretraining（中位 d = 0.75）——但两条都拿不到「加强到什么程度 / 是否重讲整段」的值域口径。**拿到可执行口径的只有一条否命题：不要按信心分流反馈路径。

---

## 一、证据逐条

### 1.1 Kulhavy & Stock (1989) —— certitude 模型的原文边界（本文最重要的一条）

- **出处**：Kulhavy, R. W., & Stock, W. A. (1989). Feedback in written instruction: The place of response certitude. *Educational Psychology Review*, 1(4), 279–308. doi:10.1007/BF01320096（Springer 页面 `https://link.springer.com/article/10.1007/BF01320096`，OpenAlex 被引 749；Crossref 元数据核到卷期页与两位作者）
- **性质**：**理论模型**（servo-control 类比），**不是实验**。不得作效应量引用。这一点与 `grading-feedback-evidence-v1.md` §1.4 同结论。
- **原文摘要（可核部分，逐字）**：「In the second section we evaluate research on the form and content of feedback. In the last section, a model is developed that applies concepts from servocontrol theory to the feedback sequence.」（Springer/Mendeley/NSTL 三处摘要一致，均为该句）
  - **可推出**：全文第二段是**评述既有研究**，最后一段才建模。**摘要里没有出现任何关于「低 certitude 该给多少反馈」的处置句**。
  - **不能推出**：不能因为摘要没写就说正文没有；正文我**未打开**（见 §四）。
- **对低 certitude 的唯一直接表述（二手带页码引文）**：
  > 「The model also predicts that 'large scale' elaborative feedback will have the greatest effect when response certitude is low.」——（Kulhavy and Stock, 1989: **297**），转引自 Imperial College London 学位论文（`spiral.imperial.ac.uk/bitstreams/a16a12fd-fcac-45c1-ba18-ca32a0c86699/download`，检索日期 2026-12-03）。同一论文在另一处以同页码复述该句。
  - **这是方向句，不是幅度句**：只说「大规模 elaboration 在低 certitude 时收益最大」，**没有**说给多少字、多少段、多长时间、什么结构。
- **同一模型的另一半（提示存在张力）**：同一篇学位论文用表格复述了 K&S 的两组预测，其中「低 response certitude / 作答正确」一格为「Low discrepancy. Shorter time required to process feedback.」「低 response certitude / 作答错误」一格标为「As when responding correctly.」。该表格的逐格归属在我拿到的转述里**排版残损、归属不清**，**不作引用**（见 §四）。
  - **可谨慎指出的张力**：若「低 certitude → discrepancy 低 → 反馈加工时间短」成立，则「低 certitude 时大范围 elaboration 效果最大」就不是靠「加工时间/努力」驱动的，而是靠「补上缺失的知识」。**这个张力原文如何调和，我未核实。**
- **对既有仓内表述的一处校正建议**：`grading-feedback-evidence-v1.md` §1.4 概括为「**低确信时反馈作用最小**」。该概括与 p.297 的方向句**表面相反**。二者可能同时成立（低确信时加工努力最小 × 但大范围 elaboration 的边际收益最大），但仓内现有措辞会让人读成「低确信就别费劲给反馈」，**方向读反了**。建议改为：「低确信时反馈引发的**加工努力**最小（discrepancy 低），但模型同时预测**大规模 elaboration 的边际收益最大**；两条合起来是主张——量要给够、但学员不会自己花力气去啃。」
- **边界 / 不得怎样用**：
  - **不得**引用为「研究证明低信心学员需要先重讲前置」——原文没有这句话。
  - **不得**引用为任何效应量。全文为模型 + 评述，无 d 值。
  - **不得**把 p.297 的方向句当作「值域依据」。**该模型不提供可执行值域。**

### 1.2 Mory (1994) —— 唯一直接检验「按 certitude 分流反馈」的实验，结果是阴性

- **出处**：Mory, E. H. (1994). Adaptive feedback in computer-based instruction: Effects of response certitude on performance, feedback-study time, and efficiency. *Journal of Educational Computing Research*, 11(3), 263–290. doi:10.2190/YM7U-G8UN-8U5H-HD8N（Crossref 核到卷期页与作者）
- **设计**：实验。本科生**随机分派**到两种处理：一种按「作答正确性 + 学员 certitude」**联合评估**改变反馈信息量，另一种反馈信息量不变。任务为言语信息与定义性概念（摘要原文：`a computer-based lesson of verbal information and defined concept tasks`）。
- **结论原文（逐字，Crossref 摘要）**：「Results indicate that effects of adaptive feedback were **not significantly different** from non-adaptive feedback on student performance. Feedback-study times for **low certitude responses were significantly higher** than for other response combinations. In terms of feedback efficiency, adaptive feedback was **significantly more efficient** than non-adaptive feedback, but for **overall lesson efficiency, non-adaptive feedback was significantly more efficient**.」
- **可推出**：①**按信心分流没有带来学习提升**（这是本仓最关心的一条）；②低信心情形下学员**确实多花了时间看反馈**——这与 K&S「低 certitude → discrepancy 低 → 反馈加工时间短」的预测**方向相反**。**但**K&S 的 discrepancy 量纲与 f(v) 符号约定本文**未核实**（见 §四），故此处**只记张力，不作证伪**；③「反馈效率」与「整课效率」两个指标**方向相反**，说明「效率」一词在本领域没有统一口径（同一现象可被读成两边）。
- **数值**：**摘要未给 F / p / d / η² 等任何统计量**；原文**未打开**，故**本笔记不写任何效果量**。
- **旁证（二手，同一事实的另一表述）**：Shute (2008) 综述写道「Mory (1994) tried to replicate the response certitude findings and found that although there were differences in the amount of feedback study time, **there was no significant learning effect** for feedback tailored to response certitude and correctness.」（Shute 2008 全文 PDF，`myweb.fsu.edu/vshute/pdf/shute%202008_b.pdf`，检索日期 2026-12-03）
- **边界 / 不得怎样用**：
  - **不得**说「按信心分流已被证明无效」——这是一个实验、一类任务、一个反馈实现，**阴性结果不等于零效应已被确立**；只能说「没有支持」。
  - **不得**把「adaptive 在 feedback efficiency 上更优」摘出来当支持——同一摘要里「整课效率」是反向的，单取一半就是断章。
  - 任务类型是**言语信息与定义性概念**；本仓的批改多为解题/论述，**不同构**。

### 1.3 Tetzlaff, Simonsmeier, Peters & Brod (2025) —— 高支持对低先备知识者更有效（本文对「先补前置」最强的间接支持）

- **出处**：Tetzlaff, L., Simonsmeier, B. A., Peters, T., & Brod, G. (2025). A cornerstone of adaptivity – A meta-analysis of the expertise reversal effect. *Learning and Instruction*, 98, 102142. 在线地址 `https://www.sciencedirect.com/science/article/pii/S0959475225000660`（2025-04-17 上线；Crossref 检索核到「Learning and Instruction 98, 102142, 2025」）。**DOI 未在本轮核到，故不写 DOI。**
- **设计**：元分析（PRISMA，metafor 处理效应量依赖性）。检索 PsycINFO 与 ERIC（2022-12 与 2024-11）。**1,590 篇**初筛，最终纳入 **176 个效应量 / 60 项实验 / 5,924 名被试**。
- **结论原文（逐字，摘要）**：「Low prior knowledge learners learn better from high-assistance instruction (**d = 0.505**). High prior knowledge learners learn better from low-assistance instruction (**d = −0.428**). These effects are **moderated by the type of prior knowledge assessment, the educational status of the sample, and the domain** of the learned content.」
- **同摘要的边界句（逐字）**：「for **younger students** and some fields of study (i.e., **humanities and language learning**), the evidence for effectiveness is **less clear**. Furthermore, the expertise reversal effect is **not symmetrical**: providing novices with assistance has a stronger effect than withholding assistance from experts.」
- **可推出**：**给低先备者更多支持是有效的**，且**不对称**——「给新手加支持」比「给老手撤支持」更站得住。这为本仓「低信心/低先备时加强支持」提供了元分析级的方向依据。
- **不能推出（关键）**：这 176 个效应量测的是「**教学支持量**（instructional assistance）高低」的对比，**不是**「批改轮内先重讲前置、再给纠正性反馈」这个**时序**对比。把它当成「先重讲」的直接证据是**抬档**。本文只按「方向支持」用。
- **边界 / 不得怎样用**：
  - 中庸调节项（先备知识怎么测、学段、学科）会显著改变效应，**不得**当常数用。
  - 「人文学科与语言学习」「低龄学段」证据**更不清楚** —— 本仓若教这两类内容，此条要降权。

### 1.4 Mayer & Pilegard —— pretraining principle（「先教关键要素」）的实验汇总

- **出处**：Mayer, R. E., & Pilegard, C. 「Principles for managing essential processing in multimedia learning: Segmenting, pre-training, and modality principles」，收于 *The Cambridge Handbook of Multimedia Learning*（2021 版，pp. 241–274，Crossref 核到 `doi:10.1017/9781108894333.024`）。
  - **注意**：我打开的是**多份独立二手转引**，**该章原文未打开**（见 §四）。
- **设计/数字（三处独立转引一致）**：「The pre-training principle … was supported in **13 out of 16** experimental tests, yielding a **median effect size of 0.75**.」（转引来源三处：① Pyc et al. 2014 章手稿 `psychnet.wustl.edu/memory/.../Pyc_etal_2014_APA.pdf`；② `core.ac.uk/download/478739970.pdf`；③ UVic 2023 课程资料表 `onlineacademiccommunity.uvic.ca/.../W61_Coursepack-DHSI-2023-eTextbook-Publishing.pdf`，表内一行写作「Pretraining principle … 0.75 … 13/16」）
- **可推出**：**先教「关键要素的名字与特征」再进入材料，有 13/16 实验支持，中位效应量 0.75**。
- **不能推出**：这是「**多媒体材料前的关键术语预训**」，不是「**纠正性反馈之前重讲前置概念**」。载体差一层、时序位置也差一层（pretraining 在**材料前**，「重讲前置」在**反馈前**）。**只能作外推，且必须标外推。**
- **边界 / 不得怎样用**：
  - 中位效应量是**跨实验的中位数**，不是某一场景的估计值；**不得**把 0.75 当成本仓「重讲一段」的预期收益。
  - 16 项实验中 3 项不支持，**不是全胜**。

### 1.5 反馈「过厚反而变差」与「信息量正向」——两条方向相反的证据链

#### 1.5.1 Kulhavy, White, Topp, Chan & Adams (1985) —— 复杂度与纠错率**负相关**

- **出处**：Kulhavy, R. W., White, M. T., Topp, B. W., Chan, A. L., & Adams, J. (1985). Feedback complexity and corrective efficiency. *Contemporary Educational Psychology*, 10(3), 285–291. doi:10.1016/0361-476X(85)90025-6（Crossref 核到卷期页与五位作者；OpenAlex 被引 172）
- **设计**：实验。大学生阅读 **2,400 词**说明文，回答 **16 道**多选题，作答后接受**四种复杂度之一**的反馈。（摘要逐字：「College undergraduates read a 2400-word passage, responded to 16 multiple-choice questions, and received one of four types of feedback following their responses.」）
  - 被试量：Imperial 学位论文转述为 **120 名**（「120 subjects first read a text on the subject of naval strategy consisting of 16 paragraphs averaging 149 words in length」）。**该数字为二手，未在摘要中核到。**
- **结论原文（逐字，摘要）**：「**Complexity of feedback was inversely related to both error correctability and criterion efficiency** taken as a ratio of feedback study time to post-test corrects.」
- **可推出**：在这一实验里，**反馈越复杂，纠错率越低、效率越低**。这是本仓问「过厚是否反而变差」时**唯一一条给出负向关系的实验**。
- **不能推出**：不能推出「四档复杂度对应四个字数区间」——原文按「成分」分层（KCR / 加错误选项 / 加解释 / 加原文段落），**不是按字数分层**，没有任何字数口径。
- **边界 / 不得怎样用**：
  - 任务为**说明文 + 多选题**，无解题步骤，**与批改轮的解题解析不同构**。
  - 指标含 **criterion efficiency = 反馈学习时间 ÷ 后测正确数**，是**效率**指标而非**纯学习量**；用它说「学得更差」是**换指标**。
  - 该实验**未操纵 certitude**，因此**不能**用来回答「低信心时该不该加厚」。

#### 1.5.2 Van der Kleij, Feskens & Eggen (2015) —— 详细反馈**正向**且最大

- **出处**：Van der Kleij, F. M., Feskens, R. C. W., & Eggen, T. J. H. M. (2015). Effects of feedback in a computer-based learning environment on students' learning outcomes: A meta-analysis. *Review of Educational Research*, 85(4), 475–511. doi:10.3102/0034654314564881（Crossref 核到卷期页与三位作者）
- **设计**：元分析。**40 项研究 / 70 个效应量**，效应量范围 **−0.78 到 2.29**，混合模型。
- **结论原文（逐字，摘要）**：「elaborated feedback (EF; e.g., providing an explanation) produced larger effect sizes (**0.49**) than feedback regarding the correctness of the answer (KR; **0.05**) or providing the correct answer (KCR; **0.32**). EF was particularly more effective than KR and KCR for **higher order learning outcomes**.」
- **同摘要的方向句（逐字）**：「Effect sizes were **positively affected by EF feedback** … Effect sizes were **negatively affected by delayed feedback timing** and by primary and high school.」
- **可推出**：**带解释的反馈 > 只给正确答案 > 只判对错**，且**高阶结果上差距更大**。方向与「加强 elaboration」**一致**。
- **不能推出**：**没有**「再往上加会怎样」的信息——EF 是一个**类**，不是剂量梯度。**不得**把它读成「越详细越好」。
- **边界**：计算机化反馈环境；EF 组内部构成**高度异质**（Mertens et al. 2022 亦指出这一点：「the content of EF can be highly variable, which has made it difficult to compare the various interventions across studies」）。

#### 1.5.3 Schimmel (1983) 与 Shute (2008) 的综述判断 —— 「信息量与效果无显著关系」

- **出处（Shute 2008 综述内转述）**：Shute, V. J. (2008). Focus on formative feedback. *Review of Educational Research*, 78(1), 153–189. doi:10.3102/0034654307313795（全文 PDF：`myweb.fsu.edu/vshute/pdf/shute%202008_b.pdf`，检索日期 2026-12-03）
- **Shute 对 Schimmel 的转述（逐字）**：「Schimmel (1983) performed a meta-analysis on feedback as used in computer-based instruction (CBI) and programmed (scripted) instruction. He analyzed the results from **15 experimental studies** and found that **the amount of information (i.e., feedback complexity) was not significantly related to feedback effects**.」
- **Shute 自己的判断（逐字，两处）**：
  > 「if feedback is **too long or too complicated**, many learners will simply **not pay attention to it, rendering it useless**. Lengthy feedback can also **diffuse or dilute** the message.」
  > 指南条：「**Provide elaborated feedback in small enough pieces so that it is not overwhelming and discarded** (Bransford et al., 2000; Sweller et al., 1998). **Presenting too much information** may not only result in superficial learning but may also **invoke cognitive overload** (e.g., Mayer & Moreno, 2002; Phye & Bender, 1989).」
  > 指南条：「**Keep feedback as simple and focused as possible. Generate only enough information to help students and not more.** Kulhavy et al. (1985) found that feedback that was too complex did not promote learning compared to simpler feedback.」
- **可推出**：综述层面承认**存在过厚上限**，但也承认**没有定量边界**。
- **不能推出**：**Shute 没有给任何字数 / 段落 / 时长的门槛**。她的措辞是「small enough pieces」「as simple as possible but no simpler」，是**相对表述**，不是值域。
- **边界 / 不得怎样用**：Shute 2008 是**叙述性综述**，不是元分析；其「too long」句**未附任何实验或数字**，属**E2 论断**，不是 E1 发现。**不得**把这句话当效应量引用。

### 1.6 Butterfield & Metcalfe (2001) —— 低信心错误**更难**被纠正（反向证据，必须记）

- **出处**：Butterfield, B., & Metcalfe, J. (2001). Errors committed with high confidence are hypercorrected. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 27(6), 1491–1494. doi:10.1037/0278-7393.27.6.1491（PubMed 11713883 核到摘要）
- **设计**：实验（hypercorrection 范式）。被试回答常识题 → 对答案作信心评定 → 给纠正性反馈 → 后测重测。
- **结论原文（逐字，摘要）**：「In contrast to the authors' expectations, **highly confident errors were the most likely to be corrected** in a subsequent retest. Participants **nearly always endorsed the correct response** in cases in which both the correct response and the original erroneous response were generated at retest, suggesting that people possess a refined metacognitive ability to know what is correct and incorrect.」
- **复现与边界（逐字，Eich, Stern & Metcalfe 2012 摘要，PMC3604148）**：「The hypercorrection effect … **has been replicated many times, and with both young adults and children**.」但「**older adults** … showed a **diminished hypercorrection effect** … the correspondence between their confidence in their errors and the probability of correction was **not significantly greater than zero**.」
  - 出处：Eich, T. S., Stern, Y., & Metcalfe, J. (2013). The hypercorrection effect in younger and older adults. *Aging, Neuropsychology, and Cognition*, 20(5), 511–521. doi:10.1080/13825585.2012.754399
- **可推出**：**「信心越低 → 越需要补前置」不是一条已被证实的规律**。在纠正性反馈范式里，**低信心错误的纠正率反而更低**——如果「低信心＝知识缺口大＝补前置更必要」成立，这个结果就应当反过来。
- **不能推出**：不能说「低信心学员不用管」。hypercorrection 范式测的是**常识性事实的回忆 + 反馈后重测**，**不是技能习得、不是解题**；本仓批改轮多为后者。**机制（注意/惊讶）也不同。**
- **边界 / 不得怎样用**：
  - **不得**用它否掉「低信心时加强支持」——它否掉的是**「低信心＝更易被纠正」这个方向**，不是「低信心时不该加支持」。
  - 高龄学员上该效应**显著削弱**，本仓若有高龄学员须降权。

### 1.7 Sadler (1989) —— 「学员须先持有标准」是理论，且作者自己限定了适用范围

- **出处**：Sadler, D. R. (1989). Formative assessment and the design of instructional systems. *Instructional Science*, 18(2), 119–144. doi:10.1007/BF00117714（Springer 页面核到摘要与卷期页）
- **性质**：**理论文章**（E2），不是实验，无数值。
- **结论原文（逐字，摘要）**：「A key premise is that for students to be able to improve, they must **develop the capacity to monitor the quality of their own work** during actual production. This in turn requires that students **possess an appreciation of what high quality work is**, that they have **the evaluative skill necessary** for them to compare with some objectivity the quality of what they are producing **in relation to the higher standard**, and that they develop **a store of tactics or moves** …」
- **作者自设边界（逐字，同一摘要第一句）**：「The theory … applies wherever **multiple criteria** are used in making judgments about the quality of student responses. **The theory has less relevance for outcomes in which student responses may be assessed simply as correct or incorrect.**」
- **可推出**：「**先建立可判性**」在本仓的**论述/给分点量表**类批改上有理论依据：学员不持有标准，反馈无法被用来比较。
- **不能推出（关键）**：Sadler **明说**该理论对「简单判对错」的产物**相关性低**。本仓大量批改是**解题对错**，**不得**拿 Sadler 给「所有低信心情形都要先讲标准」背书。
- **边界 / 不得怎样用**：理论文章，**无实验、无效果量、无阈值**。只能作 E2 骨架，不能作裁决依据。

### 1.8 Narciss (2008) —— certitude 在高阶任务上**不可靠**，不能用来分流

- **出处**：Narciss, S. (2008). Feedback strategies for interactive learning tasks. In *Handbook of Research on Educational Communications and Technology*（作者自存 PDF：`sobi.uni-passau.de/fileadmin/dokumente/fakultaeten/sobi/lehrstuehle/narciss/Narciss__S.__2008_._Feedback_strategies_for_interactive_learning_tasks.pdf`，检索日期 2026-12-03，全文可读）
- **结论原文（逐字）**：「Mory found that for **higher order learning tasks**, students' response certitude **could not be used as a reliable measure for adapting feedback**, because students were **not able to assess their answers to these tasks correctly** (in terms of the ITFL model, they were not able to generate a reliable internal feedback).」
- **同章对可 adapt 的学员特征的列举（逐字）**：「Crucial characteristics … include the learner's **prior knowledge or knowledge state** … and the learner's **metacognitive state in general measured by the learner's response certitude** (Hancock et al., 1992, 1995b; Mory, 1991, 1994).」
- **可推出**：分流依据有**两类**——先备知识、certitude；而 **certitude 只在低阶任务上可信**。
- **不能推出**：不能推出「高阶任务改用先备知识分流就被证明有效」——Narciss 只列候选特征，**未给效果量**。
- **边界 / 不得怎样用**：综述章节，**无新实验、无效果量**。作 E2 用。

### 1.9 Gardner-Medwin —— certainty 分级的**阈值来源是数学推导，不是教学效果**

- **出处**：Gardner-Medwin, T. 「Certainty-Based Marking: stimulating thinking and improving objective tests」，收于 *Innovative Assessment in Higher Education*（2nd ed., 2019, Taylor & Francis）第 12 章；作者自存 PDF：`tmedwin.net/~ucgbarg/tea/InnovAsst_ch12.pdf`（检索日期 2026-12-03，全文可读）
- **方案（逐字表）**：三级 **C=1 / C=2 / C=3**（low / mid / high），计分为：

  | Certainty Level | Mark if Correct | Penalty if wrong |
  |---|---|---|
  | C=3 (high) | 3 | −6 |
  | C=2 (mid) | 2 | −2 |
  | C=1 (low) | 1 | 0 |
  | No Reply | 0 | 0 |

- **阈值来源（逐字）**：「Depending on how likely you think your answer is to be correct, you expect to gain by choosing whichever level … gives the highest average expected mark: **C=3 for >80%, C=1 for <67%**, or **C=2 in between**.」
- **可推出**：**三个等级、两个切点（67%、80%）**是本领域常见的 certainty 分级形态，可作为**界面与档位数**的工程参考。
- **不能推出（关键）**：这两个切点是**期望收益最大化**（proper scoring rule）算出来的**计分**切点，**不是**「信心低于多少就该走另一条反馈路径」的**教学**阈值。作者全文讨论的是**评分**，**不是反馈分流**。
- **边界 / 不得怎样用**：**不得**把 67%/80% 写成「经验证的分流阈值」。这是本文里最容易被误用的一个数字。

### 1.10 二手模型描述：discrepancy 量纲（仅供理解，不作证据）

- **出处**：McLaughlin, A. C., Rogers, W. A., & Fisk, A. D. (2006). *Importance and Interaction of Feedback Variables: A Model for Effective, Dynamic Feedback*（Georgia Institute of Technology, School of Psychology, Technical Report **HFA-TR-0603**；`repository.gatech.edu/.../df1a8bae-.../content`，检索日期 2026-12-03，全文可读）
- **该报告对 K&S 模型的转述（逐字）**：「The discrepancy value was calculated as: **f(v) * c = d**, where f(v) was the verification component, c was certitude, and d was discrepancy … **Discrepancy ranged from −5 to +5** and predicted how much time spent studying the feedback …」
  「According to the response certitude model, **the amount of elaboration in feedback content should be driven by the discrepancy value**. Low discrepancy … **required little elaboration**. **High discrepancy**, when an incorrect response was paired with **high certitude** of correctness, **required the most elaboration** …」
- **可推出**：模型里**唯一有量纲的东西**是 discrepancy（转述为 −5 到 +5），且它预测的是**学习时间**；**elaboration 的量**只说「由 discrepancy 驱动」，**没有任何刻度**。
- **不能推出**：不能把「−5 到 +5」当成本仓的 1–5 信心标度可以直连——K&S 的 certitude 量纲与 f(v) 的取值方式，**该转述未给**，我**未核实**。
- **边界**：**技术报告转述，不是原文**，且是 2006 年的二手描述。**只能作理解用，不得作引用依据。**

---

## 二、据此不能推出的

1. **不能推出「低信心就该先重讲前置」**——没有任何一条实验或元分析直接检验「批改轮内先重讲、再给纠正性反馈」这个时序。最接近的是 §1.3（高支持对低先备有效，d = 0.505）与 §1.4（pretraining 中位 d = 0.75），**都是外推**。
2. **不能推出「低信心就该把解析加厚」**——方向上有 §1.5.2 支持，但 §1.5.1 给了负向关系、§1.5.3 给了「无显著关系」，**三条并存**。任何「加厚必好」的断言都只能取一半证据。
3. **不能推出「elaboration 有最优字数」**——本轮检索**没有**任何研究给出字数/段落/时长阈值。**检索未获，未核实。**
4. **不能推出「按信心分流已被证明无效」**——只有一个阴性实验（§1.2）。能说的是「**没有支持**」，不是「**已被否证**」。
5. **不能推出「67%/80% 是分流阈值」**——那是计分切点（§1.9）。
6. **不能推出「Kulhavy & Stock 支持任何具体做法」**——它是**模型**，且原文对低 certitude 只有一句带引号的**方向性预测**（§1.1）。**用它支撑任何数值都是抬档。**
7. **不能推出「hypercorrection 说明低信心不用管」**——它测的是常识回忆（§1.6），与解题、论述不同构。
8. **不能把 Shute (2008) 的「too long」句当效应量**——该句**未附任何实验或数字**，是综述判断（§1.5.3）。

---

### 二·一、对追加问的正面回答：低信心/低先备时「先补前置再给纠正性反馈」有没有实证？

**分三层答，不要混为一谈：**

| 层 | 有没有证据 | 档位 | 具体是什么 |
|---|---|---|---|
| ① **「低先备 → 需要更多教学支持」** | **有，且强** | **实验（元分析）** | Tetzlaff et al. 2025：176 效应量 / 60 实验 / 5,924 人，低先备 **d = 0.505**，高先备 **d = −0.428**（§1.3） |
| ② **「教学材料之前先教关键要素（pretraining）」** | **有，中等** | **实验（16 项汇总，二手转引）** | Mayer & Pilegard：**13/16** 支持，中位 **d = 0.75**（§1.4）。载体是**多媒体材料**，不是反馈 |
| ③ **「批改轮内，纠正性反馈之前先重讲前置」** | **没有** | — | **检索未获**任何实验或元分析直接检验这个时序（§四） |

**所以「先补前置」到底能拿到什么：**

- **能拿到的是「方向」**：低先备者拿到更多支持确实学得更多（①），「先教要素」也确有正向汇总（②）。
- **拿不到的是「做法」**：没有任何研究回答——重讲多长？讲哪几个概念？讲完隔多久给反馈？重讲和解析能不能合并成一段？**这四个问题一个都没被直接测过。**
- **更关键的否证面**：如果「低信心＝知识缺口大＝先补前置更必要」成立，那么低信心错误应当**更容易**被纠正（缺口大、可填）。但 §1.6 的 hypercorrection 反复发现的是**相反**结果——**高信心**错误最容易被纠正。这**不足以否掉**「先补前置」，但它否掉了「低信心必然更需要补」这条**直觉推理**。
- **还有一个操作性风险**：§1.8 指出 certitude 在**高阶任务上不可靠**。若本仓用「信心」触发「先重讲」，就是在用**一个在该类任务上不可信的读数**去决定一个**代价很高**的动作（加长单轮）。

---

## 三、对本仓的可落与不可落

> 每条标明依据性质：**实验 / 模型 / 工程约定**。

### 3.1 可落

| # | 落点 | 依据性质 | 依据 | 落成什么措辞 |
|---|---|---|---|---|
| L1 | **不做按信心分流的反馈路径** | **实验（阴性）** | §1.2 Mory 1994：adaptive vs non-adaptive 学习效果无显著差异 | 写进批改轮体例：「信心 1–5 **不改变反馈路径与信息量**；信心只用于 cw 与校准（`references/assessment.md:149` 既有口径），**不用于选择体例**。」 |
| L2 | **信心只作记录，不作闸口** | 实验 + 工程约定 | §1.2；§1.8 高阶任务上 certitude 不可靠 | 明写：「高阶任务（论述/迁移）上信心读数**不作任何分流依据**。」 |
| L3 | **低先备知识 → 给高支持（可加厚），高先备 → 不加厚** | **实验（元分析）** | §1.3 d = 0.505 / −0.428 | 用**先备知识/已讲授状态**（本仓已有 R35「已讲授才出题」）而不是**信心**作为加厚依据。这是本文最重要的一条可落。 |
| L4 | **加厚时优先加「成因与依据」，不加「重讲整段讲义」** | 模型 + 工程约定 | §1.1（方向句：低 certitude 时大规模 elaboration 收益最大）；§1.5.2（EF 正向）；**但无值域** | 只写方向，**不写字数**：「低信心不动路径；若已判定先备不足，按 L3 加厚**成因段**，加厚量受既有篇幅判据约束（J4 的 VBL 轮型基线、J2 的 RBL 比例线），**不新设字数线**。」（**不混口径**：J4 用 VBL、J2 用 RBL，两把尺子不共享分母。**注意：J2 现行正本是 `references/assessment.md`「J2 口径」的 `≤1/4` 比例判据，不是旧稿的「600 字线」——600 已被比例判据取代。**） |
| L5 | **设置「过厚」的兜底判据，但标明是工程约定** | **工程约定** | §1.5.1（负相关）与 §1.5.3（无阈值）都**没有**给出可用数值 | 复用本仓既有篇幅判据（J2 = `assessment.md`「J2 口径」的 `答案起始偏移 ÷ RBL ≤ 1/4`，且 `RBL < 160` 记不适用；J4 = 逐轮 VBL 超轮型基线 ×1.5 告警），**明确写「该阈值无实验来源，为 E5」**。**不要引用旧稿的「600 字线」**——那是票 124 时代的取值，已被比例判据取代，引用它会让下一个实现者追一个不存在的口径。 |
| L6 | **「先建立可判性」只用于量表类批改** | **模型（理论）** | §1.7 Sadler 自设边界：对「简单对错」相关性低 | 写：「备考型/给分点量表类批改，学员若未持有标准，先给标准再给对照；**解题对错类不走这条**。」 |

### 3.2 明确不可落

| # | 想落但落不下 | 为什么 | 只能怎么写 |
|---|---|---|---|
| N1 | 「信心 ≤ 某值时先重讲前置」 | **无语料**：无任何实验/元分析检验该时序；§1.3/§1.4 均为外推 | **证据不足，只能作工程约定**，且须写明「依据为外推，非直接实验」 |
| N2 | 「elaboration 加强到 N 字 / N 段」 | **检索未获**任何字数阈值；§1.5.1 的分层是**按成分**不是按字数 | **证据不足，只能作工程约定**；**建议不设新数**，复用既有篇幅判据 |
| N3 | 「低信心时重讲整段」 | 唯一相关的是 §1.1 的「large scale」方向句，**它没说整段**；且 §1.5.1 给了复杂度负向 | **不得**写成「研究支持重讲整段」 |
| N4 | 「67%/80% 作为信心分流阈值」 | §1.9 明确是**计分**切点 | **不得**写入体例；要用只能标 E5 并说明出处是 CBM 计分 |
| N5 | 「信心分流可提升学习」 | §1.2 唯一直接实验为阴性 | **不得**作正向断言 |

### 3.3 一句话口径（可直接进体例的候选句）

> **批改轮不按信心分流**（依据：Mory 1994 阴性实验）。是否加厚解析，按**先备知识/已讲授状态**判定（依据：Tetzlaff et al. 2025，低先备 d = 0.505）；加厚只加**成因与依据**，不加「重讲整段」；加厚量不设字数线，受既有篇幅判据（J2 / RBL 1/4）约束，该约束为**工程约定（E5）**，无实验来源。

---

## 四、未核实项（照实写）

| 项 | 状态 |
|---|---|
| **Kulhavy & Stock (1989) 正文全文** | **未打开**。Springer 正文需订阅；本轮只核到**摘要**（三处一致）、**带页码的二手引文两句**（p.296、p.297）与**二手模型转述**（Georgia Tech 技术报告）。**p.297 的方向句为二手带页码引文，未见原文版面。** |
| K&S 的预测表逐格归属 | **不可用**。Imperial 学位论文的表格在该处排版残损，「低 certitude / 作答错误」一格内容归属不清，**本笔记未引用该表任何格子**。 |
| K&S 的 certitude 量纲与 f(v) 取值 | **未核实**。Georgia Tech 报告称 discrepancy 范围 −5 到 +5，但未说明 certitude 与 f(v) 各自的取值范围。 |
| **「certitude × 反馈详细度」的交互元分析** | **检索未获**。本轮多路检索（certitude / response certitude × feedback / elaboration / adaptive）**未找到**专门元分析这个交互的文献。**写「检索未获，未核实」。** |
| Mory (1994) 的统计量（F / p / d / η²） | **未获**。摘要不含统计量，原文未打开。**本笔记未给任何效果量。** |
| Mayer & Pilegard 章原文 | **未打开**。中位 d = 0.75 与 13/16 来自**三处独立二手转引一致**，原章（Cambridge Handbook 2021, pp. 241–274）未读到版面。 |
| Schimmel (1983) 原文 | **未打开**。只经 Shute (2008) 转述（15 项实验，信息量与效果无显著关系）。 |
| Phye & Bender (1989) 原文 | **未打开**。只核到 ERIC 记录（CEP 14(2):97–110；120 名大学生 / 40 个难词 / 4 个实验）。 |
| Chanond 等「按 certitude 联合正确性给不同信息量」的更早实验（Chanond 1988 等，见 Mory 2004 转述） | **仅见二手提述，未核到原文**，故本笔记**未引用**。 |
| 「批改轮内先重讲前置、再给纠正性反馈」的直接实验 | **检索未获**。这是本文最大的证据空洞，第 3 节 N1 已照实写明。 |
| 本仓 `references/assessment.md:149` 信心字段是否已被实现读取 | **本文未查**（只读不改，不涉实现）。 |

---

## 五、一句话总结

**按现有主源证据，「只加强 elaboration」能拿到可执行的方向口径（Van der Kleij 2015：EF 0.49 vs KR 0.05，本文 §1.5.2 已核摘要；另见上游笔记 Wisniewski et al. 2020 高信息量 0.99 vs 纠正性 0.46——**该 0.99/0.46 一对数字未在本文复核，引自 `grading-feedback-evidence-v1.md` §1.2，不属本文已核证据**），「先重讲前置」只能拿到外推的方向口径（Tetzlaff et al. 2025：低先备 d = 0.505；Mayer & Pilegard：pretraining 中位 d = 0.75）——但两条都拿不到「加强到什么程度、是否重讲整段」的值域支撑；唯一拿到硬口径的是一条否命题：不要按信心分流反馈路径（Mory 1994 阴性）。**

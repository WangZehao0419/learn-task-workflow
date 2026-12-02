# 红线凭据缺口：四项外部事实核查（R1–R4）

> **调研日期**：2026-11-13（Asia/Shanghai）
> **对应票**：wayfinder 票「决策：11 条红线按证据分级重写」的前置调研。
> **要解决什么**：该票要把 11 条红线从「语气相同」改为「按凭据类型分级」，卡在**几条红线的凭据到底算什么**，仓库自己判断不了。本文件只回答这 4 个外部事实问题，不做分级决策。
> **范围**：R1 加粗/排版提示（红线 10①②）、R2 中国国家标准覆盖范围（红线 10⑤⑥）、R3 预测试边界条件（红线 2）、R4「不催促」能否用实验裁决（红线 8）。
> **不做**：不改任何判据、不跑红线回归、不评价产品实现。
> **引用纪律**：每条结论指到一手来源（作者/年份/期刊或标准号/DOI 或链接）+ **我实际读到的措辞**。读不到全文的写「仅摘要级」；读不到原文的写「未核实」。**不用二手转述冒充原文**——本文件 §R2.4 就抓到一处这类坑。

## 证据档位（沿用仓库既有 E1–E6，不新造）

| 档 | 含义 | 本文件里的典型 |
|---|---|---|
| **E1** 同场景实验 | 在「对话式 AI 教学技能」这个载体上做的对照 | **零条**（本轮没有任何一条达到） |
| **E2** 间接实验 | 真实实验/元分析，载体、材料形态或结局指标与本产品不同 | Lorch 1995；Ponce 2022 元分析；Pan & Carpenter 2023 |
| **E3** 权威规范 | 国家标准、W3C 规范、行业标准 | GB/T 15834-2011；WCAG 2.2；CY/T 154-2017 |
| **E4** 安全/伦理 | 攻击面、隐私边界、法定权利 | — |
| **E5** 工程约定 | 一致性、可机检、成本 | 加粗配额；中英空格约定 |
| **E6** 价值选择 | 产品立场，不追求实验裁决 | 红线 8 的主体 |

> 口径提醒（沿用 instructional-design-learning-science-executable-v2.md §1.2）：**档位回答「凭什么正当、被什么推翻」，不回答「有多重要」。** 一条 E5 只要诚实标 E5 就完全正当；它出问题只发生在**冒充 E1** 的时候。

---

## 〇、四问速答

| 问题 | 一句话结论 | 档位 |
|---|---|---|
| **R1** 纯文本加粗 | **有实验，但没有一条测的是「加粗」本身**；最接近的是「下划线 / 全大写 / 底色高亮」，且元分析与单项 RCT 结论不一致 | E2（不是 E3，也不是「无证据」） |
| **R2** 国标覆盖 | GB/T 15834 **只管标点形式，不管全角、不管强调**；CY/T 154 **明确不强制中英空格**；「数字与单位留空」唯一硬条文在 **GB 3101-1993 §3.4** | E3（⑤）/ E5（⑥） |
| **R3** 预测试 | 仓库设计**基本落在条件内**，但漏了三条前提：材料须具体、须有 warm-up、**有退课风险** | E2 |
| **R4** 不催促 | **没有找到「催促频率」的 RCT**；能找到的是「提醒的有无/内容」，结论偏向**轻触无效**；「断链归因」有实验且**支持**红线 8 | 部分可裁决，主体仍是 E6 |

**两处对仓库既有判断的修正**（下游票请优先看这两条）：

1. **「无学习科学证据支持加粗配额本身」这个说法需要收窄。** 存在一份 36 篇 / 85 效应量的元分析（Ponce, Mayer & Méndez 2022），报告**实验者预先提供的高亮**对记忆与理解**都**有效（各 0.44）。真正缺证据的是「**加粗**这个词本身」与「**配额**（只加在术语首现/关键判断/易错点）」，不是「预先标记重点」这个动作。
2. **「预测试在有先备知识时更强」这句在 Pan & Carpenter 2023 全文里查不到**（详见 §3.3）。仓库两份笔记把它归给该文，属**误挂**。

---

## 一、R1 加粗／排版提示（text-only 载体）

### 1.1 核心问题：有没有在纯文本/屏幕阅读上测「加粗」的一手实验？

**结论：有「排版提示（typographic cueing）」的实验，但没有一条的自变量是「加粗」。** 逐条如下。

#### (a) Lorch, Lorch & Klusewitz (1995)——**最贴近「不整段加粗」的一条**

- **出处**：*Contemporary Educational Psychology* 20(1) 51–64，1995。doi:10.1006/ceps.1995.1003
- **我读到什么**：Kentucky 机构库（scholars.uky.edu）给出的**完整摘要** + ERIC 记录 EJ502398（同一摘要）。摘要原文：

  > "In Experiment 1, college students read a 4-page text, then were tested on memory for specific target statements. The text contained no underlining (control), or the targets were underlined (light signaling), or the targets and half of the nontarget sentences were underlined (heavy signaling). **Cued recall was better in the light condition than in the control or heavy conditions, which did not differ.** Experiment 2 replicated the control and light conditions using capitalization to signal targets. … **Reading was slower and memory was better on capitalized versus uncapitalized targets.** The findings demonstrate that effects of typographical cues on memory are mediated by effects on attention during reading."

- **为什么重要**：**heavy signaling（标了一半非目标句）与 control 无差异**。这正是红线 10② 防的那个失效——标得越多，信噪比归零，等于没标。这是我能找到的、**对「不整段加粗／不连续加粗」最直接的一手实验**。
- **边界**：自变量是**下划线**与**全大写**，不是加粗；材料是 4 页说明文；被试是大学生；结局是**线索回忆**（不是迁移）。结论**不能**直接写成「加粗过多无效」，只能写「**同类排版提示标得过密时，效应归零**」。
- **档位**：E2。**不是 E3**——它不是规范；**也不是「无证据」**。

#### (b) Ponce, Mayer & Méndez (2022)——预先标记「重点」的元分析

- **出处**：*Educational Psychology Review* 34, 989–1024（2022-01-07 在线）。doi:10.1007/s10648-021-09654-1
- **我读到什么**：Springer 文章页**摘要全文**（正文付费，未读全文 → 效应量以下均为**摘要级**）。原文：

  > "We found **36 published articles** that met these criteria ranging from the years 1938 to 2019, which generated **85 effect sizes**. The results showed that **learner-generated highlighting improved memory but not comprehension, with average effect sizes of 0.36 and 0.20, respectively**; and **instructor-provided highlighting improved both memory and comprehension, both with an average effect size of 0.44**. Learner-generated highlighting improved learning for college students but not for school students, with average effect sizes of 0.39 and 0.24, respectively; and instructor-provided highlighting improved learning for both college and school students, with average effect sizes of 0.41 and 0.48, respectively."

- **怎么读这个数**（容易读错，写清楚）：
  - 「**实验者预先提供的高亮**」（≈ 作者替读者标好重点）→ 记忆 **0.44**、理解 **0.44**，**两个都显著**。
  - 「**学习者自己划线**」→ 记忆 0.36 显著，**理解 0.20 不显著**（原文用 "improved memory but not comprehension" 把两者分开）。
  - → **「预先标好」比「让学员自己标」更有效**。这跟红线 10① 的设计方向（**我**决定哪里加粗）一致，不支持「让学员自己划重点」。
- **对仓库判断的修正**：instructional-design-learning-science-executable-v2.md:101 写「无学习科学证据支持『加粗配额』本身」——**前半句需要收窄**。有证据支持的是「预先标记重点」这个**动作**；没有证据的是「**加粗**这一具体手段」与「**配额**（只加在术语首现/关键判断/易错点）」。这两件事不能合并成一句「无证据」。
- **边界**：载体是**高亮（highlighting，底色标记）**，不是加粗；材料是学术文本；1938–2019 的文献池，**未见预注册与发表偏倚检验的报告**（摘要未提，全文未读 → 标**未核实**）。
- **档位**：E2。

#### (c) Mason, Ronconi, Carretti, Nardin & Tarchi (2023)——屏幕阅读上的**阴性** RCT

- **出处**：*Journal of Computer Assisted Learning* 40, 637–653（2023-11-09 在线）。doi:10.1111/jcal.12903
- **我读到什么**：Crossref 摘要全文（Wiley 直连返回 403，PDF 未取到 → **仅摘要级**）。原文：

  > "University students (**N = 170**) were **randomly assigned** to the condition of learner-generated highlighting, experimenter-provided highlighting, or control. Reading outcomes were measured as literal and inferential text comprehension, transfer of knowledge, and metacognitive calibration … **From linear mixed-effects models, the main effect of condition did not emerge for any of the outcomes.** However, an interactive effect of condition and cognitive reflection emerged for literal text comprehension that favoured readers in the condition of experimenter-provided highlighting with higher ability to resist automatic thinking. … **Active highlighting is not effective per se during digital reading.**"

- **为什么重要**：这是**屏幕阅读 + 随机分配 + 预置高亮 vs 对照**，是 R1 里**载体最接近**的一项，结果是**主效应全不显著**。它与 Ponce 的元分析（0.44）方向相反。二者差异的合理来源：元分析池子跨 1938–2019、多为纸面；本研究是数字阅读、大学生、N=170（样本不足以检出小效应）。
- **档位**：E2。

#### (d) Frase & Schwartz (1979)——**不能用来支撑加粗**

- **出处**：*Journal of Educational Psychology* 71(2) 197，1979。doi:10.1037/0022-0663.71.2.197
- **我读到什么**：ERIC EJ203980 摘要（**仅摘要级**，APA 付费）：

  > "In five experiments, adults verified sentences by reading complex information in several technical passages. **Both segmenting and indenting influenced performance**; however, once a text had been meaningfully segmented, the addition of indentation cues did not affect response time."

- **结论**：自变量是**分段与缩进**（版面结构），不是字重。**不能迁到加粗**。仓库若有人想用它撑红线 10①，不成立。

#### (e) 没找到的部分（明写）

- **没有任何一项实验的自变量是「markdown 加粗（bold）」本身**。我检索了 ERIC（`boldface` + `comprehension` + `experiment`、`bold print`、`typographic emphasis`）、OpenAlex、Crossref，命中的加粗相关条目只有：教材编者习惯调查（Gurung 2003，**相关研究，非实验**）、盲文/语音合成对 bold/italic 属性的辨别（Argyropoulos 2009，**载体完全不同**）。
- **没有任何一项实验测过「加粗配额」**（只加在术语首现/关键判断/易错点）。这个配额是**设计规范**，不是实验结论。

> **R1.1 判定**：红线 10①② 的凭据是 **E2（间接实验，且方向不一致）+ E5（配额本身）**。**不是 E3**——没有任何标准规定加粗配额；**也不是「无证据」**——「标得过密则效应归零」有直接实验。

### 1.2 ISO 24495-1:2023（Plain language）对强调/加粗有无要求？

- **我拿到了什么**：ANSI Webstore 的**官方预览 PDF**（`webstore.ansi.org/preview-pages/ISO/preview_ISO+24495-1-2023.pdf`，含封面、版权页、**完整目录**、前言、引言）。**正文（第 1–10 页条款）需付费，未读 → 全文标「未核实」**。
- **范围原文**（ANSI Webstore 商品页，逐字）：

  > "This document establishes governing principles and guidelines for developing plain language documents. … It applies only to **printed or digital information that is primarily in the form of text**. NOTE 1 However, creators of other types of communications, such as podcasts and videos, can find this document useful. — It does **not include existing technical guidance about accessibility and digital documents**, although the guidance can apply to both. NOTE 2 For guidance on accessibility, authors of digital documents can consider the **Web Content Accessibility Guidelines** and EN 301 549."

- **目录里有没有「强调/加粗」条款**：**没有专门条款**。四条原则下共 19 条实质 guideline（另有 4 条 Overview），逐条为：5.1.2 Identify the readers / 5.1.3 Identify the readers purpose / 5.1.4 Identify the context / 5.1.5 Select the document type / 5.1.6 Select content that readers need / 5.2.2 Structure the document / 5.2.3 **Use information design techniques that enable readers to find information** / 5.2.4 **Use headings to help readers predict what comes next** / 5.2.5 Keep supplementary information separate / 5.3.2 Choose familiar words / 5.3.3 Write clear sentences / 5.3.4 Write concise sentences / 5.3.5 Write clear and concise paragraphs / 5.3.6 Consider including images and multimedia / 5.3.7 Project a respectful tone / 5.3.8 Ensure that the document is cohesive / 5.4.2–5.4.4 三条评估。
- **能不能确认「对加粗没有要求」**：**不能完全确认**——5.2.3「information design techniques」有可能在正文里展开提到强调手段，但正文未读。**诚实的写法是**：「目录层面无专门条款；正文是否在 5.2.3 下提及强调手段，**未核实**。」
- **能确认的一件事**：ISO 24495-1 **不覆盖无障碍**，且**明确指向 WCAG**（NOTE 2）。所以仓库若想用「ISO 24495 + WCAG」双支撑红线 10③，实际只有 WCAG 那一路，而 WCAG 也不管斜体（见下）。

### 1.3 WCAG 2.2 SC 1.4.8 到底要求了什么？它要求「不用斜体」吗？

- **出处**：W3C *Web Content Accessibility Guidelines (WCAG) 2.2*，W3C Recommendation，SC 1.4.8 Visual Presentation（**Level AAA**）。我读了规范正文（`w3.org/TR/WCAG22/#visual-presentation`）与 Understanding 文档（`w3.org/WAI/WCAG22/Understanding/visual-presentation.html`）。
- **原文措辞**（Understanding 文档 "Success Criterion (SC)" 一节，逐字）：

  > "For the visual presentation of **blocks of text**, **a mechanism is available** to achieve the following:
  > - Foreground and background colors can be selected by the user.
  > - **Width is no more than 80 characters or glyphs (40 if CJK).**
  > - **Text is not justified (aligned to both the left and the right margins).**
  > - **Line spacing (leading) is at least space-and-a-half within paragraphs**, and paragraph spacing is at least 1.5 times larger than the line spacing.
  > - Text can be resized without assistive technology up to 200 percent in a way that does not require the user to scroll horizontally …
  >
  > **Note 1** Content is **not required to use these values**. The requirement is that **a mechanism is available for users to change** these presentation aspects. The mechanism can be provided by the browser or other user agent. **Content is not required to provide the mechanism.**"

- **它是否要求「不用斜体」**：**没有**。我在 WCAG 2.2 规范正文里检索 `italic` / `italics` / `bold` / `emphasis` / `colour`，**各 0 命中**；在 Understanding 1.4.8 页同样 **0 命中**。W3C 的 COGA 指南（*Making Content Usable for People with Cognitive and Learning Disabilities*）里检索 `italic` / `italics` / `bold` 同样 **0 命中**。
- **它实际禁的是什么**：**两端对齐（justified）**。Understanding 给的理由原文：

  > "People with certain cognitive disabilities have problems reading text that is both left and right justified. The uneven spacing between words in fully justified text can cause **rivers of white** space to run down the page making reading difficult and in some cases impossible."

- **三条容易误用的边界**（必须写进下游票）：
  1. **AAA 级**，不是 AA；不是所有场景都要求。
  2. **是「机制可用」不是「内容必须这么排」**（Note 1 明说 content 不必使用这些值）。把「CJK 40 字/行」写成「WCAG 要求正文 40 字/行」是**误读**。
  3. **没有一条涉及字重、斜体、下划线、颜色作语义标记**。

> **R1.3 判定**：WCAG 2.2 **不能**给红线 10③「不用斜体」背书。仓库 `evidence-quality-and-applicability.md:94` 已把③的证据归到 Rello & Baeza-Yates 2013（阅读障碍者、西语材料），这是对的；但**不要顺手把 WCAG 也写进③的依据**。WCAG 能背书的是「非两端对齐」（这一条仓库现行红线里**没有**）。

---

## 二、R2 中国国家标准的实际覆盖范围

### 2.1 GB/T 15834-2011 的实际适用范围、破折号与省略号形式

**标准身份**（全国标准信息公共服务平台 `openstd.samr.gov.cn`，hcno=22EA6D162E4110E752259661E1A0D0A8，状态**现行**）：

| 字段 | 值 |
|---|---|
| 标准号 | GB/T 15834-2011（代替 GB/T 15834—1995） |
| 中文名 | 标点符号用法；英文名 *General rules for punctuation* |
| 发布 / 实施 | 2011-12-30 / 2012-06-01 |
| CCS / ICS | A19 / 01.140.10 |
| 主管 / 归口 | 教育部（语言） |
| 发布单位 | 国家质量监督检验检疫总局、国家标准化管理委员会 |

**原文来源**：教育部官网托管的官方 PDF（`moe.gov.cn/ewebeditor/uploadfile/2015/01/13/20150113091548267.pdf`），经 OCR 取文；并与 `people.ubuntu.com/~happyaron/l10n/GB(T)15834-2011.html` 的电子版逐条比对一致。

**范围（第 1 章，逐字，两句）**：

> 「本标准规定了**现代汉语标点符号**的用法。
> 本标准适用于**汉语的书面语**（包括**汉语和外语混合排版时的汉语部分**）。」

**破折号与省略号（逐字）**：

| 条款 | 原文 |
|---|---|
| 4.10.2 形式 | 「破折号的形式是「——」。」 |
| 4.11.2 形式 | 「省略号的形式是「……」。」 |
| 5.1.4 位置 | 「破折号标在相应项目之间，**占两个字位置**，上下居中，不能中间断开分处上行之末和下行之首。」 |
| 5.1.5 位置 | 「省略号**占两个字位置**，两个省略号连用时占四个字位置并须单独占一行。省略号不能中间断开……」 |

**它能不能支撑「中文正文用全角标点」？——只能支撑一半，措辞必须改。**

- **能支撑的**：破折号写 `——`、省略号写 `……`（形式条款直接对应），以及「这两个符号占两个字位置」。
- **不能支撑的**：「**全角**」。我在全文检索「全角」，**仅 1 处命中**，且是 5.1.10 讲**行末压缩**（「标点符号排在一行末尾时，若为全角字符则应占半角字符的宽度（即半个字位置），以使视觉效果更美观」），**不是**「正文标点必须用全角字符」的规定。标准用的是「**形式**」「**占几个字位置**」这套排版语言，**不是 Unicode 半角/全角码位的语言**。
- **正确改写**：把 ⑤ 从「中文正文用全角标点」改为「**中文标点用标准规定的形式**（破折号 `——`、省略号 `……`、句号 `。` 等），且**不出现半角替代**（`--`、`...`、`.`）」。前者有 E3 依据，后者是可机检的实现约束（E5）。

**顺带一条必须澄清的**：GB/T 15834 **明确规定着重号的合法用法**——

> 4.12.1「标号的一种，标示语段中某些重要的或需要指明的文字。」
> 4.12.2「着重号的形式是「.」标注在相应文字的下方。」
> 4.12.3.1「标示语段中重要的文字。」

红线 10③ 禁「着重号」。**这与 GB/T 15834 的规定方向相反**——国标不是禁止，是**给了用法**。所以 ③ 的「禁着重号」子项**不能标 E3**，只能是 **E5（工程约定：聊天轮渲染不出下加点，且与加粗功能重复）**。这条如果不写清，下游票很可能把 ③ 整条误标成「E3 有国标依据」。

### 2.2 「中英之间是否加空格」有没有国家标准强制？

**结论：没有强制。** CY/T 154-2017 把它交给排版判断，只要求**体例统一**。

- **标准身份**：CY/T 154—2017《中文出版物夹用英文的编辑规范》，新闻出版行业标准，2017-04-17 发布 / 2017-04-17 实施，SAC/TC527 归口。
- **原文来源（两份，一致）**：① 国家新闻出版署官网 PDF（`nppa.gov.cn/xxgk/fdzdgknr/hybz/202210/P020221004608768453140.pdf`）；② 华东交大学报转载 PDF。两处 §8.1 措辞逐字相同。
- **§8 空格的规则（逐字）**：

  > **8.1** 中文文本中夹用英文词句时，**应根据所选用的中英文字体、字符间距以及排版的视觉效果决定英文词句与中文文字之间是否留有空格间距。如留空格，应保证体例的统一。**
  > 示例 1：用 yes 或 no 回答的问句，可以称为 yes-no 疑问句。
  >
  > **8.2** 中文文本中夹用英文词句时，**如英文部分之前或之后有中文标点符号，则英文部分与中文标点之间不设空格。**
  > 示例：介词 at 常与表示较小地点的名词连用，如：at the bus stop、at the railway station。
  >
  > **8.3** 中文文本中夹用英文句子或段落时，英文句子或段落内部应按英文排版规则留空。

- **判定**：8.1 是「**是否**留有空格间距」由排版决定 + 「**如留**空格，应保证体例统一」。**没有「必须留」**。仓库既有笔记（`applicability-and-boundaries-v2.md:136`）的判断**经原文核实成立**，且当时标了「标准原文未打开」——本轮已补齐，可把该标注删掉。
- **仓库漏掉的一条（建议补进 ⑥）**：**8.2** —— 英文与**中文标点之间不设空格**。这是标准里**唯一带「不」字的空格规则**，可直接机检（`， english` / `english 。` 属违规）。它比 8.1 更适合做可执行判据。
- **与 ⑥ 后半句的关系**：「数字与单位之间留一个半角空格」**不在** CY/T 154 里（见下 §2.3），⑥ 现在把两件事写在同一条，**凭据等级不同，必须拆开**。

### 2.3 GB 3100-3102 与「数字与单位之间留空格」的关系

**结论：「数字与单位之间留空隙」唯一直接条文在 GB 3101-1993 §3.4，不在 GB 3100，也不在 GB 3102.x。**

- **GB 3101-1993《有关量、单位和符号的一般原则》§3.4「量的表法」（逐字）**：

  > 「表示量值时，单位符号应当置于数值之后，**数值与单位符号间留一空隙**。据此，必须指出，在表示摄氏温度时，摄氏度的符号 ℃ 的前面应留空隙。**唯一例外为平面角的单位度、分和秒，数值和单位符号之间不留空隙。**」

  同标准另一处（单位符号的印刷）：「单位符号应当用正体印刷……单位符号应当置于量的整个数值之后，**并在其间留一空隙**。」

- **GB 3100-3102 这一族的分工**（GB 3101-1993 引言原文列出）：GB 3100 国际单位制及其应用；**GB 3101 有关量、单位和符号的一般原则**；GB 3102.1–3102.13 各领域的量和单位。→ **只有 3101 管「符号怎么印」**，3100 管 SI 本身，3102.x 管各领域的量纲与单位名。**把依据写成「GB 3100-3102」是不精确的**，应写 **GB 3101-1993 §3.4**。
- **两个必须注意的边界**：
  1. **它说「空隙」，不说「半角空格」**。写成「留一个**半角**空格」是把排版量词换成了字符量词，**国标没有这个字**。
  2. **它是量和单位标准，适用领域是「各科学技术领域」**（§1 原文：「本标准规定了各科学技术领域使用的量、单位和符号的一般原则……本标准适用于各科学技术领域」），**不是出版物排版通则**。用在学习材料正文里，属**类推适用**，应标 E3 但注明「领域外推」。
- **`5%` 这类百分号为什么可以紧贴数字——GB 3101 自己有解释**（逐字）：

  > 「有时，用百分符号 **%** 代替数字 **0.01**。」「例：反射系数 r＝0.8＝**80%**」

  → **% 是「代替 0.01 的符号」，不是单位符号**，所以不适用 §3.4 的「数值与单位符号间留空隙」。仓库 ⑥ 括号里那句「`5%` 这类百分号紧贴数字」**与 GB 3101 自洽**，可以保留，且现在有了直接依据。

### 2.4 GB/T 15835-2011 到底是什么——**一处必须警示的坑**

- **它的身份**：GB/T 15835-2011《出版物上数字用法》，2011-07-29 发布 / 2011-11-01 实施，现行，归口教育部（语言），CCS A19 / ICS 01.140.10（全国标准信息公共服务平台，hcno=F5DAC3377DA99C8D78AE66735B6359C7）。
- **它管什么**：**汉字数字与阿拉伯数字的选用**（时间、物理量、非物理量、代号、概数），**不管间距**。→ **「数字与单位之间留空格」与 GB/T 15835 无关**，不能引它。
- **⚠️ 坑**：我打开中国石油大学语言文字网转载页（`cup.edu.cn/yww/gfbz/9311278.htm`，标题写「出版物上数字用法 GB/T15835-2011」），**页面正文实际是 1995 版的条文**——它的规范性引用文件列的是 `GB/T 7408—94`、`GB 8170—87`、`GB 7713—87`，这些都是 1995 版的引用；且正文出现「8.6 阿拉伯数字书写的数值在表示数值的范围时，使用波浪式连接号「~」」，而 2011 版已允许一字线（据吉林省方志办解读文）。**标题与内容版本不符**。
  → **本轮我没有打开 GB/T 15835-2011 的标准正文**（openstd 在线预览需现代浏览器 JS，未取到）。**该标准的 2011 版原文标「未核实」**。下游票若要引它，须另找可核原文。
- **对红线 10 的意义**：GB/T 15835 **不构成 ⑥ 的任何依据**。⑥ 的「数字与单位留空」依据是 **GB 3101-1993 §3.4**（E3，领域外推）；⑥ 的「中英之间留空」**没有强制依据**（E5）。

> **R2 判定汇总**
>
> | 子判据 | 可用的最强依据 | 档位 | 必须改的措辞 |
> |---|---|---|---|
> | ⑤ 中文标点 | GB/T 15834-2011 §1 范围 + 4.10.2 / 4.11.2 形式条款 | **E3** | 删「全角」，改「标准形式 + 不用半角替代」 |
> | ⑥ 中英留空 | CY/T 154-2017 §8.1（**不强制**）+ §8.2（**强制不设**） | **E5** | 从「留一个半角空格」改为「**全篇一致**」；另加 8.2 的「英文与中文标点之间不设空格」 |
> | ⑥ 数字与单位 | **GB 3101-1993 §3.4**（唯一直接条文） | **E3（领域外推）** | 依据写 GB 3101，不写「GB 3100-3102」；「半角空格」改「空隙」 |
> | ③ 禁着重号 | **无**（GB/T 15834 反而规定其合法用法） | **E5** | 不得标 E3 |

---

## 三、R3 预测试（pretesting）的边界条件

### 3.1 DOI 核实

- **票面写的**：`10.10648/s10648-023-09814-5`（前缀有误）。
- **正确 DOI**：**`10.1007/s10648-023-09814-5`**。Crossref 记录逐字确认：

  | 字段 | 值 |
  |---|---|
  | 标题 | Prequestioning and Pretesting Effects: a Review of Empirical Research, Theoretical Perspectives, and Implications for Educational Practice |
  | 作者 | **Pan, Steven C.; Carpenter, Shana K.** |
  | 期刊 / 年 | *Educational Psychology Review*，2023-09-25 |
  | 卷 / 文章号 | 35，article 97（40 页） |
  | 许可 | CC BY 4.0（Springer OA，**已下载全文 PDF 并读完**，136,391 字符 / 40 页） |

> 仓库既有笔记（`applicability-and-boundaries-v2.md:186`）写的 DOI 是 `10.1007/s10648-023-09814-5`，**是对的**；票面那个 `10.10648/...` 是笔误。

### 3.2 该综述**明确列出**的条件（逐条原文 + 位置）

以下全部出自 Pan & Carpenter (2023) 全文 PDF，页码为 PDF 页内印刷页码。

| # | 条件 | 原文措辞（逐字） | 位置 |
|---|---|---|---|
| **C1** | **之后必须有「学到正确答案」的机会**（最基本的必要条件） | "such testing—formally known as prequestioning or pretesting—**can benefit learning if there is an opportunity to study the correct answers afterwards**" | 摘要 |
| **C2** | **只对「被直接测过的内容」稳定** | "Unlike with directly tested materials, **the evidence involving untested materials presented for study is highly inconsistent**." | p.14 |
| **C3** | **配对材料需语义关联** | "That result, however, is **predicated on the two words in a given pair having at least a weak semantic association** … If that semantic association is absent (e.g., door-shoe), then **no advantage of prior testing may occur** if the posttest involves cued recall." | p.12 |
| **C4** | **反馈时距依赖材料**：配对词需即时反馈，事实/篇章可延迟 | "In the case of paired associates, **immediate correct answer feedback is often necessary** … **delaying feedback nullified that advantage**." / "pre-instruction testing enhanced learning **regardless of whether feedback was withheld** … or even 24 h after" (Kornell 2014) | p.18–19 |
| **C5** | **材料须具体直白**；复杂推断类一般不获益 | "**pre-instruction testing is a useful and effective learning strategy for material that is fairly concrete and straightforward**." / "pre-instruction questions that require **complex inferences** … **tend not to benefit learning** (Hausman & Rhodes, 2018)." | p.32 |
| **C6** | **答案须能在材料中直接找到** | "pre-instruction testing is likely to benefit learning of information that is **explicitly included in a lesson** … the benefits are still more common for **fairly discrete factual information that is directly stated in one place**." | p.32 |
| **C7** | **学员会不喜欢、会低估它，需要 warm-up** | "students **prefer to avoid making errors**, even if they know that errors are part of the learning process" / "students are **largely unaware of the learning benefits** of pre-instruction testing" / "instructors may anticipate that students may need some **warm up time**" | p.31 |
| **C8** | **有退课风险（唯一一条负面效应证据）** | "Students that had received pretests were **more likely to drop out** of the MOOC as it progressed, but **among the students that persisted** until the end of the MOOC, exam performance was better" (Janelli & Lipnevich 2021) | p.15 |

**补充：先备知识在原文里到底怎么说的**（这条仓库引错了，见 §3.3）：

> "As a related matter, **if prior knowledge of the target materials prior to the experiment is low, as is commonly the case, then performance during practice testing should also be low.** Any improvement from practice test to posttest on the same questions, therefore, would indicate that learning occurred."（p.7）

→ 原文的意思是「**先备知识低 → 练习测试时会答错 → 正好说明后来学会了**」，这是**为预测试辩护**的论证，**不是**「先备知识高才有效」的调节假设。

### 3.3 ⚠️ 仓库既有引用的一处误挂（必须纠正）

`applicability-and-boundaries-v2.md:187` 写：

> 「同文与相关综述指出预测试效应**在有先备知识时更强**（「pretesting effects tend to be stronger when there is prior knowledge upon which the learners [can draw]」），**完全新手可能无可激活的知识**。」

我在 Pan & Carpenter (2023) 全文（136,391 字符）里检索：`stronger` **0 命中**、`can draw` **0 命中**、`prior knowledge upon` **0 命中**、`aptitude` **0 命中**、`expertise` **0 命中**。**这句话不在该文里。**

- **结论**：这句引文**来源不明**（可能出自 Carpenter et al. 2023 或别的综述），归给 Pan & Carpenter 2023 属**误挂**。
- **处置建议**：从既有笔记删除该句的归属，或标「来源待核」。**不要**把它带进分级决策——它现在是**无出处的断言**。
- **注意区分**：`instructional-design-learning-science-executable-v2.md` 里 Richter 2016 那条「低先备知识者从信号中获益更多」是**另一条线**（signaling），且方向与此句**相反**。两条不能混用。

### 3.4 回答票面的问题：那个设计落在条件之内吗？

**待判设计**：「每引入新知识点前先问一句猜想、当轮立刻讲透、不计分、不计入掌握判定」。

**判定：核心条件（C1、C2）满足，但有三个条件外的前提必须写进红线。**

| 条件 | 该设计是否满足 | 依据 |
|---|---|---|
| C1 之后有学习机会 | ✅ **满足**（「当轮立刻讲透」） | 摘要 |
| C2 只承诺被直接测过的内容 | ⚠️ **需限定**：只承诺「这一问对应的那个知识点」，不承诺「整节都跟着变好」 | p.14 |
| C3 语义关联 | ⚠️ 术语首现时学员可能零关联 → 该问法在**术语类目**风险最高 | p.12 |
| C4 反馈时距 | ✅ 满足（当轮 = 即时） | p.18 |
| C5 材料具体 | ❌ **未覆盖**：讲抽象推理/复杂推断时不该用 | p.32 |
| C6 答案可在材料中直接找到 | ⚠️ 需保证「讲透」里明确给出该答案 | p.32 |
| C7 warm-up | ❌ **未覆盖**：首次使用需解释「为什么先问再讲」，否则学员会当成考试 | p.31 |
| C8 退课风险 | ❌ **未覆盖，且与本产品红线 8 直接冲突** | p.15 |

**结论（写给下游票）**：

1. 该设计**可以放进红线 2 的例外**，**前提是把上述 ⚠️/❌ 五项写成判据的一部分**，而不是只写「不计分」。
2. **C8 是最需要决策的一条**：Janelli & Lipnevich 的 MOOC 实验里，**预测试组退课率更高**，只有坚持下来的人才受益。本产品红线 8 承诺「失败日零施压」，而「每节课开头先让人答不出」**天然是一次小挫败**。两者不必然冲突（C1 的即时讲透可以中和），但**这个中和没有被任何实验验证过**。
3. **不能用它推翻红线 2 的判分部分**——综述支持的是「不计分、随后给答案」的预测试，**不涉及**「计入掌握判定」的测试。仓库把两者拆开的做法（`applicability-and-boundaries-v2.md:189–193`）**方向正确**。

---

## 四、R4 「不催促」能不能用实验裁决

### 4.1 直接回答

**没有找到任何随机对照研究，把「提醒/催促的频率」作为自变量，测它对自学坚持性、回流率或学习结果的影响。**

能找的是三类间接证据：
1. **「有没有提醒」的 RCT**（二值，不是频率）→ 结论偏向**轻触无效**。
2. **「提醒的内容/形式」的 RCT** → 有个性化 > 通用，但差异不大。
3. **「断链（streak broken）的呈现方式」的实验** → 这条**方向支持**红线 8。

### 4.2 逐条证据（含样本与效应量）

#### (a) Kizilcec et al. (2020)——最大规模的「轻触式自我调节干预」现场实验，**零效应**

> ⚠️ **先纠一个容易犯的归类错**：这项研究**不是提醒研究**。我核对了全文的实验臂描述，五类干预是 **plan-making**（计划制定）、**value-relevance**（价值关联）、**MCII**（心理对照 + 执行意图）、**social accountability**（社会问责）——**没有任何一臂是「提醒/催促」**。它属于 **R4 的间接证据**：它与红线 8 共享「轻轻推一下能不能改变坚持性」这个基本假设，但它推的是**认知活动**，不是**消息频率**。**不能**把它写成「提醒无效的直接证据」。

- **出处**：*PNAS* 117(26) 14900–14905，2020。doi:10.1073/pnas.1921417117（PMC7334459，**已读 PMC 全文**）
- **样本**：**n = 269,169 名学生**，**247 门课程**（Harvard / MIT / Stanford 的 MOOC），**2.5 年**（2016-09 至 2019-05），**循环预注册**。
- **plan-making 对课程完成率**（逐字，year 1 与 year 2 分别报告）：

  > "the long-term planning prompts **did not improve course completion** for committed English-fluent students (**year 1: β = 0.19 percentage points [pp], 95% CI = [−0.69, 1.07]**, t = 0.43, P = 0.670; **year 2: β = −0.23 pp, 95% CI = [−1.61, 1.14]**, t = −0.33, P = 0.741)."

- **对参与度**：plan-making **确实**抬高了第 1 周活动量（short plans β = 0.0437, 95% CI [0.0066, 0.0808], P = 0.021），但**第 2 周就衰减**。
- **总结论（摘要逐字）**：

  > "**Self-regulation interventions raised student engagement in the first few weeks but not final completion rates.** … **Scaling behavioral science interventions across various online learning contexts can reduce their average effectiveness by an order-of-magnitude.**"

- **对红线 8 的意义**：**「轻触式干预能提高坚持性」这个假设，在最大样本的现场实验里不成立**（完成率点估计在 ±1pp 内且不显著）。这是本产品「不靠外部推力」的**最强间接支持**——不是因为推力有害，而是因为**轻推基本推不动**。**注意它推的不是消息频率**，见上方警示。

#### (b) Dobronyi, Oreopoulos & Petronijevic (2019)——**明确把「提醒」作为随机化的一臂**

- **出处**：*Journal of Research on Educational Effectiveness* 12(1) 38–66，2019。doi:10.1080/19345747.2018.1517849（工作论文 NBER w23738，**已读全文 PDF**）
- **样本**：**约 1,400 名**加拿大某大型大学一年级本科生，AEA 注册 RCT（AEARCTR-0000810）。
- **设计（摘要逐字）**：

  > "Approximately 1,400 first-year undergraduate students … were randomly assigned to complete one of two online goal-setting treatments or a control task. Additionally, **half of treated participants also were offered the opportunity to receive follow-up goal-oriented reminders through e-mail or text messages** in an attempt to test a cost-effective method for increasing the saliency of treatment."

- **结果（摘要逐字）**：

  > "**Across all treatment groups, we observe no evidence of an effect on GPA, course credits, or second year persistence.** Our estimates are precise enough to discern a **seven percent standardized performance effect** at a five percent significance level."

- **对红线 8 的意义**：这是本轮检索中**唯一一条把「后续提醒」作为独立随机化条件的教育现场 RCT**（不排除有未检索到的同类研究）。结果是**零**，且**统计功效足以排除 0.07 SD 以上的效应**。

#### (c) Oreopoulos & Petronijevic (2019)——五年、2.5 万人，**全部无效**

- **出处**：NBER Working Paper 26059，2019-07（**已读全文 PDF**）。同一试验注册号 AEARCTR-0000810。
- **样本**：**近 25,000 名学生**，**3 个校区**，**5 年**。
- **结论（摘要逐字）**：

  > "we find some improvement from coaching-based interventions on mental health and study time, but **none of the interventions we evaluate significantly influences academic outcomes** (even for those students more at risk of dropping out). … Students study about **five to eight hours fewer each week than they plan to**, though **our interventions do not alter this tendency**. The coaching interventions make some students realize that more effort is needed … but, **rather than working harder, they settle by adjusting grade expectations downwards**."

- **对红线 8 的意义**：「**欠账感 + 更努力**」这条因果链**被证伪**：学生意识到要更努力之后，**下调的是期望，不是行为**。这为红线 8「不展示累计欠账施压」提供了一个**机制层面的间接支持**（施压改变的是期望，不是行为）。

#### (d) Tippetts, Davis, Nalbone & Zick (2022)——短信 nudge 的**混合**结果

- **出处**：*Research in Higher Education* 63, 1073–1093，2022。doi:10.1007/s11162-022-09678-8（PMC8853065，**摘要级**）
- **样本**：一所公立大学的一个大学院，随机现场实验（摘要未给 N → **未核实**）。
- **结果（摘要逐字）**：

  > "the intervention had **no impact on university persistence**, but it **did increase the odds of persisting in the college to the end of the semester**, moving the average, overall college persistence rate **from 93 to 95%**. Effects were concentrated on underclass students, whose persistence rate **moved from 87 to 93%** at the college level. … **Students who received texts but never engaged with the texting program were significantly less likely to request an advising appointment or to apply to be a student ambassador** than were students in the control group."

- **对红线 8 的意义**：**最后一句是关键**——「收到但从不互动」的学生出现**负向行为**。这提示「**发了但没被接住**」的提醒可能有反作用，与红线 8「不做无效施压」方向一致。但这是**相关，不是因果**（自我选择）。

#### (e) Aulagnon, Cristia, Cueto & Malamud (2025)——直接测「streak 会不会打击人」的现场 RCT

- **出处**：NBER Working Paper 34173，2025-08（**已读全文 PDF**，57 页）。作者自述其定位（逐字）："**To our knowledge, this is the first experimental study examining the effects of highlighting streaks in an educational context.**"
- **样本**：**60,000 名**秘鲁 4–6 年级学生，**八周**随机现场实验，四臂：①高亮 streaks ②个性化提醒 + 正强化 ③**通用提醒** ④对照。
- **结果（逐字）**：

  > "All our treatment arms generated positive and significant effects on platform use. The largest impacts were observed for highlighting streaks and providing personalized reminders … Personalized reminders generated larger effects than highlighting streaks on the extensive margin (**3.8 vs. 2.8 percentage points**). But highlighting streaks showed larger effects … on the intensive margin (**9.4 vs. 6.9 percentage points**). … **We do not observe a discouragement effect from highlighting streaks.**"

- **学习结果**：

  > "Pooling our treatments, we estimate a **0.10 to 0.12 standard deviation** increase in performance on an endline math test … students whose streaks were highlighted consistently scored approximately **0.13 to 0.17 standard deviations** higher than the control group."

- **作者自己给的四个 caution（必须一起引）**：与其他臂**差异不显著**；**只有 2.3%（约 1,500 人）参加了 endline 测试**；参加 endline 的概率本身受处理影响（+0.7pp / +0.4pp）；部分置信区间较宽。
- **⚠️ 对红线 8 的这一条是反向证据**：红线 8③ 禁止「展示你还欠多少的累计清单」，理由是会造成压力。**这项 RCT 明确检验了「高亮连续 streak（即把累计记录摆出来）」并报告「未观察到打击效应」**。→ 红线 8③ **不能再说「有实验支持」**，只能说「**产品立场（E6）**，且现有唯一直接实验**未发现**该风险」。

#### (f) Silverman & Barasch (2022)——**方向支持**红线 8 的实验

- **出处**：*Journal of Consumer Research* 49(6) 1095–1117，2022。doi:10.1093/jcr/ucac029
- **我读到什么**：Crossref 摘要全文（**摘要级**，正文付费）。原文：

  > "In **seven studies**, we find that **intact streaks** highlighted via behavioral logs **increase** consumers subsequent engagement in that behavior, **relative to when broken streaks are highlighted**. Importantly, this effect is independent of actual past behavior and **depends solely on how that behavior is represented within the log**. … the effect of intact (vs. broken) logged streaks is **amplified when consumers attribute a break in the streak to themselves rather than to external factors**, and **attenuated when consumers can repair a broken streak**."

- **对红线 8 的意义**：这条**直接支持**红线 8②「**归因到排产与状态而非归因到人**」——实验显示「断链归因于自己」时，退出效应**更强**。「可修复」时效应**减弱**，也支持红线 8①「断过 X 天，今天接上」的措辞（给出修复路径）。
- **边界**：被试是消费者（Mechanical Turk），任务是语言学习与文字/数字游戏，**不是**长期课程学员；结局是**后续参与**，不是学习成绩。

### 4.3 综合判定：红线 8 是「不可用实验裁决」吗？

**不是「完全不可裁决」，但可裁决的部分比预想窄。**

| 红线 8 的子判据 | 能否用实验裁决 | 现有证据怎么说 |
|---|---|---|
| ① 口径固定为「今天完成 X 就够」；断链给「接上」 | **部分可以** | Silverman & Barasch 2022：**可修复**时断链的负面效应减弱 |
| ② 不表达失望、不归因到人 | **部分可以** | Silverman & Barasch 2022：**自我归因**放大了退出效应 → 支持「归因到排产」 |
| ③ 不展示「你还欠多少」的累计清单 | **可以，但结果是反的** | Aulagnon 2025：直接检验「高亮 streak」并报告**未观察到打击效应**（n=60,000） |
| 「催促频率」本身 | **不能** | **没有 RCT**。最接近的是「有无提醒」的二值操纵，且功效足够排除大效应 |

> **给下游票的建议**：
> 1. 红线 8 的**主体仍是 E6（价值选择）**——「不催促」是产品立场，不需要实验批准。
> 2. 但**不要写「不可用实验裁决」**这句绝对话。可裁决的三小块已列出，其中 ③ **有反向证据**，必须诚实标注。
> 3. **最强的一条改写依据**：不是「催促有害」，而是「**轻推基本无效**」。直接证据是 **Dobronyi 2019**（明确随机化了后续提醒，n≈1,400，功效足以排除 0.07 SD）；间接旁证是 **Kizilcec 2020**（n=269,169，轻触式自我调节干预对完成率零效应，**但它不是提醒实验**）。这个理由**比价值宣示更有说服力，也更难被反驳**。

---

## 五、未核实清单（逐条写清卡在哪）

| # | 条目 | 卡在哪 |
|---|---|---|
| 1 | **ISO 24495-1:2023 正文**（第 1–10 页条款） | 仅拿到 ANSI 官方**预览 PDF**（封面/版权/目录/前言/引言）。5.2.3「information design techniques」正文是否提及强调手段，**无法确认** |
| 2 | **Ponce, Mayer & Méndez 2022 全文** | Springer 付费。效应量、k、异质性、**有无发表偏倚检验与预注册**均为**摘要级** |
| 3 | **Mason et al. 2023 全文** | Wiley 直连 403。N=170、主效应不显著为**摘要级**；具体效应量与 CI 未取 |
| 4 | **Lorch et al. 1995 全文** | Elsevier 付费。仅机构库**完整摘要**（作者摘要）+ ERIC 记录，不是二手转述 |
| 5 | **Frase & Schwartz 1979 全文** | APA 付费。仅 ERIC EJ203980 摘要 |
| 6 | **GB/T 15835-2011 标准正文** | openstd 在线预览需 JS，未取到。**注意**：中国石油大学转载页标题写 2011 但正文是 **1995 版**条文（引用文件为 GB/T 7408—94、GB 8170—87、GB 7713—87），**不可用作 2011 版原文** |
| 7 | **GB 3101-1993 的标准状态（现行/废止）** | openstd 检索未返回该记录。§3.4 条文经维基文库电子版读到，**与 GB/T 1.1 及 CY/T 154 的引用一致**，但**未在官方系统确认状态** |
| 8 | **GB 3101-1993 的「空隙」具体宽度** | 原文只说「留一空隙」，未规定宽度；「半角空格」是转写，非原文 |
| 9 | **「预测试在有先备知识时更强」的出处** | Pan & Carpenter 2023 全文检索 0 命中（`stronger` / `can draw` / `prior knowledge upon` / `aptitude` / `expertise` 全部 0）。**仓库既有笔记的归属有误，真实出处未找到** |
| 10 | **Tippetts et al. 2022 的样本量** | 摘要未给 N，PDF 未取 |
| 11 | **Aulagnon et al. 2025 的「通用提醒 vs 对照」单独效应量** | 已读全文，但该对比的逐项系数在表格中，本轮未逐格提取；引用的是**文字结论** |
| 12 | **所有加粗相关的中文实验** | **零找到**。中文语境下「加粗对学习结果」的实验，本轮检索**无命中** |
| 13 | **Kizilcec 2020 与「提醒」的关系** | 已核对全文实验臂：**五类干预均非提醒**。若下游需要「提醒频率」的直接证据，**仍缺** |
| 14 | **本文表格中所有英文引文的原页码** | Pan & Carpenter 与 Aulagnon 给的是 PDF 页内印刷页码；其余（Crossref/ERIC/机构库摘要）**无页码可标**，只能标「摘要级」 |

## 六、来源清单（可直接核对）

| 来源 | 类型 | 我读到什么 |
|---|---|---|
| Lorch, Lorch & Klusewitz (1995) *Contemp. Educ. Psychol.* 20(1) 51–64，doi:10.1006/ceps.1995.1003 | 期刊实验 | 机构库**完整摘要** + ERIC EJ502398 |
| Ponce, Mayer & Méndez (2022) *Educ. Psychol. Rev.* 34, 989–1024，doi:10.1007/s10648-021-09654-1 | 元分析 | Springer 页**摘要全文** |
| Mason et al. (2023) *J. Comput. Assist. Learn.* 40, 637–653，doi:10.1111/jcal.12903 | 期刊 RCT | Crossref **摘要全文** |
| Frase & Schwartz (1979) *J. Educ. Psychol.* 71(2) 197，doi:10.1037/0022-0663.71.2.197 | 期刊实验 | ERIC **摘要** |
| **ISO 24495-1:2023** *Plain language — Part 1* | 国际标准 | ANSI 官方**预览 PDF**（目录/引言/范围）+ 商品页范围说明 |
| **WCAG 2.2** SC 1.4.8（Level AAA） | W3C 规范 | **规范正文 + Understanding 文档全文** |
| **GB/T 15834-2011**《标点符号用法》 | 国家标准 | 教育部官网 **PDF 全文**（OCR）+ 电子版逐条比对 + openstd 元数据 |
| **CY/T 154-2017**《中文出版物夹用英文的编辑规范》 | 行业标准 | **NPPA 官网 PDF + 学报转载 PDF**，§8/§12 逐字一致 |
| **GB 3101-1993** §3.4 | 国家标准 | 维基文库电子版 §3.4 逐字 + 与 CY/T 154 §12.2.1 引用互证 |
| Pan & Carpenter (2023) *Educ. Psychol. Rev.* 35:97，doi:10.1007/s10648-023-09814-5 | 综述 | **Springer OA 全文 PDF，40 页，已读完** |
| Kizilcec et al. (2020) *PNAS* 117(26) 14900–14905，doi:10.1073/pnas.1921417117 | 现场 RCT | **PMC 全文** |
| Dobronyi, Oreopoulos & Petronijevic (2019) *JREE* 12(1) 38–66，doi:10.1080/19345747.2018.1517849 | 现场 RCT | **NBER w23738 全文 PDF** |
| Oreopoulos & Petronijevic (2019) NBER w26059 | 现场 RCT | **全文 PDF** |
| Aulagnon, Cristia, Cueto & Malamud (2025) NBER w34173 | 现场 RCT | **全文 PDF，57 页** |
| Tippetts et al. (2022) *Res. High. Educ.* 63, 1073–1093，doi:10.1007/s11162-022-09678-8 | 现场 RCT | PMC **摘要** |
| Silverman & Barasch (2022) *J. Consum. Res.* 49(6) 1095–1117，doi:10.1093/jcr/ucac029 | 7 项实验 | Crossref **摘要全文** |

### 仓库内已核过的笔记（本文件不重复调研，只引用结论）

| 路径 | 一句话结论 |
|---|---|
| `docs/research/instructional-design-learning-science-executable-v2.md` | 11 条红线的 E1–E6 分级总表；**红线 4 是全仓唯一 E1**；红线 10 判为 E3 但 6 条子判据里 3 条无脚本执行 |
| `docs/research/evidence-quality-and-applicability.md` | 四道闸（G1–G4）判 T1/T2/T3；**11 份元分析 0 份预注册、仅 4 份做发表偏倚检验**；红线 10③ 的斜体证据归 Rello 2013 |
| `docs/research/applicability-and-boundaries-v2.md` | 五类人群改判；**⑥ 中英空格无国标强制**（当时标「原文未打开」，本轮已补齐）；红线 2 与预测试的冲突处置 |
| `docs/research/redline-evidence-tiers-part1.md` | 红线 1/3/6/9/11 的 A/B/C/D 四档审查；**50 分钟与 22:30 均为产品自定**；Bunce 2010 否定「注意力耗竭点」模型 |

---

**本文件地位**：票「决策：11 条红线按证据分级重写」的**前置事实底稿**。它只提供凭据类型与原文措辞，**不构成任何判据改动**。凡涉及改判据，须经该票决策与真实回放验证。

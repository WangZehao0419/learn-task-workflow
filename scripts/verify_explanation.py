#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_explanation.py - 讲义(materials/*.md)静态结构校验(stdlib-only、幂等只读、--selftest)。

用途:对私人家教工作流的讲义材料做静态校验。静态脚本只能证明结构与格式约束,
不能证明数学、事实、代码或教学体验正确(语义正确性须人工/领域复核,见 spec
「验收证据边界」)。

【Markdown 解析契约(冻结——修改须同步 spec 与 selftest)】
1. 概念单元边界:行首 `## 概念 <数字> · …` 开启一个单元,至下一个 `## ` 二级标题
   (下一个概念单元、自测/检验答案区或其他节)或文件尾;三级标题(###)不切断单元;
   「## 概念地图」无数字编号,不是概念单元。
2. 定稿/草稿标识:头部(第一个 `## ` 之前)的 `- 状态:<基值>(<括注>)` 行;
   基值 = 冒号后、第一个全/半角左括号前的文本(去 `*` 与空白);基值含「定稿」→
   定稿文件,其余(含「草稿」与无状态行)一律按草稿处理。
3. 答案框起止:概念单元内 `③ 答案(…):` 标记行之后,跳过空行,
   自首个 `>` 引用行起连续收集(中间空行后仍为 `>` 行则延续;出现非 `>` 非空行即止)。
   框体 = Markdown 引用块;③标记行存在但框体缺失报 E-BOX-INCOMPLETE。
   标记行须留空:行内带实质内容会与框内答案并存、易不一致,报 W-MARKER-CONTENT。
   框内不写题面段(题目归 ①题目),直接从交付起笔写解题过程;标记行须行首起(正文提及不算)。
   框内分段:一段一个可独立核对的最小单元(计算类即一次变形/一次代入/一次判定),
   段间用只含 `>` 的空行隔开;段数不设下限(单步答案一段即可)。
   段内多行只在拆断了行内 `$…$` 公式或 code span(该行定界符未闭合)时报 E-BOX-WRAP
   ——渲染会直接损坏;普通文字多行不报,由「讲解出厂自检」人工核对。
   例外:框内 fenced 代码块(``` 起止)整块算一段,块内多行不计段内断行,
   块内也不查体例四类(编号/箭头/验算/批注)。
   框内体例与学科无关,只认一件:任一段以交付标识起笔
   (解/答/解答/证明/答案/参考答案/参考概括/参考译文/译文/范文/例文/代码/脚本/输出/步骤/操作/
   Answer/Solution/Proof/Model answer/Sample answer/Translation/Output/Code),
   或框内直接给出代码块(代码本身即可交付)。数学的「解:」只是交付标识之一,不是唯一形态。
   交付标识段须有实质内容:去掉标识与标点后为空,或只剩占位词(略/从略/见教材/见课本/
   同上/自行体会/此处省略/答案见…,限 20 字内)→ 报 E-BOX-EMPTY。
4. 排除范围(不参与正文 Unicode 检查):
   - ``` 代码围栏内全部行;
   - 行内 code span(`…`)与 $…$ / $$…$$ 公式内字符(剥除后按可见正文检查);
   - 答案框与非答案框的 `>` 引用块(前者按框体例单独查 E,后者整体豁免);
   - 自测/检验答案区(标题见规则 10;至下一个 `## ` 或文件尾)——节末练习短答案与五要素之③
     合法并存,不属五要素之③;该区答案可短,但只有占位词(略/见教材/同上)报
     W-SELFTEST-EMPTY(不阻断,学员无法据此对答案);整区只有标题、无任何答案行同样报此码
     (框内非空围栏代码块算作答,不判空)。
   - 判分记账状态行(「状态(日期…):…」模式)——定稿下它已被 E-LEDGER-RESIDUE
     单独捕获、草稿下它是合法记录位,均不再重复报 Unicode。
5. 分层标签允许形式:含核心词「最小必需」「选学」「后期必用」「参照」之一(允许「本节」
   前缀省略与「——/(…)」括注变体);位置为概念单元正文,或规划区(第一个概念单元
   之前)中对应概念行——表格行 `| 概念 N |…|` 或列表行 `N. …`。
   「参照」对应深度契约的参照级:只需 ①题目(定义与边界写在正文),可标
   「③ 不适用(参照级)」豁免②③④⑤;工作级/最小必需级不可用参照豁免。
6. 五要素标记:①题目 / ②解析 / ③答案 / ④易错 / ⑤小结。
   ③ 是答案框(见规则 3),标记行须在行首(可带列表项 `-`/`1.` 或加粗),匹配「③ 答案」,后缀括注可选;正文提及「见 ③ 答案」不作标记;
   ⑤ 是小结(≤3 句、只压缩不引入新信息),标记行匹配「⑤ 小结」——脚本只查标记存在,
   摘要内容质量归人工出厂自检。
   纯概念/记忆类可显式标注「③ 不适用(纯概念)」申请豁免:同时豁免②③(二者同属
   「完整示例」),①题目、④易错、⑤小结仍须具备;单元内引用块无交付标识起笔即通过。
   若同时存在「③ 答案」标记报 E-THIRD-CONFLICT;若仍有交付标识起笔
   (解:/答:/代码:/Answer: 等)报 E-THIRD-EXEMPT-MISUSE(豁免不得用于含可复现解答的单元)。

7. 扩展(选读)区:行首 `## 扩展` 起至文末(扩展区须为文件最后一个区);区内概念单元与
   答案框豁免五要素(E-REQ-MISSING)、分层标注(W-NO-TIER)与框体例(E-BOX-*),正文 Unicode 照查。

8. 给分点量表(框外,备考/阅卷型适用):含「给分点量表」的行,按 `（N分）` 取各点分值、
   按「合计 N 分」取声明总分;两者齐全时校验相加(E-RUBRIC-SUM)。该行须标性质——
   「训练量表」或「官方」字样,缺失报 W-RUBRIC-SOURCE。非备考任务不写量表,不受此查。

9. 节首导读(定稿必备三行,草稿不查):头部(第一个 `## ` 之前)须含「本节目标」「前置」
   「预计」三项;定稿缺任一 → E-HEADER-BRIEF。

10. 自测/检验答案区(标题约定——题面与答案共用词干,长词干在前):
   题面区认 `## 本节自测` / `## 自测` / `## 自测题` / `## 检验` / `## 检验题` /
   `## 检验问题` / `## 本节检验`(词干后可跟空白、全/半角括号或冒号);
   答案区认同词干 + 契约 `headings.answer_suffixes` 列出的形态(答案、答案区、答案要点、
   答案解析、答案及解析、答案与解析、答案和解析),也认通用的 `## 答案` / `## 参考答案`
   (`## 本节自测答案` 最常用)。标题统一用中文,不认英文标题(`## Self-test` 等)。
   一个文件可有多个答案区(如自测、检验各一区),逐区检查。
   题面区之后没有同族(自测/检验)答案区、也没有通用答案区 → W-SELFTEST-MISSING
   (答案无处可查;文末一个 `## 参考答案` 可统管前面多个题面区,同族答案区只覆盖同类题面区);
   有答案区时按规则 3b 逐区查占位词与空区(W-SELFTEST-EMPTY)。
   **开放/动手检验豁免**:题面区内出现 `- 检验说明:开放题,无标准答案`
   (含 开放/口头/无标准答案/不设/跳过/练手/动手/压缩 任一字样)即不报 MISSING——
   口头复述、动手练手类本无书面答案,但豁免须显式写出,不能靠不写答案默认获得。

11. 图引用死链(仅当校验入口能确定讲义所在目录时执行):框内 `图：<相对路径>` 与
   Markdown 图片语法 `![](<相对路径>)` 须指向真实文件,缺失报 E-IMG-DEADLINK;
   http(s)/data: 等外部地址与锚点不查。两种写法作用域不重叠:`图：` 的命中位置
   落在图片语法区间内即判为 alt、丢弃(残缺与引用式同样按区间排除),故
   `![流程图:先删再排](x.svg)` 只查 `x.svg`——W-READER-ALT 要求的
   「图型:一句话结论」不会反被判成死链。

【规则表(13 类检查 / 40 个规则码;末组 W-READER-* 仅 --reader 启用;W-RUBRIC-SCENE 仅 --scene 启用;
 J2 / J4 是**判据与告警**,没有规则码、不进本表——它们只打印 [J2] / [J4] 行】
| 规则码           | 级 | 触发条件                                                            |
|------------------|----|---------------------------------------------------------------------|
| E-LEDGER-RESIDUE | E  | 定稿文件正文含判分记账状态行(「状态(…):已通过/关闭/讲授中」等) |
| W-LEDGER-DRAFT   | W  | 草稿文件正文含台账状态行(同上形态)——学员会读草稿;证据移 progress.md/题组后删除 |
| E-REQ-MISSING    | E  | 概念单元五要素缺失(单元级;纯概念标「③ 不适用」时②③ 豁免,①④⑤仍查;参照级标「③ 不适用(参照级)」时②③④⑤ 豁免,仅查①) |
| W-UNICODE-CHAR   | W  | 讲义可见正文出现 denylist 字符(→ ✔ ✓ ✅ √ ≤ ≥ ∪ ⇔ ⇒)               |
| E-BOX-FORMAT     | E  | 答案框内出现句中 ①–⑩ 分点编号 / → ⇒ 箭头 / ✓ ✔ ✅ 验算标记 / 讲解批注行(围栏代码块内不查;√ 视为根号,不算验算标记) |
| E-BOX-INCOMPLETE | E  | 答案框缺交付起笔标识,或 ③标记行后无框体                           |
| E-BOX-EMPTY      | E  | 交付标识段去标识与标点后为空,或只剩「略/见教材/同上/自行体会」等占位词(20 字内) |
| E-RUBRIC-SUM     | E  | 给分点量表各点分值之和 ≠ 声明合计(两项齐全才判,缺项不报)          |
| W-RUBRIC-SOURCE  | W  | 给分点量表未标性质(缺「训练量表」或「官方」字样)                     |
| W-LONGLINE       | W  | 单行可见正文超 400 字(剥代码围栏/表格/引用块/答案区后计长)——对话轮与批改轮没有篇幅兜底,读者读太久才见答案;**默认即生效,不依赖 --reader** |
| W-RUBRIC-SCENE   | W  | 非备考场景(声明 lecture/handout)写了给分点量表——练习轮不该被打分打断;仅 --scene 显式声明 |
| W-SELFTEST-EMPTY | W  | 自测/检验答案区只有占位词(略/见教材/同上)或整区为空,学员无法对答案 |
| W-SELFTEST-MISSING | W | 有自测/检验题面区(标题见规则 10),但其后无同族/通用答案区(答案无处可查;开放/动手检验须写「- 检验说明:」显式豁免) |
| E-BOX-WRAP       | E  | 答案框段内断行拆断了行内 `$…$` / code span(渲染直接损坏)            |
| W-MARKER-CONTENT | W  | `③ 答案` 标记行带了答案内容(应与框内答案并存时易不一致;标记行应留空) |
| W-NO-TIER        | W  | 概念单元(含规划区对应行)无「最小必需/选学/后期必用/参照」任一分层标注 |
| W-STYLE-POINTER  | W  | 头部出现「…体例(/…排版(/…约定(/…格式(」整段规则块(疑似重复,应为指针行);头部含「体例约定(」指针行即合规 |
| E-THIRD-CONFLICT | E  | 概念单元同时标注「③ 不适用(纯概念)」与「③ 答案」(自相矛盾)       |
| E-THIRD-EXEMPT-MISUSE | E | 标注了「③ 不适用」但单元引用块内仍有「解:/答:」解答起笔(豁免被滥用) |
| E-HEADER-BRIEF   | E  | 定稿文件头部缺「本节目标」「前置」「预计」任一(草稿不查)             |
| E-IMG-DEADLINK   | E  | `图：<相对路径>` 或 `![](<相对路径>)` 指向的文件不存在(死链)        |
| E-READ-FILE      | E  | Markdown 读取失败或编码不是 UTF-8；继续扫描其他文件，最终 exit 1    |
| E-IMG-READ       | E  | `--reader` 下 SVG 读取失败或编码不是 UTF-8(不受「像不像讲义」约束) |
| W-EMPHASIS-IN-CODE | W | 强调标记落在行内代码/代码块/公式内,不会渲染成加粗(学员看到字面星号) |
| W-TABLE-COLUMNS | W | 表格列数超限:聊天轮 >3 列、讲义 >4 列;超限改列表或拆表 |
| W-PARSE-ECHO     | W  | 同一单元内 ② 解析行正文与 ③ 答案框任一段落有连续 ≥12 个非空白字符完全相同(公式/code 内不计;结论句双侧收尾豁免;只拦照抄式复述,换词重述抓不到——通过不等于合规) |
| W-READER-HEADING | W  | 读者版标题层级跳级(H1→H3 等);仅 `--reader`                       |
| W-READER-TABLE   | W  | 读者版表格缺表头分隔行、列数不在 2–4、表头有空列名;仅 `--reader`     |
| W-READER-ALT     | W  | 读者版图片 alt 为空或只写「示意图/图片」;仅 `--reader`(不受 gate 约束) |
| W-READER-SVG     | W  | 读者版 SVG 根元素缺 viewBox/role、缺 title/desc、字号 <14/线宽 <1.5、含脚本/外链;仅 `--reader`(不受 gate 约束) |
| W-READER-OVERVIEW | W | 读者版 `## 本节速览` 缺失、非 3 列或数据行不在 1–3;仅 `--reader`      |
| W-READER-INDEX   | W  | 读者版 `## 回看索引` 缺「核心一句话/最容易错/下一步」;仅 `--reader`    |
| W-READER-CONCLUSION | W | 启用 `## 本节速览` 时概念单元首行缺「一句话结论:」;纯概念/参照/L3 豁免;仅 `--reader` |
| W-READER-EMPHASIS | W | 读者版连续两段普通段落都出现 ≥2 处加粗;仅 `--reader`              |
| W-READER-LONGLINE | W | 读者版单条可见正文行超 200 字(公式/代码剥除后计长;标题/表格/引用/答案框/答案区豁免);仅 `--reader` |
| W-READER-DEEPNEST | W | 读者版列表嵌套超过 3 层;仅 `--reader` |
| W-READER-HEADING-BODY | W | 读者版标题后直接跟列表/表格/图片/子标题(结构区与概念单元「一句话结论」豁免);仅 `--reader` |
| W-READER-CAPTION | W | 读者版图片后缺图注(图注:… 或 图 N:…;表格内图片豁免);仅 `--reader`(不受 gate 约束) |
| W-READER-LINKTEXT | W | 读者版链接文字为空或泛称(点击这里/这里/链接等);仅 `--reader` |
| W-READER-TABLE-ALIGN | W | 读者版数值列(≥2 个纯数值单元格)未右对齐;仅 `--reader` |

denylist 口径:任务点名字符(→ ✓ √ ≤ ≥ ∪ ⇔)及其同族验算/箭头标记(✔ ✅ ⇒);
乘号「×」、全角「＝」等修辞/排版字符未纳入,避免误伤中文修辞用法。
框内只查体例四类(分点/箭头/验算/批注);≤ ≥ ∪ 等数学符号在框内不查(框体豁免
正文 W,LaTeX 合规性由 formulas.md 机制负责,不在本脚本范围)。框内验算
标记只认 ✓ ✔ ✅——「√」在答案里绝大多数是根号(`x=√2`),不再按对勾处理。

用法:
    python verify_explanation.py <材料目录|单文件.md>   # 目录递归取 *.md(忽略 assets/ 与非 .md)

排除名单(票 97):效果报告(materials/效果报告-<课程名>.md)是评审证据不是讲义,整份跳过;
跳过时打印「已跳过 N 个文件(不在讲义校验范围)」而不打印「通过」——跳过 ≠ 通过(票 66)。
    python verify_explanation.py <材料目录|单文件.md> --reader  # 加跑读者版 W 级可读性检查(不阻断)
    python verify_explanation.py <材料目录|单文件.md> --metrics # 只打印每轮 RBL / VBL(票 137)
    python verify_explanation.py <材料目录|单文件.md> --scene grading  # 声明场景,启用随场景而变的判据
    python verify_explanation.py --selftest            # 内嵌样例自检(临时目录,不写盘被校验目录)

【--scene 场景声明(票 143)】
取值:`lecture`(讲授轮)/ `grading`(批改轮)/ `handout`(讲义)。
**不声明时一律不启用随场景而变的判据**,行为与未引入本参数前逐字节一致——这是明确的
默认,不是静默猜测:脚本不会从文本里"猜"这是批改还是讲义,猜错一次就是一次假绿。
想判场景相关项,用显式声明。--help 与本段同时写明这条口径。
声明后启用两类判据:
  · `grading` → **J2 位置判据**(答案起始偏移 ÷ RBL ≤ 1/4)。J2 **只是判据,不是闸口**:
    命中不产生错误码、不改变退出码,只在输出里打印一行 `[J2]` 度量结论。理由:规格
    (explanation-quality-handoff-spec-v1)把它列在「判据(不阻断)」一栏,且它量的是
    版面位置而非正确性——把它升成 E 级就等于给"答案放得靠后"判死,本仓没人能背书。
    另有两处记「不适用」不判:RBL < 160 字(样本太短,比例无意义)、该轮命中
    THIRD_EXEMPT_RE(纯概念/参照级本就不给答案框,锚点必然不在)。
  · `lecture` / `handout` → 非备考场景出现给分点量表报 `W-RUBRIC-SCENE`(W 级不阻断):
    平时练习被逐点打分打断,是把练习变成考试(规格 US4)。`grading`(批改/备考)不报。
  · **J4 篇幅告警三个轮型都跑**(规格 §二 场景列写的是「全部」,与只跑 grading 的 J2
    不同):逐轮 VBL 超该轮型基线 × 1.5 即打印一行 [J4] 告警。同样不进 findings、
    不给错误码、不改退出码——规格把它列在「告警」一栏。

【轮次切分与 RBL / VBL 度量(票 137)】
轮次边界:`## 轮次 N` 的下一行 → 下一个 `## 轮次` / `## 附录` / EOF。无该结构时度量报
「不适用」,`--metrics` 走 rc=2(未测),**不得给 0 冒充数值**。
RBL(轮次正文净字数)= 逐行丢空行与标题行,其余行 strip() 后累加;引用块 / 表格 /
列表 / 公式 / 代码**一律计入**。VBL(可见正文净字数)= 复用 compute_visible() 后再豁免
「标题 / 引用 / 表格 / 列表项 / 附录」整行。
两者的差异**不止一处**,照实说清(实测 RBL 77 / VBL 6):
  1) 引用块: RBL 计,VBL 豁免——这是设计要的,因为答案框就在引用块里;
  2) 代码围栏与 $$ 块: VBL 经 compute_visible 后整段抹成空串/空格,RBL 照常计;
  3) 表格与列表项: VBL 整行豁免,RBL 照常计。
J4(篇幅)= 逐轮 VBL 与**轮型基线**比:lecture 2455 / grading 502 / handout 1279,
超「基线×1.5」打印一行 [J4]。基线是三份已落盘回放的实测值(见 J4_BASELINE_VBL
注释里的复跑命令),**只按轮型、不设全局线**;样本量 1/轮型定不出有意义的阈值线,
所以 J4 只告警不阻断——与 J2 同一条红线:无错误码、不改退出码、不进 findings。
所以「RBL 计引用块、VBL 不计」只概括了第 1) 条,**不构成完整差异**;要判分只能用
各自给出的数,不能拿「差额 = 引用块字数」去反推任何东西。
这两个度量是 J2(答案起始偏移 ÷ RBL)与 J4(轮型篇幅)的分母地基,自身不产生错误码、
不判红——判据在票 9 的 `--scene` 轮型门控里落(J2 只跑 grading,J4 跑全部轮型)。
J2 的被除数同样在这里:`answer_offset()` 取轮次内答案框交付标识(`> 解：` 等,复用
SOLVED_LEAD_RE)**之前**的净字数,口径与 RBL 同源;无答案框的轮次返回 None(不适用),
不给 0——0 会让 J2 算出「答案还没给就 0% 达标」的假绿。

输出:按 文件路径→行号→规则码 稳定排序,逐条「[级] 码 路径:行号 提示」;末尾摘要行。
退出码:0 = 无 E(可有 W);1 = 有 E;2 = 用法/路径错误。3 = 未进入判据(缺参数)。
`--metrics` 是**度量而非判据**,故它只用两档:0 = 量到、2 = 无轮次结构(不适用),
永不返回 1——它没有「违规」这个概念,给 1 就等于把度量冒充成闸口。
"""

import argparse
import re
import sys
import tempfile
from pathlib import Path

import ltw_exit
import rule_contract
import ltw_typography

# ── denylist:已被 LaTeX 约定取代的 Unicode 写法(顺序即输出消息中的展示顺序)──
_C = rule_contract.load_or_exit()["constants"]
READER = _C["reader"]
# 对话轮/批改轮单行超长阈值(票 147)。400 是工程取值(E5,无文献依据),
# 口径同 W-PARSE-ECHO 的 12 字:不得引研究为据。不套用 reader 的 200——
# 那 200 是讲义版式的行长,对话轮一段本就短于讲义,同一个数在两种场景里
# 含义不同。改它等于改 W-LONGLINE 的灵敏度,须同批改本注释与 selftest。
CONVERSATION_LINE_MAX = 400
DENY_CHARS = "".join(_C["headings"]["unicode_denylist"])
CIRCLED = "①②③④⑤⑥⑦⑧⑨⑩"
# 交付标识:可复现答案的起笔,覆盖数学/编程/语言/文科/记忆/设计/精读各族
LEAD_WORDS = "|".join(re.escape(w) for w in _C["headings"]["lead_words"])
LEAD_RE = re.compile(r"^\s*(?:" + LEAD_WORDS + r")\s*[：:]", re.I)

CONCEPT_RE = re.compile(r"^##\s*概念\s*(\d+)")
H2_RE = re.compile(r"^##\s")
# 自测/检验标题约定(见 handout-layout.md「自测与题组的分工」):题面区=词干,
# 答案区=词干+答案(可带「区/与解析」);长词干在前,避免「## 检验问题答案」被 `检验` 先吃掉。
# 词干后须是行尾/空白/左括号/冒号:防「## 检验方法」「## 检验步骤」「## 检验清单」被当成
# 题面区,也防交替回溯让「## 检验问题答案」经 `检验` 分支漏成题面区。
SELFTEST_TAIL = r"(?![^\s（(：:])"
SELFTEST_STEM = "(?:" + "|".join(re.escape(h) for h in _C["headings"]["self_test"]) + ")"
# 答案区标题的完整形态由契约给出(常量 headings.answer_suffixes)；长词优先,
# 避免「答案」先吃掉「答案与解析」后尾随断言失败再回溯。
SELFTEST_ANS = "(?:" + "|".join(
    re.escape(s) for s in sorted(_C["headings"]["answer_suffixes"], key=len, reverse=True)) + ")"
SELFTEST_HEAD_RE = re.compile(
    r"^##\s*(?:" + SELFTEST_STEM + r"\s*" + SELFTEST_ANS +
    r"|(?:本节)?(?:参考)?" + SELFTEST_ANS + r")" + SELFTEST_TAIL)
# 开放/动手检验豁免:题面区内显式声明不按书面答案核对(开放、口头、练手、本节不设),不报 MISSING
SELFTEST_OPEN_RE = re.compile(
    r"^\s*[-*]\s*(?:检验|自测)说明\s*[：:].*"
    r"(?:开放|口头|无标准答案|不设|跳过|练手|动手|压缩)")
STATUS_LINE_RE = re.compile(r"^-\s*状态\s*[:：]\s*(.*)$")

# ── 讲义排除名单(票 97)──
# materials/ 里住着两类东西:讲义(NN-<节名>.md,本脚本的被测对象)与**效果报告**
# (效果报告-<课程名>.md)。效果报告是结课时的评审证据,不是讲义——它没有概念单元、
# 没有五要素、没有答案框,按讲义扫必然零命中,于是旧实现打印"通过:无违规项"。
# 这是**假绿**:它把"这份文件根本不是讲义"伪装成"这份讲义写得没问题"。
# 五要素完整性归 verify_effect_report.py(W-EFFECT-*),本脚本不重复判、也不替它判。
#
# 名单按**形状**匹配,不写死单个文件名:
#   ① 文件名前缀(EXEMPT_NAME_PREFIXES)——"效果报告-<任意课程名>.md" 全部命中;
#   ② 路径段(EXEMPT_DIR_SEGMENTS)——"<数据根>/<slug>/materials/" 下的整段路径。
# 新增一类同类文件时只加一条前缀/一个路径段,不改判定逻辑(可扩展是硬要求)。
EXEMPT_NAME_PREFIXES = ("效果报告-", "效果报告_")
EXEMPT_DIR_SEGMENTS = ("materials",)


def exemption_reason(rel):
    """该相对路径是否在讲义校验范围之外;在则返回原因串,否则 None。

    rel 用 POSIX 分隔的相对路径(与输出里的 rel 同一坐标系)。
    """
    name = rel.rsplit("/", 1)[-1]
    for prefix in EXEMPT_NAME_PREFIXES:
        if name.startswith(prefix):
            return "效果报告(评审证据,不按讲义五要素校验)"
    parts = rel.split("/")[:-1]
    for seg in EXEMPT_DIR_SEGMENTS:
        if seg in parts:
            return "materials/ 下的非讲义文件"
    return None
# 记账状态行:「状态(日期…):」+ 判分词确认;头部「- 状态:定稿(…)」是「状态:」在前,
# 不满足「状态(」紧邻结构,不会误命中
LEDGER_RE = re.compile(r"状态\s*[(（][^)）]*[)）]\s*[:：]")
LEDGER_WORD_RE = re.compile(r"通过|关闭|讲授中|已讲|封档")
# 列表项前缀:项目符号(- * +)或「1. / 1、/ 1)」;标记行须在行首,正文提及不算
_ITEM = r"(?:[-*+]\s+|\d+[.、)]\s*)"


def marker_re(num, word):
    """五要素标记行:行首(可带列表项与加粗),正文提及「见 ③ 答案」不算标记。"""
    return re.compile(r"^\s*" + _ITEM + r"?(?:\*\*)?\s*" + num + r"\s*" + word, re.M)


THIRD_RE = marker_re("③", "答案")              # 答案框标记行
FIFTH_RE = marker_re("⑤", "小结")              # 小结标记行(必检;只查存在,内容归人工自检)
# 标记行带内容:与框内答案并存、易不一致 → W(标记行应留空)
MARKER_CONTENT_RE = re.compile(
    r"^\s*" + _ITEM + r"?(?:\*\*)?\s*③\s*答案\s*"
    r"(?:[（(][^)）]*[)）])?\s*[：:]\s*(.*)$")
# 旧编号写法(①目标/⑤标准答案/⑤卷面)不特判——按普通缺项与框体例错误照报
EXT_HEAD_RE = re.compile(r"^##\s*扩展")
THIRD_EXEMPT_RE = re.compile(
    r"^\s*" + _ITEM + r"?(?:\*\*)?\s*③\s*不适用|纯概念[·・]?\s*无\s*③", re.M)
# 豁免误用检测:只认引用块内的交付标识起笔(答案框体例),
# 不匹配普通行首的问答式表述(如「答:这个术语指……」),避免误伤纯概念正文
SOLVED_LEAD_RE = re.compile(r"(?m)^\s*>\s*(?:" + LEAD_WORDS + r")\s*[：:]", re.I)
REQ_RES = (
    (marker_re("①", "题目"), "① 题目"),
    (marker_re("②", "解析"), "② 解析"),
    (marker_re("③", "答案"), "③ 答案"),
    (marker_re("④", "易错"), "④ 易错"),
    (marker_re("⑤", "小结"), "⑤ 小结"),
)
# ②③同属「完整示例」,纯概念豁免时一并跳过;①题目、④易错、⑤小结仍须具备
EXAMPLE_ITEMS = ("② 解析", "③ 答案")

# ── ② 与 ③ 的整段复述(W-PARSE-ECHO;票 141)──
#
# 判据:同一概念单元内,② 解析行正文与 ③ 答案框内任一段落,存在**连续 ≥PARSE_ECHO_MIN
# 个非空白字符完全相同**的子串 → 告警。
#
# 红线(实现时不得放宽,也不得包装成更强的判定):
#   ① **召回率低是设计使然**,不是缺陷。本判据只拦「照抄式复述」;「换词重述」
#      (同一推导换一套措辞)机器抓不到,属人工判断,**绝不伪装成机器判定**。
#      通过 W-PARSE-ECHO **不等于合规**,仍须人工过 handout-unit.md 出厂自检第 11 项。
#   ② PARSE_ECHO_MIN=12 是**工程约定(E5)**,无文献依据;注释与文档里不得引研究为据。
#      12 的来源只有两条:小于 12 时中文常见短语(「机会成本等于」「开口向上时」)
#      易误杀;大于 12 时官方范例那种逐句照抄照样抓得到(其照抄远超 12 字)。
#   ③ W 级**不阻断**:命中不改变退出码(exit 仍只由 E 级决定)。
#
# 不参与比对的载体(compute_visible 已等长抹白,再按空白折叠掉):
#   代码围栏、行内 code span、$…$ / $$…$$ 公式——公式内的「相同」不是复述证据。
# ③ 段落首行的交付标识(`解：`/`答：`/`代码：` 等)先剥掉:否则所有答案框都会因
# 「解:」两字多出公共前缀(虽不足 12,但口径上不该计入)。
#
# 结论句豁免(**窄口径,只认一种形态**):② 与 ③ 都允许「结论句各出现一次」,而机器
# 无法判断一句话是不是结论。故只豁免唯一可机械确认的形态——公共片段**同时收在
# ② 末尾与 ③ 该段末尾,且两侧都还有别的内容**。整段照抄仍报(两侧都没有前缀时
# 不豁免),只有「②…收尾」与「③…收尾」的同一句被放过。
PARSE_ECHO_MIN = 12
PARSE_RE = marker_re("②", "解析")       # ② 标记行(与五要素共用同一套行首规则)
# ② 行的正文起点:行首列表符 + 可加粗 + `② 解析` + 可选括注 + 冒号之后
PARSE_BODY_RE = re.compile(
    r"^\s*" + _ITEM + r"?(?:\*\*)?\s*②\s*解析\s*"
    r"(?:[（(][^)）]*[)）])?\s*[：:]\s*")
_ECHO_WS_RE = re.compile(r"\s+")
_ECHO_EMPH_RE = re.compile(r"[*_]")
# 片段两端的标点不算「相同字符」:提取出的公共片段常常多带一个收尾句号或起头逗号
# (「,所以……」),拿它去判「是否落在段末」会假阴性/假阳性各一半。剥掉再判。
_ECHO_PUNCT = "，,。.；;、：:！!？?…—~～()（）「」『』\"\'"


def echo_text(s):
    """比对用的归一化正文:去强调符、去全部空白(公式与 code 已被抹成空格,随之消失)。"""
    return _ECHO_EMPH_RE.sub("", _ECHO_WS_RE.sub("", s))


def echo_at_end(text, end):
    """片段之后是否只剩标点(即该片段收在段末)。"""
    return all(ch in _ECHO_PUNCT for ch in text[end:])


def echo_has_prefix(text, start):
    """片段之前是否还有非标点内容(有才谈得上「后面那句是结论」)。"""
    return any(ch not in _ECHO_PUNCT for ch in text[:start])


def echo_trim_pair(two, three, ai, bi, n):
    """片段两端的标点**两侧同步**剥掉,返回 (ai, bi, n)。

    必须同步剥:两侧看到的是同一段字符,若只在一边剥,偏移就对不上了。
    剥完可能不足 PARSE_ECHO_MIN——那说明「相同的部分」其实是标点,不算复述。
    """
    lead = 0
    while lead < n and two[ai + lead] in _ECHO_PUNCT and three[bi + lead] in _ECHO_PUNCT:
        lead += 1
    tail = 0
    while (tail < n - lead and two[ai + n - 1 - tail] in _ECHO_PUNCT
           and three[bi + n - 1 - tail] in _ECHO_PUNCT):
        tail += 1
    return ai + lead, bi + lead, n - lead - tail


def echo_overlap(two, three, k=PARSE_ECHO_MIN):
    """在 two / three 里找一处「连续 ≥k 个字符完全相同」的片段。

    返回 (长度, 片段, two 起点, three 起点);无公共片段则 None。

    为什么先做 k-gram 预筛:任何长度 ≥k 的公共子串**必然包含**一个长度恰为 k 的
    公共子串(取它自己的前 k 个字符),所以「两侧 k 字窗口有交集」与「存在 ≥k 字
    公共片段」等价——预筛不会漏判,却把 DP 的 O(n·m) 降成 O(n)。
    命中后向左右各扩一次取极大,只为把「连续 N 字」报准;N 是**实测到的那一处**的
    真实长度,不是全文档最长公共子串(后者要 DP,对判据没有增益)。
    """
    if len(two) < k or len(three) < k:
        return None
    first = {}
    for j in range(len(three) - k + 1):
        first.setdefault(three[j:j + k], j)
    for i in range(len(two) - k + 1):
        j = first.get(two[i:i + k])
        if j is None:
            continue
        a, b = i, j
        while a > 0 and b > 0 and two[a - 1] == three[b - 1]:
            a -= 1
            b -= 1
        x, y = i + k, j + k
        while x < len(two) and y < len(three) and two[x] == three[y]:
            x += 1
            y += 1
        return (x - a, two[a:x], a, b)
    return None
TIER_WORDS = ("最小必需", "选学", "后期必用", "参照")
# 概念单元正文必须用【…】标签承载分层;规划区行按纯文本宽容解析(表格列/列表行)
TIER_TAG_RE = re.compile(r"【[^】]*(?:最小必需|选学|后期必用|参照)[^】]*】")
PLAN_ROW_RE = re.compile(r"^\s*(\d+)\s*\.\s")
PLAN_TABLE_RE = re.compile(r"^\|\s*概念\s*(\d+)\s*\|")
# 头部整段规则块:体例/排版/约定/格式 + 括号(全半角);指针行(体例约定()另行放行
POINTER_BLOCK_RE = re.compile(r"(?:体例|排版|约定|格式)\s*[（(]")
POINTER_OK_RE = re.compile(r"体例约定\s*[（(]")
# 节首导读三行(定稿必备);草稿不查
BRIEF_WORDS = ("本节目标", "前置", "预计")
# 自测题面区(有题无答案区 → W);「…答案」由 SELFTEST_HEAD_RE 单独识别
SELFTEST_STEM_RE = re.compile(r"^##\s*" + SELFTEST_STEM + SELFTEST_TAIL)
# 标题正文归类(自测/检验),用于判断答案区是否与题面区同族——「本节自测答案」
# 要能覆盖「## 自测题」,所以按族比而不是按字面前缀比
SELFTEST_KEY_RES = (("自测", re.compile(r"^(?:本节)?自测题?")),
                    ("检验", re.compile(r"^(?:本节)?检验(?:问题|题)?")))


def is_selftest_q(line):
    """题面区标题 = 是自测/检验标题,且不是对应的答案区。"""
    return bool(SELFTEST_STEM_RE.match(line)) and not SELFTEST_HEAD_RE.match(line)


def selftest_key(body):
    """标题正文归类:自测 / 检验 / None(通用答案区或非自测标题)。"""
    for key, rx in SELFTEST_KEY_RES:
        if rx.match(body):
            return key
    return None


def answer_covers(q_line, a_line):
    """该答案区是否覆盖这个题面区:同族答案区,或通用答案区(## 答案 / ## 参考答案)。

    同族只覆盖同类题面区(「检验问题答案」不给「自测」兜底);通用答案区出现在
    题面区之后即视为覆盖——文末一个「## 参考答案」统管前面多个题面区是合法布局。
    """
    q_key = selftest_key(q_line.strip().lstrip("#").strip())
    a_key = selftest_key(a_line.strip().lstrip("#").strip())
    return a_key is None or a_key == q_key
# 图引用:框内「图:assets/x.svg(示意)」与 Markdown 图片语法;外部地址不查
IMG_LABEL_RE = re.compile(r"图\s*[：:]\s*([^\s（()）]+)")
IMG_MD_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
# 一整段图片语法(含 path 或引用式)的字符区间:落在区间内的「图:」是 alt,不是路径(票 67)
IMG_SPAN_RE = re.compile(r"!\[[^\]]*\](?:\([^)]*\)|\[[^\]]*\])?")
BOX_ANNOT_RE = re.compile(r"^\s*>\s*[（(]?\s*(?:注意?|验证|说明|批注)\s*[:：]")
# 占位答案:结构上像答案、实际不可复现;限 20 字内,避免误伤含「略」的正常表述
PLACEHOLDER_RE = re.compile(
    r"^(?:[（(]\s*略\s*[)）]|略[。.]?$|从略|见(?:教材|课本|原书|讲义|本节答案|上文答案)"
    r"|同上[。.]?$|自行(?:体会|补充|推导|查看|思考)|此处省略|答案见)")
ANSWER_PUNCT_RE = re.compile(r"[\s。．.，,；;：:、…—\-（）()【】\[\]\"'“”!！?？]+")


def has_code_block(lines, start, end):
    """答案区内是否有非空的围栏代码块(编程类自测以代码作答,不得判空)。"""
    in_fence = False
    for i in range(start, end):
        s = lines[i].strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence and s:
            return True
    return False
# 给分点量表:框外单独一行,「①…（2分）；②…（3分）；合计 5 分（训练量表,非官方细则）」
RUBRIC_RE = re.compile(r"给分点量表")
SCORE_RE = re.compile(r"[（(]\s*(\d+(?:\.\d+)?)\s*分\s*[)）]")
TOTAL_RE = re.compile(r"合计\s*(\d+(?:\.\d+)?)\s*分")
RUBRIC_SOURCE_RE = re.compile(r"训练量表|官方")


def image_refs(vis_line):
    """取一行里的全部图引用路径:Markdown 图片的路径 + 正文「图:路径」写法。

    alt 是给读者的显示文字、路径是资源目标,两种语法的作用域不重叠:「图:」的
    命中位置一旦落在图片语法区间内,它就是 alt,不是路径,丢弃(票 67)。按位置
    判定而非抹白重扫,残缺形态(无 path、引用式)同样归入图片语法区间,不会被
    当成正文写法而漏掉,也不会在其内部误报。path 一侧仍由 IMG_MD_RE 独立取出。
    """
    spans = [m.span() for m in IMG_SPAN_RE.finditer(vis_line)]
    refs = [m.group(1) for m in IMG_MD_RE.finditer(vis_line)]
    for m in IMG_LABEL_RE.finditer(vis_line):
        if any(start <= m.start() < end for start, end in spans):
            continue
        refs.append(m.group(1))
    return refs


def _run_len(line, i):
    """从 i 起同字符连续长度。"""
    j = i
    while j < len(line) and line[j] == line[i]:
        j += 1
    return j - i


def _escaped(line, i):
    """line[i] 是否被奇数个反斜杠转义(CommonMark 反斜杠转义只认奇数前缀)。

    连续反斜杠必须整段数:两个反斜杠不构成转义(第一个转义第二个),三个才转义。
    只数紧邻一两个会算错,「反斜杠+反斜杠+反引号」就是反例。
    """
    k, j = 0, i - 1
    while j >= 0 and line[j] == "\\":
        k += 1
        j -= 1
    return k % 2 == 1


def _tick_span_end(line, i, run):
    """找闭合反引号 run 的起址,找不到返回 -1。

    CommonMark 只认**等长** run 闭合,且 code span 内部反斜杠不生效:
    这里既不认转义,也不接受长度不同的 run 当闭合——双反引号 span 里
    出现的单反引号必须跳过继续找。
    """
    j, n = i + run, len(line)
    while j < n:
        if line[j] == "`":
            r = _run_len(line, j)
            if r == run:
                return j
            j += r
        else:
            j += 1
    return -1


def _dollar_close(line, i):
    """从 i+1 找可作为行内公式闭合的 `$`,返回 (闭合起址, 是否见过候选)。

    GitHub 行内公式(实测)三条硬约束,缺一条就不成公式:
      - 闭合 `$` 前一个字符不能是空白(`$x $` 是字面);
      - 闭合 `$` 后一个字符不能是数字(`$x$5` 是字面);
      - `$$` 归块级,不作行内闭合。

    第二个返回值区分两种「没找到」,breaks_inline 靠它判 E-BOX-WRAP:
      - 见过候选但被规则否掉 → 该 `$` 是**确定的字面**("$5-$9"),不算拆断;
      - 连候选都没见过 → 形如 "$x=" 的**悬空定界符**,可能是公式被换行截断。
    """
    j, n = i + 1, len(line)
    saw_candidate = False
    while j < n:
        if line[j] == "$":
            if j + 1 < n and line[j + 1] == "$":
                j += 2
                continue
            saw_candidate = True
            if line[j - 1].isspace():
                j += 1
                continue
            if j + 1 < n and line[j + 1].isdigit():
                j += 1
                continue
            return j, saw_candidate
        j += 1
    return -1, saw_candidate


def scan_inline(line):
    """把一行切成 [(kind, start, end)],kind ∈ {text, code, math};另报未闭合的 `$$`。

    返回 (segs, block_open, unclosed)。block_open ≥ 0 表示该行有一个找不到
    同行闭合的 `$$`(跨行块起点),调用方据此让整行退出正文;unclosed 只记
    **反引号 code span** 的「开了没闭合」起址,供 breaks_inline 判跨行拆断
    (E-BOX-WRAP)。行内 `$` 未找到闭合符时按字面保留;只有整行除 `$$` 外恰好
    剩一个无处配对的 `$`(形如被换行截断的 "$x=")才计入 unclosed,
    "$5-$9" 这类成对出现的字面美元符号因此不会被误判成拆断。

    **单一真源**:compute_visible 与 breaks_inline 都走这里,两处不得再各写一套
    定界符规则——票 69 的缺陷正源于配对逻辑只有一份且是错的。

    规则按 CommonMark 0.31.2 §Code spans / §Backslash escapes 与 GitHub GFM 实测:
      - 起始定界符必须未被转义(奇数反斜杠前缀);正文的转义反引号与
        转义美元符号都是字面,不成 span / 公式;
      - code span 闭合侧不认转义,只认等长 run(span 内转义不生效);
      - 行内 `$` 的开闭侧另受空白与数字约束,见 _dollar_close;
      - 任一侧找不到配对,该定界符按字面文本保留(不吞正文)。
    """
    segs = []
    i, n = 0, len(line)
    text_start = 0
    block_open = -1
    unclosed = []
    pending_dollar = []
    while i < n:
        ch = line[i]
        if ch == "`":
            run = _run_len(line, i)
            if _escaped(line, i):
                i += run            # 正文里被转义的反引号是字面,不成 span
                continue
            close = _tick_span_end(line, i, run)
            if close < 0:
                unclosed.append(i)  # 开了没闭合:跨行拆断的判据(breaks_inline)
                i += run            # 字面,整行余下照常是正文
                continue
            if text_start < i:
                segs.append(("text", text_start, i))
            segs.append(("code", i, close + run))
            i = text_start = close + run
            continue
        if ch == "$":
            if _escaped(line, i):
                i += 1              # 转义美元符号是字面,不开公式
                continue
            if i + 1 < n and line[i + 1] == "$":
                close = line.find("$$", i + 2)
                if close < 0:
                    block_open = i  # 跨行块起点,由 compute_visible 整行退出正文
                    break
                if text_start < i:
                    segs.append(("text", text_start, i))
                segs.append(("math", i, close + 2))
                i = text_start = close + 2
                continue
            if i + 1 >= n or line[i + 1].isspace():
                # 开侧规则直接否掉 → 这是**确定的字面**("$ 5"、". $"),
                # 不是悬空定界符,不记 unclosed。
                i += 1
                continue
            close, saw_candidate = _dollar_close(line, i)
            if close < 0:
                # 先按字面保留;是否算「悬空定界符」在行末统一裁定(见函数尾)。
                pending_dollar.append(i)
                i += 1              # 不吞该行余下正文
                continue
            if text_start < i:
                segs.append(("text", text_start, i))
            segs.append(("math", i, close + 1))
            i = text_start = close + 1
            continue
        i += 1
    if block_open < 0 and text_start < n:
        segs.append(("text", text_start, n))
    # 行末裁定 `$` 是否「悬空」。判据:全行除 `$$` 外恰好只剩一个无处配对的 `$`。
    # "$5-$9"、"$35/年 与 $50/年"、"$x $" 这类成对出现的字面美元符号剩下 0 个或
    # 成对残留,都不算拆断;形如 "$x="(换行把 `$…$` 截断)只剩 1 个,才算。
    if len(pending_dollar) % 2 == 1:
        unclosed.append(pending_dollar[0])
    return segs, block_open, unclosed


def compute_visible(lines):
    """逐行产出「可见正文」:剥代码围栏、行内 code span、$…$ 与 $$…$$ 公式。

    返回 (vis_lines, fence_flags)。围栏内 vis 为空串;跨行 $$ 块起点整行退出正文,
    直到含闭合 $$ 的行。公式/代码内的 denylist 字符(如字面反斜杠命令、
    code span 中引述的旧写法示例)因此天然豁免。

    抹白区间一律替换成等长空格:除**代码围栏内**的 vis 固定为空串外,每一行 vis
    都与原文逐字符等长(含跨行 $$ 块的起点行与续行)——下游 check_caption 用
    `ln[m.end():]` 按位置取尾巴,长度一变就错位(票 68 的假闸口就在这条链上)。
    围栏行不参与位置取尾(靠 fence 标记短路),故保留空串。
    定界符规则见 scan_inline。
    """
    vis, fence = [], []
    in_fence = False
    in_math_block = False
    for ln in lines:
        if in_fence:
            vis.append("")
            fence.append(True)
            if ln.lstrip().startswith("```"):
                in_fence = False
            continue
        if ln.lstrip().startswith("```"):
            vis.append("")
            fence.append(True)
            in_fence = True
            continue
        fence.append(False)
        if in_math_block:
            # 续行同样保持等长:与起点行一致,下游按位置取尾巴才不错位。
            vis.append(" " * len(ln))
            if "$$" in ln:
                in_math_block = False
            continue
        segs, block_open, _unclosed = scan_inline(ln)
        if block_open >= 0:         # 跨行 $$ 块起点:整行退出正文(原行为)
            # 但仍须与原文等长:下游按位置取尾巴,空串会错位。
            vis.append(" " * len(ln))
            in_math_block = True
            continue
        out = list(ln)
        for kind, start, end in segs:
            if kind == "text":
                continue
            for k in range(start, end):
                out[k] = " "
        vis.append("".join(out))
    return vis, fence


# ═══════════════════ 轮次切分与 RBL / VBL 度量(票 137) ═══════════════════
#
# 这两个度量是 J2(答案起始偏移 ÷ 轮次正文净字数)与 J4(轮型篇幅基线)的唯一分母/被除数。
# 它们本身**不是判据**,不产生任何错误码:本模块只回答「这一轮有多长」「答案前有多少字」,
# 判不判由调用方(票 9 的 --scene 轮型门控)决定。
#
# ── RBL(轮次正文净字数,Round Body Length)──
# 逐行丢弃空行与标题行,其余行 strip() 后累加;引用块 / 表格 / 列表 / 公式 / 代码
# **一律照常计入**。
#
# 为什么引用块必须计入:批改轮的答案框本身就是 `>` 引用块。剥掉引用块等于把答案
# 从分母里删掉,J2 的分母会缩成判词那几十个字,比例反而虚高到接近 100%
# (规格 §三已用构造反例证伪 VBL 作分母:同一形态 RBL 分母 10.59% vs VBL 分母 100.00%)。
# 所以 RBL 的定义不是「正文」二字的直觉,是「这一轮学员实际要读的全部字数」。
#
# ── VBL(可见正文净字数,Visible Body Length)──
# 复用上面已有的 compute_visible()(剥代码围栏 / 行内 code / $…$),再与
# 「标题 / 引用 / 表格 / 列表项 / 附录行」豁免组合,**不新造度量**。
#
# 两者的差异**不止「引用块计不计」这一条**(实测同一段 RBL 77 / VBL 6):
#   引用块、表格、列表项由 VBL 整行豁免;代码围栏与 $$ 块由 compute_visible 抹空。
# 所以「RBL 计引用块、VBL 不计」只概括了引用块那一条,不能当作完整差异去反推字数。
# 同一段文本上 RBL ≥ VBL 恒成立,
# 差额就是「学员要读但不算正文」的那部分(答案框、表格、清单)。
#
# ── 已知边界(照实写,不粉饰)──
# compute_visible 的抹白区间是**等长空格**(下游按位置取尾巴,长度一变就错位,见其
# docstring)。所以对 vis 行取 len() 时,行内 code 与 $…$ 公式**仍然被计数**——
# 「剥除」在这一层只保证它们不参与字符集检查,不保证它们不参与计数。这与既有
# W-READER-LONGLINE 的口径完全一致(那里也是 len(vis) 判 200 字),故不在此处另造一套。

TURN_HEAD_RE = re.compile(r"^##\s*轮次\s*\d+")
TURN_STOP_RE = re.compile(r"^(?:##\s*轮次\s*\d+|##\s*附录)")
HEADING_LINE_RE = re.compile(r"^#{1,6}\s")
# 豁免集**逐字照规格 §三**:「标题 / 引用 / 表格 / 列表项 / 附录」。
# 不多加一项:图片、分隔线之类若也被豁免,就是自己发明口径,而规格已声明「不新造度量」。
# 标题与空行在循环里用 HEADING_LINE_RE 与 strip() 先挡掉,故这里只列后三类行首形态。
VBL_EXEMPT_RE = (
    re.compile(r"^\s*>"),                        # 引用块(答案框)
    re.compile(r"^\s*\|"),                      # 表格
    re.compile(r"^\s*(?:[-*+]|\d+[.、)])\s"),   # 列表项
)


def split_turns(lines):
    """按 `## 轮次 N` 切出每轮范围;无轮次结构时返回 None(不适用)。

    边界:轮次范围 = `## 轮次 N` 的**下一行** → 下一个 `## 轮次…` / `## 附录` / EOF。
    标题行本身不属于任何一轮的正文——它记的是轮型与标题,不是学员要读的内容
    (规格 §Further Notes 的复算:220 与 236 差 16 字,差的正是轮次标题行)。

    返回 [{"num": N, "title": 标题原文, "start": 标题行下标, "end": 结束行下标(不含)}, …]
    """
    heads = [i for i, ln in enumerate(lines) if TURN_HEAD_RE.match(ln)]
    if not heads:
        return None
    out = []
    for i in heads:
        m = re.search(r"轮次\s*(\d+)", lines[i])
        end = len(lines)
        for j in range(i + 1, len(lines)):
            if TURN_STOP_RE.match(lines[j]):
                end = j
                break
        out.append({"num": int(m.group(1)) if m else None,
                    "title": lines[i], "start": i, "end": end})
    return out


def rbl(lines, start, end):
    """RBL:轮次正文净字数。空行与标题行不计,其余行 strip() 后累加。

    start / end 是 split_turns 给出的 **[start, end) 行区间**,起点是 `## 轮次 N` 那一行,
    即函数自己跳过标题行。
    """
    total = 0
    for i in range(start + 1, end):
        ln = lines[i]
        if not ln.strip() or HEADING_LINE_RE.match(ln):
            continue
        total += len(ln.strip())
    return total


def vbl(lines, start, end):
    """VBL:可见正文净字数。复用 compute_visible(),叠加行级豁免(引用/表格/列表/图片)。

    豁免的是**整行**,不是行内片段:答案框、表格、清单属于「版面」而非「正文」。
    """
    vis, _fence = compute_visible(lines)
    total = 0
    for i in range(start + 1, end):
        ln = lines[i]
        if not ln.strip() or HEADING_LINE_RE.match(ln):
            continue
        if any(p.match(ln) for p in VBL_EXEMPT_RE):
            continue
        total += len(vis[i].strip())
    return total


def answer_offset(lines, start, end):
    """J2 的被除数:轮次内、答案框交付标识(`> 解：` 等)**之前**的净字数。

    锚点取答案框内的交付标识(复用 SOLVED_LEAD_RE,不新造词表),**不取** `③ 答案：`
    ——后者量的是「离讲义框架多远」,不是「离答案多远」(规格 §三)。
    锚点所在行不计(它是答案的开始,不是到达答案前要读的字)。
    口径与 rbl() 完全同源:丢空行与标题行,其余行 strip() 后累加,引用块照常计入。

    返回 None 表示这一轮没有答案框交付标识(如出题轮)——调用方据此报「不适用」。
    """
    for i in range(start + 1, end):
        if SOLVED_LEAD_RE.search(lines[i]):
            return rbl(lines, start, i)
    return None


def turn_metrics(lines):
    """切轮并给出每轮的 RBL / VBL;无轮次结构时返回 None(调用方据此报「不适用」)。

    返回 [{"num","title","start","end","rbl","vbl"}, …]
    """
    turns = split_turns(lines)
    if turns is None:
        return None
    return [dict(t, rbl=rbl(lines, t["start"], t["end"]),
                 vbl=vbl(lines, t["start"], t["end"])) for t in turns]


# ═══════════ 场景声明与 J2 位置判据(票 143:--scene 轮型门控) ═══════════
#
# ── 为什么 --scene 不声明就什么都不变 ──
# 场景是**输入**(这一轮到底是批改还是讲授),不是能从正文里稳定推断出来的量。谁提供它:
# 调用方。脚本能做的只有一件事——把机器判不了的东西留给显式声明,并且**不猜**。
# 「猜」的代价不是多一次误报,是把一处判据变成一处假绿:猜成 grading 时讲义被套上
# 批改轮的 1/4 线,J2 说合格,而那份材料根本没有人要读答案。
# 所以默认值是 None,除 --scene 显式给出外,下面两类判据一条都不启用。
SCENE_LECTURE = "lecture"      # 讲授轮
SCENE_GRADING = "grading"      # 批改轮(含备考型)
SCENE_HANDOUT = "handout"      # 讲义
SCENE_CHOICES = (SCENE_LECTURE, SCENE_GRADING, SCENE_HANDOUT)
# 非备考场景:平时练习/讲授/讲义不该出现逐点打分(规格 US4「练习不被打分打断」)。
SCENE_NON_EXAM = (SCENE_LECTURE, SCENE_HANDOUT)

# ── J2:答案起始偏移 ÷ RBL ≤ 1/4 ──
#
# 定义只有一处正本(references/assessment.md「J2 口径」),这里**只实现,不重定义**:
#   被除数 = answer_offset():轮次内答案框交付标识(> 解：)之前的净字数,锚点行不计;
#   分母   = RBL:轮次正文净字数,引用块/表格/列表/公式/代码一律计入;
#   豁免   = 该轮命中 THIRD_EXEMPT_RE(纯概念/参照级本就不给答案框)记「不适用」。
#
# 红线(实现时不得放宽,也不得包装成闸口):
#   ① **J2 是判据,不是闸口。** 它没有错误码,不进 findings,不改变退出码——只打印
#      [J2] 行。规格把它列在「判据(不阻断)」一栏;把它升成 E 级等于给「答案放得
#      靠后」判死,而本仓没有任何证据支持这条处置强度。想让它挡人,先说清挡的是谁。
#   ② **不新增 E 级码**:任何「给 J2 配一个 E-…」的改动都会把 ① 直接推翻。
#   ③ 两处「不适用」不是「通过」,措辞里必须出现「不适用」二字,不得省略成 0%。
#      本仓吃过的假绿就是这一类:量不到写成量到 0,再写成达标。
#   ④ J2_MAX_RATIO=0.25 与 RBL_MIN_FOR_J2=160 都是**规格给的**(assessment.md
#      「阈值」/「分母下限守卫」),不是本脚本自定的工程约定——改这两个数等于改规格。
J2_MAX_RATIO = 0.25
RBL_MIN_FOR_J2 = 160


# ── J4:VBL 超轮型基线(规格 §二 列为「告警」,§三 只按轮型设阈值) ──
#
# 定义只有一处正本(规格 §三「J4(篇幅)」),这里**只实现,不重定义**:
#   J4 = VBL 可见正文净字数 |> 按轮型取基线 |> 超基线只打印 [J4] 行。
#   · 度量直接复用 vbl():它就是 compute_visible() 叠加「标题/引用/表格/列表项/附录」
#     整行豁免的产物,**不新造度量**(规格原话「不新造度量」)。本函数只负责
#     「取基线 + 比一比 + 说人话」,一行度量代码都不另写。
#   · 基线**只按轮型**,不设全局线(规格「阈值只按轮型、不设全局线」)。
#   · 与 J2 同口径:不声明 --scene 不跑;跑起来也只打印,不产生错误码、不改退出码。
#
# 基线数值来源(**实测,不编**):2026-12-03 在本仓对三份已落盘回放各跑一次
#   python -B scripts/verify_explanation.py outputs/probe-<x>/transcript.md --metrics
# 得 VBL:A 讲授轮 2455 / B 批改轮 502(轮次 1 计 88,VBL 与其 RBL 同值)/
# C 讲义 1279。这三个数与 docs/research/j2-j4-unique-definition-spec-v1.md §2.3
# 记录的 2455 / 590 / 1279 中 A、C 一致;B 的差异是口径差(规格 §2.3 的 590 是
# 全篇「去标题去引用去列表」,本仓 vbl() 是**逐轮**区间度量,轮次 2 实得 502),
# 本实现按 vbl() 的实得值取基线,不复刻 §2.3 那张表。
#
# 样本量 1/轮型,**定不出有意义的阈值线**(规格 §2.6 原话)。所以基线只做一件事:
# 把「这一轮的正文比该轮型的实测样本还长」这一事实说出来。乘 1.5 是为了让它别
# 把正常浮动报成告警——1.0 倍基线等于「比样本长一个字就报警」,那是噪声不是判据。
# 这条乘数是工程取值(E5,无文献依据),改它等于改本判据的灵敏度,须同批改本注释与
# selftest 用例。规格侧曾把告警线数值**主动留给实现者**(j2-j4-unique-definition-spec-v1
# §2.6:「本票给基线,不给告警线数值」);票 151 已把实取值 1.5 补登记进该规格 §2.6.1,
# 本常量与那里是同一口径,不再是无主的裸常量。
# 能力边界:基线只有 1 份样本/轮型,所以本线只说明「比那份样本长 1.5 倍」,
# 不说明「太长」——它只打印 [J4],不产错误码、不改退出码。
J4_BASELINE_VBL = {
    SCENE_LECTURE: 2455,   # A 讲授轮实测(outputs/probe-a-lecture)
    SCENE_GRADING: 502,    # B 批改轮实测(outputs/probe-b-grading 轮次 2)
    SCENE_HANDOUT: 1279,   # C 讲义实测(outputs/probe-c-handout)
}
J4_WARN_FACTOR = 1.5


def j4_notes(lines, rel, scene):
    """J4 篇幅告警的逐轮度量与结论(纯函数,不产生 findings、不影响退出码)。

    scene 取 SCENE_CHOICES 之一;基线按轮型取 J4_BASELINE_VBL,取不到该轮型的基线
    时返回空列表(不猜、不套用别的轮型)。度量复用 vbl(),不新造度量。

    返回 [{"rel","turn","scene","vbl","baseline","limit","verdict"}, …];
    verdict ∈ {"pass"(≤ 基线×倍数), "warn"(> 基线×倍数), "na"(无轮次结构)}。
    """
    baseline = J4_BASELINE_VBL.get(scene)
    if baseline is None:
        return []
    limit = baseline * J4_WARN_FACTOR
    turns = split_turns(lines)
    if turns is None:
        return [{"rel": rel, "turn": None, "scene": scene, "vbl": None,
                 "baseline": baseline, "limit": limit, "verdict": "na"}]
    out = []
    for t in turns:
        v = vbl(lines, t["start"], t["end"])
        out.append({"rel": rel, "turn": t["num"], "scene": scene, "vbl": v,
                    "baseline": baseline, "limit": limit,
                    "verdict": "pass" if v <= limit else "warn"})
    return out


def format_j4(note):
    """把一条 J4 结论拼成一行人读文本(只打印,不参与判定)。

    措辞与 J2 区分开:J4 是**告警**不是判据,所以超线的措辞是「超基线」而不是
    「超线」——J2 有规格给的硬线(1/4),J4 只有实测基线,两者的处置强度不同。
    """
    turn = note["turn"] if note["turn"] is not None else "?"
    head = "[J4] {} 轮次 {}".format(note["rel"], turn)
    if note["verdict"] == "na":
        return head + " 不适用(未发现 `## 轮次 N` 结构)"
    if note["verdict"] == "pass":
        tail = "未超基线"
    else:
        tail = "超基线(告警,不阻断)"
    return head + " VBL {} / 基线 {}×{:.1f}={:.0f}({} 轮型) → {}".format(
        note["vbl"], note["baseline"], J4_WARN_FACTOR, note["limit"],
        note["scene"], tail)


def j2_notes(lines, rel):
    """J2 位置判据的逐轮度量与结论(纯函数,不产生 findings、不影响退出码)。

    返回 [{"rel","turn","rbl","offset","ratio","verdict","reason"}, …];
    verdict ∈ {"pass"(≤1/4), "fail"(>1/4), "na"(不适用)}。无轮次结构时返回单条
    verdict="na"(未发现轮次结构)——**不是通过**。
    """
    out = []

    def na(turn, reason, rbl_v=None, off=None):
        out.append({"rel": rel, "turn": turn, "rbl": rbl_v, "offset": off,
                    "ratio": None, "verdict": "na", "reason": reason})

    turns = split_turns(lines)
    if turns is None:
        na(None, "未发现 `## 轮次 N` 结构")
        return out
    for t in turns:
        body = "\n".join(lines[t["start"] + 1:t["end"]])
        rbl_v = rbl(lines, t["start"], t["end"])
        if THIRD_EXEMPT_RE.search(body):
            na(t["num"], "该轮命中 ③ 不适用(纯概念/参照级不给答案框)", rbl_v)
            continue
        off = answer_offset(lines, t["start"], t["end"])
        if off is None:
            na(t["num"], "本轮无答案框交付标识(锚点未出现)", rbl_v)
            continue
        if rbl_v < RBL_MIN_FOR_J2:
            na(t["num"], "RBL %d < 下限 %d 字,比例无意义" % (rbl_v, RBL_MIN_FOR_J2),
               rbl_v, off)
            continue
        ratio = float(off) / float(rbl_v)
        out.append({"rel": rel, "turn": t["num"], "rbl": rbl_v, "offset": off,
                    "ratio": ratio,
                    "verdict": "pass" if ratio <= J2_MAX_RATIO else "fail",
                    "reason": ""})
    return out


def format_j2(note):
    """把一条 J2 结论拼成一行人读文本(只打印,不参与判定)。"""
    turn = note["turn"] if note["turn"] is not None else "?"
    head = "[J2] {} 轮次 {}".format(note["rel"], turn)
    if note["verdict"] == "na":
        detail = " 不适用({})".format(note["reason"])
    else:
        detail = " 答案起始偏移 {}/RBL {} = {:.2f}% (线 {:.0%}) → {}".format(
            note["offset"], note["rbl"], 100.0 * note["ratio"], J2_MAX_RATIO,
            "达标" if note["verdict"] == "pass" else "超线")
    return head + detail


def parse_doc(lines):
    """划分文档结构:头部/规划区边界、概念单元列表、自测/检验答案区范围(可多区)、定稿标识。"""
    n = len(lines)
    h2 = [i for i, ln in enumerate(lines) if H2_RE.match(ln)]
    header_end = h2[0] if h2 else n
    units = []
    for pos, i in enumerate(h2):
        m = CONCEPT_RE.match(lines[i])
        if m:
            end = h2[pos + 1] if pos + 1 < len(h2) else n
            units.append({"num": int(m.group(1)), "start": i, "end": end})
    plan_end = units[0]["start"] if units else n
    # 答案区可有多个(如自测、检验各一区):逐区收集,逐区查占位/空区
    selftest_rngs = []
    for st in [i for i, ln in enumerate(lines) if SELFTEST_HEAD_RE.match(ln)]:
        after = [i for i in h2 if i > st]
        selftest_rngs.append((st, after[0] if after else n))
    # 定稿判定只认头部第一条状态行的基值(冒号后、左括号前),括注里的
    # 「闸口通过后转定稿」等字样不得影响判定
    is_final = False
    for ln in lines[:header_end]:
        m = STATUS_LINE_RE.match(ln)
        if m:
            base = re.split(r"[（(]", m.group(1))[0].replace("*", "").strip()
            is_final = "定稿" in base
            break
    return {"header_end": header_end, "plan_end": plan_end, "units": units,
            "selftest": selftest_rngs, "is_final": is_final}


def box_body(line):
    """取引用行去 `>` 后的正文(保留行内可见文本)。"""
    s = line.strip()
    return s[1:].strip() if s.startswith(">") else s


# 题号前缀:多题单元在框内以「（1）/1.」起笔属正常卷面,不算「缺交付起笔」
QNUM_RE = re.compile(r"^\s*(?:[（(]\s*\d+\s*[)）]|\d+\s*[.、)])\s*")


def lead_text(vis_line):
    """取段落首行的起笔文本:剥引用标记、题号与强调符,便于匹配交付标识。"""
    t = re.sub(r"^\s*>+\s?", "", vis_line).strip()
    return QNUM_RE.sub("", re.sub(r"[*_]", "", t)).strip()


def answer_body(line):
    """交付标识段的答案正文(保留公式与代码字面,去引用符、题号与强调符)。"""
    return LEAD_RE.sub("", QNUM_RE.sub("", re.sub(r"[*_`]", "", box_body(line))), count=1).strip()


def split_paragraphs(lines, rows):
    """按「只含 > 的空行」切分答案框段落,围栏代码块整块算一段。

    返回 [{"rows": [行号,...], "code": bool}, ...](保持行序)。code=True 的段是
    框内 ``` 围栏块,块内多行不按「段内断行」判,块内也不查体例四类。
    """
    paras, cur = [], []

    def flush(code=False):
        if cur:
            paras.append({"rows": list(cur), "code": code})
            del cur[:]

    in_code = False
    for r in sorted(rows):
        body = box_body(lines[r])
        is_fence = body.startswith("```")
        if in_code:
            cur.append(r)
            if is_fence:            # 闭合围栏:整块收尾
                in_code = False
                flush(code=True)
            continue
        if is_fence:
            flush()                 # 围栏另起一段
            cur.append(r)
            in_code = True
            continue
        if body:
            cur.append(r)
        else:
            flush()
    flush(code=in_code)             # 未闭合围栏按代码段收尾,渲染仍是一块
    return paras


def breaks_inline(lines, rows):
    """段内多行是否拆断了行内 `$…$` 公式或 code span(定界符跨行未闭合)。

    判据是 scan_inline 报出的**开了没闭合**的定界符:成对的已切出去,
    转义与落单的按字面保留(不算未闭合),剩下的未闭合起点才是被换行
    截断的公式/代码——渲染会直接损坏,这是判 E 的唯一情形。

    **不得退回「整行数定界符奇偶」**:转义反引号与落单反引号都是字面
    (票 69),数奇偶会把合法行判成拆断,那是同一个缺陷的第二个入口。
    """
    for r in rows:
        _segs, _block, unclosed = scan_inline(box_body(lines[r]))
        if unclosed:
            return True
    return False


def collect_boxes(lines, units):
    """定位每个③标记行对应的答案框。返回 [{marker_line, rows, exists, paras}]。"""
    boxes = []
    for u in units:
        for i in range(u["start"], u["end"]):
            if not THIRD_RE.search(lines[i]):
                continue
            rows = set()
            j = i + 1
            while j < u["end"] and not lines[j].strip():   # 跳过标记行与框之间的空行
                j += 1
            started = False
            while j < u["end"]:
                s = lines[j].strip()
                if s.startswith(">"):
                    rows.add(j)
                    started = True
                    j += 1
                elif not s and started:
                    # 松散引用:空行后仍是 > 行则延续,否则框结束
                    k = j + 1
                    while k < u["end"] and not lines[k].strip():
                        k += 1
                    if k < u["end"] and lines[k].strip().startswith(">"):
                        j = k
                        continue
                    break
                else:
                    break
            boxes.append({"marker_line": i, "rows": rows, "exists": started,
                          "paras": split_paragraphs(lines, rows) if started else []})
    return boxes


def check_text(text, rel, base_dir=None, reader=False, skips=None,
               scene=None, j2=None, j4=None):
    """校验单份讲义文本,返回 findings 列表(已按 文件→行号→规则码 排序)。

    base_dir 给定时才做图引用死链检查(相对路径按讲义所在目录解析);
    selftest 等内存校验不传,避免把宿主目录当成讲义目录。

    reader=True 且 skips 给定时,把「没能执行的读者版规则码」追加进 skips——
    跳过必须可判定,不得与通过混为一谈(票 66)。

    scene(票 143)是**场景声明**,取 SCENE_CHOICES 之一或 None。None = 未声明 =
    不启用任何随场景而变的判据(默认口径,行为与引入本参数前一致):
      · `grading` → 逐轮算 J2,结论追加进 j2 参数(列表)后由调用方打印。
        J2 只打印不进 findings——它不是闸口,不给错误码、不改退出码。
      · 三个轮型**都**逐轮算 J4(篇幅超轮型基线,规格 §二 列为「告警」),结论追加进
        j4 参数后由调用方打印。J4 与 J2 同口径:只打印、无错误码、不改退出码。
      · `lecture` / `handout` → 出现给分点量表体报 W-RUBRIC-SCENE(W 级不阻断);
        `grading` 不报(备考型本该有量表)。指针行(只提到「给分点量表」而未给
        分值/合计)两种场景都不报——它不是在打分,是在说「量表在那边」。
    """
    lines = text.splitlines()
    doc = parse_doc(lines)
    vis, fence = compute_visible(lines)
    boxes = collect_boxes(lines, doc["units"])
    box_rows = set()
    for b in boxes:
        box_rows |= b["rows"]
    ans_ranges = doc["selftest"]
    findings = []

    def in_answer(i):
        """是否落在任一自测/检验答案区内(短答案合法,不查五要素与 Unicode)。"""
        return any(s <= i < e for s, e in ans_ranges)

    def add(level, code, line0, msg):
        findings.append((level, code, rel, line0 + 1, msg))

    # 扩展(选读)区:本文件最后一个区,范围到文末;区内豁免五要素/分层/框体例,Unicode 照查
    ext_ranges = []
    for i, ln in enumerate(lines):
        if EXT_HEAD_RE.match(ln):
            ext_ranges.append((i, len(lines)))
            break

    def in_ext(idx):
        return any(s <= idx < e for s, e in ext_ranges)

    # ── 规则 1:判分记账残留(定稿 E;草稿 W——学员会读草稿,台账行同样是噪音)──
    ledger_rows = set()
    for i, ln in enumerate(lines):
        if LEDGER_RE.search(ln) and LEDGER_WORD_RE.search(ln):
            ledger_rows.add(i)
            if doc["is_final"]:
                add("E", "E-LEDGER-RESIDUE", i,
                    "定稿内判分记账残留(「状态(日期):已通过/关闭/讲授中」等状态行)——"
                    "历史证据移 exercises/ 与 progress.md,定稿须记账零残留")
            else:
                add("W", "W-LEDGER-DRAFT", i,
                    "草稿内台账状态行——判分记账只留 progress.md 与题组文件,"
                    "学员会读草稿;移交证据后删除本行")

    # ── 规则 1c:表格列数超限(聊天轮 3 列,讲义 4 列)──
    # 聊天界面在 4 列且单元格较长时裁切末列;讲义沿用既有 2–4 列版面标准。
    _tbl_blocks = ltw_typography.table_blocks(lines, fence)
    for _blk in _tbl_blocks:
        if not _blk:
            continue
        _hdr = ltw_typography.table_cells(lines[_blk[0]])
        _limit = READER["table_cols_max"]
        if len(_hdr) > _limit:
            add("W", "W-TABLE-COLUMNS", _blk[0],
                "表格 " + str(len(_hdr)) + " 列,超过上限 " + str(_limit) +
                "——聊天界面会裁切末列;超限改列表或拆表")

    # ── 规则 1d:单行超长(默认生效,不受 --reader 约束;票 147)──
    # 规格 §二「准入机检的五条」第 1 行写的是「长行 | W | 全部」,但既有
    # W-READER-LONGLINE 只在 --reader 下跑、且只对「像讲义」的文本生效,
    # 对话轮与批改轮因此**完全没有**篇幅判据。批改轮正文过长正是本规格
    # Problem Statement 第二条要治的症状之一,这条判据缺席就没有兜底信号。
    #
    # 与 W-READER-LONGLINE 的分工(不合并,票面「不建议的做法」已说明理由):
    # · W-READER-LONGLINE 管**读者版版式**,豁免答案框与答案区,阈值取
    #   contracts 的 prose_line_max_chars,只在 --reader 且像讲义时启用。
    # · 本码管**全部场景的篇幅**,不看像不像讲义,默认即跑。
    # 两者豁免口径不同,混用一个码会让「--reader 下的豁免」静默影响对话轮。
    #
    # 阈值取 CONVERSATION_LINE_MAX 而非套用 200:对话轮/批改轮是一问一答、
    # 段落本就短于讲义版式,200 字对它们是「已经很长的讲义段」而非「对话里
    # 塞了多个逻辑层」。400 字是工程取值(E5,无文献依据),口径同 12 字那条
    # (见 W-PARSE-ECHO):不得引研究为据。改它等于改本判据灵敏度,
    # 须同批改本注释与 selftest。
    for i, ln in enumerate(lines):
        if fence[i] or i in box_rows:
            continue
        if in_answer(i):
            continue
        s = vis[i].strip()
        if not s or s.startswith(("#", "|", ">")):
            continue
        if len(s) > CONVERSATION_LINE_MAX:
            add("W", "W-LONGLINE", i,
                "单行可见正文 " + str(len(s)) + " 字,超过 " +
                str(CONVERSATION_LINE_MAX) + " 字——一行塞了多个逻辑层;"
                "按「一段一义」拆句拆段,推导每步一行")

    # ── 规则 1b:强调落在不解析强调的位置(渲染后看不见)──
    # 行内代码/代码块/公式里的 ** 不会渲染成加粗,学员看到的是字面星号。
    # 定界符规则一律走 scan_inline(单一真源,见该函数说明),本处不另写一套。
    for i, ln in enumerate(lines):
        if fence[i]:
            continue
        segs, _block_open, _unclosed = scan_inline(ln)
        # 声明出口:确需展示字面字符时先声明,本行或上一行含声明即豁免。
        declared = ("字面字符" in ln) or (i > 0 and "字面字符" in lines[i - 1])
        for kind, a, b in segs:
            if declared:
                break
            if kind in ("code", "math") and "**" in ln[a:b]:
                add("W", "W-EMPHASIS-IN-CODE", i,
                    "强调标记落在" + ("行内代码" if kind == "code" else "公式") +
                    "内,不会渲染成加粗——学员看到的是字面星号;要强调请写在正文,"
                    "确需展示字面字符时先声明「下面是字面字符」")
                break

    # ── 规则 2:概念单元五要素(单元级,不得全文件计数代替)──
    for u in doc["units"]:
        if in_ext(u["start"]):
            continue
        body = "\n".join(lines[u["start"]:u["end"]])
        has_third = bool(THIRD_RE.search(body))
        exempt = bool(THIRD_EXEMPT_RE.search(body))
        if has_third and exempt:
            add("E", "E-THIRD-CONFLICT", u["start"],
                "概念 " + str(u["num"]) + " 同时标注「③ 不适用」与「③ 答案」——"
                "二者只能取一:确有可复现解答就给③框,纯概念/纯记忆/已会·检索版就删③标记")
        elif exempt:
            if SOLVED_LEAD_RE.search(body):
                add("E", "E-THIRD-EXEMPT-MISUSE", u["start"],
                    "概念 " + str(u["num"]) + " 标注「③ 不适用」但单元内仍有「解:/答:」解答起笔——"
                    "有可复现解答的概念须给完整③框,不得用豁免跳过")
            else:
                # 参照级只需①题目(定义与边界写在正文),②③④⑤一并豁免;
                # 其余情况豁免②③(同属完整示例),①题目、④易错、⑤小结仍须具备
                is_ref = bool(re.search(r"【[^】]*参照[^】]*】", body))
                drop = set(EXAMPLE_ITEMS) | ({"④ 易错", "⑤ 小结"} if is_ref else set())
                missing = [label for rx, label in REQ_RES
                           if label not in drop and not rx.search(body)]
                if missing:
                    scope = ("参照级可省②③④⑤,但①题目不得省" if is_ref
                             else "纯概念/纯记忆/已会·检索版可省②③,但①题目、④易错、⑤小结不得省")
                    add("E", "E-REQ-MISSING", u["start"],
                        "概念 " + str(u["num"]) + " 豁免下仍缺:" + "、".join(missing) +
                        "——" + scope)
        else:
            missing = [label for rx, label in REQ_RES if not rx.search(body)]
            if missing:
                add("E", "E-REQ-MISSING", u["start"],
                    "概念 " + str(u["num"]) + " 五要素缺失:" + "、".join(missing) +
                    "——①题目 ②解析 ③答案(框) ④易错 ⑤小结 逐个补齐(③ 须写在本单元内,任何 `## ` 标题都会终结单元);纯概念/纯记忆/已会·检索版无可复现产物"
                    "可标「③ 不适用(纯概念/纯记忆/已会·检索版)」豁免②③(①④⑤仍须);参照级可标"
                    "「③ 不适用(参照级)」豁免②③④⑤(①仍须);不得以全文件计数代替")

    # ── 规则 3:正文 Unicode denylist(按排除范围过滤后逐行检查)──
    for i, ln in enumerate(lines):
        if fence[i]:
            continue
        if in_answer(i):
            continue                      # 自测/检验答案区:短答案合法并存
        if i in box_rows:
            continue                      # 答案框:按 E-BOX-FORMAT 单独查
        if ln.lstrip().startswith(">"):
            continue                      # 非答案框的引用块豁免
        if i in ledger_rows:
            continue                      # 记账行已单独捕获/属合法记录位,不重复报
        hit = [ch for ch in DENY_CHARS if ch in vis[i]]
        if hit:
            add("W", "W-UNICODE-CHAR", i,
                "正文违规字符:" + "、".join(hit) +
                "——已被 LaTeX 约定取代($\\rightarrow$、$\\checkmark$、$\\leq$ 等),"
                "正文须改用 LaTeX 或文字表述")

    # ── 规则 3b:自测/检验答案区的占位/空答案(W,不阻断;每区各查一次)──
    for hs, he in ans_ranges:
        answered = False
        for i in range(hs + 1, he):
            if fence[i]:
                continue
            body = re.sub(r"^\s*(?:\d+[.、)]|[-*])\s*", "", lines[i].strip())
            compact = ANSWER_PUNCT_RE.sub("", body)
            if not compact:
                continue
            answered = True
            if len(compact) <= 20 and PLACEHOLDER_RE.match(compact):
                add("W", "W-SELFTEST-EMPTY", i,
                    "答案区只有占位词——短答案可以,但「略/见教材/同上」学员对不了答案;"
                    "须给可核对的短答案或指向讲义 ③")
        if not answered and not has_code_block(lines, hs + 1, he):
            add("W", "W-SELFTEST-EMPTY", hs,
                "答案区为空——学员做完无处核对;至少给一行可核对的短答案或指向讲义 ③")

    # ── 规则 4:答案框体例(学科中立)──
    for b in boxes:
        if in_ext(b["marker_line"]):
            continue
        if not b["exists"]:
            add("E", "E-BOX-INCOMPLETE", b["marker_line"],
                "③标记行后无答案框(> 引用块)——框须紧邻标记行(只允许空行),"
                "教材原题等其他引用前移;框内直接从交付起笔写解题过程")
            continue
        mm = MARKER_CONTENT_RE.match(lines[b["marker_line"]].strip())
        if mm and ANSWER_PUNCT_RE.sub("", mm.group(1).strip("*_ ")):
            add("W", "W-MARKER-CONTENT", b["marker_line"],
                "③答案标记行带了答案内容——标记行只写「③ 答案:」,答案写进紧随的 > 框;"
                "两处并存容易与框内内容不一致")
        paras = b["paras"]
        code_rows = set()
        for p in paras:
            if p["code"]:
                code_rows |= set(p["rows"])
        text_rows = [r for r in sorted(b["rows"]) if r not in code_rows]
        # 框内四类体例违规各自定位到首个违规框行,便于直接修;围栏代码块内不查
        for r in text_rows:
            body = LEAD_RE.sub("", lead_text(vis[r]), count=1).lstrip(CIRCLED + " \t")
            if any(c in body for c in CIRCLED):
                add("E", "E-BOX-FORMAT", r,
                    "答案框内出现句中分点编号——给分点须各占一段、以 ① 起头"
                    "(段首编号合法),推导类改为连续解答")
                break
        arrow = [r for r in text_rows if ("→" in vis[r] or "⇒" in vis[r])]
        if arrow:
            add("E", "E-BOX-FORMAT", arrow[0],
                "答案框内出现箭头(→/⇒)——须改用文字或 LaTeX($\\rightarrow$/$\\Rightarrow$)")
        check = [r for r in text_rows if any(c in vis[r] for c in "✓✔✅")]
        if check:
            add("E", "E-BOX-FORMAT", check[0],
                "答案框内出现验算/核对标记(✓/√)——验算归「②解析」,框内只留成品答案")
        for r in text_rows:
            if BOX_ANNOT_RE.match(lines[r]):
                add("E", "E-BOX-FORMAT", r,
                    "答案框内出现讲解性批注行——批注归「②解析」,框内只留成品答案")
        starts = [p["rows"][0] for p in paras if not p["code"]]
        if not (any(LEAD_RE.match(lead_text(vis[r])) for r in starts)
                or any(p["code"] for p in paras)):
            add("E", "E-BOX-INCOMPLETE", b["marker_line"],
                "答案框缺交付起笔——须有一段以交付标识起笔(解:/答:/证明:/参考答案:/"
                "参考概括:/参考译文:/范文:/代码:/输出:/Answer:/Solution: 等),或直接给出代码块;"
                "题目归 ①题目,框内不重复题面")
        # 空答案 / 占位答案:结构合规但不可复现(「代码:」后接代码块属合法留空)
        has_code = any(p["code"] for p in paras)
        for r in starts:
            lm = LEAD_RE.match(lead_text(vis[r]))
            if not lm:
                continue
            compact = ANSWER_PUNCT_RE.sub("", answer_body(lines[r]))
            if not compact:
                if has_code and re.match(r"(?:代码|脚本|Code|Script)\s*[：:]", lm.group(0), re.I):
                    continue
                add("E", "E-BOX-EMPTY", r,
                    "答案框内的答案为空——须给可复现的完整内容")
                break
            if len(compact) <= 20 and PLACEHOLDER_RE.match(compact):
                add("E", "E-BOX-EMPTY", r,
                    "答案框内只有占位答案——「略/见教材/同上/自行体会」不算答案,"
                    "须给可复现的完整内容")
                break
        # 分段:一段一个可独立核对的最小单元,段数不设下限(单步答案一段即可);段内多行按其后果分级
        for p in paras:
            if p["code"]:
                continue
            if len(p["rows"]) > 1:
                if breaks_inline(lines, p["rows"]):
                    add("E", "E-BOX-WRAP", p["rows"][1],
                        "答案框段内断行拆断了行内公式或代码——同一段里的多行会被渲染成"
                        "一行,`$…$` / `…` 被换行截断会直接破坏渲染;把该句合并成一行")
                # 普通文字多行不再提示(降噪);是否按最小单元分段归「讲解出厂自检」人工核对

    # ── 规则 5:给分点量表(框外;只校验声明与合计,两项齐全才判)──
    for i, ln in enumerate(lines):
        if fence[i] or not RUBRIC_RE.search(ln) or in_ext(i):
            continue
        head = ln.split("合计")[0]
        scores = [float(x) for x in SCORE_RE.findall(head)]
        total_m = TOTAL_RE.search(ln)
        if not total_m and len(scores) < 2:
            continue          # 只是提到「给分点量表」的指针行,不是量表体
        # 规则 5c:非备考场景写了给分点量表 → W-RUBRIC-SCENE(票 143)。
        # 只在 --scene 显式声明 lecture/handout 时判:grading(批改/备考)本该有量表,
        # 不报;未声明场景时整段跳过(默认口径:不猜场景、不改既有行为)。
        # 位置刻意放在「指针行过滤」之后、「合计/性质两项」之前:判的是**有没有在打分**,
        # 与合计对不对、有没有标性质是三件事,不得互相代偿(量表合计错了不豁免本条)。
        # 扩展区豁免沿用规则 5 的同一处判据(in_ext),不为这条另开第二个豁免口径——
        # 已知边界:扩展区里的量表本条不判,与 E-RUBRIC-SUM/W-RUBRIC-SOURCE 一致。
        # W 级不阻断:练习被逐点打分是「把练习变成考试」,提示改法,不拦停(规格 US4)。
        if scene in SCENE_NON_EXAM:
            add("W", "W-RUBRIC-SCENE", i,
                "非备考场景(--scene " + str(scene) + ")出现给分点量表——平时练习/讲授/"
                "讲义逐点打分,会把练习变成考试,学员先看分值再想思路(规格 US4:"
                "平时练习不被打分打断);删掉分值改「关键步骤 + 验证方式」,或将本文件"
                "按 --scene grading 声明为批改/备考轮")
        if total_m and len(scores) >= 2:
            total = float(total_m.group(1))
            if abs(sum(scores) - total) > 0.01:
                add("E", "E-RUBRIC-SUM", i,
                    "给分点量表分值不相加:各点合计 " + "{:g}".format(sum(scores)) +
                    " 分,声明合计 " + "{:g}".format(total) +
                    " 分——改各点分值或改合计,二者须一致")
        if not RUBRIC_SOURCE_RE.search(ln):
            add("W", "W-RUBRIC-SOURCE", i,
                "给分点量表未标性质——无官方细则写「训练量表,非官方细则」,"
                "有官方来源写「官方细则」并附名称/年份")

    # ── 规则 6:分层标注缺失(概念单元正文 + 规划区对应行)──
    plan_hits = {}
    for i in range(doc["plan_end"]):
        m = PLAN_TABLE_RE.match(lines[i])
        if m:
            plan_hits.setdefault(int(m.group(1)), []).append(i)
            continue
        m = PLAN_ROW_RE.match(lines[i])
        if m:
            plan_hits.setdefault(int(m.group(1)), []).append(i)
    for u in doc["units"]:
        if in_ext(u["start"]):
            continue
        body = "\n".join(lines[u["start"]:u["end"]])
        body_tagged = bool(TIER_TAG_RE.search(body))
        plan_tagged = any(any(w in lines[i] for w in TIER_WORDS)
                          for i in plan_hits.get(u["num"], []))
        if not (body_tagged or plan_tagged):
            add("W", "W-NO-TIER", u["start"],
                "概念 " + str(u["num"]) + " 缺分层标注——正文用【本节最小必需】/"
                "【选学·后期必用(何时用/依赖哪节)】/【参照】(只须知其存在);"
                "规划区对应行可写纯文本")

    # ── 规则 6b:② 解析与 ③ 答案框的整段复述(W,不阻断;票 141)──
    # 见 PARSE_ECHO_MIN 处的红线注释:只拦照抄式复述,换词重述抓不到,通过不等于合规。
    for u in doc["units"]:
        if in_ext(u["start"]):
            continue
        ub = [b for b in boxes
              if u["start"] <= b["marker_line"] < u["end"] and b["exists"]]
        if not ub:
            continue                      # 无 ③ 框(纯概念豁免等):本判据不适用
        two_text, two_line = "", None
        for i in range(u["start"], u["end"]):
            if not PARSE_RE.search(lines[i]):
                continue
            m = PARSE_BODY_RE.match(lines[i])
            if not m:
                continue                  # ② 标记行未带正文,无从比对
            two_text = echo_text(vis[i][m.end():])
            two_line = i
            break                         # 只认单元内第一条 ② 解析行
        if two_line is None or len(two_text) < PARSE_ECHO_MIN:
            continue
        hit = None
        for b in ub:
            for p in b["paras"]:
                if p["code"]:
                    continue              # 围栏代码块整段豁免(与 E-BOX-* 同口径)
                # 首行剥交付标识(`解：`/`答：` 等)后再拼段落正文:标识是版式,不是内容,
                # 且它出现在每个框里,留着只会给比对添公共前缀。
                head_body = box_body(vis[p["rows"][0]])
                lead = LEAD_RE.match(head_body)
                if lead:
                    head_body = head_body[lead.end():]
                three_text = echo_text(
                    head_body + "".join(vis[r] for r in p["rows"][1:]))
                hit = echo_overlap(two_text, three_text)
                if hit is not None:
                    break
            if hit is not None:
                break
        if hit is None:
            continue
        n, frag, ai, bi = hit
        # 两端标点先剥掉,否则「,所以……」这类片段会多带一个逗号/句号,把收尾判定带偏。
        ai, bi, n = echo_trim_pair(two_text, three_text, ai, bi, n)
        if n < PARSE_ECHO_MIN:
            continue                      # 剥完不足 12 字:只剩标点相同,不算复述
        frag = two_text[ai:ai + n]
        # 结论句豁免(窄口径):公共片段同时收在两侧末尾,且两侧都还有别的内容。
        # 机器判不了「这句是不是结论」,只能判「这段公共片段是不是双侧收尾且两段都
        # 还有别的话」——整段照抄两侧都没有前缀,照样报。
        # 「收尾」按语义判:片段之后**只剩标点**才算收尾(否则 ③ 末尾多个句号就判不出
        # 来);「有别的内容」同理,指片段之前还有非标点字符。
        if (echo_at_end(two_text, ai + n) and echo_at_end(three_text, bi + n)
                and echo_has_prefix(two_text, ai) and echo_has_prefix(three_text, bi)):
            continue
        add("W", "W-PARSE-ECHO", two_line,
            "② 解析与 ③ 答案框有连续 " + str(n) + " 字完全相同:"
            + frag + "——疑似把 ③ 的推导整段复述进 ②;② 只承载判据与决策"
            "(为什么选这条路、按什么顺序走、卡在哪里),完整推导只在 ③ 出现一次。"
            "判据见 teaching-method.md「讲解文本密度原则」;若确为结论句重复"
            "(允许 ②③ 各一次)请人工放行。**本判据只拦照抄式复述,换词重述抓不到,"
            "通过不等于合规**")

    # ── 规则 7:头部疑似重复规则块(体例/排版/约定/格式 泛化)──
    has_pointer = any(POINTER_OK_RE.search(lines[i]) for i in range(doc["header_end"]))
    for i in range(doc["header_end"]):
        m = POINTER_BLOCK_RE.search(lines[i])
        if not m or POINTER_OK_RE.search(lines[i]):
            continue                        # 指针行本身合规,不报
        add("W", "W-STYLE-POINTER", i,
            "头部出现整段「" + m.group(0).rstrip("（(") + "…」规则块——疑似重复规则"
            "(指针行" + ("已同时存在,仍应删除规则块正文" if has_pointer else "缺失") +
            ");应压为一行「体例约定(LaTeX 排版/答案框):统一见 progress.md『质量保障机制』」")

    # ── 规则 8:定稿缺节首导读三行(草稿不查)──
    if doc["is_final"] and doc["units"]:
        head_text = "\n".join(lines[:doc["header_end"]])
        lack = [w for w in BRIEF_WORDS if w not in head_text]
        if lack:
            add("E", "E-HEADER-BRIEF", 0,
                "定稿缺节首导读:" + "、".join(lack) +
                "——第一个概念单元之前补三行「- 本节目标:……」「- 前置:……(无则写「无」)」"
                "「- 预计:约 N 分钟」,学员隔周回看据此判断学什么、要不要补前置、多久")

    # ── 规则 9:题面区后面没有答案区 → 答案无处可查(W;逐区判断)──
    q = [i for i, ln in enumerate(lines) if is_selftest_q(ln)]
    for qi in q:
        q_end = next((j for j, ln in enumerate(lines) if j > qi and H2_RE.match(ln)),
                     len(lines))
        # 该区算「有答案」:其后出现同词干答案区,或任一通用答案区
        if any(st > qi and answer_covers(lines[qi], lines[st]) for st, _ in ans_ranges):
            continue
        if any(SELFTEST_OPEN_RE.match(lines[i]) for i in range(qi, q_end)):
            continue
        add("W", "W-SELFTEST-MISSING", qi,
            "有自测/检验题面区但后面没有答案区——学员做完无处对答案;"
            "在该区之后补「## 本节自测答案」(或「## 检验问题答案」「## 参考答案」,"
            "短答案合法,占位词会被 W-SELFTEST-EMPTY 拦);确属开放/口头/练手检验"
            "则在该区首行写「- 检验说明:开放题,无标准答案」申请豁免")

    # ── 规则 10:图引用死链(需要讲义所在目录;外部地址不查)──
    if base_dir is not None:
        for i, ln in enumerate(lines):
            if fence[i]:
                continue
            # 用可见正文匹配:行内 code span / $…$ 中引述的写法示例不算图引用
            for ref in image_refs(vis[i]):
                ref = ref.strip().strip("<>").split("#")[0]
                if not ref or re.match(r"(?:https?:|data:|mailto:)", ref, re.I):
                    continue
                target = (Path(base_dir) / ref) if not Path(ref).is_absolute() else Path(ref)
                if not target.exists():
                    add("E", "E-IMG-DEADLINK", i,
                        "图引用死链:" + ref + " 不存在——图须先落盘后引用(相对讲义所在目录解析),"
                        "先写 SVG 再引用,或删掉该行改文字描述")

    # ── 规则 11:读者版 P1 可读性(W;仅 --reader 显式启用)──
    # 拆成两个开关(票 66):
    #   ① 图检查:对任何含图文本都成立 → 不受「像不像讲义」约束。
    #      gate 想挡的是冷读记录/台账的文案噪声,图检查在 docs/references/evals
    #      实测零命中,没有理由跟着一起被挡。
    #   ② 文案/结构检查:动机真实(别把台账当讲义),保持 gate。
    # 两者曾绑在同一个 if 上,导致「结构越不全,查得越少」,还把 E-IMG-READ 吞成通过。
    if reader:
        if ltw_typography.has_image_ref(lines, vis, fence):
            ltw_typography.check_image_rules(lines, vis, fence, base_dir, add, READER)
        looks_like_handout = (doc["units"] or "## 本节速览" in lines
                              or "## 回看索引" in lines)
        if looks_like_handout:
            ltw_typography.run_checks(lines, doc, vis, fence, base_dir, box_rows, add,
                                      READER)
        elif skips is not None:
            skips.extend(ltw_typography.TEXT_RULE_CODES)

    # ── 规则 12:J2 位置判据(票 143;仅 --scene grading;判据,不是闸口)──
    # 结果只追加进 j2(list),**不进 findings**:J2 没有错误码、不改退出码、不排序输出。
    # 规格把 J2 列在「判据(不阻断)」一栏;把它塞进 findings 就等于给它 E/W 级的处置,
    # 而处置强度没有任何证据背书。要升级处置,先改规格,别在代码里偷偷升。
    if scene == SCENE_GRADING and j2 is not None:
        j2.extend(j2_notes(lines, rel))

    # ── 规则 13:J4 篇幅告警(票 143;--scene 任一轮型;告警,不是闸口)──
    # 规格 §二 把 J4 列在「告警」一栏、场景列「全部」,所以三个轮型都跑,不是只跑 grading。
    # 与 J2 同一条红线:结果只进 j4(list),**不进 findings**——J4 没有错误码、不改退出码。
    if scene is not None and j4 is not None:
        j4.extend(j4_notes(lines, rel, scene))

    findings.sort(key=lambda f: (f[2], f[3], f[1], f[4]))
    return findings


def report(findings, skips=None, exempt=None, j2=None, j4=None):
    """打印逐条结果与摘要行,返回退出码(0=无 E,1=有 E)。

    skips 非空时额外打印「已跳过」行:跳过与通过是两回事,跳过时不得出现
    「通过:无违规项」——那会把「没查」伪装成「查过且没问题」(票 66)。
    j2(票 143)是 J2 位置判据的度量结论列表;有它时逐行打印 [J2],且**阻止**打印
    「通过:无违规项」——「场景判据超线」不能被一句「通过」盖掉。J2 行不进 findings,
    也不参与「有 E 就 rc=1」的退出码计算:它是判据,不是闸口。
    exempt(票 97)是被排除名单挡下的文件名列表;它同样**阻止**打印「通过:无违规项」:
    一份都没校验时还报"通过",就是把"没查"再包装一次。措辞与 skips 分开写,
    因为两者跳过的东西不同(一个是读者版规则、一个是整份文件)。
    跳过不改变退出码语义(0=无 E,1=有 E,2=用法/路径错误)。
    """
    # J2 判据行进 findings **之前**打印:它是度量结论,不是违规项,混进逐条结果会
    # 被下游 grep 当成错误码。行首统一 [J2],既不与 [E]/[W] 撞前缀,也不参与排序。
    # 有 J2 行时**不打印**「通过:无违规项」——那份文件的场景判据跑过并可能超线,
    # 一句「通过」会把「超线未阻断」读成「没问题」(跳过≠通过,同一口径)。
    j2 = list(j2 or ())
    for note in j2:
        print(format_j2(note))
    # J4 与 J2 同一处置:度量结论行,不是违规项。行首统一 [J4],不撞 [E]/[W] 前缀,
    # 也不参与排序与「有 E 就 rc=1」。它同样**阻止**打印「通过」——理由同 J2。
    j4 = list(j4 or ())
    for note in j4:
        print(format_j4(note))
    for level, code, rel, lineno, msg in findings:
        print("[{}] {} {}:{} {}".format(level, code, rel, lineno, msg))
    skipped = sorted(set(skips or ()))
    exempted = sorted(set(exempt or ()))
    if findings:
        e_count = sum(1 for f in findings if f[0] == "E")
        w_count = len(findings) - e_count
        print("共 {} 项:E {} 项,W {} 项".format(len(findings), e_count, w_count))
    if skipped:
        print("已跳过 {} 项读者版检查(本文不像讲义,未校验):{}".format(
            len(skipped), "/".join(skipped)))
    if exempted:
        print("已跳过 {} 个文件(不在讲义校验范围,未校验):{}".format(
            len(exempted), "/".join(exempted)))
    if findings:
        return 1 if any(f[0] == "E" for f in findings) else 0
    if not skipped and not exempted:
        if j2 or j4:
            # 场景判据跑过 ≠ 全部通过:J2 可能"超线"。此处不印「通过」,只陈述
            # 「没有 E/W 级违规」并把结论指向 [J2] 行——同一口径见 skips/exempt 的处理。
            print("无 E/W 级违规项(结构层面;场景判据结论见上方 [J2]/[J4] 行,"
                  "J2 与 J4 均不阻断、不改变退出码;内容准确性、来源可信度与教学体验"
                  "未校验,须人工/领域复核)")
        else:
            print("通过:无违规项(结构通过;内容准确性、来源可信度与教学体验未校验,须人工/领域复核)")
    return 0


def collect_md_files(path):
    """解析材料路径 → (文件列表, 根目录|None, 错误码|None)。

    main() 与 metrics_main() 共用这一处:两条路径要是各写一份目录遍历,
    迟早出现「讲义校验跳过某文件、度量却去量它」的分歧——那是同一份口径两个实现,
    本仓已把它记为假绿形态之一。
    """
    p = Path(path)
    if p.is_dir():
        files = sorted(f for f in p.rglob("*.md")
                       if f.is_file() and "assets" not in f.parts)
        if not files:
            # 目录里没有材料 = 输入不可用（判据没跑起来），属「未测」rc=2。
            return [], None, ltw_exit.env_error("目录下未找到 .md 材料：" + str(p))
        return files, p, None
    if p.is_file():
        return [p], None, None
    return [], None, ltw_exit.env_error("路径不存在或不可访问：" + str(p))


def metrics_main(path):
    """--metrics:逐轮打印 RBL / VBL。这是**度量地基**,不是判据——永不 rc=1。

    退出码只区分「量到了(0)」与「量不了(2)」:
      0  至少切出一轮且给出了数值
      2  输入里没有 `## 轮次 N` 结构 —— 度量没跑起来

    为什么无轮次结构必须 rc=2 而不是 0/打印 0:
      静默给 0 会让下游(票 9 的 J2)算出「答案起始偏移 ÷ 0」的假百分比,或者把
      0 当成「这一轮没内容」而放行。本仓吃过的假绿就是这一类:**没量到**被写成
      **量到 0**。所以这里按 ltw_exit 的口径报 untested,并在 stdout 明确写「不适用」。
    """
    files, root, err = collect_md_files(path)
    if err is not None:
        return err
    measured = 0
    unmeasured = []
    for f in files:
        rel = f.relative_to(root).as_posix() if root else f.name
        if exemption_reason(rel):
            # 与讲义校验同一判据:效果报告等不是讲义,度量也不该量它。
            # 两条路径各写一份排除名单,就会出现「校验跳过、度量照量」的分歧。
            unmeasured.append(rel + "（不在度量范围）")
            continue
        try:
            text = f.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            return ltw_exit.env_error("文件读取失败或编码不是 UTF-8：%s（%s）"
                                      % (rel, exc))
        lines = text.replace("\r\n", "\n").split("\n")
        turns = turn_metrics(lines)
        if turns is None:
            unmeasured.append(rel)
            print("%s：不适用(未发现 `## 轮次 N` 结构，RBL/VBL 无从计算)" % rel)
            continue
        for t in turns:
            measured += 1
            off = answer_offset(lines, t["start"], t["end"])
            if off is None:
                print("%s 轮次 %s：RBL=%d VBL=%d 答案起始偏移=不适用(本轮无答案框交付标识)"
                      % (rel, t["num"] if t["num"] is not None else "?", t["rbl"], t["vbl"]))
            else:
                ratio = (100.0 * off / t["rbl"]) if t["rbl"] else None
                print("%s 轮次 %s：RBL=%d VBL=%d 答案起始偏移=%d 占比=%s"
                      % (rel, t["num"] if t["num"] is not None else "?", t["rbl"], t["vbl"],
                         off, ("%.2f%%" % ratio) if ratio is not None else "不适用(RBL=0)"))
    if not measured and unmeasured:
        # 一份都量不了 = 判据没有跑起来，不是「量到 0」。
        return ltw_exit.env_error(
            "无轮次结构，RBL/VBL 不适用：%s" % "、".join(unmeasured))
    print("共 %d 轮；RBL 与 VBL 口径见脚本 docstring「轮次切分与 RBL / VBL 度量」" % measured)
    if unmeasured:
        print("不适用 %d 份(无轮次结构)：%s" % (len(unmeasured), "、".join(unmeasured)))
    return ltw_exit.EXIT_OK


def main(argv=None):
    if sys.stdout and hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
            sys.stderr.reconfigure(encoding="utf-8")
        except (OSError, ValueError):
            pass
    ap = ltw_exit.UsageParser(
        prog="verify_explanation.py",
        description="讲义静态结构校验(只读、幂等;规则明细见脚本 docstring 契约)")
    ap.add_argument("path", nargs="?", default=None,
                    help="材料目录(递归取 *.md,忽略 assets/ 与非 .md)或单个 .md 文件")
    ap.add_argument("--selftest", action="store_true",
                    help="运行内嵌样例自检(临时目录,不写盘被校验目录)")
    ap.add_argument("--reader", action="store_true",
                    help="读者版 P1 可读性检查(W 级、不阻断;仅显式启用)")
    ap.add_argument("--metrics", action="store_true",
                    help="只打印每轮的 RBL / VBL 度量(票 137;判据地基,自身不判红)")
    ap.add_argument("--scene", default=None, choices=list(SCENE_CHOICES),
                    metavar="{lecture,grading,handout}",
                    help="声明本条内容的场景(票 143)。**不声明即默认:不启用任何随场景"
                         "而变的判据**,行为与引入本参数前一致——脚本不猜场景,猜错一次"
                         "就是一次假绿。lecture=讲授轮 / handout=讲义时,出现给分点量表"
                         "报 W-RUBRIC-SCENE(W 级不阻断);grading=批改轮时启用 J2 位置"
                         "判据(答案起始偏移 ÷ RBL ≤ 1/4),J2 只打印 [J2] 结论、不是"
                         "闸口:不产生错误码、不改变退出码;三个轮型都会跑 J4 篇幅告警"
                         "(VBL 超轮型基线即打印 [J4]),J4 同样不是闸口")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    if args.metrics:
        if not args.path:
            return ltw_exit.usage_error("--metrics 需要材料路径", parser=ap)
        return metrics_main(args.path)
    if not args.path:
        return ltw_exit.usage_error("缺少材料路径", parser=ap)
    p = Path(args.path)
    if p.is_dir():
        files = sorted(f for f in p.rglob("*.md")
                       if f.is_file() and "assets" not in f.parts)
        if not files:
            # 目录里没有材料 = 输入不可用（判据没跑起来），属「未测」rc=2。
            return ltw_exit.env_error("目录下未找到 .md 材料：" + str(p))
    elif p.is_file():
        files = [p]
    else:
        return ltw_exit.env_error("路径不存在或不可访问：" + str(p))
    findings = []
    skips = []
    exempt = []
    j2 = []
    j4 = []
    for f in files:
        rel = f.relative_to(p).as_posix() if p.is_dir() else f.name
        # 排除名单(票 97):效果报告等非讲义文件不参与讲义五要素检查。
        # 显式点名单文件时也走同一判据——**按形状排除,不按调用方式排除**,
        # 否则「目录里跳过、单文件却校验」就是同一判据写两份。
        if exemption_reason(rel):
            exempt.append(rel)
            continue
        try:
            text = f.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            # 扫描失败必须进入最终判定，不能把漏扫文件伪装成通过。
            findings.append(("E", "E-READ-FILE", rel, 1,
                             "文件读取失败或编码不是 UTF-8:" + str(exc)))
            continue
        findings.extend(check_text(text, rel, base_dir=f.parent, reader=args.reader,
                                   skips=skips, scene=args.scene, j2=j2, j4=j4))
    return report(findings, skips, exempt, j2, j4)


# ═══════════════════ selftest 内嵌样例(运行于临时目录,不写盘被校验目录) ═══════════════════

_HEAD = """# 第 1 节 · 示例
- 状态:草稿(进行中)
- 节内概念单元规划(1):
  1. 甲 【本节最小必需】

## 概念 1 · 甲
"""


def _unit(box, goal="一。", parse="二，得三。", err="四。", summary="三步法。"):
    """拼一个五要素齐的单元:①题目 → ②解析 → ③答案(框) → ④易错 → ⑤小结。"""
    return ("- ① 题目:" + goal + "\n"
            "- ② 解析:" + parse + "\n"
            "- ③ 答案:\n\n"
            + box +
            "\n- ④ 易错:" + err + "\n"
            "- ⑤ 小结:" + summary + "\n")


# 合规定稿:指针行 + 导读三行 + 规划分层 + 五要素齐 + 两段干净框 + 各豁免区
FIX_OK = """# 第 1 节 · 示例
- 状态:定稿(节闸口通过)
- 体例约定（LaTeX 排版/答案框）:统一见 progress.md『质量保障机制』
- 本节目标:能独立解一元一次方程并代回验算。
- 前置:会移项与合并同类项(无则写「无」)。
- 预计:约 20 分钟。
- 节内概念单元规划(1):
  1. 甲 【本节最小必需】

## 概念 1 · 甲
正文含公式 $x \\rightarrow 2$ 与代码 `→ √ ≤`,均为合法载体;公式 $$a^2+b^2=c^2$$ 亦合规。
> 这是普通引用块:→ ✓ √ 均豁免。

""" + _unit("> 解:由 $x^2-4=0$ 得 $x=\\pm 2$。\n>\n> ∴ 原方程有两个实根。\n") + """
## 本节自测答案
1. $x=2$,答案行含 → 与 √ 属合法区
"""

# 定稿 + 概念末记账状态行 → E-LEDGER-RESIDUE(定稿另缺导读,此处只查记账)
FIX_LEDGER = _HEAD.replace("- 状态:草稿(进行中)", "- 状态:定稿(闸口通过)") + _unit(
    "> 解:$x^2-1=(x+1)(x-1)$。\n") + """
- **状态(2026-10-10):已通过**——全对,概念 1 关闭。
"""

# 同文改草稿 → 不查记账
FIX_LEDGER_DRAFT = FIX_LEDGER.replace("- 状态:定稿(闸口通过)", "- 状态:草稿(讲授中)")

# 两个概念单元,概念 1 缺④、概念 2 齐 → 单元级计数,只报概念 1
FIX_UNITS = """# 第 1 节 · 示例
- 状态:草稿(进行中)
- 节内概念单元规划(2):
  1. 甲 【本节最小必需】
  2. 乙 【本节最小必需】

## 概念 1 · 甲
- ① 题目:一。
- ② 解析:二，得三。
- ③ 答案:

> 解:一步。

- ⑤ 小结:三步法。

## 概念 2 · 乙
""" + _unit("> 解:一步。\n")

# 概念缺③标记 → E-REQ-MISSING 且消息指向「③ 答案」
FIX_NO_THIRD = _HEAD + """- ① 题目:一。
- ② 解析:二，得三。
- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 正文裸违规字符 → W-UNICODE-CHAR
FIX_UNICODE = _HEAD + "正文裸箭头 → 与对勾 ✓ 属违规。\n" + _unit("> 解:一步。\n")

# 排除范围不误报:围栏 / code span / 公式 / 引用块 / 自测区
FIX_UNICODE_EXEMPT = _HEAD + """围栏内合法:
```
→ ✓ √ ≤ ≥ ∪ ⇔
```
行内 code `→ ✓ √` 与公式 $a \\leq b$、`√` 字面均豁免。
> 普通引用块豁免:→ ✓ √。

""" + _unit("> 解:一步。\n") + """
## 本节自测答案
1. → √ ≤ 答案行合法
"""

# 框内四类体例违规:句中分点 / 箭头 / 验算标记 / 批注行(各计一条 E-BOX-FORMAT)
FIX_BOX_BAD = _HEAD + _unit(
    "> 解:先移项 → 再配方;① 设 $x$,② 求根;\n>\n> 验算:$x=2$ ✓;\n>\n> (注:这里容易错。)\n")

# ③标记行后无框体 → E-BOX-INCOMPLETE
FIX_BOX_MISSING = _HEAD + """- ① 题目:一。
- ② 解析:二，得三。
- ③ 答案:

这一行不是引用块,框体缺失。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# ③ 与引用块之间插普通文字 → 框不成立
FIX_BOX_GAP = _HEAD + """- ① 题目:一。
- ② 解析:二，得三。
- ③ 答案:

教材原题如下(非答案框):

> 教材原题：解方程 $x^2-4=0$。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 规划行与概念内均无分层标注 → W-NO-TIER(纯 W,退出码 0)
FIX_TIER = (_HEAD.replace(" 【本节最小必需】", "")) + _unit("> 解:一步。\n")

# 正文出现「选学」二字但无【】标签 → W-NO-TIER(关键词不算分层标注)
FIX_TIER_LOOSE = (_HEAD.replace(" 【本节最小必需】", "")
                  ).replace("## 概念 1 · 甲\n", "## 概念 1 · 甲\n本节选学内容后面再讲。\n"
                            ) + _unit("> 解:一步。\n")

# 头部两个旧规则块 → 2 条 W-STYLE-POINTER
FIX_POINTER = """# 第 1 节 · 示例
- 状态:草稿(进行中)
- 数学排版约定(2026-10-17 学员要求):公式一律用 LaTeX
- 答案体例(2026-10-17 学员反馈后确立):只放连续解答
- 节内概念单元规划(1):
  1. 甲 【本节最小必需】

## 概念 1 · 甲
""" + _unit("> 解:一步。\n")

# 化学/代码规则块同样属「整段规则块」
FIX_POINTER_MORE = FIX_POINTER.replace(
    "- 数学排版约定(2026-10-17 学员要求):公式一律用 LaTeX",
    "- 化学方程式排版约定(2026-10-17):系数、条件与状态写全").replace(
    "- 答案体例(2026-10-17 学员反馈后确立):只放连续解答",
    "- 代码体例(2026-10-17):围栏块 + 输出")

# 「## 概念地图」不是概念单元;表格行承载分层标注 → 单元级零误报
FIX_MAP = """# 第 1 节 · 示例
- 状态:草稿(进行中)

## 概念地图
| 单元 | 内容 | 分层 |
|---|---|---|
| 概念 1 | 甲 | 本节最小必需 |

## 概念 1 · 甲
""" + _unit("> 解:一步。\n")

# 记账行内的违规字符不重复报(只报 E-LEDGER-RESIDUE)
FIX_LEDGER_MIX = """# 第 1 节 · 示例
- 状态:定稿(通过)
- 节内概念单元规划(1):
  1. 甲 【本节最小必需】

## 概念 1 · 甲
""" + _unit("> 解:一步。\n") + """
- **状态(2026-10-10):已通过**——全对 → 关闭。
"""

# 纯概念显式豁免:标「③ 不适用(纯概念)」,②③ 一并豁免,①④⑤ 齐 → 零 E
FIX_THIRD_EXEMPT = _HEAD + """- ① 题目:认识 $\\pm$ 记号的读法。
- ④ 易错:把 $\\pm$ 读成「两个符号」而非「两次取值」。
- ⑤ 小结:$\\pm$ 是一口气算两次。
- ③ 不适用（纯概念）:本节只讲记号语义,无可复现产物。
"""

# 豁免被滥用:标了「③ 不适用」却仍有「> 解:」起笔
FIX_THIRD_EXEMPT_BAD = FIX_THIRD_EXEMPT + """
> 解:$x=2$。
"""

# ③答案 与 ③不适用 并存 → E-THIRD-CONFLICT
FIX_THIRD_CONFLICT = _HEAD + """- ① 题目:一。
- ④ 易错:四。
- ⑤ 小结:三步法。
- ③ 答案:

> 解:一步。

- ③ 不适用（纯概念）:补充说明。
"""

# 纯概念豁免 + 正文行首「答:」属普通问答表述,不得误判为解答起笔 → 零 E
FIX_THIRD_EXEMPT_ANS = _HEAD + """- ① 题目:认识术语。
- ④ 易错:混淆近义词。
- ⑤ 小结:一句话记术语。
- ③ 不适用（纯概念）:只讲术语语义。
答:这个术语指一组可复现的操作。
"""

# 纯记忆/已会·检索版:同一豁免结构,文档标签必须被接受
FIX_THIRD_MEMORY = _HEAD + """- ① 题目:记住三个条约年份。
- ④ 易错:年份张冠李戴。
- ⑤ 小结:时间线 + 关键词。
- ③ 不适用（纯记忆）:只做线索卡,无可复现产物。
"""

FIX_THIRD_L3 = _HEAD + """- ① 题目:独立完成检索题。
- ④ 易错:把旧条件套到新情境。
- ⑤ 小结:先判别再执行。
- ③ 不适用（已会·检索版）:已会单元只检索,不再给完整示例。
"""

# 头部指针行改用半角括号 → 同样合规
FIX_OK_HALF = FIX_OK.replace("体例约定（LaTeX 排版/答案框）", "体例约定(LaTeX 排版/答案框)")

# 正文提及「见 ③ 答案」不得被当成标记行(行首限定)
FIX_MARKER_MENTION = _HEAD + """- ① 题目:一。
- ② 解析:关键步骤见 ③ 答案。
- ③ 答案:

> 解:一步。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 框内以题号起笔(多题单元卷面)同样算交付起笔
FIX_QNUM_BOX = _HEAD + """- ① 题目:一。
- ② 解析:二，得三。
- ③ 答案:

> (1) 答:B。
>
> (2) 解:由 $a_n=a_1+(n-1)d$ 代入得 $a_n=2n-9$。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 卡片式布局:检验写成列表行、③ 详解在单元内(不设 ## 检验 标题)
FIX_CARD = """# 第 1 节 · 示例
- 状态:草稿(进行中)

## 概念 1 · 甲 【本节最小必需】
- ① 题目:本卡题型与分值。
- ② 解析:第一步、第二步。
- ④ 易错:四。
- ⑤ 小结:三步法。
- 检验:①已知 $a_1=-7$、$d=2$,求 $a_n$。②已知 $a_1=2$、$q=3$,求 $a_5$。
- ③ 答案(第 1 题):

> 解:由 $a_n=a_1+(n-1)d$ 代入,得 $a_n=2n-9$。

- ③ 答案(第 2 题):

> 解:由 $a_n=a_1q^{n-1}$ 代入,得 $a_5=162$。
"""

# 有序列表写标记(1. ① 题目)同样识别
FIX_NUMBERED = """# 第 1 节 · 示例
- 状态:草稿(进行中)

## 概念 1 · 甲 【本节最小必需】
1. ① 题目:一。
2. ② 解析:二，得三。
3. ③ 答案:

> 解:一步。

4. ④ 易错:四。
5. ⑤ 小结:三步法。
"""

# ③ 标记行带答案内容 → W-MARKER-CONTENT(与框内答案并存)
FIX_MARKER_CONTENT = _HEAD + """- ① 题目:一。
- ② 解析:二，得三。
- ③ 答案:三。

> 解:一步。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""


# ── 答案框分段:一段一个可独立核对的最小单元,段数不设下限 ──
_BOX_SEG = _HEAD + """- ① 题目:一。
- ② 解析:二，得三。
- ③ 答案:

"""

# 单段多行:不再由脚本提示(降噪),由出厂自检人工核对 → 零 findings
FIX_BOX_ONELINE = _BOX_SEG + """> 解:第一步。
> 第二步。
> 第三步。
> ∴ 结论。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 段内断行:2 段、第 1 段 3 行 → 同样不再提示(仅拆断公式才报 E)
FIX_BOX_LONGSEG = _BOX_SEG + """> 解:第一步。
> 第二步。
> 第三步。
>
> ∴ 结论。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 分段合规:2 段各 1 行 → 0 条
FIX_BOX_OKSEG = _BOX_SEG + """> 解:第一步。
>
> ∴ 结论。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# ── ② ③ 整段复述(W-PARSE-ECHO;票 141)──
# 判据只测「触发与否」,不测语义正确性。四类夹具逐字给出,期望值写死在这里,
# 不由被测函数生成(否则是照代码再算一遍的同义反复)。
# 共同片段 24 个非空白字符,ASCII 与汉字混排(判据按字符计,不按字节、不按汉字)
_ECHO_FRAG = "(x-3)(x+2)=0,解得两根为三与负二"

# ① 照抄:② 把 ③ 的推导整段搬过去 → 报
FIX_ECHO_COPY = _HEAD + """- ① 题目:一。
- ② 解析:先分解再定号,十字相乘得{FRAG}。
- ③ 答案:

> 解:十字相乘得{FRAG}。

- ④ 易错:四。
- ⑤ 小结:三步法。
""".format(FRAG=_ECHO_FRAG)

# ② 结论句两现:② 末句与 ③ 末句同一句,两侧都还有别的内容 → 不报
FIX_ECHO_CONCLUSION = _HEAD + """- ① 题目:一。
- ② 解析:先看开口方向再取区间,所以原不等式的解集是两根之外全体实数。
- ③ 答案:

> 解:由图象可知,所以原不等式的解集是两根之外全体实数。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# ③ 公式内重复:同一公式在 ②③ 各出现一次 → 不报(公式内字符剥除后不计)
FIX_ECHO_FORMULA = _HEAD + """- ① 题目:一。
- ② 解析:用平方差公式展开。$x^2-4=(x-2)(x+2)$
- ③ 答案:

> 解:$x^2-4=(x-2)(x+2)$

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# ④ 边界:同一片段取前 11 字不报、前 12 字报(切片保证「只差一个字」,改基准串不会失准)
_ECHO_BASE = "开口向上时两根之外本题取正值区间"
_ECHO_11 = _ECHO_BASE[:11]
_ECHO_12 = _ECHO_BASE[:12]
FIX_ECHO_BOUND11 = _HEAD + """- ① 题目:一。
- ② 解析:先分解。{FRAG11}。
- ③ 答案:

> 解:{FRAG11}。

- ④ 易错:四。
- ⑤ 小结:三步法。
""".format(FRAG11=_ECHO_11)

FIX_ECHO_BOUND12 = _HEAD + """- ① 题目:一。
- ② 解析:先分解。{FRAG12}。
- ③ 答案:

> 解:{FRAG12}。

- ④ 易错:四。
- ⑤ 小结:三步法。
""".format(FRAG12=_ECHO_12)

# 单步答案只占一段 → 合规(段数不设下限)
FIX_BOX_ONE = _BOX_SEG + """> 答:B。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 段内断行拆断了行内公式(该行 $ 未闭合)→ E-BOX-WRAP(渲染直接损坏)
FIX_BOX_BROKENMATH = _BOX_SEG + """> 解:先算 $x=
> 2$ 再代入。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 旧编号写法(①目标/⑤标准答案)不特判——按普通缺项与框体例错误照报
FIX_LEGACY = _HEAD + """- ① 目标:一。
- ② 分步:二。
- ③ 答案:三。
- ④ 易错:四。
- ⑤ 标准答案:

> 题目:一题。
>
> 解:一步。
"""

# 扩展(选读)区:区内单元缺五要素/无分层/框未分段,全部豁免
FIX_EXT_IN = _BOX_SEG + """> 解:一步。

- ④ 易错:四。
- ⑤ 小结:三步法。

## 扩展（选读）
## 概念 2 · 乙
补充内容,无五要素、无分层标注。
- ① 题目:只有一个题目行。
- ③ 答案:

> 解:一步。
> 解:两步。
"""

# 同内容但不在扩展区 → 五要素/分层/分段三项照常报
FIX_EXT_OUT = _BOX_SEG + """> 解:一步。

- ④ 易错:四。
- ⑤ 小结:三步法。

## 概念 2 · 乙
补充内容,无五要素、无分层标注。
- ① 题目:只有一个题目行。
- ③ 答案:

> 解:一步。
> 解:两步。
"""


# ── 跨学科答案框体例:交付标识与学科无关,段首分点合法,代码块整块一段 ──

# 文科按点给分:每点一段、段首 ①–⑩ 是给分点,合法
FIX_BOX_HUMAN = _BOX_SEG + """> 答:①资本:殖民扩张与海外贸易积累了大量资本。
>
> ②劳动力:圈地运动为工厂提供自由劳动力。
>
> ③市场:海外殖民地扩大了商品需求。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 编程:代码块整块算一段,块内多行不判段内断行
FIX_BOX_CODE = _BOX_SEG + """> 代码:

> ```python
> import os
> for name in os.listdir('.'):
>     if name.endswith('.txt'):
>         os.rename(name, 'out_' + name)
> ```
>
> 输出:目录内 .txt 文件均带 out_ 前缀,无报错即成功。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 英语:交付标识用英文,同样合规
FIX_BOX_EN = _BOX_SEG + """> Model answer: He runs very fast.

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 精读笔记式:参考概括起交付、原文定位收尾
FIX_BOX_READING = _BOX_SEG + """> 参考概括：作者主张中国乡土社会是「熟悉社会」，以人情与礼俗维持秩序，而非契约。
>
> 原文定位：第一章第 2 段，第 3–7 句。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 设计类:方案/设计说明起交付,多解+评价标准
FIX_BOX_DESIGN = _BOX_SEG + """> 方案：先满足约束 A；再在 B/C 之间取舍。
>
> 评价标准：约束覆盖、取舍理由、可行性。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

FIX_BOX_DESIGN2 = _BOX_SEG + """> 设计说明：目标、约束、备选、取舍。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 给分点挤在一句里(句中编号)→ E-BOX-FORMAT
FIX_BOX_MIDPOINT = _BOX_SEG + """> 答:①先设未知数②再列方程。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 无交付起笔(整段是叙述)→ E-BOX-INCOMPLETE
FIX_BOX_NOLEAD = _BOX_SEG + """> 我们把两式相减得 $x=2$。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 答案为空(只有起笔)→ E-BOX-EMPTY
FIX_BOX_EMPTY = _BOX_SEG + """> 解:

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 占位答案(略)→ E-BOX-EMPTY
FIX_BOX_PLACEHOLDER = _BOX_SEG + """> 解:略。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 「代码:」后接代码块属合法留空,不得误报 E-BOX-EMPTY
FIX_BOX_CODELABEL = _BOX_SEG + """> 代码:
>
> ```python
> import os
> print(os.listdir('.'))
> ```

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 给分点量表(框外)合计正确且标了性质 → 零违规
FIX_RUBRIC_OK = _BOX_SEG + """> 解:$x^2-4=0$,∴ $x=\\pm 2$;代回均成立。

- ④ 易错:四。
- ⑤ 小结:三步法。
- 给分点量表：①移项（2分）；②求根（3分）；合计 5 分（训练量表，非官方细则）
"""

# 量表各点之和 5 分 ≠ 声明合计 6 分 → E-RUBRIC-SUM
FIX_RUBRIC_BAD = FIX_RUBRIC_OK.replace("合计 5 分", "合计 6 分")

# 量表未标性质 → W-RUBRIC-SOURCE
FIX_RUBRIC_NOSRC = FIX_RUBRIC_OK.replace("（训练量表，非官方细则）", "")

# 自测答案只有占位词 → W-SELFTEST-EMPTY(不阻断)
FIX_SELFTEST_PLACEHOLDER = FIX_RUBRIC_OK + """
## 本节自测答案
1. 略
"""

# 自测答案区只有标题、没有任何答案行 → W-SELFTEST-EMPTY
FIX_SELFTEST_BLANK = FIX_RUBRIC_OK + """
## 本节自测答案

"""

# √ 在答案里多是根号(x=√2),不得按验算标记判 E-BOX-FORMAT
FIX_BOX_SQRT = _BOX_SEG + """> 解:x=√2。

- ④ 易错:四。
- ⑤ 小结:三步法。
"""

# 参照级单元:标【参照】+「③ 不适用(参照级)」,只需①题目 → 零 E、零 W-NO-TIER
FIX_TIER_REF = """# 第 1 节 · 示例
- 状态:草稿(进行中)
- 节内概念单元规划(1):
  1. 乙 【参照】

## 概念 1 · 乙 【参照】
- ① 题目:这个术语指什么、什么时候用不上。
- ③ 不适用（参照级）:只作参照,不要求作答,定义与边界见正文。
"""

# 定稿缺节首导读三行 → E-HEADER-BRIEF
FIX_NO_BRIEF = """# 第 1 节 · 示例
- 状态:定稿(闸口通过)
- 节内概念单元规划(1):
  1. 甲 【本节最小必需】

## 概念 1 · 甲
""" + _unit("> 解:一步。\n")

# 有「## 本节自测」题面区、无「## 本节自测答案」→ W-SELFTEST-MISSING
FIX_SELFTEST_NOANS = FIX_BOX_OKSEG + """
## 本节自测
1. 一题?
2. 二题?
"""

# 标题别名:自测写在「## 检验问题」下且无答案区 → 同样报 W-SELFTEST-MISSING
FIX_SELFTEST_ALT = FIX_BOX_OKSEG + """
## 检验问题
1. 这块的主张是什么?
"""

# 标题别名配对:「## 检验问题」+「## 检验问题答案」→ 不报 MISSING/EMPTY
FIX_SELFTEST_ALT_OK = FIX_SELFTEST_ALT + """
## 检验问题答案
1. 主张是「乡土社会是熟悉社会」。
"""

# 开放检验显式豁免:该区首行写「- 检验说明:」→ 不报 MISSING
FIX_SELFTEST_OPEN = FIX_BOX_OKSEG + """
## 检验
- 检验说明:开放题,无标准答案(说出即算)
1. 用自己的话复述这块。
"""

# 反例:「## 检验方法」是化学正文节,不是自测题面区 → 零违规
FIX_SELFTEST_METHOD = FIX_BOX_OKSEG + """
## 检验方法
向溶液中滴加 BaCl2 溶液,生成白色沉淀。
"""

# 别名:「## 自测题」+ 通用答案区「## 参考答案」→ 不报 MISSING
FIX_SELFTEST_ALIAS_OK = FIX_BOX_OKSEG + """
## 自测题
1. 一题?

## 参考答案
1. 答案一。
"""

# 别名:「## 检验题」+「## 答案与解析」→ 不报 MISSING
FIX_SELFTEST_ALIAS2_OK = FIX_BOX_OKSEG + """
## 检验题
1. 一题?

## 答案与解析
1. 答案一。
"""

# 两个答案区各自检查:第二个为空 → 恰 1 条 W-SELFTEST-EMPTY,且不误报 MISSING
FIX_SELFTEST_TWO = FIX_BOX_OKSEG + """
## 检验问题
1. 一题?

## 检验问题答案
1. 答案一。

## 自测题
1. 二题?

## 本节自测答案
"""

# 动手练手类检验:写「- 检验说明:练手任务…」→ 不报 MISSING
FIX_SELFTEST_HANDSON = FIX_BOX_OKSEG + """
## 检验
- 检验说明:练手任务,按成功标志自评
1. 把脚本跑通。
"""

# 两个题面区共用文末一个通用答案区 → 都算有答案,不报 MISSING
FIX_SELFTEST_SHARED = FIX_BOX_OKSEG + """
## 自测
1. 一题?

## 检验问题
1. 二题?

## 参考答案
1. 答案一。
2. 答案二。
"""

# 同词干答案区只覆盖同名题面区 → 恰 1 条 MISSING
FIX_SELFTEST_SPECIFIC = FIX_BOX_OKSEG + """
## 自测
1. 一题?

## 检验问题
1. 二题?

## 检验问题答案
1. 答案二。
"""

# 编程类自测:答案区只有代码块,也算已作答(不得判空)
FIX_SELFTEST_CODE = FIX_BOX_OKSEG + """
## 本节自测
1. 打印当前目录。

## 本节自测答案
1.

```python
print(os.listdir('.'))
```
"""


def selftest():
    ok = True

    def chk(name, cond):
        nonlocal ok
        ok = ok and bool(cond)
        print("[{}] {}".format("OK" if cond else "FAIL", name))

    def codes(findings, code):
        return [f for f in findings if f[1] == code]

    # ① 合规定稿:全规则通过
    chk("合规定稿零违规", check_text(FIX_OK, "ok.md") == [])

    # ①b 强调落在不解析强调的位置:双向用例(该红的红,该绿的绿)
    _emph_bad = "概念 1 示例:把 `the **red** apple` 里的 red 写成加粗,学员看到的是星号。\n"
    _emph_ok = "概念 1 示例:把 the **red** apple 里的 red 写成加粗,学员看到的是加粗。\n"
    chk("行内代码内的强调标记报 W-EMPHASIS-IN-CODE",
        len(codes(check_text(_emph_bad, "e.md"), "W-EMPHASIS-IN-CODE")) == 1)
    chk("正文里的正常加粗不报 W-EMPHASIS-IN-CODE",
        len(codes(check_text(_emph_ok, "e.md"), "W-EMPHASIS-IN-CODE")) == 0)

    # ② 定稿记账残留
    r = check_text(FIX_LEDGER, "ledger.md")
    ledger_line = FIX_LEDGER.splitlines().index(
        "- **状态(2026-10-10):已通过**——全对,概念 1 关闭。") + 1
    chk("定稿记账残留恰 1 条且行号正确",
        len(codes(r, "E-LEDGER-RESIDUE")) == 1
        and codes(r, "E-LEDGER-RESIDUE")[0][3] == ledger_line)

    # ③ 草稿台账:W 提示,不报 E
    r_draft = check_text(FIX_LEDGER_DRAFT, "draft.md")
    chk("草稿台账行报 W-LEDGER-DRAFT 且不报 E-LEDGER-RESIDUE",
        len(codes(r_draft, "W-LEDGER-DRAFT")) == 1
        and len(codes(r_draft, "E-LEDGER-RESIDUE")) == 0)

    # ④ 概念单元级计数:两概念其一缺④只报该单元
    r = check_text(FIX_UNITS, "units.md")
    req = codes(r, "E-REQ-MISSING")
    chk("单元级五要素:恰 1 条且只指向概念 1",
        len(req) == 1 and "概念 1" in req[0][4] and "④ 易错" in req[0][4])

    # ⑤ 概念缺③ → E-REQ-MISSING 且消息指向「③ 答案」
    r = check_text(FIX_NO_THIRD, "nothird.md")
    req = codes(r, "E-REQ-MISSING")
    chk("缺③报 E-REQ-MISSING 且消息含「③ 答案」",
        len(req) == 1 and "③ 答案" in req[0][4])

    # ⑥ 正文裸违规字符
    r = check_text(FIX_UNICODE, "uni.md")
    uni = codes(r, "W-UNICODE-CHAR")
    chk("正文违规字符报 W 且行号正确",
        len(uni) == 1 and "→" in uni[0][4] and "✓" in uni[0][4]
        and uni[0][3] == FIX_UNICODE.splitlines().index("正文裸箭头 → 与对勾 ✓ 属违规。") + 1)

    # ⑦ 排除范围不误报
    chk("围栏/code/公式/引用块/自测区零误报",
        len(codes(check_text(FIX_UNICODE_EXEMPT, "exempt.md"), "W-UNICODE-CHAR")) == 0)

    # ⑧ 框内四类体例违规各计一条
    r = check_text(FIX_BOX_BAD, "boxbad.md")
    chk("框内分点/箭头/验算/批注各 1 条 E-BOX-FORMAT",
        len(codes(r, "E-BOX-FORMAT")) == 4)

    # ⑨ ③标记行后无框体
    chk("③行后无框体报 E-BOX-INCOMPLETE",
        len(codes(check_text(FIX_BOX_MISSING, "nob.md"), "E-BOX-INCOMPLETE")) == 1)

    # ⑩ ③与框之间插内容 → 框不成立
    chk("③与引用块之间插内容报 E-BOX-INCOMPLETE",
        len(codes(check_text(FIX_BOX_GAP, "boxgap.md"), "E-BOX-INCOMPLETE")) == 1)

    # ⑪ 分层标注缺失:纯 W、退出码 0
    r = check_text(FIX_TIER, "tier.md")
    chk("分层缺失报 W-NO-TIER 且无 E",
        len(codes(r, "W-NO-TIER")) == 1 and not [f for f in r if f[0] == "E"])
    chk("正文关键词不算分层标注",
        len(codes(check_text(FIX_TIER_LOOSE, "tierloose.md"), "W-NO-TIER")) == 1)

    # ⑫ 头部规则块
    chk("头部规则块报 2 条 W-STYLE-POINTER",
        len(codes(check_text(FIX_POINTER, "ptr.md"), "W-STYLE-POINTER")) == 2)
    chk("化学/代码规则块同样报 2 条 W-STYLE-POINTER",
        len(codes(check_text(FIX_POINTER_MORE, "ptrmore.md"), "W-STYLE-POINTER")) == 2)
    chk("半角括号指针行不报 W-STYLE-POINTER",
        len(codes(check_text(FIX_OK_HALF, "okhalf.md"), "W-STYLE-POINTER")) == 0)

    # ⑬ 概念地图不生成单元;表格行分层生效
    r = check_text(FIX_MAP, "map.md")
    chk("概念地图不误判 + 表格行分层生效",
        len(codes(r, "E-REQ-MISSING")) == 0 and len(codes(r, "W-NO-TIER")) == 0)

    # ⑭ 记账行内违规字符不重复报
    r = check_text(FIX_LEDGER_MIX, "mix.md")
    chk("记账行不重复报 Unicode",
        len(codes(r, "E-LEDGER-RESIDUE")) == 1
        and len(codes(r, "W-UNICODE-CHAR")) == 0)

    # ⑮ 输出稳定排序
    mixed = check_text(FIX_UNICODE, "a.md") + check_text(FIX_BOX_BAD, "a.md")
    keys = [(f[2], f[3]) for f in mixed]
    chk("输出按 文件→行号 稳定排序", keys == sorted(keys))

    # ⑯ 纯概念③豁免:合法零 E / 滥用报错 / 并存报冲突 / 正文「答:」不误判
    r = check_text(FIX_THIRD_EXEMPT, "exempt3.md")
    chk("纯概念豁免③零 E", not [f for f in r if f[0] == "E"])
    r = check_text(FIX_THIRD_EXEMPT_BAD, "exemptbad.md")
    chk("豁免滥用报 E-THIRD-EXEMPT-MISUSE",
        len(codes(r, "E-THIRD-EXEMPT-MISUSE")) == 1)
    r = check_text(FIX_THIRD_CONFLICT, "conflict.md")
    chk("③答案与③不适用并存报 E-THIRD-CONFLICT",
        len(codes(r, "E-THIRD-CONFLICT")) == 1)
    r = check_text(FIX_THIRD_EXEMPT_ANS, "exemptans.md")
    chk("正文行首「答:」不误判为解答起笔", not [f for f in r if f[0] == "E"])
    r = check_text(FIX_THIRD_MEMORY, "memory.md")
    chk("纯记忆③豁免零 E", not [f for f in r if f[0] == "E"])
    r = check_text(FIX_THIRD_L3, "l3.md")
    chk("已会·检索版③豁免零 E", not [f for f in r if f[0] == "E"])

    # ⑰ 正文提及标记词不误判;标记行带内容报 W
    chk("正文提及「见 ③ 答案」不误判为标记行",
        check_text(FIX_MARKER_MENTION, "mention.md") == [])
    chk("有序列表写标记同样识别",
        check_text(FIX_NUMBERED, "numbered.md") == [])
    chk("框内题号起笔不误判缺交付起笔",
        check_text(FIX_QNUM_BOX, "qnum.md") == [])
    chk("卡片式布局(检验列表行+多③框)零违规",
        check_text(FIX_CARD, "card.md") == [])
    r = check_text(FIX_MARKER_CONTENT, "marker.md")
    chk("③标记行带答案内容报 W-MARKER-CONTENT 且无 E",
        len(codes(r, "W-MARKER-CONTENT")) == 1 and not [f for f in r if f[0] == "E"])

    # ⑱ 跨学科答案框
    chk("文科按点给分的答案框零违规", check_text(FIX_BOX_HUMAN, "human.md") == [])
    chk("编程代码块答案框零违规", check_text(FIX_BOX_CODE, "code.md") == [])
    chk("英语 Model answer 框零违规", check_text(FIX_BOX_EN, "en.md") == [])
    chk("精读框（参考概括/原文定位）零违规",
        check_text(FIX_BOX_READING, "reading.md") == [])
    chk("设计类「方案：」答案框零违规",
        check_text(FIX_BOX_DESIGN, "design.md") == [])
    chk("设计类「设计说明：」答案框零违规",
        check_text(FIX_BOX_DESIGN2, "design2.md") == [])
    chk("句中分点编号仍报 E-BOX-FORMAT",
        len(codes(check_text(FIX_BOX_MIDPOINT, "mid.md"), "E-BOX-FORMAT")) == 1)
    chk("缺交付起笔报 E-BOX-INCOMPLETE",
        len(codes(check_text(FIX_BOX_NOLEAD, "nolead.md"), "E-BOX-INCOMPLETE")) == 1)
    chk("空答案报 E-BOX-EMPTY",
        len(codes(check_text(FIX_BOX_EMPTY, "empty.md"), "E-BOX-EMPTY")) == 1)
    chk("占位答案报 E-BOX-EMPTY",
        len(codes(check_text(FIX_BOX_PLACEHOLDER, "placeholder.md"), "E-BOX-EMPTY")) == 1)
    chk("「代码:」后接代码块不误报 E-BOX-EMPTY",
        check_text(FIX_BOX_CODELABEL, "codelabel.md") == [])
    chk("√ 作根号不误报 E-BOX-FORMAT", check_text(FIX_BOX_SQRT, "sqrt.md") == [])

    # ⑲ 分段:按最小单元,段数不设下限
    r = check_text(FIX_BOX_ONELINE, "oneline.md")
    chk("单段多行不再提示(降噪,零 findings)", r == [])
    r = check_text(FIX_BOX_LONGSEG, "longseg.md")
    chk("多段中段内多行同样不再提示", r == [])
    chk("分段合规的框零 E-BOX-WRAP",
        len(codes(check_text(FIX_BOX_OKSEG, "okseg.md"), "E-BOX-WRAP")) == 0)
    chk("单步答案一段不被判未分段",
        check_text(FIX_BOX_ONE, "one.md") == [])
    chk("段内拆断公式报 E-BOX-WRAP",
        len(codes(check_text(FIX_BOX_BROKENMATH, "brokenmath.md"), "E-BOX-WRAP")) == 1)

    # ⑳ 旧编号:不再特判,按普通缺项与框体例错误照报
    r = check_text(FIX_LEGACY, "legacy.md")
    chk("旧编号按普通体例错误照报(缺项+框体例各 1 条)",
        len(codes(r, "E-REQ-MISSING")) == 1
        and len(codes(r, "E-BOX-INCOMPLETE")) == 1)

    # ㉑ 量表
    chk("给分点量表合计正确零违规", check_text(FIX_RUBRIC_OK, "rubric.md") == [])
    chk("量表合计不符报 E-RUBRIC-SUM",
        len(codes(check_text(FIX_RUBRIC_BAD, "rubricbad.md"), "E-RUBRIC-SUM")) == 1)
    r = check_text(FIX_RUBRIC_NOSRC, "rubricsrc.md")
    chk("量表未标性质报 W-RUBRIC-SOURCE 且无 E",
        len(codes(r, "W-RUBRIC-SOURCE")) == 1 and not [f for f in r if f[0] == "E"])

    # ㉑c 全场景单行超长(票 147):默认生效、W 级不阻断、与 --reader 无关
    # 命中 / 未命中 / 边界(399 不报、400 报)/ 代码围栏与表格不误伤。
    # 期望值写死在用例里,不由被测常量反推——否则改阈值不会变红。
    _ll_body = "这是一段正文。" * 60          # 480 字 > 400
    _ll_long = "## 轮次 1 —— 讲授\n\n" + _ll_body + "\n"
    r = check_text(_ll_long, "ll.md")
    chk("对话轮超长单行默认即报 W-LONGLINE(不传 --reader)",
        len(codes(r, "W-LONGLINE")) == 1)
    chk("W-LONGLINE 是 W 级不阻断",
        codes(r, "W-LONGLINE")[0][0] == "W" and not [f for f in r if f[0] == "E"])
    chk("W-LONGLINE 在 --reader 下同样报(两码各管一摊,不互相吞)",
        len(codes(check_text(_ll_long, "ll2.md", reader=True), "W-LONGLINE")) == 1)
    # 边界:399 字不报 / 400 字不报(严格大于才报)
    _ll_399 = "## 轮次 1 —— 讲授\n\n" + ("字" * 399) + "\n"
    _ll_400 = "## 轮次 1 —— 讲授\n\n" + ("字" * 400) + "\n"
    chk("399 字单行不报 W-LONGLINE(边界下侧)",
        not codes(check_text(_ll_399, "ll399.md"), "W-LONGLINE"))
    chk("400 字单行恰好不报(判据是「超过」不是「达到」)",
        not codes(check_text(_ll_400, "ll400.md"), "W-LONGLINE"))
    # 豁免:代码围栏 / 表格 / 引用块 / 答案区
    _ll_fence = "## 轮次 1 —— 讲授\n\n```\n" + ("x" * 500) + "\n```\n"
    chk("代码围栏内超长行不报 W-LONGLINE",
        not codes(check_text(_ll_fence, "llfence.md"), "W-LONGLINE"))
    _ll_table = "## 轮次 1 —— 讲授\n\n| 甲 | 乙 |\n|---|---|\n| " + ("字" * 450) + " | 丙 |\n"
    chk("表格行不报 W-LONGLINE",
        not codes(check_text(_ll_table, "lltable.md"), "W-LONGLINE"))
    _ll_quote = "## 轮次 1 —— 讲授\n\n> " + ("字" * 450) + "\n"
    chk("引用块(答案框所在)不报 W-LONGLINE",
        not codes(check_text(_ll_quote, "llquote.md"), "W-LONGLINE"))

    # ㉑b ② ③ 整段复述(票 141):命中 / 结论句不报 / 公式不报 / 边界 11·12
    # 期望值写死在夹具处,不由被测函数生成;四条各测一件事,互不替代。
    r = check_text(FIX_ECHO_COPY, "echocopy.md")
    chk("②③ 照抄式复述报 W-PARSE-ECHO 且为 W 级不阻断",
        len(codes(r, "W-PARSE-ECHO")) == 1
        and codes(r, "W-PARSE-ECHO")[0][0] == "W"
        and not [f for f in r if f[0] == "E"])
    chk("②③ 复述报出的行号指向 ② 解析行",
        codes(r, "W-PARSE-ECHO")[0][3] ==
        FIX_ECHO_COPY.splitlines().index(
            "- ② 解析:先分解再定号,十字相乘得" + _ECHO_FRAG + "。") + 1)
    r = check_text(FIX_ECHO_CONCLUSION, "echoconc.md")
    chk("结论句 ②③ 各一次不报 W-PARSE-ECHO",
        not codes(r, "W-PARSE-ECHO"))
    r = check_text(FIX_ECHO_FORMULA, "echoformula.md")
    chk("公式内相同片段不报 W-PARSE-ECHO(剥 $…$ 后不计)",
        not codes(r, "W-PARSE-ECHO"))
    chk("边界:11 字相同不报",
        not codes(check_text(FIX_ECHO_BOUND11, "echo11.md"), "W-PARSE-ECHO"))
    chk("边界:12 字相同报",
        len(codes(check_text(FIX_ECHO_BOUND12, "echo12.md"), "W-PARSE-ECHO")) == 1)
    # 跨单元不得命中:概念 1 的 ② 与 概念 2 的 ③ 有同一片段,但不是「同一单元内」
    _echo_cross = (FIX_ECHO_COPY.split("## 概念 1")[0]
                   + "## 概念 1 · 甲\n- ① 题目:一。\n- ② 解析:先分解。" + _ECHO_FRAG + "\n"
                   + "- ③ 答案:\n\n> 解:一步。\n\n- ④ 易错:四。\n- ⑤ 小结:三步法。\n\n"
                   + "## 概念 2 · 乙\n- ① 题目:二。\n- ② 解析:另一种。\n"
                   + "- ③ 答案:\n\n> 解:" + _ECHO_FRAG + "\n\n- ④ 易错:四。\n- ⑤ 小结:三步法。\n")
    chk("跨单元的相同片段不报(只查同一单元内)",
        not codes(check_text(_echo_cross, "echocross.md"), "W-PARSE-ECHO"))

    # ㉒ 自测答案区
    r = check_text(FIX_SELFTEST_PLACEHOLDER, "stempty.md")
    chk("自测答案写「略」报 W-SELFTEST-EMPTY 且无 E",
        len(codes(r, "W-SELFTEST-EMPTY")) == 1 and not [f for f in r if f[0] == "E"])
    r = check_text(FIX_SELFTEST_BLANK, "stblank.md")
    chk("自测答案区为空报 W-SELFTEST-EMPTY 且无 E",
        len(codes(r, "W-SELFTEST-EMPTY")) == 1 and not [f for f in r if f[0] == "E"])
    r = check_text(FIX_SELFTEST_NOANS, "stnoans.md")
    chk("有自测无答案区报 W-SELFTEST-MISSING 且无 E",
        len(codes(r, "W-SELFTEST-MISSING")) == 1 and not [f for f in r if f[0] == "E"])
    r = check_text(FIX_SELFTEST_ALT, "stalt.md")
    chk("「## 检验问题」无答案区同样报 W-SELFTEST-MISSING",
        len(codes(r, "W-SELFTEST-MISSING")) == 1 and not [f for f in r if f[0] == "E"])
    r = check_text(FIX_SELFTEST_ALT_OK, "staltok.md")
    chk("「## 检验问题答案」配对后不报 MISSING/EMPTY",
        not codes(r, "W-SELFTEST-MISSING") and not codes(r, "W-SELFTEST-EMPTY")
        and not [f for f in r if f[0] == "E"])
    r = check_text(FIX_SELFTEST_OPEN, "stopen.md")
    chk("开放检验写「- 检验说明:」后不报 W-SELFTEST-MISSING",
        not codes(r, "W-SELFTEST-MISSING") and not [f for f in r if f[0] == "E"])
    chk("「## 检验方法」正文节不误判为自测题面区",
        check_text(FIX_SELFTEST_METHOD, "stmethod.md") == [])
    r = check_text(FIX_SELFTEST_ALIAS_OK, "stalias.md")
    chk("「## 自测题」+「## 参考答案」配对后不报 MISSING",
        not codes(r, "W-SELFTEST-MISSING") and not [f for f in r if f[0] == "E"])
    r = check_text(FIX_SELFTEST_ALIAS2_OK, "stalias2.md")
    chk("「## 检验题」+「## 答案与解析」配对后不报 MISSING",
        not codes(r, "W-SELFTEST-MISSING") and not [f for f in r if f[0] == "E"])
    r = check_text(FIX_SELFTEST_ALIAS2_OK.replace("答案与解析", "答案要点"), "stalias3.md")
    chk("「## 答案要点」也认作答案区",
        not codes(r, "W-SELFTEST-MISSING") and not [f for f in r if f[0] == "E"])
    # 答案区后缀由契约 answer_suffixes 驱动:契约列出的每种形态都须被识别,
    # 契约外的近似写法(如「答案分析」)不得被当成答案区。
    all_forms = all(SELFTEST_HEAD_RE.match("## 本节自测" + s)
                    for s in _C["headings"]["answer_suffixes"])
    chk("契约 answer_suffixes 的 %d 种形态全部识别" % len(_C["headings"]["answer_suffixes"]),
        all_forms)
    chk("答案区后缀不外溢:「## 本节自测答案分析」不识别",
        not SELFTEST_HEAD_RE.match("## 本节自测答案分析"))
    r = check_text(FIX_SELFTEST_TWO, "sttwo.md")
    chk("多个答案区逐区检查:仅空区报 1 条 W-SELFTEST-EMPTY",
        len(codes(r, "W-SELFTEST-EMPTY")) == 1
        and not codes(r, "W-SELFTEST-MISSING")
        and not [f for f in r if f[0] == "E"])
    r = check_text(FIX_SELFTEST_HANDSON, "sthandson.md")
    chk("练手类检验写「- 检验说明:」后不报 W-SELFTEST-MISSING",
        not codes(r, "W-SELFTEST-MISSING") and not [f for f in r if f[0] == "E"])
    r = check_text(FIX_SELFTEST_SHARED, "stshared.md")
    chk("文末通用答案区统管多个题面区,不报 MISSING",
        not codes(r, "W-SELFTEST-MISSING") and not [f for f in r if f[0] == "E"])
    r = check_text(FIX_SELFTEST_SPECIFIC, "stspecific.md")
    chk("同词干答案区不兜底其他题面区:恰 1 条 W-SELFTEST-MISSING",
        len(codes(r, "W-SELFTEST-MISSING")) == 1 and not [f for f in r if f[0] == "E"])
    r = check_text(FIX_SELFTEST_CODE, "stcode.md")
    chk("答案区只有代码块时不误报 W-SELFTEST-EMPTY",
        not codes(r, "W-SELFTEST-EMPTY") and not [f for f in r if f[0] == "E"])

    # ㉓ 参照级 / 导读 / 扩展区
    r = check_text(FIX_TIER_REF, "tierref.md")
    chk("参照级【参照】+③不适用(参照级)零 E、零 W-NO-TIER",
        not [f for f in r if f[0] == "E"] and len(codes(r, "W-NO-TIER")) == 0)
    chk("定稿缺节首导读报 E-HEADER-BRIEF",
        len(codes(check_text(FIX_NO_BRIEF, "nobrief.md"), "E-HEADER-BRIEF")) == 1)
    r = check_text(FIX_EXT_IN, "extin.md")
    chk("扩展区内豁免五要素/分层/框体例",
        not [f for f in r
             if f[1] in ("E-REQ-MISSING", "W-NO-TIER", "E-BOX-WRAP")])
    r = check_text(FIX_EXT_OUT, "extout.md")
    chk("扩展区外同内容照常报错",
        len(codes(r, "E-REQ-MISSING")) == 1
        and len(codes(r, "W-NO-TIER")) == 1)
    r = check_text(FIX_OK, "reader-missing.md", reader=True)
    chk("reader 缺本节速览报 W-READER-OVERVIEW",
        len(codes(r, "W-READER-OVERVIEW")) == 1)
    r_long = check_text(_HEAD + _unit("> 解:一步。\n") + "这" * 260 + "\n",
                        "longline.md", reader=True)
    chk("reader 超长正文行报 W-READER-LONGLINE",
        len(codes(r_long, "W-READER-LONGLINE")) == 1)
    r_nest = check_text(_HEAD + _unit("> 解:一步。\n")
                        + "- 甲\n  - 乙\n    - 丙\n      - 丁\n",
                        "deepnest.md", reader=True)
    chk("reader 列表嵌套 4 层报 W-READER-DEEPNEST",
        len(codes(r_nest, "W-READER-DEEPNEST")) == 1)
    r_hb = check_text(_HEAD + "- 甲\n- 乙\n", "heading-body.md", reader=True)
    chk("reader 标题后直接跟列表报 W-READER-HEADING-BODY",
        len(codes(r_hb, "W-READER-HEADING-BODY")) == 1)
    r_cap = check_text(_HEAD + _unit("> 解:一步。\n") + "![](assets/x.svg)\n",
                       "caption.md", reader=True)
    chk("reader 图片后缺图注报 W-READER-CAPTION",
        len(codes(r_cap, "W-READER-CAPTION")) == 1)
    r_link = check_text(_HEAD + _unit("> 解:一步。\n")
                        + "[点击这里](https://example.com)\n",
                        "linktext.md", reader=True)
    chk("reader 泛称链接文字报 W-READER-LINKTEXT",
        len(codes(r_link, "W-READER-LINKTEXT")) == 1)
    r_align = check_text(_HEAD + _unit("> 解:一步。\n")
                         + "| 项 | 数值 |\n|---|---|\n| a | 1 |\n| b | 2 |\n",
                         "tablealign.md", reader=True)
    chk("reader 数值列未右对齐报 W-READER-TABLE-ALIGN",
        len(codes(r_align, "W-READER-TABLE-ALIGN")) == 1)

    # ㉓ 轮次切分与 RBL / VBL 度量(票 137)
    # 这些是**预期值**,不是「照代码再算一遍」——手算样例逐字给出算式,真实样本的
    # 数列来自规格已有的记录(1205 / 220 / 18.26%),两边都不由被测函数生成。
    #
    # 手算样例的算式(逐行):
    #   第 2 行 `一二三。`        strip 后 4 字
    #   第 4 行 `> 四五六。`      strip 后 6 字(含 `>` 与空格)——引用块计入 RBL
    #   第 6 行 `- 七八。`        strip 后 5 字
    #   第 8 行 `| 九 | 十 |`     strip 后 9 字   合计 4+6+5+9 = 24
    _FIX_TURN = (
        "## 轮次 1 —— 讲授\n"      # 标题行不计
        "\n"                        # 空行不计
        "一二三。\n"
        "\n"
        "> 四五六。\n"
        "\n"
        "- 七八。\n"
        "\n"
        "| 九 | 十 |\n"
        "\n"
        "## 轮次 2 —— 批改\n"
        "\n"
        "拾壹拾贰。\n"              # strip 后 5 字
        "\n"
        "## 附录\n"
        "\n"
        "附录正文不计入任何一轮。\n"
    )
    _tl = _FIX_TURN.split("\n")
    _tm = turn_metrics(_tl)
    chk("轮次切分:识别 2 轮,附录不另成轮", _tm is not None and len(_tm) == 2)
    chk("轮次切分:轮号与标题正确",
        _tm[0]["num"] == 1 and _tm[1]["num"] == 2
        and "批改" in _tm[1]["title"])
    chk("RBL 手算 = 24(引用块/列表/表格行一律计入)", _tm[0]["rbl"] == 24)
    chk("轮次 2 的 RBL 被附录边界截住(不吞附录)", _tm[1]["rbl"] == 5)
    # VBL 豁免引用/表格/列表:只剩 `一二三。`(4)与 `拾壹拾贰。`(5)
    chk("VBL 豁免引用块/列表/表格", _tm[0]["vbl"] == 4 and _tm[1]["vbl"] == 5)
    chk("RBL ≥ VBL(引用块计入与否的差额)", _tm[0]["rbl"] > _tm[0]["vbl"])

    # 无轮次结构:必须报「不适用」(None),不得静默给 0——0 会被下游当成
    # 「这一轮是空的」而算出 0/0 或把比值抬到无穷,那是把「没量到」伪装成「量到 0」。
    chk("无轮次结构返回 None(不适用),不静默给 0",
        turn_metrics(["# 讲义", "", "正文。"]) is None)
    chk("split_turns 对无轮次输入同样返回 None",
        split_turns(["## 概念 1 · 一", "正文。"]) is None)

    # 真实样本 RBL 复现规格记录的数。规格 §Further Notes 复算表钉了三个值:
    #   批改轮 RBL = 1205,`> 解：` 行前净字 = 220,比例 = 18.26%。
    # 样本本身不入库(outputs/ 含真实学员数据,且 CI 读不到),所以把该轮**逐字内嵌**
    # 成夹具——不是「等价片段」,是同一段文本:少一个字这三个数就对不上。
    # 期望值来自规格记录,不由被测函数生成(否则是照代码再算一遍的同义反复)。
    _GRADE = (
        "## 轮次 2 —— 批改与解析\n"
        "\n"
        "**不对。** 分母是 x³ 不是 x，所以答案不是 0；更关键的是，你把只对乘积成立的替换用在了减法上。\n"
        "\n"
        "先定位错在哪一步。tan x ~ x 与 sin x ~ x 这两句都没错，但等价无穷小替换的作用范围是**乘积因子**，不是加减项。两个量各自与 x 只差一个高阶小量，一相减，一阶项先互相抵消，剩下的全是那个高阶小量——你把它当成 0 扔掉了，而决定这道题结果的恰恰是你扔掉的那部分。所以第一步不是替换，是把分子化成乘积。\n"
        "\n"
        "③ 答案：\n"
        "\n"
        "> 解：分子提公因式 sin x，得 tan x − sin x = sin x (1/cos x − 1) = sin x (1 − cos x)/cos x。\n"
        ">\n"
        "> 当 x→0 时 cos x→1 而不是 0，它不是无穷小，先把它从分母里单独摘出来：原式 = lim [sin x (1 − cos x) / (x³ cos x)] = lim [sin x (1 − cos x) / x³] · lim (1/cos x)。\n"
        ">\n"
        "> lim (1/cos x) = 1，故原式 = lim sin x (1 − cos x) / x³。\n"
        ">\n"
        "> 此时分子是两个因子相乘，逐个替换才成立：sin x ~ x；1 − cos x ~ x²/2（依据 1 − cos x = 2sin²(x/2) ~ 2·(x/2)² = x²/2）。\n"
        ">\n"
        "> 代入得原式 = lim [x · (x²/2)] / x³ = lim (x³/2) / x³ = 1/2。\n"
        ">\n"
        "> 验算：tan x = x + x³/3 + o(x³)，sin x = x − x³/6 + o(x³)，相减得 x³/3 + x³/6 + o(x³) = x³/2 + o(x³)，除以 x³ 取极限仍是 1/2，与上式一致。\n"
        ">\n"
        "> 结论：lim(x→0) (tan x − sin x) / x³ = 1/2。\n"
        "\n"
        "- 给分点量表：①把分子化成乘积 sin x (1 − cos x)/cos x（2 分）；②只用 sin x ~ x、1 − cos x ~ x²/2 对乘积因子做替换（2 分）；③得出 1/2（1 分）；合计 5 分（训练量表，非官方细则）。\n"
        "\n"
        "对照你的卷面：第①点完全没做，分子从头到尾停在减法形态，这是这道题唯一的分水岭；第②点规则你背得出来，却用在了不成立的场景里；第③点结论因此跟着错。三处错误其实是同一处。\n"
        "\n"
        "这类错不是不会极限，是**规则记得对、适用条件记错**。所以补的办法不是再刷十道同型题，而是把判据换成一句能立刻说出口的话：看到分子或分母是加减，先问一句「相减的两项一阶会不会抵消」，会抵消就先化乘积，或者展开到足够阶再说。\n"
        "\n"
        "下一题同型，只动一个条件：分母从 x³ 换成 x⁴，其余不变，求 lim(x→0) (tan x − sin x) / x⁴。先别算，先说结论会变成什么、为什么，再动笔。\n"
        "\n"
        "## 附录\n"
        "\n"
        "附录正文不计入任何一轮。\n"
    )
    _gl = _GRADE.split("\n")
    _g_turn = turn_metrics(_gl)
    chk("批改样本切出 1 轮(附录不另成轮)", _g_turn is not None and len(_g_turn) == 1)
    chk("规格记录:批改轮 RBL = 1205", _g_turn[0]["rbl"] == 1205)
    _g_off = answer_offset(_gl, _g_turn[0]["start"], _g_turn[0]["end"])
    chk("规格记录:`> 解：` 行前净字 = 220", _g_off == 220)
    chk("规格记录:比例 = 18.26%",
        ("%.2f%%" % (100.0 * _g_off / _g_turn[0]["rbl"])) == "18.26%")
    chk("答案框在引用块内仍计入 RBL", _g_turn[0]["rbl"] > _g_off)
    # 锚点不取 `③ 答案：`:该口径会得到 215(规格 §Further Notes 记录),不是 220。
    chk("锚点取 `> 解：` 而非 `③ 答案：`(后者是 215)", _g_off != 215)

    # 反证:把引用块从 RBL 里摘掉,1205 立刻对不上(证明「计引用块」不是可选项)。
    _no_quote = sum(len(l.strip()) for l in _gl
                    if l.strip() and not HEADING_LINE_RE.match(l)
                    and not l.strip().startswith(">"))
    chk("反证:摘掉引用块后 RBL 不再是 1205(引用块确实被计入)", _no_quote != 1205)
    chk("反证:摘掉引用块后 RBL 明显变小", _no_quote < 1205)

    # answer_offset 的「不适用」路径:出题轮没有答案框交付标识,必须返回 None,
    # 不得返回 0(0 会让 J2 算出 0% 的假达标——答案压根还没给)。
    _ASK = (
        "## 轮次 1 —— 出题\n"
        "\n"
        "求极限 lim(x→0) (tan x − sin x) / x³。\n"
        "\n"
        "## 附录\n"
    )
    _al = _ASK.split("\n")
    _a_turn = turn_metrics(_al)
    chk("出题轮无答案框时 answer_offset 返回 None(不适用)",
        answer_offset(_al, _a_turn[0]["start"], _a_turn[0]["end"]) is None)
    chk("出题轮 RBL 仍可量", _a_turn[0]["rbl"] > 0)

    # ㉔ 退出码:0=无 E / 1=有 E / 2=用法或路径错误
    with tempfile.TemporaryDirectory() as td:
        d0 = Path(td) / "ok"
        d0.mkdir()
        (d0 / "a.md").write_text(FIX_OK, encoding="utf-8")
        bad_encoding = Path(td) / "bad-encoding"
        bad_encoding.mkdir()
        (bad_encoding / "bad.md").write_bytes(b"\xff\xfe\xfa")
        chk("Markdown 非法 UTF-8 结构化失败", main([str(bad_encoding)]) == 1)
        d1 = Path(td) / "bad"
        d1.mkdir()
        (d1 / "a.md").write_text(FIX_LEDGER, encoding="utf-8")
        chk("退出码 0(无 E)", main([str(d0)]) == 0)
        chk("退出码 1(有 E)", main([str(d1)]) == 1)
        chk("退出码 2(路径不存在=未测)", main([str(Path(td) / "不存在")]) == 2)
        chk("退出码 3(缺参数=未进入判据)", main([]) == 3)
        d2 = Path(td) / "img"
        (d2 / "assets").mkdir(parents=True)
        (d2 / "assets" / "ok.svg").write_text("<svg/>", encoding="utf-8")
        md_ok = FIX_BOX_OKSEG + "图：assets/ok.svg（示意）\n"
        md_dead = FIX_BOX_OKSEG + "![](assets/missing.svg)\n"
        chk("图存在时不报死链",
            len(codes(check_text(md_ok, "ok.md", base_dir=d2), "E-IMG-DEADLINK")) == 0)
        chk("图缺失报 E-IMG-DEADLINK",
            len(codes(check_text(md_dead, "dead.md", base_dir=d2), "E-IMG-DEADLINK")) == 1)
        md_code = FIX_BOX_OKSEG + "示例：`图：assets/missing.svg` 这样写\n"
        chk("行内 code span 里的图示例不误报死链",
            len(codes(check_text(md_code, "code.md", base_dir=d2), "E-IMG-DEADLINK")) == 0)

        # 票 67:Markdown 图片 alt 里的「图：」是结论文字,不是图引用路径。
        # W-READER-ALT 恰恰要求 alt 写成「图型:一句话结论」,流程图/结构图 100% 命中。
        md_alt_ok = FIX_BOX_OKSEG + "![流程图:先删不可行项,再排序](assets/ok.svg)\n"
        chk("alt 含「图：」且图存在时不报死链",
            len(codes(check_text(md_alt_ok, "altok.md", base_dir=d2),
                      "E-IMG-DEADLINK")) == 0)
        md_alt_dead = FIX_BOX_OKSEG + "![流程图:先删不可行项,再排序](assets/missing.svg)\n"
        r_alt_dead = codes(check_text(md_alt_dead, "altdead.md", base_dir=d2),
                           "E-IMG-DEADLINK")
        chk("alt 含「图：」且图真缺失时仍报 1 条,消息指向路径不指向 alt",
            len(r_alt_dead) == 1 and "assets/missing.svg" in r_alt_dead[0][4]
            and "先删不可行项" not in r_alt_dead[0][4])
        md_prose_missing = FIX_BOX_OKSEG + "图：assets/missing.svg\n"
        chk("正文「图：路径」死链照报(修复不得靠删正则)",
            len(codes(check_text(md_prose_missing, "prose.md", base_dir=d2),
                      "E-IMG-DEADLINK")) == 1)
        md_both = FIX_BOX_OKSEG + "图：assets/missing.svg 与 ![流程图:结论](assets/ok.svg)\n"
        r_both = codes(check_text(md_both, "both.md", base_dir=d2), "E-IMG-DEADLINK")
        chk("同行两种写法各归各:只报正文那条死链",
            len(r_both) == 1 and "assets/missing.svg" in r_both[0][4])
        # 反向边界(Standards 轴 P1):图片语法区间必须整段排除,但正文写法不能因此被吞
        md_bare = FIX_BOX_OKSEG + "![图：assets/missing.svg]\n"
        chk("残缺图片语法(无 path)里的图:不报,也不把 alt 当路径",
            len(codes(check_text(md_bare, "bare.md", base_dir=d2),
                      "E-IMG-DEADLINK")) == 0)
        md_ref = FIX_BOX_OKSEG + "![图：assets/missing.svg][r]\n"
        chk("引用式图片语法里的图:不报,也不把 alt 当路径",
            len(codes(check_text(md_ref, "ref.md", base_dir=d2),
                      "E-IMG-DEADLINK")) == 0)
        md_after = FIX_BOX_OKSEG + "![图:结论](assets/ok.svg) 之后正文 图：assets/missing.svg\n"
        chk("图片语法之后的正文写法仍生效(排除只限区间内)",
            len(codes(check_text(md_after, "after.md", base_dir=d2),
                      "E-IMG-DEADLINK")) == 1)
        (d2 / "dead.md").write_text(md_dead, encoding="utf-8")
        chk("入口目录校验能命中图死链(退出码 1)", main([str(d2)]) == 1)
        (d2 / "assets" / "bad.svg").write_bytes(b"\xff\xfe\xfa")
        (d2 / "bad-svg.md").write_text(FIX_BOX_OKSEG + "![](assets/bad.svg)\n", encoding="utf-8")
        chk("SVG 非法 UTF-8 结构化失败", main([str(d2 / "bad-svg.md"), "--reader"]) == 1)

        # ── 票 66:图检查不得被「像不像讲义」的 gate 挡住 ──
        # 结构不全的讲义最需要查图;gate 的正当动机(别把冷读记录/台账当讲义)只该挡文案类规则。
        d3 = Path(td) / "gate-outside"
        (d3 / "assets").mkdir(parents=True)
        (d3 / "assets" / "bad.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" width="40" height="20">'
            '<text x="1" y="9" font-size="8px">x</text></svg>', encoding="utf-8")
        gate_out = ("# 第 1 节 · 示例\n\n正文一句。\n\n"
                    "![流程图:先删不可行项,再排序](assets/bad.svg)\n")
        r_out = codes(check_text(gate_out, "gate-outside.md", base_dir=d3, reader=True),
                      "W-READER-SVG")
        chk("gate 外侧(无概念单元/速览/回看索引)的坏图仍报 W-READER-SVG",
            len(r_out) == 1)
        gate_in = gate_out + ("\n## 本节速览\n\n| 要解决的问题 | 一句话结论 | 用在哪 |\n"
                              "|---|---|---|\n| 甲 | 乙 | 丙 |\n")
        r_in = codes(check_text(gate_in, "gate-inside.md", base_dir=d3, reader=True),
                     "W-READER-SVG")
        chk("A/B 断言组:仅多一个 ## 本节速览 时图检查结论一致",
            len(r_out) == 1 and len(r_in) == 1 and r_out[0][4] == r_in[0][4])
        (d3 / "assets" / "bad-read.svg").write_bytes(b"\xff\xfe\xfa")
        (d3 / "read.md").write_text(gate_out.replace("assets/bad.svg", "assets/bad-read.svg"),
                                    encoding="utf-8")
        chk("gate 外侧的非 UTF-8 SVG 必须报 E-IMG-READ",
            len(codes(check_text((d3 / "read.md").read_text(encoding="utf-8"), "read.md",
                                 base_dir=d3, reader=True), "E-IMG-READ")) == 1)
        chk("E-IMG-READ 不被 gate 吞掉(端到端 rc=1)",
            main([str(d3 / "read.md"), "--reader"]) == 1)

        # 「跳过」必须以可判定形式说出来,不得输出「通过:无违规项」。
        d4 = Path(td) / "ledger"
        d4.mkdir()
        (d4 / "ledger.md").write_text("# 台账\n\n今天学了甲。\n", encoding="utf-8")
        skip_probe = []
        findings_skip = check_text("# 台账\n\n今天学了甲。\n", "ledger.md",
                                   base_dir=d4, reader=True, skips=skip_probe)
        chk("gate 关闭时登记被跳过的规则码(非图检查)",
            bool(skip_probe) and not any("IMG" in c or "SVG" in c or "ALT" in c
                                         or "CAPTION" in c for c in skip_probe))
        chk("gate 关闭时不报任何 reader 图检查/文案检查",
            not [f for f in findings_skip if f[1].startswith(("W-READER", "E-IMG-READ"))])
        skip_probe2 = []
        check_text(gate_out, "gate-outside.md", base_dir=d3, reader=True, skips=skip_probe2)
        chk("gate 关闭但有图时,非图规则仍登记跳过",
            set(skip_probe2) == set(skip_probe))

        # ── 图引用两种写法都要查(Spec 轴 P1-1)──
        # has_image_ref 认得出「图:路径」,check_image_rules 也必须查它,
        # 否则探针与检查脱节:认得出图、却不查那张图。
        (d3 / "assets" / "bad-read2.svg").write_bytes(b"\xff\xfe\xfa")
        prose_md = "# 第 1 节 · 示例\n\n正文一句。\n\n图：assets/bad-read2.svg\n"
        (d3 / "prose.md").write_text(prose_md, encoding="utf-8")
        chk("gate 外侧的「图：路径」非 UTF-8 也报 E-IMG-READ",
            len(codes(check_text(prose_md, "prose.md", base_dir=d3, reader=True),
                      "E-IMG-READ")) == 1)
        chk("「图：路径」的 E-IMG-READ 不被 gate 吞掉(端到端 rc=1)",
            main([str(d3 / "prose.md"), "--reader"]) == 1)
        prose_bad = "# 第 1 节 · 示例\n\n正文一句。\n\n图：assets/bad.svg\n"
        chk("gate 外侧的「图：路径」坏 SVG 也报 W-READER-SVG",
            len(codes(check_text(prose_bad, "prosebad.md", base_dir=d3, reader=True),
                      "W-READER-SVG")) == 1)

        # ── 图注检查的坐标系与豁免(票 68)──
        # 文档自己会写「`![](x.svg)` 这样引用」。ALT/SVG 走 vis 已豁免,
        # 图注若仍走原始行就会漏出来——两处必须同一坐标系。
        # 各用例共用一张「真图+正确图注」作前置:has_image_ref 读 vis 判「有没有图」,
        # 只有 code span 的文档会被判成无图、整套图检查不执行,用例就恒过了(假闸口)。
        (d3 / "assets" / "ok.png").write_bytes(b"\x89PNG\r\n\x1a\n")
        img_ok = "![流程图:先删不可行项,再排序](assets/ok.png)\n\n- 图注：图下一句话结论。\n"
        img_head = "# 第 1 节 · 示例\n\n正文一句。\n\n" + img_ok + "\n"
        span_probe = "写法示例：`![](assets/bad.svg)` 这样引用。\n"
        span_md = img_head + span_probe
        # 自防护:夹具退化(真图被删)会让下面 code span 那条重新恒过而无人报警。
        # 这里钉死「探针确实认得出图」,夹具一退化就先红。
        span_lines = span_md.splitlines()
        span_vis, span_fence = compute_visible(span_lines)
        chk("夹具前置:图检查确实被触发(防夹具退化成恒过)",
            ltw_typography.has_image_ref(span_lines, span_vis, span_fence))
        r_span = codes(check_text(span_md, "span.md", base_dir=d3, reader=True),
                       "W-READER-CAPTION")
        chk("code span 里引述的图片语法不报 W-READER-CAPTION", len(r_span) == 0)
        img_findings = check_text(img_head, "img.md", base_dir=d3, reader=True)
        chk("同一份含真图的文档里,真图也不会被误报",
            len(codes(img_findings, "W-READER-CAPTION")) == 0)
        # 这张真图对上述断言承重(它决定 has_image_ref 为真)。只判 CAPTION 的话,
        # 文件被当废文件清掉也不会红,故在此钉死「真图确实落盘且无死链」。
        chk("夹具前置:真图确实落盘可供图检查(防被当废文件清掉)",
            (d3 / "assets" / "ok.png").exists()
            and len(codes(img_findings, "E-IMG-DEADLINK")) == 0)
        fenced_md = img_head + "```markdown\n![](assets/bad.svg)\n```\n"
        chk("围栏代码块里的图片不报 W-READER-CAPTION",
            len(codes(check_text(fenced_md, "fenced.md", base_dir=d3, reader=True),
                      "W-READER-CAPTION")) == 0)
        table_md = img_head + "| 写法 | 说明 |\n|---|---|\n| ![](assets/bad.svg) | 示例 |\n"
        chk("表格内图片不报 W-READER-CAPTION",
            len(codes(check_text(table_md, "table.md", base_dir=d3, reader=True),
                      "W-READER-CAPTION")) == 0)
        # 反向:删掉图注必须照报,且只报真图那条(code span 不得凑数)。
        missing_md = img_head.replace("- 图注：图下一句话结论。\n", "") + span_probe
        r_missing = codes(check_text(missing_md, "missing.md", base_dir=d3, reader=True),
                          "W-READER-CAPTION")
        chk("真图缺图注仍恰报 1 条,code span 不凑数", len(r_missing) == 1)

        # ── 票 69:可见正文的定界符扫描必须以渲染真值为准 ──
        # 真值全部来自 GitHub /markdown(mode=gfm) 实测,不是照 CommonMark 推的:
        # 正文里的转义反引号是字面文本;code span 内转义不生效、只认等长 run;
        # 落单的反引号/美元符号是字面,不得吞掉该行余下正文。
        # 旧实现把这四件事全判反,"$35/学生/年" 这类正文会被整段抹白而漏报。
        def vis_of(line):
            return compute_visible([line])[0][0]

        chk("票 69 正文转义反引号是字面,不成 code span",
            "foo" in vis_of(r"普通文本 \`foo` 结束")
            and r"`foo`" in vis_of(r"普通文本 \`foo` 结束"))
        chk("票 69 转义反引号两侧的可见正文不被吞掉",
            vis_of(r"普通文本 \`foo` 结束 ![](assets/ok.svg) 尾巴")
            == r"普通文本 \`foo` 结束 ![](assets/ok.svg) 尾巴")
        chk("票 69 code span 内转义不生效:反斜杠反引号照样闭合",
            vis_of(r"| `写法：\`![](assets/ok.svg)\` 如此` （code span） | x |")
            .count("![](assets/ok.svg)") == 1)
        # 判别式:等长 run 闭合后,收尾的 `` 也应被抹白;若被内部单反引号提前闭合,
        # 收尾 `` 会漏成可见正文——用收尾 run 是否残留来区分,比只看图片名更硬。
        chk("票 69 双反引号 span 不被内部单反引号提前闭合",
            "``" not in vis_of("x ``a`b`` y")
            and "``" not in vis_of("| `` `![](assets/ok.svg)` `` | x |"))
        chk("票 69 六反引号等长配对整段抹白",
            "![](assets/ok.svg)" not in vis_of(r"`````` ![](assets/ok.svg) ``````"))
        chk("票 69 落单反引号是字面,不吞该行余下正文",
            vis_of(r"落单的反引号 ` 在句中。") == r"落单的反引号 ` 在句中。")
        chk("票 69 双反引号 span 里的违规字符仍被抹白",
            "→" not in vis_of(r"用 ``→`` 表示箭头。"))
        chk("票 69 转义美元符号是字面,不成公式",
            vis_of(r"价格 \$5 到 \$9 结束。") == r"价格 \$5 到 \$9 结束。")
        chk("票 69 落单美元符号不吞该行余下正文",
            vis_of(r"学区付费约 $35/学生/年 结束") == r"学区付费约 $35/学生/年 结束")
        chk("票 69 真行内公式仍整段抹白",
            "x^2" not in vis_of(r"公式 $x^2$ 结束。")
            and "结束" in vis_of(r"公式 $x^2$ 结束。"))
        chk("票 69 开侧 $ 紧跟空白使该处不成公式(与 GitHub 一致)",
            r"$ x$" in vis_of(r"公式 $ x$ 结束。"))
        chk("票 69 闭合 $ 前的空白使该处不成公式(与 GitHub 一致)",
            r"$x $" in vis_of(r"公式 $x $ 结束。"))
        chk("票 69 闭合 $ 后紧跟数字使该处不成公式(与 GitHub 一致)",
            r"$x$5" in vis_of(r"价格 $x$5 结束。"))
        # 不变量:抹白只换字符不换长度,否则 check_caption 的 ln[m.end():] 会错位。
        for probe in (r"| `![](a.svg)` | x |", r"用 ``→`` 表示。",
                      r"价格 \$5 到 \$9 结束。"):
            chk("票 69 可见正文与原文等长: " + probe,
                len(vis_of(probe)) == len(probe))
        # 跨行 $$ 块的起点行与续行都必须等长(旧实现两处都返回空串,长度会错位)。
        for start_line, rest, expect_open in (
                ("> 说明$$", None, True),
                ("$$", None, True),
                ("文字 $$", "后续 $$", True),
                ("文字 $$ $$ 之后", None, False)):
            block_lines = [start_line] + ([rest] if rest is not None else [])
            block_vis, _bf = compute_visible(block_lines)
            # 前三例真跨行(block_open 生效),末例同行闭合——两者都须等长。
            chk("票 69 块公式行与原文等长(跨行起点): " + start_line,
                len(block_vis[0]) == len(block_lines[0]))
            if rest is not None:
                chk("票 69 块公式行与原文等长(跨行续行): " + rest,
                    len(block_vis[1]) == len(block_lines[1]))
        # 第二入口:breaks_inline 也必须走同一套规则,否则同一缺陷要被修两次。
        # 框体行须带引用前缀,breaks_inline 走 box_body 取正文。
        chk("票 69 breaks_inline 不再把转义反引号当未闭合定界符",
            not breaks_inline([r"> 解:用 \` 表示反引号。"], [0])
            and breaks_inline([r"> 解:用 \\` 表示反引号。"], [0]))
        chk("票 69 breaks_inline 仍抓真拆断的公式",
            breaks_inline(["> 解:先算 $x=", "> 2$ 再代入。"], [0, 1]))
        # 票 69 code review P0:字面美元符号不得判成 E-BOX-WRAP(假阳性回归)。
        # "$5-$9" 这类正文在 BASE 上不报;修复过程中一度被 breaks_inline 误判成拆断。
        for literal in ("> 价格 $5-$9 之间。", "> 区间 $5 到 $9。",
                        "> 学费 $35/年 与 $50/年。"):
            chk("票 69 字面美元符号不判拆断: " + literal,
                not breaks_inline([literal], [0]))
        chk("票 69 真被换行截断的公式仍报拆断(行内只剩悬空 $)",
            breaks_inline(["> 解:先算 $x=", "> 2$ 再代入。"], [0, 1]))
        chk("票 69 breaks_inline 仍抓真拆断的 code span",
            breaks_inline(["> 解:见 `x", "> y` 结束。"], [0, 1]))
        # ── 票 97:效果报告排除名单 ──
        # 效果报告(materials/效果报告-<课程名>.md)住在讲义目录里,但它不是讲义:
        # 没有概念单元、没有五要素、没有答案框。旧实现在这里**静默返回「通过:无违规项」**
        # ——那不是「检查通过」,是「根本没检查」。这组用例钉死三件事:
        #   ① 报告不被当讲义扫(不产生五要素类 E);
        #   ② 报告缺要素时不得打印「通过」,必须打印「已跳过 N 个文件(不在讲义校验范围)」;
        #   ③ 退出码语义不变(跳过 ≠ 通过,但也没变成失败:0 仍是 0)。
        import contextlib
        import io

        def _run_main(args):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = main(args)
            return rc, buf.getvalue()

        d5 = Path(td) / "materials"
        d5.mkdir()
        # 缺五要素的效果报告:若被当讲义扫,必然出 E-REQ-MISSING;排除后应零命中。
        report_md = ("# 效果报告:测试课程\n\n"
                     "- 结课绝对水平:得分 18/25(按契约默认 4/5)\n\n"
                     "## 延迟保持\n- 判定:未测(理由:第 30 天回填)\n\n"
                     "## 元认知校准\n- 判定:未测(理由:第 30 天回填)\n\n"
                     "## 证据指针\n- 判定:未测(理由:第 30 天回填)\n")
        (d5 / "效果报告-测试课程.md").write_text(report_md, encoding="utf-8")
        rc5, out5 = _run_main([str(d5)])
        chk("效果报告不被当讲义扫(缺五要素不报 E-REQ-MISSING)", rc5 == 0)
        chk("效果报告不被当讲义扫(零逐条结果)", "[E]" not in out5)
        chk("效果报告缺要素时不得打印「通过」", "通过" not in out5)
        chk("跳过必须显式说出来(已跳过 N 个文件)", "已跳过" in out5 and "个文件" in out5)
        chk("跳过措辞指明「不在讲义校验范围」", "不在讲义校验范围" in out5)
        chk("排除不改退出码语义(跳过仍 rc=0)", rc5 == 0)
        # ② 同一目录里**真正的讲义**照旧被校验:排除只挡形状命中的文件,不挡整目录。
        (d5 / "01-示例.md").write_text(FIX_LEDGER, encoding="utf-8")
        rc5b, out5b = _run_main([str(d5)])
        chk("同一 materials/ 目录里的讲义照旧被校验(排除不误伤)",
            rc5b == 1 and "E-LEDGER-RESIDUE" in out5b)
        chk("有讲义违规时不打印「通过」", "通过:无违规项" not in out5b)
        # ③ 显式点名单个效果报告也走同一判据(按形状排除,不按调用方式排除)
        rc5c, out5c = _run_main([str(d5 / "效果报告-测试课程.md")])
        chk("显式传单个效果报告文件同样被排除", rc5c == 0 and "通过" not in out5c)
        # ④ 排除名单可扩展:换一个课程名(前缀命中)仍然生效,不是写死文件名
        (d5 / "效果报告-另一门课.md").write_text(report_md, encoding="utf-8")
        d6 = Path(td) / "materials2"
        d6.mkdir()
        (d6 / "效果报告-另一门课.md").write_text(report_md, encoding="utf-8")
        rc6, out6 = _run_main([str(d6)])
        chk("排除名单按前缀可扩展(不写死单个文件名)",
            rc6 == 0 and "已跳过" in out6 and "通过" not in out6)
        # ⑤ 夹具前置(实测得出的,不是推的):效果报告被当讲义扫时**一条都不会报**——
        #    它没有概念单元、没有答案框,所有讲义规则都走不到。这正是「假绿」的机制:
        #    不是「查了没问题」,是「压根没查」。若这一条变红,说明报告开始能命中讲义规则,
        #    上面「不打印通过」的断言就失去了测对象,必须先复核夹具。
        chk("夹具前置:效果报告被当讲义扫时零命中(假绿的机制本身)",
            check_text(report_md, "效果报告-测试课程.md", base_dir=d5) == [])
        # ⑥ 牙齿证明:同一个检查器对报告里的违规字符**确实会报**——
        #    否则「零命中」可能只是检查器眼瞎,排除名单就成了给瞎子戴墨镜。
        chk("夹具前置:检查器对报告类文本确实有牙齿(denylist 字符照报)",
            any(f[1] == "W-UNICODE-CHAR"
                for f in check_text(report_md.replace("4/5", "4/5 → 已达"),
                                    "效果报告-测试课程.md", base_dir=d5)))

    # --metrics 的命令行行为:量到了 rc=0 / 量不了 rc=2(不静默给 0)
    with tempfile.TemporaryDirectory() as td_m:
        dm = Path(td_m)
        (dm / "turn.md").write_text(_FIX_TURN, encoding="utf-8")
        (dm / "noturn.md").write_text("# 讲义\n\n正文。\n", encoding="utf-8")
        def _run_metrics(args):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = main(args)
            return rc, buf.getvalue()
        rc_t, out_t = _run_metrics([str(dm / "turn.md"), "--metrics"])
        chk("--metrics 有轮次时 rc=0", rc_t == 0)
        chk("--metrics 打印轮次与 RBL/VBL 数值",
            "RBL=24" in out_t and "VBL=4" in out_t)
        chk("--metrics 读不出轮次时不打印「通过」", "通过" not in out_t)
        rc_n, out_n = _run_metrics([str(dm / "noturn.md"), "--metrics"])
        chk("--metrics 无轮次结构 rc=2(未测，不是量到 0)", rc_n == 2)
        chk("--metrics 无轮次时显式写「不适用」", "不适用" in out_n)
        chk("--metrics 无轮次时不得给出 0 值冒充数值", "RBL=0" not in out_n)

        # 与讲义校验共用同一排除判据:效果报告不该被当成待量材料。
        # 两条路径各写一份排除名单,就会出现「校验跳过、度量照量」的分歧。
        (dm / "效果报告-测试课程.md").write_text(_FIX_TURN, encoding="utf-8")
        # 被排除的文件量不出东西 → 走 env_error 的 untested 通道(stderr 结构化 JSON),
        # 与「无轮次结构」同一档:没量到 ≠ 量到 0。
        _buf_err = io.StringIO()
        with contextlib.redirect_stderr(_buf_err):
            rc_e, out_e = _run_metrics([str(dm / "效果报告-测试课程.md"), "--metrics"])
        chk("--metrics 对效果报告走同一排除判据", "不在度量范围" in _buf_err.getvalue())
        chk("--metrics 排除后不给数值", "RBL=24" not in out_e)
        chk("--metrics 排除后按未测退出(rc=2)", rc_e == 2)


    # ㉕ 场景声明 --scene 与 W-RUBRIC-SCENE(票 143)
    # 三条边界必须各有一条断言:命中(lecture/handout 报)/ 不命中(grading 不报)/
    # 不声明(行为与引入本参数前逐条一致)。判据来源:规格 U-D3-c 与 US4「平时练习
    # 不被打分打断」;期望值写死在这里,不由被测函数生成。
    _sc_lecture = check_text(FIX_RUBRIC_OK, "sc-lecture.md", scene="lecture")
    chk("--scene lecture + 给分点量表 → 报 W-RUBRIC-SCENE",
        len(codes(_sc_lecture, "W-RUBRIC-SCENE")) == 1)
    # 先取长度再取 [0]:反证时若本条变红,不得因空列表索引而中断后续用例
    # (中断会让"只有一条红"看起来像"其余都对",那是测试自己制造的假绿)。
    _sc_hits = codes(_sc_lecture, "W-RUBRIC-SCENE")
    chk("W-RUBRIC-SCENE 是 W 级、不阻断(无 E)",
        len(_sc_hits) == 1 and _sc_hits[0][0] == "W"
        and not [f for f in _sc_lecture if f[0] == "E"])
    _sc_handout = check_text(FIX_RUBRIC_OK, "sc-handout.md", scene="handout")
    chk("--scene handout + 给分点量表同样报 W-RUBRIC-SCENE",
        len(codes(_sc_handout, "W-RUBRIC-SCENE")) == 1)
    _sc_grading = check_text(FIX_RUBRIC_OK, "sc-grading.md", scene="grading")
    chk("--scene grading(备考型)+ 量表 → 不报 W-RUBRIC-SCENE",
        not codes(_sc_grading, "W-RUBRIC-SCENE"))
    chk("--scene grading 下该文件仍零 E/W", _sc_grading == [])
    # 指针行(提到「给分点量表」但无分值/合计)不是量表体,三种场景都不报
    _sc_pointer = FIX_RUBRIC_OK.replace(
        "- 给分点量表：①移项（2分）；②求根（3分）；合计 5 分（训练量表，非官方细则）",
        "- 给分点量表见题组文件（本轮不打分）。")
    chk("指针行不是量表体:不声明与 lecture 均不报 W-RUBRIC-SCENE",
        not codes(check_text(_sc_pointer, "sc-ptr.md"), "W-RUBRIC-SCENE")
        and not codes(check_text(_sc_pointer, "sc-ptr.md", scene="lecture"),
                      "W-RUBRIC-SCENE"))
    # 场景边界:不声明时与引入本参数前**逐条一致**(不是「大致一样」)
    chk("不声明 --scene 时同文件零违规(默认不启用场景判据)",
        check_text(FIX_RUBRIC_OK, "sc-none.md") == [])
    chk("不声明 --scene 时 W-RUBRIC-SOURCE 结论原样保留、且不冒 W-RUBRIC-SCENE",
        not codes(check_text(FIX_RUBRIC_NOSRC, "sc-src.md"), "W-RUBRIC-SCENE")
        and len(codes(check_text(FIX_RUBRIC_NOSRC, "sc-src.md"),
                      "W-RUBRIC-SOURCE")) == 1)
    # 两条判据互不代偿:量表合计错(有 E)也照样报 W-RUBRIC-SCENE
    _sc_badsum = check_text(FIX_RUBRIC_BAD, "sc-badsum.md", scene="lecture")
    chk("量表合计错误不豁免 W-RUBRIC-SCENE(两条各判各的)",
        len(codes(_sc_badsum, "E-RUBRIC-SUM")) == 1
        and len(codes(_sc_badsum, "W-RUBRIC-SCENE")) == 1)

    # ㉖ J2 位置判据(票 143;仅 --scene grading)
    # 样本 _GRADE 是规格记录的那一轮**逐字内嵌**(RBL 1205 / 偏移 220),期望值来自
    # 规格 §Further Notes 的复算,不由被测函数生成。
    _j2 = []
    _j2_findings = check_text(_GRADE, "j2-grade.md", scene="grading", j2=_j2)
    chk("--scene grading 跑出 J2 数值:恰 1 条", len(_j2) == 1)
    chk("J2 结论与规格记录对上:1205 / 220 / 18.26% 达标",
        _j2[0]["verdict"] == "pass" and _j2[0]["rbl"] == 1205
        and _j2[0]["offset"] == 220
        and ("%.2f%%" % (100.0 * _j2[0]["ratio"])) == "18.26%")
    chk("J2 行文本含 18.26% 与「达标」", "18.26%" in format_j2(_j2[0])
        and "达标" in format_j2(_j2[0]))
    # 「J2 不产生 findings」的正确断言是**与不声明的结果逐条相等**,不是"零 findings":
    # 样本自身有 1 条 W-UNICODE-CHAR(第 29 行的 → 在正文行),它跟 J2 无关。
    # 断言零 findings 会把这个无关的既有 W 一起否掉,那是断言写错,不是判据有牙。
    # 顺带把「J2 没有 E」钉死:它没有错误码,退出码只由 E 决定。
    chk("J2 不产生任何 findings(与不声明场景逐条相等,且无 E)", 
        _j2_findings == check_text(_GRADE, "j2-grade.md")
        and not [f for f in _j2_findings if f[0] == "E"])
    _j2_none = []
    check_text(_GRADE, "j2-none.md", j2=_j2_none)
    chk("不声明 --scene 时 J2 根本不跑(j2 保持为空)", _j2_none == [])
    _j2_lect = []
    check_text(_GRADE, "j2-lect.md", scene="lecture", j2=_j2_lect)
    chk("--scene lecture 不启用 J2", _j2_lect == [])
    # 「不适用」不是「通过」:两种豁免都要出现「不适用」措辞,且 verdict 是 na 不是 pass
    _J2_SHORT = "## 轮次 1 —— 批改\n\n判词一句。\n\n③ 答案：\n\n> 解：$x=2$。\n"
    _j2_short = []
    check_text(_J2_SHORT, "j2-short.md", scene="grading", j2=_j2_short)
    chk("RBL < 160 记「不适用」不判(短样本比例无意义)",
        len(_j2_short) == 1 and _j2_short[0]["verdict"] == "na"
        and "不适用" in format_j2(_j2_short[0])
        and "下限" in format_j2(_j2_short[0]))
    _J2_EXEMPT = ("## 轮次 1 —— 批改\n\n③ 不适用（纯概念）\n\n"
                  + "这一轮是纯概念讲解，没有答案框，正文补足一百六十字以上以便越过 RBL 下限。" * 5
                  + "\n\n> 解：这里即便出现交付标识也不判。\n")
    _j2_ex = []
    check_text(_J2_EXEMPT, "j2-exempt.md", scene="grading", j2=_j2_ex)
    chk("命中 THIRD_EXEMPT_RE 记「不适用」不判(纯概念本就不给答案框)",
        _j2_ex and all(n["verdict"] == "na" for n in _j2_ex)
        and "不适用" in format_j2(_j2_ex[0]))
    _j2_noturn = []
    check_text("# 讲义\n\n正文。\n", "j2-noturn.md", scene="grading", j2=_j2_noturn)
    chk("无轮次结构记「不适用」,不得当成达标",
        len(_j2_noturn) == 1 and _j2_noturn[0]["verdict"] == "na"
        and "不适用" in format_j2(_j2_noturn[0]))
    # 判据有牙齿:答案远在 3/4 之后必须判「超线」——否则 18.26% 达标只是「永远达标」
    _J2_LATE = ("## 轮次 1 —— 批改\n\n" + "判词。" * 90 + "\n\n③ 答案：\n\n> 解：$x=2$。\n")
    _j2_late = []
    check_text(_J2_LATE, "j2-late.md", scene="grading", j2=_j2_late)
    chk("答案落在 3/4 之后判「超线」(判据不是永远达标)",
        len(_j2_late) == 1 and _j2_late[0]["verdict"] == "fail"
        and _j2_late[0]["ratio"] > J2_MAX_RATIO
        and "超线" in format_j2(_j2_late[0]))

    # 命令行层:--scene 真的接上了,且 J2 不改变退出码
    with tempfile.TemporaryDirectory() as td_s:
        ds = Path(td_s)
        (ds / "grade.md").write_text(_GRADE, encoding="utf-8")
        (ds / "rubric.md").write_text(FIX_RUBRIC_OK, encoding="utf-8")

        def _run_scene(args):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = main(args)
            return rc, buf.getvalue()

        rc_g, out_g = _run_scene([str(ds / "grade.md"), "--scene", "grading"])
        chk("--scene grading 命令行:J2 行打印出 18.26%", "18.26%" in out_g)
        chk("--scene grading 命令行:J2 不改变退出码(rc=0)", rc_g == 0)
        chk("有 J2 行时不打印「通过:无违规项」", "通过:无违规项" not in out_g)
        rc_l, out_l = _run_scene([str(ds / "grade.md"), "--scene", "lecture"])
        chk("--scene lecture 命令行:不跑 J2(无 [J2] 行)", "[J2]" not in out_l)
        rc_r, out_r = _run_scene([str(ds / "rubric.md"), "--scene", "lecture"])
        chk("--scene lecture 命令行:量表文件报 W-RUBRIC-SCENE 且 rc=0",
            "W-RUBRIC-SCENE" in out_r and rc_r == 0)
        rc_d, out_d = _run_scene([str(ds / "rubric.md")])
        chk("不声明 --scene:同一文件零违规、打印「通过」(行为未变)",
            rc_d == 0 and "通过:无违规项" in out_d and "W-RUBRIC-SCENE" not in out_d)
        # 非法场景值走用法错误(rc=3),不得静默降级成「未声明」
        try:
            rc_bad = main([str(ds / "grade.md"), "--scene", "review"])
        except SystemExit as exc:          # UsageParser 以 SystemExit(3) 收口
            rc_bad = exc.code
        chk("--scene 非法值按用法错误退出(rc=3),不静默当未声明", rc_bad == 3)

    # ㉗ J4 篇幅告警(票 143;--scene 任一轮型;告警,不是闸口)
    # 期望值来自三份已落盘回放的**实测 VBL**(见 J4_BASELINE_VBL 注释的复跑命令与
    # outputs/probe-*/transcript.md 的 --metrics 输出),不由被测函数生成。
    # 断言分三层:基线数值对得上实测 / 判据真的会告警 / 不产生错误码与退出码变化。
    chk("J4 三条轮型基线齐全(lecture/grading/handout)",
        set(J4_BASELINE_VBL) == set(SCENE_CHOICES))
    chk("J4 基线取实测值:lecture 2455 / grading 502 / handout 1279",
        (J4_BASELINE_VBL[SCENE_LECTURE], J4_BASELINE_VBL[SCENE_GRADING],
         J4_BASELINE_VBL[SCENE_HANDOUT]) == (2455, 502, 1279))
    # 度量不新造:同一份文本上 J4 报的 VBL 必须与 vbl() 逐轮相等(等价于 compute_visible
    # 口径),否则就是悄悄另写了一套度量。
    # _gl / _g_turn 是上面 J2 段切好的同一份逐字样本,这里直接复用:J4 报的 VBL
    # 必须与 turn_metrics 的 VBL 逐轮相等,不等就说明它另写了一套度量。
    _j4g = j4_notes(_gl, "j4-grade.md", SCENE_GRADING)
    chk("J4 复用 vbl():数值与 turn_metrics 的 VBL 逐轮相等",
        len(_j4g) == len(_g_turn)
        and all(a["vbl"] == b["vbl"] for a, b in zip(_j4g, _g_turn)))
    chk("J4 只按轮型取基线:grading 轮用 502,不套用 lecture 的 2455",
        all(n["baseline"] == 502 for n in _j4g))
    chk("J4 等于基线时**不**告警(样本自身不红)", 
        all(n["verdict"] == "pass" for n in _j4g))
    # 反向:同一段文本换 lecture 轮型(基线 2455)更不会告警——证明「按轮型」真的在取
    _j4l = j4_notes(_gl, "j4-grade.md", SCENE_LECTURE)
    chk("同一轮换 lecture 轮型不告警(基线更大)", 
        all(n["verdict"] == "pass" for n in _j4l))
    # 告警路径:把正文撑到超基线×1.5,必须转 warn——否则「只按轮型取基线」等于没有判据
    # 1000 ×「讲正文。」= 4000 字可见正文,超 lecture 基线×1.5 = 3682.5。
    # 取值由基线反推:少于 3683 字这条反证会假绿(见验收记录的「基线调小后转红」)。
    _j4_big = ("## 轮次 1 —— 讲授\n\n" + "讲正文。" * 1000 + "\n")
    _j4b = j4_notes(_j4_big.split("\n"), "j4-big.md", SCENE_LECTURE)
    chk("J4 超基线 ×1.5 → 转 warn(判据真的会告警)",
        len(_j4b) == 1 and _j4b[0]["verdict"] == "warn"
        and _j4b[0]["vbl"] > _j4b[0]["limit"])
    chk("J4 告警措辞是「超基线」而非 J2 的「超线」(两者处置强度不同)",
        "超基线" in format_j4(_j4b[0]) and "超线" not in format_j4(_j4b[0]))
    # 不适用路径:无轮次结构时必须是 na,不得给 0 或直接通过
    _j4na = j4_notes("# 讲义\n\n正文。\n".split("\n"), "j4-noturn.md", SCENE_HANDOUT)
    chk("J4 无轮次结构 → na(不给 0、不算通过)",
        len(_j4na) == 1 and _j4na[0]["verdict"] == "na"
        and "不适用" in format_j4(_j4na[0]))
    # 与 J2 同一红线:J4 不进 findings、不改变退出码、不冒错误码
    _j4f = []
    _j4j = []
    # 这条守的是「J4 自己不产码」,不是「整份文本零告警」——后者是另一件事:
    # 票 147 的 W-LONGLINE 会命中这份 4000 字单行夹具(它本来就该命中)。
    # 所以改成更忠实的断言:开/关 --scene 两份 findings **逐条相同**,
    # 且其中不含任何 E——J4 只往 j4 列表写结论,不许碰 findings。
    _j4_base = check_text(_j4_big, "j4-big.md")
    _j4_find = check_text(_j4_big, "j4-big.md", scene=SCENE_LECTURE,
                          j2=_j4j, j4=_j4f)
    chk("J4 告警不新增任何错误码(与不声明 --scene 时逐条相同)",
        _j4_find == _j4_base and not [f for f in _j4_find if f[0] == "E"])
    chk("J4 结论单独走 j4 列表、不混进 findings", len(_j4f) == 1)
    _j4_none = []
    check_text(_j4_big, "j4-none.md", j4=_j4_none)
    chk("不声明 --scene 时 J4 根本不跑(j4 保持为空)", _j4_none == [])

    # 命令行层:J4 真的接上了,且不改变退出码
    with tempfile.TemporaryDirectory() as td_j4:
        dj = Path(td_j4)
        (dj / "big.md").write_text(_j4_big, encoding="utf-8")
        (dj / "small.md").write_text(_GRADE, encoding="utf-8")

        def _run_j4(args):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = main(args)
            return rc, buf.getvalue()

        rc_b, out_b = _run_j4([str(dj / "big.md"), "--scene", "lecture"])
        chk("--scene lecture 命令行:J4 行打印出「超基线」", "[J4]" in out_b
            and "超基线" in out_b)
        chk("--scene lecture 命令行:J4 告警不改变退出码(rc=0)", rc_b == 0)
        chk("有 J4 行时不打印「通过:无违规项」", "通过:无违规项" not in out_b)
        rc_s, out_s = _run_j4([str(dj / "small.md"), "--scene", "grading"])
        chk("--scene grading 命令行:同一文件同时打印 [J2] 与 [J4]",
            "[J2]" in out_s and "[J4]" in out_s)
        rc_n2, out_n2 = _run_j4([str(dj / "big.md")])
        chk("不声明 --scene 命令行:不跑 J4(无 [J4] 行)", "[J4]" not in out_n2)
        chk("不声明 --scene 命令行:退出码不变(rc=0)", rc_n2 == 0)

    print(("OK " if ok else "FAIL ") + "verify_explanation --selftest")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
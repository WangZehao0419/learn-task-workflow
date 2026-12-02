# 教学法条款「重复与漂移」清单（只读清点）

> **本文件所在目录被 `.gitignore` 第 21 行 `docs/research/` 忽略，不入库、不随仓库分发。**本清单是一次性的本地清点产物；其中任何需要长期引用、写进技能正文或对外承诺的事实，必须另行转入已入库文件（`SKILL.md` / `references/` / `CREDITS.md` / `contracts/`），否则会随本地环境丢失。清点原则：只读，未改动任何其他文件，未 git 提交；所有结论指到 `file:line`，未查证处写「未核实」。

清点范围：`SKILL.md`、`CREDITS.md`、`README.md`、`references/*.md`（15 册）、`references/disciplines/*.md`（12 包）、`references/subjects-*.md`（7 包）、`evals/*.md`（含 `coldread-packet.md` 的 SKILL 镜像）、`contracts/*.json`。`docs/research/`、`docs/specs/` 只作交叉核对，不计入副本数（本目录本身即被忽略）。

---

## 一、汇总表

| 家族 | 副本数 | 完整判据处 | 指针处 | 状态 | 最全副本位置 |
|---|---:|---:|---:|---|---|
| 1 工作样例先于出题 / 示范先行 | 19 | 3（含 1 镜像） | 11 | 一致 | `SKILL.md:50` |
| 2 自我解释「为什么」 | 8 | 1 | 5 | 一致（触发点分层） | `references/teaching.md:293` |
| 3 反馈层级（禁自我层） | 7 | 2 | 4 | 一致 | `references/teaching.md:187` |
| 4 支架渐撤与撤架阈值 | 18 | 4 | 9 | **冲突** | `references/handout-layout.md:692–701` |
| 5 交错（blocked→interleaved） | 9 | 1 | 8 | 一致 | `references/assessment.md:166–167` |
| 6 迁移题与掌握判定 | 12 | 0 | 12 | **漂移** | `references/handout-layout.md:305`（另一半在 `assessment.md:47`） |
| 7 概念探测（R56 / elicit） | 5 | 1 | 3 | 单点 | `references/teaching.md:73–82` |
| 8 目内新概念预算 4 / 密度 7±2 | 7 | 1 | 3 | **冲突** | `references/workflow.md:183` |

> 「完整判据」= 该处单独读即可判定某次输出是否违规；「指针/提及」= 只给别名、编号或「见某册」，离开被指处不可判定。

---

## 二、逐家族明细

### 家族 1 · 工作样例先于出题 / 示范先行 / 先教后练

| 位置 | 原文（≤20 字） | 类型 |
|---|---|---|
| `SKILL.md:45` | 「示范：先完整做一遍给学员看」 | 定义 |
| `SKILL.md:50` | 「对该目出任何题之前，必须已经示范过」 | **完整判据**（①–⑤ + 教法固定：示范→补步→独立） |
| `SKILL.md:87` | 「唯一事实源见 references/teaching.md」 | 指针 |
| `SKILL.md:88` | 「逐目分块、示范先行、反馈时机」 | 指针 |
| `evals/coldread-packet.md:59` | 「示范：先完整做一遍」 | 镜像（=SKILL:45） |
| `evals/coldread-packet.md:64` | 「出任何题之前…必须已经示范过」 | **完整判据**（SKILL:50 镜像） |
| `README.md:3` | 「先教后练、判分四态」 | 提及 |
| `references/teaching.md:279` | 「不做先测后教、不做前置测」 | **完整判据**（默认序列） |
| `references/teaching.md:328` | 「先给完整工作样例…再叠加三型」 | 完整（动作级） |
| `references/teaching.md:333` | 「完整示例为必选项…不得直接出题」 | 条件判据（零基础/入门 + 解题型） |
| `references/teaching.md:334` | 「不得替代首次完整呈现」 | 完整（选用规则） |
| `references/teaching.md:402` | 「新内容默认先看完整示范再练习」 | 提及 |
| `references/handout-layout.md:200` | 「完整示范（或补全）→ 配对练习」 | 完整（四段支架） |
| `references/handout-layout.md:425` | 「每个新概念至少 1 道完整示范例」 | 完整（讲义层） |
| `references/ops.md:181` | 「不能推出「第二次必撤示例」」 | 边界 |
| `references/subjects-language.md:119` | 「规则先行…完整示范句，再进练习」 | 学科复述 |
| `CREDITS.md:207` | 「示范先行 / 工作样例…」 | 指针 |
| `CREDITS.md:236` | 「小步/示范/检查（handout-layout）」 | 指针 |
| `docs/adr/0001-teaching-product-first.md:10` | 「先教后练、进度落盘」 | 提及（已入库） |

**判定：一致。** 判据形态统一（先完整示范 → 补步 → 独立），差异只在颗粒度（redline / 六拍 / 讲义四段）。**唯一需要保留的例外**是概念探测（见家族 7），它自己声明了豁免。

### 家族 2 · 自我解释「为什么」（说出关键步依据）

| 位置 | 原文（≤20 字） | 类型 |
|---|---|---|
| `references/teaching.md:293` | 「首次独立成功…说清关键步依据」 | **完整判据**（只此一次、不落盘、不每题追问） |
| `references/handout-layout.md:201` | 「关键步自解释…≤3 个/节，不判分」 | 完整（讲义生成动作） |
| `references/handout-layout.md:349` | 「遮住③、保留②，解释为什么这一步」 | 完整（操作化） |
| `references/teaching.md:107` | 「这一步为什么先算它？」 | 相邻（教师提问，非学员自解释） |
| `references/subjects-science.md:155` | 「独立完成 + 说出每步依据」 | 学科判据（同时是撤架信号） |
| `references/subjects-math.md:21` | 「说出关键步的理由（SOLO 关联）」 | 学科验收天花板 |
| `references/disciplines/physics.md:57` | 「独立完成并说出每一步物理依据」 | 学科复述 |
| `CREDITS.md:232` | 「自我解释…Bisra 2018」 | 指针 |
| `CREDITS.md:220` | 「深度契约…自我解释方向」 | 指针 |

**判定：一致（触发点分层）。** 对话轮=首次独立成功时一次；讲义=每节 ≤3 个关键步；学科=验收天花板。三处措辞不同但无互斥。**注意**：`handout-layout.md:201` 的「≤3 个/节」与 `teaching.md:293` 的「只此一次」计的是不同对象（讲义动作 vs 对话追问），若合并正本需写清适用范围，否则会被读成数值冲突。

### 家族 3 · 反馈层级

| 位置 | 原文（≤20 字） | 类型 |
|---|---|---|
| `references/teaching.md:42` | 「只落任务层/过程层/自我调节层，禁用自我层」 | **完整判据** |
| `references/teaching.md:187` | 「三问组织…禁用自我层空泛表扬」 | **完整判据**（含改过程性表扬） |
| `references/teaching.md:249` | 「不写空泛表扬、不混入判分台账」 | 动作级 |
| `references/teaching.md:312` | 「温暖只放过程反馈…不做人格表扬」 | 动作级 |
| `references/teaching.md:400` | 「不在空泛自我层表扬」 | 提及（人设） |
| `CREDITS.md:214` | 「反馈三问…禁自我层」 | 指针 |
| `CREDITS.md:120` | 「self 层（夸人）几乎无效且有害」 | 指针（证据） |

**判定：一致。** 现行规则只有「禁自我层 + 落三层」，**没有**「必须 ≥ process-level」这条更硬的表述——该表述只出现在 `docs/research/instructional-design-learning-science-executable.md:214/368/410`（研究稿，gitignored，非现行规则）。若要把「≥ process-level」立为判据，须新写入已入库文件。

### 家族 4 · 支架渐撤与撤架阈值（**冲突**）

| 位置 | 原文（≤20 字） | 类型 |
|---|---|---|
| `references/teaching.md:40` | 「独立正确率稳定 ≥70–80% 即停发完整样例」 | **完整判据**（含「跨新 KP 重置」） |
| `references/teaching.md:316` | 「支架选择与渐撤（按证据，T08）」 | 小节锚 |
| `references/teaching.md:320` | 「有独立成功证据 → 渐退」 | 原则（无数值） |
| `references/teaching.md:321` | 「第二次仍不会 → 继续给支架」 | 完整（反向判据） |
| `references/teaching.md:335` | 「不按出现次数硬撤」 | **完整判据（与计数式相反）** |
| `references/teaching.md:336` | 「伺服持续 >90% → 可跳过样例」 | **完整判据（阈值 3）** |
| `references/handout-layout.md:678` | 「L2…伺服 70–90%」 | 判定证据（支持级） |
| `references/handout-layout.md:679` | 「L3…伺服 >90%、跨会话持续正确」 | 判定证据 |
| `references/handout-layout.md:692` | 「L1：连续 2 次独立成功（可同会话）→L2」 | **完整判据（阈值 2）** |
| `references/handout-layout.md:693` | 「L2：伺服 >90% + 跨会话 →L3」 | **完整判据** |
| `references/handout-layout.md:696` | 「L3：连续 2 次跨会话独立成功」 | **完整判据** |
| `references/handout-layout.md:698` | 「L1→L2 是支架渐退」 | 说明 |
| `references/handout-layout.md:701` | 「第二次仍不会 → 继续给支架」 | 完整（反向判据） |
| `references/ops.md:181` | 「不能推出「第二次必撤示例」」 | 边界 |
| `references/subjects-math.md:158` | 「稳定在七到八成即停发完整样例」 | 学科复述（阈值 1 的重复） |
| `references/subjects-science.md:155` | 「达到即撤完整样例，不按课时硬撤」 | 学科复述（无数字） |
| `CREDITS.md:118` | 「≥70–80% 即撤指导」 | 指针 |
| `CREDITS.md:208` | 「专长反转…熟练度升高后支架优势缩小」 | 指针 |
| `CREDITS.md:165` | 「支架 fading 补充」 | 指针 |

**判定：冲突。** 同一个决策点（何时停发完整样例 / 何时升支持级）并存三个判据形态：**连续 2 次独立成功**（`handout-layout.md:692/696`）、**≥70–80% 独立正确率**（`teaching.md:40` + `subjects-math.md:158` + `CREDITS.md:118`）、**>90% 伺服**（`teaching.md:336` + `handout-layout.md:679/693`）。且 `teaching.md:335`/`ops.md:181` 明写「不按出现次数硬撤」，与 `handout-layout.md:692` 的计数式直接相反。三者之间没有任何换算关系或优先级声明。`docs/research/threshold-provenance-audit.md:58–75` 已记录同一现象（交叉核对一致，但该文件不入库、不能当正本）。

### 家族 5 · 交错（blocked → interleaved）

| 位置 | 原文（≤20 字） | 类型 |
|---|---|---|
| `references/assessment.md:164` | 「分块与交错切换」 | 小节锚 |
| `references/assessment.md:166` | 「习得期…同型分块练」 | **完整判据（前半）** |
| `references/assessment.md:167` | 「独立解题开始成功 → 切为交错混练」 | **完整判据（切换条件）** |
| `references/assessment.md:168` | 「切换时序为推断级」 | 证据等级声明 |
| `references/subjects-math.md:42` | 「独立解题成功率稳定后…混排两类以上旧题型」 | 学科复述 + 指针 |
| `references/subjects-humanities.md:48` | 「概念对比、案例、机制复述三类混排」 | 学科复述（无指针） |
| `references/subjects-medicine.md:47` | 「机制题、病例题、鉴别题混排」 | 学科复述（无指针） |
| `references/subjects-science.md:44` | 「概念、计算、图像三类混排」 | 学科复述（无指针） |
| `references/subjects-skill.md:121` | 「一旦动作稳定，改为随机混排」 | 学科复述（技能域版本） |
| `references/subjects-skill.md:60` | 「只分块不混排…两段都要走」 | 反模式表 |
| `CREDITS.md:209` | 「分块 → 交错切换判据（assessment；workflow）」 | 指针（**含悬空指针：`workflow.md` 全文无「交错」**） |
| `CREDITS.md:160` | 「分块→交错切换判据的补充」 | 指针 |

**判定：一致。** 切换条件语义统一（习得期分块 → 独立成功/动作稳定后交错），无相互矛盾的数值。**两处需要拍板的事实**：① **没有任何一处把交错限定在「高度易混 KP 对」**——最接近的是 `handout-layout.md:585` 的「对比辨析卡：一对易混概念」，那是讲义卡型、不是交错规则；`assessment.md:167` 只说「迫使学员区分适用条件」，属于隐含意图而非限定条件。② `CREDITS.md:209` 的 `workflow.md` 指向悬空（疑似从已合并册遗留）。

### 家族 6 · 迁移题与掌握判定（**漂移**）

| 位置 | 原文（≤20 字） | 类型 |
|---|---|---|
| `references/handout-layout.md:200` | 「评估例/迁移（新情境）」 | 结构（四段支架末段） |
| `references/handout-layout.md:305` | 「独立完成迁移/评估任务…算独立证据」 | **判据（迁移=执行证据）** |
| `references/handout-layout.md:695` | 「L3：检索或迁移失败 →L2」 | **判据（迁移=降级触发）** |
| `references/assessment.md:47` | 「比例 + 关键能力独立通过 + 复述 → 达标」 | **完整判据（闸口不含迁移）** |
| `references/assessment.md:227` | 「关键能力独立通过与复述通过是底线」 | 完整（闸口底线，同样不含迁移） |
| `references/assessment.md:135` | 「>90% → 加难（去提示/迁移题）」 | 判据（迁移=难度工具） |
| `references/assessment.md:172` | 「不进节闸口分母、不计入伺服样本」 | **判据（加练迁移不计闸口）** |
| `references/assessment.md:174` | 「迁移的判据是结构可见，不是做对就算」 | **判据（迁移自身的判分口径）** |
| `references/assessment.md:114` | 「迁移情境…以变式为默认」 | 提及（复习变式） |
| `references/workflow.md:301` | 「迁移综合测验」 | 提及（S5 结课类型） |
| `references/workflow.md:306` | 「按目标量表判定」 | 判据（S5 闸口，非节闸口） |
| `CREDITS.md:117` | 「优势主要在迁移测验」 | 指针 |

**判定：漂移。** 同一个「迁移题」在仓库里承担四种互不统属的角色：四证之一/执行证据（`handout-layout.md:305`）、支持级降级触发（`:695`）、难度伺服加难工具（`assessment.md:135`）、明确不计闸口的可选加练（`assessment.md:172`）。而**节闸口的完整定义（`assessment.md:47`、`:227`）里根本没有迁移**，也没有任何一处声明「迁移不进闸口」或「迁移是闸口必要条件」——这是缺失，不是矛盾，故判漂移而非冲突。`handout-layout.md:362`（「每项至少一次…迁移/判定」）是备课核查项，不是判分闸口。

### 家族 7 · 概念探测（R56 / elicit）

| 位置 | 原文（≤20 字） | 类型 |
|---|---|---|
| `references/teaching.md:73` | 「概念探测（elicit，不计分，R56）」 | 小节锚 |
| `references/teaching.md:77` | 「触发（软默认）…零基础跳过」 | **完整判据（触发）** |
| `references/teaching.md:78` | 「①探测 ②冲突 ③反驳式讲授」 | **完整判据（三步）** |
| `references/teaching.md:79` | 「默认开放短答…干扰项取 R42」 | 完整（形态） |
| `references/teaching.md:80` | 「不受「先教后练」约束（该条管判分题域）」 | **完整判据（豁免声明）** |
| `references/teaching.md:31` | 「先探测旧直觉（R56…不计分）」 | 指针（概念行） |
| `SKILL.md:88` | 「概念探测见 references/teaching.md」 | 指针 |
| `evals/coldread-packet.md:102` | 同 `SKILL.md:88` | 镜像 |
| `CREDITS.md:221` | 「概念探测（elicit→冲突→反驳式）R56」 | 指针 + 证据 |

**判定：单点。** 完整协议只有 `teaching.md:73–82` 一处，其余全是指针或镜像。**该条自带对家族 1 的豁免声明**（`:80`），是全家清单里唯一显式写入的例外。

### 家族 8 · 目内新概念预算 4 / 呈现密度 7±2（**冲突**）

| 位置 | 原文（≤20 字） | 类型 |
|---|---|---|
| `references/workflow.md:183` | 「新概念+新记号超过 4 个 → 拆目」 | **完整判据（硬规则，4±1）** |
| `references/handout-layout.md:277` | 「概念 5–7；程序 3–5 个决策点」 | 判据（自称「不是闸口」） |
| `references/handout-layout.md:278` | 「workflow 的「~7 个概念」只适用概念型」 | **指针（悬空：workflow 现文为 4±1，无「~7」）** |
| `references/handout-layout.md:1113` | 「一次呈现的节点 ≤7±2」 | 判据（图） |
| `references/handout-layout.md:1190` | 「信息元素 ≤7±2，超过先分组」 | 判据（图） |
| `references/data.md:194` | 「最多 5–7 条」（记忆日志） | 判据（不同对象） |
| `CREDITS.md:191` | 「7±2 / 4±1…阈值根源」 | **指针（把两数并列为同一根源）** |

**判定：冲突。** 三个数值（4 / 5–7 / 7±2）管着同一族「工作记忆承载」决策，且对象有重叠：`workflow.md:183` 规定「目内新概念 >4 → 拆目」，`handout-layout.md:277` 规定「概念单元 5–7」，一个 6 概念的单元在 `:183` 违规、在 `:277` 合规。同时 `CREDITS.md:191` 把 Miller 7±2 与 Cowan 4±1 并列为同一条规则的「阈值根源」，而它标注的两条规则（节点 ≤7±2、列表 ≤7 项）实际用的都是 7±2，真正用 4 的 `workflow.md:183` 反而不在该行覆盖范围内——归因错位。`handout-layout.md:278` 指向的「~7 个概念」在现行 `workflow.md` 中**不存在**（悬空指针）。

---

## 三、必须由人拍板的冲突（只列真正互斥的）

1. **撤样例判据二选一**：`references/teaching.md:40`「≥70–80% 即停发完整样例」 vs `references/handout-layout.md:692`「连续 2 次独立成功方可 L1→L2」——同一动作两个判据，无优先级。
2. **计数式 vs 表现式直接相反**：`references/handout-layout.md:692/696`（连续 2 次才升级） vs `references/teaching.md:335` + `references/ops.md:181`（「不按出现次数硬撤」「第二次必撤不成立」）。
3. **>90% 与 70–80% 无法同时成立**：`references/teaching.md:336`（>90% 才可跳样例）与 `references/teaching.md:40`（70–80% 已停发完整样例）之间缺一档换算；`handout-layout.md:693`（L2→L3 也要 >90%）再叠加一层。
4. **概念预算 4 vs 5–7**：`references/workflow.md:183`（目内 >4 拆目） vs `references/handout-layout.md:277`（概念 5–7）——同一对象两个阈值；`CREDITS.md:191` 又把 4±1 与 7±2 说成同一根源。
5. **迁移题是否进掌握**：`references/handout-layout.md:305`（迁移=独立执行证据）+ `:695`（迁移失败即降级） vs `references/assessment.md:47/227`（闸口三件不含迁移）+ `:172`（迁移加练不计闸口）。
6. **概念探测 vs 永不先测未讲**：`references/teaching.md:78-80`（未讲先问、并声明不受先教后练约束） vs `SKILL.md:50②`（从未讲授的目一律不出题，无豁免）；`CREDITS.md:48/253` 站在 SKILL 一侧（prequestions 不采纳）。

---

## 四、方法与被排除项（可复核）

- 检索方式：`glob` 列目录 + `grep` 正则全仓命中 + `read` 逐行核对原文；每处落点均打开原文件读取，未凭摘要下结论。
- **不计入副本数**：`docs/research/*`、`docs/specs/*`（本目录同属 gitignored 过程文档）；其中 `threshold-provenance-audit.md`、`instructional-design-learning-science-executable.md` 仅作交叉核对。
- **误命中已排除**：`references/disciplines/computing-theory.md:20/28/42`（「线程交错时间线」= 学科图示术语，非交错练习）；`references/routing.md:11/70`（scaffold-exercises 技能名，非支架渐撤）；`references/subjects-computing.md:44`（Parsons 打乱代码行）。
- **未核实**：`contracts/rules.json` 只定义 `gates.min_ratio=2/3`、`final_ratio=4/5`、`restatement.keypoints=2`，与家族 4 的三个阈值均无映射关系；是否存在仓库外的口径（如发布版说明）未核实。

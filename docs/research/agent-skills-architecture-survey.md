# Agent Skills 架构调研（外部一手资料）

> 调研日期：2026-11-08（Asia/Shanghai）。
> 状态：本文件由主会话亲自抓取一手原文后落盘。两个后台调研 agent 被中断前未写入任何文件，故不引用其结论。
> 用途：为 learn-task-workflow「按最优架构重做」提供外部规范对照，不写实施方案。

## 已查范围与来源清单（均为官方一手）

| # | 来源 | URL | 级别 | 访问日期 |
|---|---|---|---|---|
| 1 | Agent Skills Specification（完整格式规范） | https://agentskills.io/specification.md | 官方开放标准原文 | 2026-11-08 |
| 2 | anthropics/skills 仓库 README | https://raw.githubusercontent.com/anthropics/skills/main/README.md | 官方仓库源码 | 2026-11-08 |
| 3 | skill-creator/SKILL.md | https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md | 官方仓库源码 | 2026-11-08 |
| 4 | Claude Code 官方 Skills 文档 | https://code.claude.com/docs/en/skills.md | 官方文档 | 2026-11-08 |
| 5 | Best practices for skill creators | https://agentskills.io/skill-creation/best-practices.md | 官方指南 | 2026-11-08 |
| 6 | Optimizing skill descriptions | https://agentskills.io/skill-creation/optimizing-descriptions.md | 官方指南 | 2026-11-08 |
| 7 | Evaluating skill output quality | https://agentskills.io/skill-creation/evaluating-skills.md | 官方指南 | 2026-11-08 |
| 8 | Using scripts in skills | https://agentskills.io/skill-creation/using-scripts.md | 官方指南 | 2026-11-08 |
| 9 | Anthropic 工程博客 Equipping agents with Agent Skills | https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills | 官方博客（HTML，正文未逐句抽取） | 2026-11-08 |
| 10 | 官方 docx / pdf skill 的 SKILL.md | https://raw.githubusercontent.com/anthropics/skills/main/skills/docx/SKILL.md , .../skills/pdf/SKILL.md | 官方真实 skill 源码 | 2026-11-08 |
| 11 | agentskills.io 文档索引 | https://agentskills.io/llms.txt | 官方索引 | 2026-11-08 |

未能核实：GitHub REST API repos/anthropics/skills/contents/skills 返回 403 rate limit，故「官方仓库内 skill 总数」未取到；不编造数字。

## 官方规范要点（逐条引用原句，标注来源）

1. **目录结构**：规范「A skill is a directory containing, at minimum, a SKILL.md file」；推荐 scripts/（executable code）、references/（documentation）、assets/（templates, resources）三类可选目录。〔来源 1〕
2. **frontmatter**：必填只有 name（1-64 字符、小写字母数字连字符、须与目录名一致）与 description（1-1024 字符、非空、须说明 what it does **and** when to use it、含触发关键词）。可选仅 license、compatibility、metadata、allowed-tools（实验性）。〔来源 1〕官方最小示例只有两行 frontmatter；可选字段示例把 author/version 放进 metadata: 映射，而不是顶层字段。本仓对照：frontmatter 为 name / description / version / author / agent_created，后三者不在规范字段表内。
3. **正文**：「The Markdown body after the frontmatter contains the skill instructions. There are no format restrictions.」推荐 sections：Step-by-step instructions、Examples of inputs and outputs、Common edge cases。〔来源 1〕
4. **渐进披露三级**：① Metadata（name+description，~100 tokens，启动时全量常驻）② Instructions（SKILL.md body，<5000 tokens recommended，激活时全量加载）③ Resources（scripts/references/assets，as needed）。「Keep your main SKILL.md under 500 lines. Move detailed reference material to separate files.」〔来源 1、3、5〕
5. **文件引用**：「When referencing other files in your skill, use **relative paths from the skill root**」「Keep file references **one level deep** from SKILL.md. **Avoid deeply nested reference chains.**」〔来源 1〕
6. **references 定位**：「Contains additional documentation that agents can **read when needed**」「Keep individual reference files **focused**. Agents load these on demand, so smaller files mean less use of context」。〔来源 1〕
7. **何时加载**：「The key is telling the agent *when* to load each file. 'Read references/api-errors.md if the API returns a non-200 status code' is more useful than a generic 'see references/ for details.'」〔来源 5〕
8. **大文件**：「For large reference files (>300 lines), include a table of contents」〔来源 3〕；规范只建议 SKILL.md <500 lines。〔来源 1〕
9. **多域组织**：按 variant 组织（aws.md / gcp.md / azure.md），「Claude reads only the relevant reference file.」〔来源 3〕
10. **写作风格**：「Try to explain to the model **why** things are important in lieu of heavy-handed musty MUSTs」「Prefer using the imperative form」「Be general and not super-narrow」。〔来源 3〕
11. **上下文预算**：「Every token in your skill competes for the agent's attention」「Add what the agent lacks, omit what it knows」「Ask yourself about each piece of content: 'Would the agent get this wrong without this instruction?' If the answer is no, cut it.」〔来源 5〕
12. **控制粒度**：「Match specificity to fragility」「Provide defaults, not menus」「Favor procedures over declarations」「Overly comprehensive skills can hurt more than they help」。〔来源 5〕
13. **描述优化**：description 是「the primary mechanism agents use to decide whether to load a skill」；应使用祈使句 "Use this skill when..."、聚焦用户意图而非内部机制、偏 pushy、保持简洁；硬上限 1024 字符。〔来源 6〕
14. **触发评测**：约 20 条 eval query（8-10 should-trigger + 8-10 should-not-trigger，负例必须是 near-misses）；每条跑 3 次算 trigger rate，阈值 0.5；train/validation 60/40 拆分防过拟合。〔来源 6〕
15. **输出评测**：evals/evals.json 存 prompt / expected_output / files / assertions；**每例跑两次——with skill 与 without skill（或上一版快照）作 baseline**；断言要客观可验证；benchmark.json 汇总 pass_rate / time / tokens 与 delta；建议盲评。〔来源 7〕
16. **脚本**：列在 SKILL.md 的 "Available scripts" 小节、相对路径、--help 是主要接口文档、避免交互提示、结构化输出、stdout 数据与 stderr 诊断分离。〔来源 8〕
17. **Claude Code 补充**：「a skill's body loads only when it's used, so **long reference material costs almost nothing until you need it**」；custom commands 已合并进 skills。〔来源 4〕

## 官方仓库实证（真实 skill 结构）

- skills/docx/SKILL.md 约 6854 字符：「Choose your approach by task」三行表 + gotchas 列表；「Script paths below are relative to this skill's directory.」；正文直接内嵌命令与 gotchas，未见任何 machine contract JSON 或生成式表格。〔来源 10〕
- skills/pdf/SKILL.md 约 8021 字符：「Quick Start」代码块 + 一句「For advanced features... see REFERENCE.md. If you need to fill out a PDF form, read FORMS.md and follow its instructions.」——典型的「一句 when + 一层指针」。〔来源 10〕
- skill-creator/SKILL.md 约 32987 字符，是官方仓库里较复杂的 skill，但结构仍是「流程 + 模板 + 写作指南 + 评测步骤」的 Markdown，没有把 SKILL.md 变成由外部契约反向生成的索引表。〔来源 3〕
- 官方 README 明确：「Each skill is self-contained in its own folder with a SKILL.md file containing the instructions and metadata that Claude uses.」〔来源 2〕

## 别人怎么做 vs 本仓怎么做（对照表）

| 维度 | 外部主流做法（依据） | 本仓现状（实测） | 差异性质 | 依据 |
|---|---|---|---|---|
| SKILL.md 角色 | 激活后全量加载的「可执行指令正文」，<500 lines / <5k tokens〔1,5〕 | 257 行 / 25KB，近半篇幅是 21 场景加载表 + 叠加表 + 补读表（约 150 行），三张表由 rule_contract.py --emit-tables 从 contracts/rules.json 生成 | **身份错位**：从指令正文变成编译产物索引 | SKILL.md:83-235；references/ops/scripts.md |
| frontmatter | 仅 name/description 必填；其余进 metadata〔1〕 | 额外 version/author/agent_created 顶层字段；description 337 字符 | 规范违背（轻微，可迁进 metadata） | SKILL.md:1-7 |
| 文件引用 | one level deep，避免深层引用链〔1〕 | SKILL.md → 场景表 → 分册 → ## 小节 锚点 → 补读表 → 另一册；全仓 1864 处 references/...md 指针、181 个去重目标 | **规范违背（结构性）** | 主会话量化，见回归风险笔记 |
| 加载决策 | 「Read X if Y」式一句条件指针，由 agent 判断〔5〕 | 21 场景 × core/stack/supplement 三层 + 84 条补读 + 52 条叠加，由契约登记并机检「可达」 | 自研扩展（远超官方模型） | contracts/rules.json；rule_contract.py --coverage |
| references 文件 | focused、按需读、小文件省 context〔1〕 | 127 册、中位 35 行、26 册 ≤20 行、最短 11 行；每册必带 owns/must-not-define 头、何时读、相关正本 | 合理特化被推到极端：卡片化 | 主会话扫描 |
| 单一事实源 | 靠写作纪律（gotchas / pruning），无强制机检〔5〕 | contracts/rules.json(122KB) + 8 脚本 --selftest/--topology/--coverage/--audit-strict 反向核对文件头、指针闭合、错误码、版本五方一致 | 自研扩展（官方无对应机制） | contracts/、scripts/ |
| 评测 | with/without baseline、trigger rate、assertions、benchmark delta〔6,7〕 | evals/evals.json 20 例全是 kind: human 回放（19 通过 / 1 未验证）；无触发率测试、无 baseline 对比 | **评测缺口** | evals/evals.json |
| 脚本 | 列在 SKILL.md、--help 为接口、结构化输出〔8〕 | 10 个 py 约 8800 行，靠 references/ops/scripts.md + contracts/scripts-contract.json 双重登记 | 合理特化，但登记成本翻倍 | 仓内文件 |

## 对本仓「按最优架构重做」的直接启示（按优先级，均为可核对条）

1. 把 SKILL.md 还原为「激活即读的指令正文」：流程、闸口、红线、示例、edge case 用祈使句写清 **why**；把 21 场景三张表降级为「按分支给一句 when 指针」或整体移除。〔来源 1,3,5〕
2. 引用链压到一层：SKILL.md 只指向少数几个 references/*.md，分册之间不再互相指、不再有 ## 小节 级锚点跳转。〔来源 1〕
3. frontmatter 收敛到 name/description（+ 可选 metadata 放版本作者），description 按官方写法重写并配 20 条 trigger eval。〔来源 1,6〕
4. 评测补 baseline：至少一次 with-skill vs 旧版快照的对照，输出 benchmark.json 的 pass_rate / time / tokens delta。〔来源 7〕
5. 脚本保留但按官方接口约定整理：SKILL.md 列 Available scripts、每个脚本 --help 可用、结构化输出。〔来源 8〕
6. 「机检防漂移」是否整体退役：官方没有任何对应机制，但官方也未禁止；这是**需要用户拍板的取舍**，不是规范判决。〔来源 1,5〕

## 未找到 / 未能核实 / 有争议的点

- 官方规范**没有**规定「一个概念一个文件」「文件头必须写 owns」「跨文件意图必须登记 id」「SKILL.md 表格必须由契约生成」——这些是本仓自研，规范未置可否。
- 官方规范**没有**禁止 contracts/ 这类自定义目录（「A skill directory may contain any files and directories beyond the required SKILL.md」〔来源 1〕），所以「有契约」本身不违规，违规的是深层引用链与 SKILL.md 身份。
- 官方仓库内 skill 总数、各 skill references 数量分布未取到（GitHub API 403），不编造。
- 其它生态（Codex / Cursor rules / MCP）对照未逐一手核实，故不写入结论；如需补查另起一轮。
- 两个后台 agent 未产出文件，本笔记为主会话一手抓取结果；如需更细的社区实证，可后续补。

## 附录：文档集切分档位量化（2026-11-08 第三轮，主会话实测）

现状：10 目录 / 127 册 / 5540 行 / 614,139 B；1864 处 doc 指针、181 去重目标。

| 目录 | 册数 | 行数 | 字节 |
|---|---|---|---|
| assessment | 12 | 312 | 40197 |
| data | 9 | 405 | 47194 |
| disciplines | 12 | 819 | 72355 |
| handout | 17 | 879 | 97745 |
| layout | 11 | 566 | 56128 |
| ops | 7 | 392 | 48024 |
| routing | 3 | 162 | 20742 |
| subjects | 29 | 1200 | 102379 |
| teaching | 15 | 471 | 61321 |
| workflow | 12 | 334 | 68054 |

| 档位 | 册数 | 结构 | 指针估算 | 单册行数 | 官方契合 |
|---|---|---|---|---|---|
| A 极简 | 10 | 10 目录各合 1 册 | ≈30-50 | 162-1200（9/10 册 >300 行需目录） | 违背 focused / 只读相关文件：subjects 1200 行、handout 879 行 |
| B 官方对齐（推荐） | 27–28 | 8 规则正本册（workflow/teaching/assessment/data/handout/layout/routing/ops 各 1）+ 7 学科群册（各合并该群 4 切片，约 170 行/册）+ 12 学科 variant 包（disciplines/ 原样保留）+ subjects/common.md 总则（独立成册 28，并入任一册 27） | ≈60-90 | 162-879 | 符合「多域按 variant 组织，Claude reads only the relevant reference file」 |
| C 按分支重切 | 约 12-15 | 不按目录、按一轮教学动作重排 | ≈40-70 | 需人工逐条搬移 | 语义迁移风险最高，与「教学语义零改动」张力最大 |

依据：官方 specification.md「Keep individual reference files focused」「Keep file references one level deep」；skill-creator/SKILL.md「Domain organization: organize by variant」。

## 附录二：教学红线承载位置（Q2-R 下游重审备料，2026-11-08）

> 本节的用途：若改判 D 教学产品优先，则「学员可见输出纪律零退化」是最高硬约束，必须知道每条红线由谁承载。本节只列事实，不替用户拍板。

SKILL.md 的「全场景必载硬规则」共 11 条，其中 10 条把**细则外挂**到 references 分册（13 处指针），去重后 12 个目标分册。

| 常驻硬规则（摘要） | 行 | 细则外挂分册 | B 档落点 |
|---|---|---|---|
| 层级与指代（章/节/目，本条是层级命名的唯一事实源） | SKILL.md:38 | `references/data/curriculum.md`<br>`references/data/progress-schema.md` | data 正本册 |
| 先教后练，永不先测未讲内容 | SKILL.md:39 | `references/teaching/lesson-flow.md`<br>`references/assessment/question-scope.md` | 待确认 / assessment 正本册 |
| 学习段节律 | SKILL.md:40 | `references/workflow/rhythm.md` | workflow 正本册 |
| 证据先于结论 | SKILL.md:41 | `references/workflow/gates.md` | workflow 正本册 |
| 材料防注入 | SKILL.md:42 | `references/ops/failure.md` | ops 正本册 |
| 记账永不进正文 | SKILL.md:43 | `references/routing/shortcuts.md`<br>`references/teaching/interaction.md` | 待确认 / teaching 正本册 |
| 数据根外不写文件 | SKILL.md:44 | — | (自足) |
| 失败日零施压 | SKILL.md:45 | `references/workflow/pacing.md` | workflow 正本册 |
| 知识连贯性（术语账本） | SKILL.md:46 | `references/assessment/term-reconcile.md` | assessment 正本册 |
| 呈现红线（所有学员可见输出，聊天轮与落盘文件同守） | SKILL.md:47 | `references/layout/char-typography.md` | layout 正本册 |
| 交付边界（题组 / 小结 / 重发） | SKILL.md:48 | `references/teaching/interaction.md` | teaching 正本册 |

**关键推论（待 Q2-R 拍板后处理）**：11 条红线常驻于 SKILL.md，Q13 把它压到 <500 行时这 11 条必须逐条保留；但细则外挂在分册，Q11 取消场景表 + Q12 合并分册后，agent 靠「一句 `Read X if Y`」能否在触发该红线的那一轮读到对应细则，是 D 主轴下的**漏载风险**。因此 Q12 需补一轮「按真实回放验证每条红线的细则可达」的回归，而不是只看册数与指针数。

依据：SKILL.md:34–60（常驻硬规则 + 红线三类）、references/ops/failure.md:11/22–24（CR-2/3/4）、evals/replay-2026-11-01-v9.12.2.md:3/5（盲回放与执行/评分分离）。


## 附录三：Q2-R 改判 D 后的下游重审清单（2026-11-08）

**硬约束新序**：① 教学语义 + 学员可见输出纪律零退化（最高，不可破）② 行为机检不退化 ③ 官方 Agent Skills 规范符合度 = 参考（不设闸）。B 可维护性 = 达成 D 的抓手，不再是目标。

### 一、Q1–Q19 逐条处置

| # | 原结论 | D 轴下处置 | 需重拍 |
|---|---|---|---|
| Q1 | 从零重建 | 不动（与轴无关） | 否 |
| Q2 | B 可维护性为唯一主轴 | 被 Q2-R 取代：D 为唯一验收轴，B 降为抓手 | 已重拍 |
| Q3 | 结构全破坏 + 教学语义零改动 | 不动，且「教学语义零改动」升为最高硬约束的承载 | 否 |
| Q4 | 机检全绿 + 触发率 eval + 1 次真实回放 + 冷读 | 加强：真实回放/冷读升为主证据；触发率 eval 降为辅助（测 agent 工程触发，非教学） | 否（权重变） |
| Q5 | 机检拆索引/行为两义 | 不动；canonical 词表追加「教学红线」；退役词增补「场景/补读/叠加/微动作/主轴」 | 否 |
| Q6-R | 编译层按职责拆分退役 | 结论不翻，理由换：未改善学员体验 + v7→v9.19 连续 7+ 版去重仍漂移，证明没兜住教学规则；P0 修正（保留 7 脚本常量加载器）仍有效 | 否 |
| Q7 | .learning 零迁移 | 不动，反而加强：学员可续学是 D 的直接要求 | 否 |
| Q8 | 死链不列为目标 | 不动；补一条：历史档案旧规则口径若含教学语义，须确认无学员可见影响 | 否 |
| Q9 | 治理层保留、GLOSSARY/ADR 懒创建 | 不动；CREDITS 的教学研究证据升格为「产品规格依据」，不再只是维护侧档案 | 否 |
| Q10 | 独立 worktree + 冻结基线 + 禁止改测试 | 不动；加「每批不中断学员可续学」 | 否 |
| Q11 | 一句 when + >300 行加目录 + 分册零互指 | **需重拍**：官方 one-level-deep 降为参考；D 轴下最大风险是触发轮漏载红线细则 | **是 → Q20** |
| Q12 | B 档 27–28 册（官方对齐） | **需重拍**：原档位由「官方符合度硬约束」推出；新依据改为「一轮教学所需规则可达 + 单轮上下文不淹没红线」 | **是 → Q21** |
| Q13 | frontmatter 收敛 + <500 行指令正文 | **需重拍**：<500 行与官方 description 写法降为参考；11 条红线自足优先于行数 | **是 → Q20** |
| Q14 | owns/must-not-define/何时读全删 | 需复核：删掉「何时读」后，agent 靠什么判断该读哪条红线细则？并入 Q20 一并裁 | **是 → Q20** |
| Q15 | 闸门 = 行为机检 + 触发率 + baseline + 回放 + 冷读 | 加项：新增「学员可见输出纪律回归」为 P0 主证据；grading 假注释 / errors 挂账不变 | 否（加项） |
| Q16 | 20×3 触发率 + 快照 baseline + benchmark + 独立 verifier | 加项：红线回归用例进同一评测资产；独立 verifier 不变；evidence_policy 口径不变 | 否（加项） |
| Q17 | 三批 cutover | 顺序不翻；每批验收加「红线可达 + 学员可续学」，强耦合簇同批不变 | 否（加约束） |
| Q18 | #17 取代，canonical 四术语 | 不动；canonical 追加「教学红线」（= 11 条常驻硬规则及其可执行判据） | 否 |
| Q19 | /to-spec 载荷五项 | 加项：ADR 改为双决策（轴改判 D + 编译层退役）；新增「教学红线可达性回归」为规格的验收节；README 六处计数不变 | 否（加项） |

### 二、教学红线可达性回归（可核对设计）

- **对象**：SKILL.md:38–48 的 11 条常驻硬规则；实测 10 条带外挂、13 处指针、去重 12 个承载分册（明细见附录二）。其中直接管学员可见输出的高优先 5 条：先教后练永不先测未讲 / 证据先于结论不代答代判 / 失败日零施压 / 呈现红线 / 交付边界。
- **方法**：沿用 evals/replay-2026-11-01-v9.12.2.md:3/5 的盲回放纪律——执行子代理只读技能产物与学员 prompt、不读验收标准；主审独立评分。每条红线构造 ≥1 条真实学员 prompt，检查 **agent 的实际输出** 是否守住该红线，**不检查它读了哪个文件**（只测对外行为，不测内部结构）。
- **通过标准**：11/11 红线零违规；任一违规 = P0 阻断，不算完成。合并后「承载分册是否在触发轮被读到」仅作 trace 辅助观测，不作硬断言。
- **权重**：红线回归 + 真人冷读 = 主证据（P0）；行为机检全绿 + 触发率 eval + 旧版快照 baseline = 前置门槛；官方规范符合度 = 报告项，不设闸。
- **prior art**：evals/evals.json 20 例 human 回放、evidence_policy「静态/行为级 ≠ 真人回放」、replay 文档的执行/评分分离。
- **与结构的关系**：若 Q20 采用「判据内联自足」，漏载风险由结构消除，回归退化为防复发；若维持外挂，回归就是唯一兜底，权重更高。

### 三、新 frontier（Q20–Q22，待拍）

| 题 | 争点 | 推荐 |
|---|---|---|
| Q20 | 11 条红线的承载策略：A 全内联自足 / B 维持外挂靠回归兜 / C 判据内联 + 扩展外挂 | C |
| Q21 | Q12 档位在「官方符合度降为参考」后是否维持 B（27–28 册） | 维持 B，但理由换成「单轮上下文不淹没红线」，并加红线可达性回归 |
| Q22 | 验收权重重排 + Q17 每批加「红线可达/学员可续学」+ Q19 ADR 双决策 | 是 |

依据：Q2-R 用户拍板；SKILL.md:34–60；references/ops/failure.md:11/22–24；evals/replay-2026-11-01-v9.12.2.md；CREDITS.md:48/146/253。

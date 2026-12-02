# 教学类 Agent Skills / 插件生态与社区实践（外部调研）

> **调研日期**：2026-11-09（Asia/Shanghai）
> **状态**：已完成一手抓取。所有结论标注来源编号；未能核实的点集中在文末「未核实清单」，不做推测性补全。
> **用途**：为 learn-task-workflow 的架构取舍（纯 prompt + stdlib Python vs MCP server）提供外部证据，不写实施方案。
> **方法论**：只引用官方文档原文、仓库源码、期刊元数据与实验报告原文。二手解读（awesome 列表描述、博客转述）仅作线索，逐条回溯到原始仓库文件或 DOI。凡「流行但证据不足」的判断，必须给出反证来源。

## 已查范围与来源清单

| # | 来源 | URL | 级别 | 访问日期 |
|---|---|---|---|---|
| 1 | Agent Skills Specification | https://agentskills.io/specification.md | 官方标准原文 | 2026-11-09 |
| 2 | Best practices for skill creators | https://agentskills.io/skill-creation/best-practices.md | 官方指南 | 2026-11-09 |
| 3 | Optimizing skill descriptions | https://agentskills.io/skill-creation/optimizing-descriptions.md | 官方指南 | 2026-11-09 |
| 4 | Evaluating skill output quality | https://agentskills.io/skill-creation/evaluating-skills.md | 官方指南 | 2026-11-09 |
| 5 | Using scripts in skills | https://agentskills.io/skill-creation/using-scripts.md | 官方指南 | 2026-11-09 |
| 6 | Claude Platform: Skill authoring best practices | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md | 官方文档（厂商侧，与 #2 不同源） | 2026-11-09 |
| 7 | Claude Code: Extend Claude with skills | https://code.claude.com/docs/en/skills.md | 官方文档 | 2026-11-09 |
| 8 | Anthropic Engineering: Equipping agents with Agent Skills | https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills | 官方博客（2025-10-16） | 2026-11-09 |
| 9 | Anthropic Engineering: Code execution with MCP | https://www.anthropic.com/engineering/code-execution-with-mcp | 官方博客（2025-11-04） | 2026-11-09 |
| 10 | anthropics/skills 仓库目录树与各 `SKILL.md` 原文（raw） | https://api.github.com/repos/anthropics/skills/contents/skills | 官方仓库源码 | 2026-11-09 |
| 11 | skills/`academy-guide/SKILL.md` | https://raw.githubusercontent.com/anthropics/skills/main/skills/academy-guide/SKILL.md | 官方仓库源码 | 2026-11-09 |
| 12 | skills/`discernment-nudge/SKILL.md` | https://raw.githubusercontent.com/anthropics/skills/main/skills/discernment-nudge/SKILL.md | 官方仓库源码 | 2026-11-09 |
| 13 | skills/skill-creator/（`SKILL.md` + `scripts/run_eval.py` + `references/schemas.md`） | https://github.com/anthropics/skills/tree/main/skills/skill-creator | 官方仓库源码 | 2026-11-09 |
| 14 | skills/`pdf/SKILL.md` | https://raw.githubusercontent.com/anthropics/skills/main/skills/pdf/SKILL.md | 官方仓库源码 | 2026-11-09 |
| 15 | skills.sh Agent Skills Directory（排行榜） | https://www.skills.sh | 社区市场（可核对数字） | 2026-11-09 |
| 16 | hesreallyhim/awesome-claude-code README | https://raw.githubusercontent.com/hesreallyhim/awesome-claude-code/main/README.md | 社区聚合 | 2026-11-09 |
| 17 | BehiSecc/awesome-claude-skills README | https://raw.githubusercontent.com/BehiSecc/awesome-claude-skills/main/README.md | 社区聚合 | 2026-11-09 |
| 18 | VoltAgent/awesome-agent-skills README | https://raw.githubusercontent.com/VoltAgent/awesome-agent-skills/main/README.md | 社区聚合 | 2026-11-09 |
| 19 | PatrickJS/awesome-cursorrules README | https://raw.githubusercontent.com/PatrickJS/awesome-cursorrules/main/README.md | 社区聚合 | 2026-11-09 |
| 20 | openclaw/clawhub README | https://raw.githubusercontent.com/openclaw/clawhub/main/README.md | 社区仓库源码 | 2026-11-09 |
| 21 | Li-Evan/Bloom（skills/`bloom-tutor/SKILL.md` + `references/syllabus.md` + README） | https://github.com/Li-Evan/Bloom | 社区仓库源码 | 2026-11-09 |
| 22 | ZeKaiNie/universal-examprep-skill（`SKILL.md` + README） | https://github.com/ZeKaiNie/universal-examprep-skill | 社区仓库源码 | 2026-11-09 |
| 23 | ljx-chase/research-field-onboarding README | https://github.com/ljx-chase/research-field-onboarding | 社区仓库源码 | 2026-11-09 |
| 24 | ankimcp/anki-mcp-server README（53 工具清单） | https://raw.githubusercontent.com/ankimcp/anki-mcp-server/main/README.md | 社区仓库源码 | 2026-11-09 |
| 25 | modelcontextprotocol/servers: src/memory README | https://raw.githubusercontent.com/modelcontextprotocol/servers/main/src/memory/README.md | 官方参考实现 | 2026-11-09 |
| 26 | 54yyyu/zotero-mcp README（含 token 实测表） | https://raw.githubusercontent.com/54yyyu/zotero-mcp/main/README.md | 社区仓库源码 | 2026-11-09 |
| 27 | makenotion/notion-mcp-server README | https://raw.githubusercontent.com/makenotion/notion-mcp-server/main/README.md | 厂商仓库源码 | 2026-11-09 |
| 28 | coddingtonbear/obsidian-local-rest-api README | https://raw.githubusercontent.com/coddingtonbear/obsidian-local-rest-api/main/README.md | 社区仓库源码 | 2026-11-09 |
| 29 | Anki Manual: Deck Options（FSRS 章节） | https://docs.ankiweb.net/manual/deck-options.md | 产品官方文档 | 2026-11-09 |
| 30 | open-spaced-repetition/free-spaced-repetition-scheduler README | https://raw.githubusercontent.com/open-spaced-repetition/free-spaced-repetition-scheduler/main/README.md | 算法官方仓库 | 2026-11-09 |
| 31 | Oreopoulos & Low (2026) One Click Away: AI Tutoring with Khanmigo in a Two-Year School Experiment, EdWorkingPaper 26-1551, DOI 10.26300/kner-hv33 | https://edworkingpapers.com/ai26-1551 | 大样本整群 RCT 原文 | 2026-11-09 |
| 32 | Barnum, M. (2026-04-09) Chalkbeat 对 Sal Khan 的采访 | https://www.chalkbeat.org/2026/04/09/sal-khan-reflects-on-ai-in-schools-and-khanmigo/ | 一手采访 | 2026-11-09 |
| 33 | Bastani et al. (2025) Generative AI without guardrails can harm learning, PNAS, DOI 10.1073/pnas.2422633122 | https://doi.org/10.1073/pnas.2422633122 | 期刊论文（摘要经 Crossref 验证） | 2026-11-09 |
| 34 | Kestin et al. (2025) AI tutoring outperforms in-class active learning, Sci. Rep., DOI 10.1038/s41598-025-97652-6 | https://doi.org/10.1038/s41598-025-97652-6 | 期刊论文 | 2026-11-09 |
| 35 | VanLehn (2011) The Relative Effectiveness of Human Tutoring, Intelligent Tutoring Systems, and Other Tutoring Systems, Educational Psychologist, DOI 10.1080/00461520.2011.611369（摘要取自 ERIC 记录） | https://doi.org/10.1080/00461520.2011.611369 | 元分析综述 | 2026-11-09 |
| 36 | Pashler, McDaniel, Rohrer & Bjork (2008) Learning Styles: Concepts and Evidence, PSPI, DOI 10.1111/j.1539-6053.2009.01038.x；Rohrer & Pashler (2012) Learning Styles: Where's the Evidence?（ERIC 摘要） | https://doi.org/10.1111/j.1539-6053.2009.01038.x | 综述 + 评论 | 2026-11-09 |
| 37 | HN 讨论：AI tutoring with Khanmigo in a two-year school experiment（73 pts / 70 comments） | https://news.ycombinator.com/item?id=49972419 | 社区讨论原文 | 2026-11-09 |
| 38 | 知乎全网检索（中文社区）：AI 家教 / AI 外教 产品拆解 | https://zhuanlan.zhihu.com/p/1974889912252785232 | 中文二手 / 产品侧 | 2026-11-09 |
| 39 | MCP 官方文档：Build with Agent Skills | https://modelcontextprotocol.io/docs/develop/build-with-agent-skills | 官方文档 | 2026-11-09 |

**访问受限、未取到原文的源**：Reddit（403）、PNAS 网页（Cloudflare 挑战，改用 Crossref 摘要）、LessWrong（仅首页可达，GraphQL 需客户端渲染）、Anki 文档 HTML 版（改为抓 .md）。这些不进入结论链。

---

## 一、官方 Agent Skills 生态：教学相关 skill 的真实结构

### 1.1 anthropics/skills 里与「教学」沾边的只有两个，且都不是家教

仓库 skills/ 下共 **19 个目录**（API 实测）：academy-guide、algorithmic-art、brand-guidelines、canvas-design、claude-api、discernment-nudge、doc-coauthoring、docx、frontend-design、internal-comms、mcp-builder、pdf、pptx、skill-creator、slack-gif-creator、theme-factory、web-artifacts-builder、webapp-testing、xlsx〔10〕。

两个最近教学位的，是**行为约束型**而不是**内容生产型**：

- **academy-guide**（7,755 B，单文件，无 references）〔11〕：定位是「回答完问题后补一条 Academy 课程推荐」。它的全部价值在**禁止项**上：Only recommend on a strong match / never invent Academy content / if you have not read the catalog, you do not know what is in it / 最多 2 条。目录不内嵌，改为运行时拉 `catalog.json`，并用 `staleAfter` 时间戳判新鲜度——Trust a fetched file only while the current date is before its `staleAfter` timestamp.
  → **可抄的机制**：把「会过期的外部事实」从 prompt 里剥出去，改成带过期字段的运行时数据源。本技能的「学科包 / 考纲版本」同理会烂在 references 里。
- **discernment-nudge**（10,592 B，单文件）〔12〕：回答后追加 2–3 个**具体到本次答案**的反问，帮用户自查事实 / 推理 / 缺失上下文；at most once per conversation；并列出大量**不该触发**的情形——其中明确包含 Purely educational explanations ... The user is building understanding, not about to make a decision on it。
  → **可抄的机制**：这是「元认知提示」的产品化形态——触发条件写成可判定的排除清单，而不是「在合适的时候提醒」。本技能的十一条红线若改成这种「触发 / 不触发」成对清单，可直接进入 eval。

**结论（可核对）**：截至 2026-11-09，Anthropic 官方仓库**没有任何一个「一对一私人家教 / 系统学习流程」类 skill**。教学位只有「推荐课程」与「事后反问」两个轻量件〔10〕。

### 1.2 真实 skill 的目录形态：references 都只有一层

实测四个官方 skill 的目录结构〔10、14〕：

| skill | `SKILL.md` | references | scripts | 备注 |
|---|---|---|---|---|
| docx | 6,897 B | 无 | accept_changes.py / comment.py / merge_runs.py / templates/ | 纯脚本型 |
| pdf | 8,058 B | forms.md(11,854) + reference.md(16,692)，**平铺在 skill 根**，不在 references/ 子目录 | scripts/ | 两级披露 |
| pptx | 20,782 B | 无 | scripts/ | 单文件大 skill |
| mcp-builder | 11,129 B | reference/ 下 5 个 md（evaluation 21,663 / node_v2 35,171 / node 28,745 / python 25,099 / best_practices 7,330） | scripts/ | 变体组织 |

pdf 的 `SKILL.md` 结尾这样写〔14〕：For advanced pypdfium2 usage, see REFERENCE.md / If you need to fill out a PDF form, follow the instructions in FORMS.md。
→ **每个指针都带「什么情况下读」**，且**全部一层**。这与规范 Keep file references one level deep from `SKILL.md`. Avoid deeply nested reference chains〔1〕和平台文档的强化说明一致：Claude might use commands such as head -100 to preview content rather than reading entire files, resulting in incomplete information.〔6〕

### 1.3 「何时加载 references」的官方原话

- 规范：The key is telling the agent when to load each file. "Read references/api-errors.md if the API returns a non-200 status code" is more useful than a generic "see references/ for details."〔2〕
- 平台文档：Keep references one level deep from `SKILL.md`. All reference files should link directly from `SKILL.md` to ensure Claude reads complete files when needed.〔6〕
- 长文件：For reference files longer than 100 lines, include a table of contents at the top.〔6〕；skill-creator 的口径是 >300 lines〔13〕。**两份官方文档阈值打架**，见 §6。
- Anthropic 博客：If certain contexts are mutually exclusive or rarely used together, keeping the paths separate will reduce the token usage.〔8〕

### 1.4 多步骤流程与状态持久化：官方**没有**给方案

这是本次调研最重要的一条空白。逐字核对三份官方指南〔2、4、5、6〕：

- best-practices（两份）对「跨会话状态」「进度落盘」「断点续跑」**零命中**（persist / state across / resume / checkpoint 均无可执行建议）。
- 唯一相关的只有 using-scripts 的一条：Idempotency. Agents may retry commands. "Create if not exists" is safer than "create and fail on duplicate."〔5〕
- evaluating-skills 反而要求反向操作：Each eval run should start with a clean context — no leftover state from previous runs〔4〕。

→ **判断**：官方生态把 skill 当**无状态的过程知识**，持久化被默认推给宿主或外部系统。本仓库的「三簿 + progress.md」是**自研且没有官方模板可抄**的部件；它既不是抄来的，也就没有官方背书，必须自己扛验证成本。

### 1.5 官方评测机器的真实形态（可直接抄结构）

skill-creator 的 `scripts/run_eval.py` 源码〔13〕显示触发评测的真实做法，比文档描述更硬：

- 把 skill 的 description 写进 .claude/commands/<name>-skill-<uuid>.md 制造「已安装」状态；
- 起 claude -p <query> --output-format stream-json --verbose --include-partial-messages；
- **在 `content_block_start` 阶段就判定**：首个 tool_use 若是 Skill / Read 且累积 JSON 里出现该 uuid 即算命中，否则立刻 return False（早停省 token）；
- 结束后 command_file.unlink() 清理。

`references/schemas.md` 给出四个可抄的 JSON 结构〔13〕：`evals.json`（id / prompt / expected_output / files / expectations[]）、`grading.json`（每条 expectation 带 passed + evidence 引文）、`metrics.json`（tool_calls 计数、total_steps、errors_encountered、output_chars）、`timing.json`。
→ **对本技能最直接的影响**：本仓库 `evals/evals.json` 的 `trigger_eval` 20 条 `runs_done`=0，其字段（expect_trigger / split / runs_required / `runs_done` / triggered / verdict / evidence）**已经对齐官方 schema**，缺的不是设计而是执行。

### 1.6 官方对脚本的硬要求（对 stdlib-only 有直接影响）

using-scripts〔5〕的原话要求：脚本要 Separate data from diagnostics（结构化数据走 stdout、诊断走 stderr）、Prefer structured formats — JSON, CSV, TSV、Meaningful exit codes（不同失败类型用不同码并写进 --help）、Idempotency。
官方对依赖的态度是**开放**的：推荐 PEP 723 内联依赖 + uv run，或 uvx / pipx 隔离运行——即官方**并不要求** stdlib-only。
→ **判断**：零依赖是**本仓库的选择**，不是生态要求。取舍见 §5。

---

## 二、社区市场与聚合：教学条目真实有多少

### 2.1 数量级：教学是长尾里的小众

- **skills.sh** 首页排行榜「All Time (1,295,039)」，前 7 名是 find-skills、grill-me、hyperframes-cli、hyperframes、agent-browser、media-use、design-mobile-apps——**清一色编码 / 设计**，无教学条目〔15〕。
- **VoltAgent/awesome-agent-skills**（36,996★，称 1000+ skills）README 抓取前 100 KB 后按 teach / tutor / learn / exam / 课程 过滤，仅 3 条命中，且**全部是工程语义**：microsoft/continual-learning、azure-search-documents-ts、openai/jupyter-notebook〔18〕。
- **PatrickJS/awesome-cursorrules**（41,137★）同样过滤：命中全是 Node/MongoDB、Pandas、PyTorch、TensorFlow 的规则包，**零教学条目**〔19〕。
- **ClawHub**（openclaw/clawhub，9,550★）是 OpenClaw 的 skill registry，主打语义向量检索、版本化发布、moderation；定位是分发基础设施，不含教学垂类〔20〕。

→ **结论**：教学 / 学习类 skill 在 2026 年的生态里**确有但极少**，且不进入任何主流排行榜。本技能面对的不是拥挤赛道。

### 2.2 有教学条目的是两个「知识 & 学习」分节

- **hesreallyhim/awesome-claude-code**「Documentation, Knowledge & Learning」〔16〕列了：Bloom（Bloom 2-sigma 家教）、learn-faster-kit（FASTER 框架）、RAG Learning Academy、Universal Exam Cram Coach、research-field-onboarding。
- **BehiSecc/awesome-claude-skills**「Learning & Knowledge」〔17〕列了 learn-this、ship-learn-next、universal-exam-cram-coach、research-field-onboarding、claudemy、AlterLab-Academic-Skills 等。

### 2.3 三个可逐字核对的做法（源码级）

**(a) Bloom（Li-Evan/Bloom）——「文档驱动 + 反馈循环」，非对话驱动**
skills/`bloom-tutor/SKILL.md`（5,701 B）+ references/{syllabus,articles,summary,logging}.md，另有 6 个 learn-* 兄弟 skill〔21〕。它把家教流程压成**文件状态机**：

~~~text
<课题名>/
├── syllabus.md        # 最先生成，定义可验证的学习目标
├── 01.md, 02.md ...   # 逐篇讲解，自适应推进
├── <评估篇>.md         # 开头含 eval-article 标记
├── pre-summary.md     # 中间产物，学完自动删除
└── summary.md
根目录/learning-log.jsonl   # 全局学习日志，仅追加
~~~

硬规则写成**不可谈判的守则**：每次只生成一篇文档……绝不一次性批量生成多篇、启动新课题必须在同一轮内生成 `syllabus.md` + 首篇 01.md、衔接阶段的苏格拉底式提问每次最多 2 轮，到点必出下一篇。
`syllabus.md` 里把「掌握项」写成 - [ ] 能够…… 的**可验证行为**，并规定禁止写「了解 X」「熟悉 Y」这类无法验证的表述，三档深度各给条目数（简单 8–10 / 标准 10–12 / 深入 12–15）。

→ **可抄**：①「掌握项 = 可勾选的行为断言」且**有配额**；②「每篇文档必须更新 syllabus 的勾选，此步不得跳过」——把进度落盘写进**生成流程的副作用**，而不是提醒模型去记；③ `pre-summary.md` 中间产物学完删除，控制脏数据。

**(b) Universal Exam Cram Coach（ZeKaiNie）——脚本当唯一事实源，Agent 只负责讲解**
`SKILL.md` 10,561 B + `coach.py` 入口 + coach/ 包；compatibility: "Python 3.8+ (standard library). Optional: pypdfium2"〔22〕。核心设计是**Agent 不许自己记状态**：

- 每个学习命令输出末尾强制带一行 📍 定位行（章节、答题分、错题数、剩余天数、下一条命令），`SKILL.md` 要求 Copy the latest 📍 line as the last line of every reply and follow its next command；
- 出范围提问 Exit code 4 = not in the materials: say so（**用退出码做拒答闸口**，不靠模型自觉）；
- 溯源分级：绿标来自材料 / 黄标自己补充 / 警示标存疑；
- 状态落在本地 `study_state.json` + 错题本，without external vector databases or token bloat，新会话第一条永远是 status。

→ **可抄**：**「下一条命令」回显 + 退出码语义**。这两条把「续学」从模型记忆问题降级为文本解析问题，是对本技能「跨会话续学」承诺最便宜的加固。本仓库已有 progress.md 的「当前阶段」，但**没有强制每条回复回显下一步命令**。

**(c) research-field-onboarding（ljx-chase）——把「先诊断前置」变成首轮契约**
README〔23〕写死：A good first response names the prerequisites and asks which ones you already have. It does not open with a paragraph of definitions.，且 never names a paper it hasn't checked、a part you got wrong stays marked shaky until you get it right。
→ **可抄**：「首轮回复的可接受形态」被写成**可判定的验收句**，而不是「先了解学情」。这与本技能 S1 诊断闸口同构，但它的表述更适合直接进 eval。

### 2.4 社区做法的共同骨架（归纳，非臆断）

三条可核对共性，全部能在源码里指到：
1. **单文件 `SKILL.md` + 一个 Python 入口 + 若干 references**——Bloom、Exam Cram、research-field-onboarding 三者形态一致〔21、22、23〕。
2. **状态落在工作区的普通文本里**（md / json / jsonl），不引外部库〔21、22〕。
3. **「下一篇 / 下一步」由脚本或固定文件名推进**，不让模型自由发挥〔21、22〕。

→ 与本仓库形态**高度同构**；差别在体量（本仓库 27 册 vs 它们 1–4 个 references）。

---

## 三、MCP 生态里与学习相关的：值得抄的数据结构

### 3.1 Anki MCP：卡片 / 调度字段的工业级约定〔24〕

53 个工具，分 Review & Study / Deck Management / Note Management 等。**最值得抄的不是工具名，是它对「记录什么算一次复习」的严格区分**：

- `rate_card`（Again / Hard / Good / Easy）= **记录一次真实复习**，改变 ease / interval；
- `forgetCards` / `setDueDate` = **改排期但不记录复习**。README 原文警示：rating a card "Again" to bury it deeper records a real lapse and drops its ease factor, permanently skewing both future scheduling and your statistics。
- `deckStats` 分 counts（浏览器口径：受每日上限约束）与 states（真实计数：new / learning / review / suspended / buried），明确 review is not "mature cards"。
- 卡片状态枚举可直接照搬：new / learning / review / suspended / buried。

→ **对本技能**：`assessment.md` 的复习调度若只有「对 / 错」两态，就等于把 `setDueDate` 当 `rate_card` 用。至少要区分三件事：**作答结果**（对错 / 部分对）、**调度事件**（间隔变化）、**干预事件**（重讲 / 降难度，不应污染遗忘曲线）。

### 3.2 FSRS 的真实参数与「别假装」〔29、30〕

Anki 官方手册的 FSRS 章节：an alternative to Anki's legacy SuperMemo 2 (SM-2) algorithm；开启后 SM-2 specific options, such as Graduating interval, Easy bonus, etc. are hidden；排序里 FSRS equivalent is Ascending retrievability, which is calculated based on each card's retrievability (probability of recall) and the desired retention in the preset。
FSRS 官方仓库：三变量 DSR——**difficulty / stability / retrievability**，三条记忆律：材料越难稳定性增幅越小、稳定性越高增幅越小（stabilization decay）、可提取性越低增幅越大（stabilization curve）；源自 MaiMemo DHP 模型（DSR 的变体），DSR 由 Wozniak 提出〔30〕。

→ **判断**：FSRS 是**有明确数学形式 + 官方 optimizer + 多语言实现**的算法〔30〕。本仓库声明「非 FSRS，亦非 SM-2，不做参数个性化拟合」是**诚实的**，比自称 FSRS 却只做乘法表要强。但也要承认：既然 `py-fsrs`（MIT，PyPI 包名 fsrs）存在，未来若要升级，路径是清楚的——代价是打破 stdlib-only。

### 3.3 记忆 / 知识图谱 MCP：Entity + 原子 observation〔25〕

官方 memory server 的结构极简：
Entity {name, entityType, observations: string[]}、Relation {from, to, relationType}（active voice），observation Should be atomic (one fact per observation)。

**但有两条被低估的行为，正是本类系统最常踩的坑**：
- `create_entities` **忽略同名实体**，且 their observations are not added（要扩展必须另调 `add_observations`）→ 幂等写入会静默丢数据；
- `create_relations` Fails if either the source or target entity doesn't exist → 图是有序依赖的。

→ **对本技能**：记忆.md（叙事簿）若将来图谱化，「同名即忽略」这个坑必须提前设计——用 id 而非 name 做键。

### 3.4 Obsidian / Zotero / Notion：三种「外部知识库」的真实边界

- **Obsidian Local REST API**〔28〕：提供 conditional writes、patching notes、targeting specific sections、search、event streams，并明确 The configuration directory is off-limits、Failed authentication is throttled。→ 笔记库可被 agent 当**可并发写的文档树**用，关键是条件写。
- **Zotero MCP**〔26〕：默认只读（搜索 / 读 / 标注），写入需 authorize-local 或 API key；语义检索是 **extra**（pip install "zotero-mcp-server[semantic]"，拉 ChromaDB + sentence-transformers）。
- **Notion MCP（官方本地版）**〔27〕：README 顶部直接写 This repository is a separate, self-hosted MCP server implementation that is no longer actively maintained or supported，官方转向 Remote MCP，理由之一是 faster results using far fewer tokens。

→ **判断**：MCP 生态自身正在从「本地 stdio server」向「托管 + 按需取上下文」迁移。把架构押在自建 MCP server 上，在 2026 年不是稳态选择。

---

## 四、真实社区讨论里的失败模式（含反证）

### 4.1 「AI 家教有效」这件事，规模最大的一次实验是否证

Oreopoulos & Low (2026)，18 所田纳西中学、两年、整群随机〔31〕：
- 效应量 **+1.3 全国百分位 / 学期**，约 **0.06–0.08 SD / 学年**，全勤参与上限 **0.14 SD**；
- 原文：These gains resemble those from Khan Academy practice without AI assistance.（**与不用 AI 的 Khan 练习相当**）；
- 使用数据：96 percent of students tried Khanmigo at least once, but the median student messaged it on only a third of the days they practiced, and in only 17 percent of the exercise sessions in which they made a mistake；
- 结论句：The binding constraint appears to be engagement: realizing the promise of AI tutoring will require getting students to use it, not just giving them access.

Sal Khan 本人 2026-04 对 Chalkbeat 承认〔32〕：For a lot of students, it was a non-event. They just didn't use it much. 并给出类比：坐在教室后排等人来问。

→ **可执行推论**：**「学生不主动提问」是主要失效点，不是「答得不好」。** 一个被动等待的私人家教 agent，在真实使用中会退化成没人用的工具。本技能 S3 的「每轮一小步 + 推进到下一个需要用户输入的位置就停轮」方向对，但**没有任何主动性机制**（例如超时未回应就降难度 / 换表征，或主动抛一个 30 秒小测）。这是可比对的结构缺口。

### 4.2 「不给答案」的护栏是**有效**的，而且有实验量化

Bastani et al. (2025) PNAS，近千名高中数学学生〔33〕：
- 有 GPT-4 可用时：GPT Base 成绩 **+48%**，带学习护栏的 GPT Tutor **+127%**；
- **撤走 AI 后**：GPT Base 学生比从未用过的还差 **−17%**；unfettered access to GPT-4 can harm educational outcomes；
- 护栏版 These negative learning effects are largely mitigated by the safeguards in GPT Tutor.；机制被点名为 students attempt to use GPT-4 as a "crutch" during practice problem sessions, and subsequently perform worse on their own。

→ **对本技能**：这是「不代劳 / 苏格拉底边界」红线的**最强外部证据**，可直接引用进判据的 rationale。同时它给出一个**必须自检的对照条件**：效果依赖「练习时不给成品答案」，而不是「讲解得多好」。

### 4.3 反向证据：AI 家教也能赢过课堂（但基线不同）

Kestin et al. (2025) Sci. Rep.〔34〕：哈佛物理课 RCT，students learn more than twice as much in less time，对照是**课堂主动学习**。
→ 必须并列引用：**它能赢「大班主动学习」，但不等于赢「真人一对一」**（见 4.4）。宣传里常见的「AI = 私教」是把两个不同基线混为一谈。

### 4.4 负面发现（必答项）：Bloom 的 2σ 被系统性滥用

**流行说法**：一对一辅导 = +2σ = 前 2%（Li-Evan/Bloom README 原文：Bloom's 2-Sigma research: 1-on-1 tutoring = top 2%、the effect is proven）〔21〕。

**一手反证**：VanLehn (2011) 综述〔35〕（ERIC 摘要原文）：It is widely believed ... the effect sizes of answer-based tutoring systems, intelligent tutoring systems, and adult human tutors are believed to be d = 0.3, 1.0, and 2.0 respectively. This review did not confirm these beliefs. Instead, it found that the effect size of human tutoring was much lower: d = 0.79. Moreover, the effect size of intelligent tutoring systems was 0.76, so they are nearly as effective as human tutoring.

即：**真人一对一 d≈0.79，不是 2.0；ITS 与其几乎持平**。Bloom 1984 的 2σ 是「课堂 vs 一对一」特定对照下的观察，且 Bloom 原文讨论的是**掌握学习（mastery learning）+ 个别辅导**的组合〔35 同批 ERIC 记录〕，并不是「只要一对一就 +2σ」。

→ **判断**：把 +2σ / top 2% 当产品定位是**证据不足的营销**。可以说的最强版本是「一对一格式相对大班有中到大效应（d≈0.8）」，而这恰好也是 ITS 的水平——**这意味着「是不是真人」不是关键变量，「是否有逐步交互 + 即时反馈」才是**（VanLehn 的 step-based 粒度论点）。对本技能：**卖点应从「私教」转到「step-based 交互粒度」**，后者可判定、可评测。

### 4.5 第二个负面发现：「学习风格」没有证据，而社区竞品正在卖它

Li-Evan/Bloom README 的选型表把 Web 模式标为 Visual learners〔21〕。
Pashler et al. (2008) 与 Rohrer & Pashler (2012)〔36〕：a thoughtful review of the data provides no support for style-based instruction；且指出相关分类法多达 71 different schemes。

→ **对本技能**：**不要**引入 VAK / 视觉型 / 听觉型之类画像字段。`profile.md` 若已有「偏好」，应限定为**可观测的行为偏好**（喜欢先例后理 / 喜欢先公式后例子 / 是否容忍长讲义），而不是「学习类型」。可判定边界：**凡是无法用两条相反教学处理做交叉验证的画像字段，都不该存。**

### 4.6 第三个负面发现（范围限定）：「多媒体原则」在纯文本 agent 里没有抓手

Mayer 的多媒体原则需要可控的呈现通道与可测的呈现变量；本技能当前是纯文本 + Markdown 讲义，**无法实施「通道分离」「冗余消除」这类需要真正并行呈现的操作**，写进 references 只会变成无法判定的规则。
→ 需要视觉的教学场景，交给 `handout-layout.md` 的版面规则与宿主渲染能力，**不要挂理论名头**。
（本节**未做 Mayer 主题的一手检索**，故只作「不可实施」判断，不对其证据强弱下结论——见未核实清单第 10 条。）

### 4.7 HN 讨论里的重复指控〔37〕

thread 49972419（73 pts / 70 comments）中反复出现的模式，按出现频次：
1. **被动性**：The act of (human) tutoring is absolutely the opposite of how these chatbots are built. Tutors are proactive, not reactive.
2. **幻觉**：一名高中生自述 tutors that hallucinate。
3. **无理解、只产「像辅导的文本」**：All LLMs can do is produce text that statistically looks like tutoring.（此条有大量反驳，属争议项，不作结论。）
4. **动机缺失**：Remedial students, already checked out, barely used it.

→ 与本仓库十一条红线的映射：1 → 需要主动触达机制（当前缺）；2 → ops.md 来源分级已覆盖（需评测验证）；3 → 无法用 prompt 解决，只能靠「判分脚本 + 证据引用」降低；4 → **完全没有对应设计**。

### 4.8 中文社区

知乎检索到的主流叙事是**产品拆解**而非失败复盘〔38〕。其中一条可用的工程口径来自斑马 AI 外教的公开拆解：通用大模型的本能是迎合用户，但在教学场景中，这会破坏学习结构；并自建「受挫率」指标，理由是低龄儿童大量发音不准来自生理发育，并非态度问题，强行频繁纠正反而损伤开口意愿。
→ **注意**：这是**厂商自述**（PR 性质），只能作为「业内确实把过度纠正当问题」的旁证，不能作为效果证据。**未核实其指标定义与统计口径。**

---

## 五、重点判断题：prompt + stdlib Python vs MCP server + 外部数据库

### 5.1 有一份可直接引用的实测数字

Zotero MCP 作者在同一 README 里给了两条路线自己的 token 账单〔26〕：

| 路线 | 常驻上下文 | 何时付费 |
|---|---:|---|
| MCP server，默认档（41 tools） | **16,815 tokens** | 每次请求 |
| MCP server，全量（53 tools） | 20,942 tokens | 每次请求 |
| Agent skill，仅 frontmatter | **98 tokens** | 常驻 |
| Agent skill，正文加载后 | 2,400 tokens | 触发时 |
| Agent skill + 完整命令参考 | 6,158 tokens | 最坏情况 |

作者的结论原话：An MCP server sends every tool's schema on every request, before you type anything. / Use the MCP server when your client speaks MCP but has no shell ... use the skill when it has a shell.

Anthropic 官方 2025-11-04 的工程博客给出同一结论的机制解释〔9〕：MCP 的 Tool definitions overload the context window，且 Every intermediate result must pass through the model——一次两小时的会议转录会在上下文里**流两遍**（约多 50,000 tokens）。官方方向是「把 MCP server 当 code API，让 agent 写代码调用，只把结果带回上下文」。

→ **可核对推论**：**当宿主有 shell 时，skill + 脚本在上下文成本上比 MCP 低一个数量级。** 本仓库「只用 stdlib Python」不是保守，而是**正好落在官方推荐的那一侧**。

### 5.2 但本仓库自己也踩了同一条线：references 的加载预算

按官方 compaction 口径，Claude Code 在压缩后**每 skill 只保留前 5,000 tokens，所有重挂 skill 共享 25,000 tokens 预算**〔7〕。而本仓库「阶段速查」表里，S4 复习一行就要读：workflow + assessment + data + teaching + handout-layout + subjects-common + subjects-{group}。

实测这些文件（Node.js 直接统计字符数与 CJK 数，非分词器）：

| 文件 | 字节 | 字符 | CJK 字符 | 粗估 token |
|---|---:|---:|---:|---:|
| `workflow.md` | 63 KB | 26,888 | 15,792 | ~18,962 |
| `assessment.md` | 36 KB | 15,959 | 8,633 | ~10,726 |
| `data.md` | 44 KB | 20,940 | 9,804 | ~12,986 |
| `teaching.md` | 54 KB | 22,679 | 13,804 | ~16,340 |
| `handout-layout.md` | 135 KB | 58,407 | 33,125 | ~40,348 |
| `subjects-common.md` | 5 KB | 2,033 | 1,190 | ~1,431 |
| `subjects-math.md` | 14 KB | 5,613 | 3,522 | ~4,119 |
| **S4 合计（估）** | — | — | — | **~104,900** |

（粗估口径：CJK 按 1 token/字，非 CJK 按 3.5 字符/token。**这是估算，不是分词器实测，误差可能 ±30%**；见未核实清单第 8 条。）

→ **这是本次调研最硬的一条自检结果**：单行 S4 的参考材料体量约为官方建议「正文 <5,000 tokens」的 **20 倍**，也是 compaction 预算（25,000）的 **4 倍**。官方文档警告的情形逐字命中：Overly comprehensive skills can hurt more than they help — the agent struggles to extract what's relevant and may pursue unproductive paths triggered by instructions that don't apply to the current task.〔2〕
且 `handout-layout.md` 单册约 4 万 tokens，超过 compaction 单 skill 上限 8 倍——**压缩一旦发生，这一册必然被截断**，「按需加载」在长会话里会退化为「加载不到」。

### 5.3 边界该怎么划（给结论，不给方案）

| 维度 | prompt + stdlib 脚本 | MCP server + 外部库 |
|---|---|---|
| 上下文成本 | 98 tokens 常驻，按需加载〔26〕 | 16.8k+ 每请求常驻〔26、9〕 |
| 分发 | 拷目录即可，跨宿主（Claude Code / Codex / Cursor / Gemini CLI）〔22〕 | 需客户端支持 MCP + 装进程 / 鉴权 |
| 能力上限 | 受限于本地 shell 与文件 | 真数据库、并发、跨设备、语义检索 |
| 状态生命周期 | 随工作区，用户可读可删 | 独立于会话，可多端共享 |
| 失败面 | 宿主无 shell 即全废 | 宿主无 MCP 即全废 |
| 本仓库现状 | 一致 | 无依赖 |

**取舍建议（三条，均可核对）**：
1. **保持 stdlib-only 是正确的主线**：§5.1 的实测与官方指引都指向「有 shell 时 skill 更省」。所谓「与成熟生态脱节」在**成本维度上不成立**。
2. **真正的脱节在「状态」而非「依赖」**：MCP 生态的心智是「状态在库、agent 无状态」，本仓库是「状态在文件、agent 靠读」。前者不优于后者，但前者有并发与多端语义。**结论：不需要 MCP，但需要把文件格式写成「别人也能读」的公开 schema**（对齐 §3.3 的 Entity / observation 原子化与 §1.5 的 `metrics.json` 结构），这样将来接任何读写端都不必重写。
3. **最该补的是「主动触达」**，而这一点 MCP 帮不上：见 §4.1，约束是 engagement 不是 capability。

---

## 六、2026 年官方要求是否变了：逐条核实

| 说法 | 2026-11 现状 | 证据 |
|---|---|---|
| `SKILL.md` **< 500 行** | **未变，仍是硬建议**。规范、两份 best-practices、Claude Code 文档四处一致 | 〔1〕〔2〕〔6〕Keep the `SKILL.md` body under 500 lines for optimal performance〔7〕Keep `SKILL.md` under 500 lines |
| `SKILL.md` **< 5,000 tokens** | **厂商侧文档已不再出现**。agentskills.io 与 skill-creator 仍写 < 5,000 tokens；platform.claude.com 的 best-practices 全文检索「5,000 tokens / 5000 tokens」**命中 0**，只保留行数口径 | 〔2〕〔13〕 vs 〔6〕（实测计数） |
| description **≤ 1,024 字符** | **未变**（规范 + 平台文档）；但 Claude Code 在**列表展示**时把 description + `when_to_use` 合并按 **1,536 字符**截断 | 〔1〕〔6〕〔7〕 |
| references **只允许一层** | **规范与平台文档保留**；但 agentskills.io 的 best-practices 页**没有**这条（实测 one level deep 命中 false） | 〔1〕〔6〕 vs 〔2〕 |
| 长 reference 加目录 | **两份官方文档阈值冲突**：平台文档「>100 行」，skill-creator「>300 行」 | 〔6〕 vs 〔13〕 |
| references 何时加载 | **未变**：必须写「什么条件下读哪个文件」，禁止 see references/ for details | 〔2〕〔6〕〔8〕 |
| description 触发优化 | **未变且在强化**：约 20 条 query（8–10 正 / 8–10 负），每条跑 3 次算 trigger rate，阈值 0.5，train / validation 60/40 防过拟合；skill-creator 已把该流程脚本化 | 〔3〕〔13〕 |
| 官方是否给状态持久化规范 | **没有**。三份指南对跨会话状态零命中；唯一相关是 Idempotency | 〔2〕〔4〕〔5〕〔6〕（实测） |
| Skills 与 MCP 的关系 | 官方定性为**互补**：we'll also explore how Skills can complement Model Context Protocol (MCP) servers；MCP 官方文档已新增独立页「Build with Agent Skills」，把 MCP 开发本身做成 skill 分发给 agent | 〔8〕〔39〕 |
| 官方对第三方依赖 | **不禁止**，反而推荐 PEP 723 + uv run / uvx / pipx | 〔5〕 |

**对本仓库的即时核对**（本地实测，非引用）：
- description 实测 **309 字符**，未超 1,024，也未超 1,536 截断线——**合规**。
- `SKILL.md` 实测 **145 行 / 22,300 字节 / 10,482 字符（CJK 4,917）**。**行数口径合规（145 ≪ 500），但 token 口径存疑**：行数与体量在中英混排下已脱钩，用「行数」自证精简是无效论证。
- references 实测 **27 个 md**；从 `SKILL.md` 直接点名的是 11 个路径模式。subjects-{group}.md 与 disciplines/{discipline}.md 走**变量模板**间接引用——**形式上是一层，实质上把 19 个文件藏在模式后面**（disciplines/* 12 个、subjects-* 7 个）。这与官方「All reference files should link directly from `SKILL.md`」〔6〕的**意图**不符，但符合字面（一层）。

---

## 七、对本技能的直接影响清单

> 每条一句话、可核对；括号内指向本文档内可复核的来源编号或实测数据。

1. **不要再用「Bloom 2σ / top 2%」作为理论卖点**：VanLehn (2011) 实测真人一对一 d≈0.79、ITS d≈0.76，This review did not confirm these beliefs〔35〕。
2. **把「私教」换成「step-based 交互粒度」作为核心主张**：同一综述指出逐步交互粒度才是效应来源，且这是可判定的行为规则〔35〕。
3. **为「不代劳」红线补上定量依据**：Bastani et al. (2025) 无护栏组撤走 AI 后成绩 −17%，护栏组负效应被 largely mitigated〔33〕。
4. **不要引入任何「学习风格 / 视觉型」画像字段**：Pashler / Rohrer 明确 provides no support for style-based instruction，社区竞品正在犯这个错〔36、21〕。
5. **补一个「学生不主动」的兜底机制**：Khanmigo 两年 RCT 的结论是 engagement 而非 capability，中位数学生只在 1/3 练习日发消息、犯错时有互动的仅 17%〔31、32〕。
6. **把「每条回复末尾回显下一动作」写进协议**：Exam Cram Coach 用强制 📍 行 + 退出码 4 拒答，把续学降级为文本解析〔22〕。
7. **复习记录必须三态分离**：Anki MCP 严格区分 `rate_card`（真实复习）与 `setDueDate` / `forgetCards`（改排期不计复习），并警告混用会 permanently skewing ... statistics〔24〕。
8. **保持零第三方依赖是对的，但理由要换成上下文成本**：Zotero MCP 自测 41 工具常驻 16,815 tokens / 请求 vs skill 常驻 98 tokens〔26〕，Anthropic 官方同向〔9〕。
9. **真正的爆点是自己踩了同一条线**：本仓库 S4 一行要加载的 7 册粗估 ≈10.5 万 tokens，是官方 <5,000 tokens 建议的 20 倍、Claude Code compaction 单 skill 上限（5,000）的 20 倍〔7、§5.2 实测表〕。
10. **`handout-layout.md`（约 4 万 tokens）必然在压缩后被截断**：压缩后每 skill 只保留前 5,000 tokens、总预算 25,000〔7〕。
11. **给每本 >100 行的 reference 加目录**：平台文档要求 >100 lines 加 TOC〔6〕；本仓库 27 册中 workflow / data / teaching / handout-layout / assessment / ops / routing 全部远超此线。
12. **给「会过期的事实」加 `staleAfter` 式字段**：academy-guide 用 Trust a fetched file only while the current date is before its `staleAfter` timestamp 处理课程目录失效〔11〕，学科包与考纲同理。
13. **把 description 触发评测从「已设计」推进到「已执行」**：官方要求约 20 条 query × 3 runs、阈值 0.5、train / validation 60/40〔3〕；本仓库 `trigger_eval` 20 条 `runs_done` 全为 0（本地实测）。
14. **直接复用 skill-creator 的评测文件结构**：`evals.json` / `grading.json`（每条带 evidence 引文）/ `metrics.json` / `timing.json` 四件套已开源〔13〕，本仓库 `evals/evals.json` 字段已对齐，缺的是运行。
15. **`SKILL.md` 的「精简」自证不能靠行数**：实测 145 行但 10,482 字符（CJK 4,917），行数在中英混排下与体量脱钩（实测）；官方行数阈值是英文语料下的经验值。
16. **subjects-{group}.md / disciplines/{discipline}.md 的变量模板引用与官方意图不符**：平台文档要求 All reference files should link directly from `SKILL.md`〔6〕，当前 19 个文件藏在模式后面（实测）。
17. **持久化没有官方模板，风险自担**：三份官方指南对跨会话状态零命中，唯一相关是 Idempotency〔2、5、6〕；三簿设计属自研，必须自带回归测试。
18. **若要保住 stdlib-only 又想要真调度，路径是明确的**：`py-fsrs`（MIT，PyPI 包名 fsrs）已实现 DSR 三变量〔30〕，但引入即打破零依赖——建议只在文档里记录该升级路径，不现在引入。
19. **外部竞品的 references 只有 1–4 个，本仓库 27 个是数量级差异**：Bloom 4 个、Exam Cram 1 个脚本包、research-field-onboarding 数个〔21、22、23〕；册数本身不是问题，**单册体量才是**。
20. **「官方没有教学 skill」意味着没有可对比基线**：本技能评测只能自建参照（before / after 版本对比、与无 skill 基线对比），这正是 evaluating-skills 要求的两条基线之一〔4〕。

---

## 未核实清单（明确写出来，不用推测填空）

1. **agentskills.io 客户列表的具体产品名**：/clients.md 返回运行时渲染的交互页，抓到的 md 只有标题与「Shuffle / Alphabetical」两个字符串，**未能列出客户端清单**（https://agentskills.io/clients.md）。
2. **Reddit 与 LessWrong 的一手讨论**：Reddit 返回 403，LessWrong GraphQL 需客户端渲染，**未能取到任何可引用原文**。本文档「社区讨论」只覆盖 HN 与知乎。
3. **Kestin et al. (2025) 的具体效应量与样本细节**：Sci. Rep. 页面与 Crossref 均未返回摘要正文（NO_ABS），只能引用「learn more than twice as much in less time」这一句，来自预印本（DOI 10.21203/rs.3.rs-4243877/v1）摘要。**正式版效应量数值未核实。**
4. **Pashler et al. (2008) 的原文摘要**：Semantic Scholar 显示 abstract 被出版方 elided。本文引用的是同作者群的 ERIC 记录（Rohrer & Pashler 2012）原句，**属同一作者但不同文献**，已在正文标注。
5. **Bloom 1984 原文对 2σ 的限定条件**：只拿到 ERIC 摘要（Discusses the use of mastery learning techniques...），**未读全文**，因此「Bloom 本人是否主张 2σ 可被掌握学习复现」这一层**未核实**；本文只断言「VanLehn 未能复现 d=2.0」。
6. **`study_state.json` / `learning-log.jsonl` 的实际字段**：只从 README 与 `SKILL.md` 读到行为描述，**未读脚本源码**，故不评其 schema 优劣。
7. **skills.sh 的「8W Activity / Installs」统计口径**：页面只给数字（如 find-skills 4.3M），**未说明统计窗口与去重方式**，本文只把它当量级用。
8. **本仓库 token 数**：§5.2 表与「4 万 / 10 万 tokens」均为按字符数 + CJK 比例的粗估，**未用官方分词器实测**，误差可能 ±30%。
9. **「斑马 AI 外教受挫率指标」**：来自知乎专栏（厂商侧转述），**未找到一手技术文档或论文**，仅作旁证，不作结论依据。
10. **Mayer 多媒体原则的证据强度**：本次**未做该主题的一手检索**，故 §4.6 只指出其在纯文本 agent 中的不可实施性，**不对其证据强弱下任何结论**。

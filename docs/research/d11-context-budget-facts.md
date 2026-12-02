# D11 上下文预算：四项事实核查（票 48 供给）

> 抓取/实测日期：**2026-11-13**（Asia/Shanghai）。全部引文为第一手页面原文，全部实测在本会话现跑。
> 本文件是 `docs/research/` 下的过程资产，按 `.gitignore` 不入库。
> 复用（未重做）：`d2-doc-set-split-measurements.md`（51,200 字节上限、27 册字节台账）、`teaching-agent-ecosystem-v2.md`（官方四数字、输出预算 20–27K 字符）。
> **本文件只补这两份笔记没有的四件事；与之冲突处以本文件为准并注明。**

---

## 0. 一句话结论

| 编号 | 结论（≤2 行） |
|---|---|
| **R1** | 条款**仍在**且数字对，但**主语被票面弄错了**：5,000 是「压缩后每个 skill 只重新挂载**前** 5,000 tokens」的**截断线**，25,000 是「所有被重新挂载 skill 的**合计**预算」；只在 **auto-compaction 之后**触发，不是常驻裁剪。 |
| **R2** | 四条官方数字（<500 行 / <5,000 tokens / 引用一层 / description ≤1024）**2026-11-13 全部仍有效，无一处改动**；且同节新增一条与它们并列的要求：**必须写「何时加载」**。 |
| **R3** | 按行号续读**可靠**（533 → 534 无缝接上，无重叠无跳行）；但 `read` 只回 `path/offset/lines/totalLines` 四个字段，**没有 truncated 标记**——截断只能靠 `lines.length < totalLines` 自己判。 |
| **R4** | 「机读头」**有先例、无标准**：`rhdh-skills` 的 `architecture-patterns.md` 确有 `Read this when ...`（票面说法成立），但同仓另一册只写导语；本仓 `SKILL.md` 的加载表**一条「何时读」都没有**。 |

**对票 48 的直接回答（一句话）**：「按需加载在长会话里会不会退化成加载不到」→ **会，但失效点不是文件读不回来，而是压缩后 `SKILL.md` 被砍在前 5,000 tokens，若加载路由表落在砍点之后，模型手里就没有「该去读哪本册」的指令。** 本仓实测该表在 `SKILL.md` 第 137 行 / 字节偏移 21,553 = **全文 93% 处**，落在砍点之后（§R1.4）。

---

## R1｜「Skill content lifecycle」到底怎么写的

### R1.0 问题

票面声称 `code.claude.com/docs/en/skills.md` 的 Skill content lifecycle 一节说「长会话压缩后每 skill 只保留前 5,000 tokens、总预算 25,000」。要回答四问：是否原文 / 适用范围 / 截断还是摘要 / 是否仍存在。

### R1.1 页面身份（先证明抓到的是哪一页）

| 项 | 值 |
|---|---|
| URL | `https://code.claude.com/docs/en/skills.md` |
| HTTP | 200 |
| 页面 H1 | `# Extend Claude with skills` |
| 页面副题（原文） | `Create, manage, and share skills to extend Claude's capabilities in Claude Code.` |
| 章节锚点 | `### Skill content lifecycle`（页面第 606 行） |
| 页内日期字符串 | **未检出**（页面正文无发布/更新日期） |
| 抓取日期 | 2026-11-13 |

> 等价页面核查：`https://docs.claude.com/en/docs/claude-code/skills.md` **跨域 301 到 `code.claude.com`**（抓取器原文报错：`cross-origin redirect to https://code.claude.com is not followed automatically`）。故当前等价页面**就是** `code.claude.com/docs/en/skills.md` 这一页，不存在第二份平行文本。

### R1.2 逐字原文（`### Skill content lifecycle` 节，全节照录）

> When you or Claude invoke a skill, the rendered `SKILL.md` content enters the conversation as a single message and stays there across later turns. This persistence applies to the skill's instructions, not its permissions: an [`allowed-tools`](#pre-approve-tools-for-a-skill) grant clears when you send your next message. Claude Code does not re-read the skill file on later turns, so write guidance that should apply throughout a task as standing instructions rather than one-time steps.
>
> When Claude re-invokes a skill whose rendered content is identical to the copy already in context, Claude Code adds a short note that the skill is already loaded rather than a second copy of the content. When the rendered content differs, because the arguments changed or a [dynamic context](#inject-dynamic-context) command produced new output, Claude Code appends the full content again.
>
> [Auto-compaction](https://code.claude.com/docs/en/how-claude-code-works.md#when-context-fills-up) carries invoked skills forward within a token budget. When the conversation is summarized to free context, Claude Code re-attaches the most recent invocation of each skill after the summary, **keeping the first 5,000 tokens of each**. Re-attached skills share a **combined budget of 25,000 tokens**. Claude Code fills this budget starting from the most recently invoked skill, so **older skills can be dropped entirely after compaction** if you have invoked many in one session.
>
> If Claude stops following a skill partway through a session, see [Claude stops following a skill](#claude-stops-following-a-skill).

（加粗为本笔记所加，原文无加粗。）

同页 `## Troubleshooting` 下 `### Claude stops following a skill` 的补充逐字（第 1221 行）：

> * **The conversation was compacted**: invoke the skill again to restore its full content. After [compaction](https://code.claude.com/docs/en/how-claude-code-works.md#when-context-fills-up), Claude Code [can keep only the start of an invoked skill](#skill-content-lifecycle), so **put the most important instructions near the top of `SKILL.md`**.

同页 `## Best practices` 区（第 375 行）逐字：

> Keep the body itself concise. Once a skill loads, its content [stays in context across turns](#skill-content-lifecycle), so **every line is a recurring token cost**. State what to do rather than narrating how or why, and apply the same conciseness test you would for [CLAUDE.md content](https://code.claude.com/docs/en/best-practices.md#keep-claude-md-short).

### R1.3 四问逐条作答

| # | 问题 | 答案 | 依据 |
|---|---|---|---|
| 1 | 「5,000 / 25,000」是原文吗？ | **是原文，但票面把两个数字的主语合并错了。** 5,000 = 单个 skill 被重新挂载时保留的**前** N tokens（截断线）；25,000 = 所有被**重新挂载**的 skill **共享**的合计预算。二者不是「每 skill 预算 / 总预算」的关系，而是一层单条上限 + 一层总量上限。 | R1.2 第 3 段逐字 |
| 2 | 适用于所有已加载 skill，还是超预算才裁剪？ | **都不是。** 触发条件是 **auto-compaction 发生**（"When the conversation is summarized to free context"），不是「超预算」。对象是「每个 skill 的**最近一次调用**」。未压缩的常驻期**没有任何** 5,000/25,000 约束——加载后全文驻留（"stays there across later turns"）。压缩时：每个 skill 先按 5,000 截断，再按 25,000 总量**从最近调用往前填**，填满即停，**老 skill 可能被整个丢弃**。 | R1.2 第 1、3 段 |
| 3 | 「只保留前 5,000」是截断、摘要，还是重载？ | **是截断**（"keeping the first 5,000 tokens of each"），后面的内容**丢失**，不是摘要、不是重载。唯一恢复手段是**再次调用该 skill**（"invoke the skill again to restore its full content"）——**不会自动重载**。且重复调用若内容相同，只会追加一句"已加载"的提示，**不会**重新灌入全文。 | R1.2 第 3 段 + 第 1221 行 |
| 4 | 条款是否已消失？ | **没有消失，2026-11-13 抓取时仍在**，位于页面第 606 行的 `### Skill content lifecycle` 节。 | R1.1 章节锚点 |

### R1.4 对本仓「上下文预算」的意义（本票最关键的一段）

**压缩后的失效形态不是「文件读不回来」，而是「不知道该去读哪个文件」。**

拆成两步：

1. **常驻期**：skill 内容全文驻留，`references/` 仍可随时用 `read` 取回。R3 证明取回本身是可靠的。→ 这一段**不会**退化。
2. **压缩后**：`SKILL.md` 被砍在**前 5,000 tokens**。若「该读哪本册」的路由指令落在砍点之后，模型残余上下文里只剩教学法正文，**没有任何指令告诉它去读 `handout-layout.md`**。此时「按需加载」退化为「凭记忆猜」，且**没有任何报错或提示**——这是静默失效。

**本仓实测该表的位置（现跑）**：

| 项 | 实测 |
|---|---:|
| `SKILL.md` 总行数 | 149 |
| `SKILL.md` 字节 | 23,180 |
| `## 参考文件（按需加载）` 表起始行 | **第 137 行** |
| 该表之前的字节偏移 | **21,553（= 全文 93.0%）** |
| 由 d2 比率（0.6764 token/字符）外推全文 tokens | ~7,145 |
| 按同一比率，5,000 tokens ≈ | **16,218 字节 ≈ 全文 70%** |

**结论**：表的字节位置（93%）**远在**估算砍点（70%）之后 → **压缩后该表被整段砍掉的概率高**。

**必须同时标注误差边界（不标注就是过度断言）**：tokenizer 未实跑，全文 token 的 ±30% 误差带是 **5,002–9,289**。
- 若真实 token 落在误差带上半（>5,000），砍点 ≤70%，表**必被砍**；
- 只有当真实 token 恰好 ≤5,000（误差带的**最低端点**）时全文才完整保留、表不被砍。

即：**除极端有利端点外，加载表都落在砍点之后。** 要把这条从「高概率」抬成「确证」，只需跑一次真实 tokenizer（见 §3 未核实第 1 条）。

**顺带一条同源结论**（同一节第 375 行逐字）："every line is a recurring token cost" —— 官方对 body 的判据是**每行都按每次对话计费**，所以「把加载表放前面」不是排版偏好，是**在压缩下保住路由能力的唯一位置约束**。

---

## R2｜渐进披露与文件体量的现行官方数字

### R2.0 问题

核实 <500 行、<5,000 tokens、引用一层、description ≤1024 四条在 2026-11-13 是否仍成立。

### R2.1 逐字引文（`https://agentskills.io/specification.md`，HTTP 200，全文 7,655 字符，未截断）

**`## Progressive disclosure` 节**（两条数字同出一节）：

> 1. **Metadata** (~100 tokens): The `name` and `description` fields are loaded at startup for all skills
> 2. **Instructions** (< 5000 tokens recommended): The full `SKILL.md` body is loaded when the skill is activated
> 3. **Resources** (as needed): Files (e.g. those in `scripts/`, `references/`, or `assets/`) are loaded only when required
>
> Keep your main `SKILL.md` under 500 lines. Move detailed reference material to separate files.

**`## File references` 节**：

> Keep file references one level deep from `SKILL.md`. Avoid deeply nested reference chains.

**`### `description` field` 节**：

> The required `description` field:
>
> * Must be 1-1024 characters
> * Should describe both what the skill does and when to use it
> * Should include specific keywords that help agents identify relevant tasks

### R2.2 平台侧复述（`https://agentskills.io/skill-creation/best-practices.md`，HTTP 200，15,012 字符）

> The [specification](https://agentskills.io/specification.md#progressive-disclosure) recommends keeping `SKILL.md` under 500 lines and 5,000 tokens — just the core instructions the agent needs on every run. When a skill legitimately needs more content, move detailed reference material to separate files in `references/` or similar directories.

**紧接下一段是本轮新增的一条（两份既有笔记都没记）**：

> The key is telling the agent *when* to load each file. "Read `references/api-errors.md` if the API returns a non-200 status code" is more useful than a generic "see references/ for details." This lets the agent load context on demand rather than up front, which is how [progressive disclosure](https://agentskills.io/specification.md#progressive-disclosure) is designed to work.

### R2.3 判定

| 数字 | 今天是否成立 | 有无改动 | 出处 |
|---|---|---|---|
| `SKILL.md` < **500 行** | ✅ 成立 | 无 | spec `## Progressive disclosure`；bp 复述 |
| `SKILL.md` < **5,000 tokens** | ✅ 成立（原文用括注 `recommended`，是**建议**不是硬校验） | 无 | spec 同上；bp 复述 |
| 引用**一层深** | ✅ 成立 | 无；bp 页**未**复述这一条（`one level deep` 在 bp 页命中 0 次），只存在于 spec | spec `## File references` |
| `description` ≤ **1024 字符** | ✅ 成立（原文 "Must"，**硬约束**） | 无 | spec `### `description` field` |

**与既有笔记的一致性**：`teaching-agent-ecosystem-v2.md` §1.1/1.2/1.5 的判定**全部复现成立**，无一条需要订正。本轮只**新增**了 R2.2 末段那条「必须写何时加载」。

### R2.4 对「上下文预算」的意义

官方把三条数字（行 / tokens / 深度）和一条**写法要求**（"tell the agent *when* to load each file"）放在同一层。
**本仓只满足了前三条中的前两条，第四条（何时加载）零覆盖**（证据见 R4.4：`SKILL.md` 加载表 9 条全是「这是什么」）。
在压缩场景下，这条不是「优化项」——**它是让路由指令值得被放在前 5,000 tokens 内的唯一理由**：一条没有条件、只有描述的目录表，压缩后即便侥幸保留，也无法让模型判断「现在该读哪本」。

---

## R3｜截断之后怎么续读（本宿主实测）

### R3.0 问题

用 `read` 默认参数读 `references/handout-layout.md`；再用 `offset/limit` 续读；确认是否准确接上；给出字节上限与可执行纪律。

### R3.1 第一次：默认参数

| 项 | 实测值 |
|---|---:|
| `totalLines` | **1,335** |
| 实际返回行数 | **533** |
| 返回行号区间 | 1 – 533 |
| 返回字节数 | **51,080** |
| 首行原文 | `# 讲义与版面 正本册` |
| 末行（第 533 行）原文 | *（空行）* |
| 文件全量（`ops_stat`） | **140,077 字节 / 1,335 行**，`complete: true` |
| 平均 | 104.9 字节/行 |
| 覆盖率 | **39.9% 的行，36.5% 的字节** |

### R3.2 第二次：`offset=534, limit=200`

| 项 | 实测值 |
|---|---:|
| 返回行号区间 | **534 – 733** |
| 返回行数 | **200**（与 limit 一致） |
| 首行原文 | `**元素预算检查（定稿前，派生）**：每单元 ≤1 主图/≤1 答案框/≤1 `<details>`；全文 1 强调色；标题 ≤3 级；无嵌套框/图标/装饰线（完整口径唯一事实源见「元素预算与视觉一致性」）。` |
| 返回字节数 | 26,156 |

### R3.3 接缝核验（专门多读一次 529–537 行看边界）

```
529| 1. 隔天只看标题 + 回看索引，2 分钟内能否重建核心、易错、下一步？
530| 2. 手机 375px 宽是否无横向滚动、无过小图字？
531| 3. 黑白打印/去色后，主线、支线、重点是否仍可区分？
532| 4. 200% 缩放是否无横向滚动、无重叠？屏幕阅读器能否按标题层级跳读、图片 alt 是否可理解？
533|            <- 空行，第一次读取的最后一行
534| **元素预算检查（定稿前，派生）**：…   <- 第二次读取的第一行
535|
536| **格式自检（定稿前，非阻断）**：…
537|
```

**判定：续读精确接上。无重叠、无跳行、无重复行、无遗漏行。** 第 533 行（空行）是第一次的末行，第 534 行是第二次的首行，序号连续。

### R3.4 返回结构：这是本节最重要的一条

`read` 的返回**只有 4 个字段**：

```json
{ "path": "...", "offset": 1200, "lines": [{ "number": 1200, "text": "" }], "totalLines": 1335 }
```

- **没有 `truncated`**、**没有 `nextOffset`**、**没有 `bytes`**、**没有 `truncatedBy`**。
- 因此，模型**无法从返回值直接判断「读完了」还是「被截断了」**。
- 唯一可行的判据：**比较 `lines.length` 与 `totalLines`**（首读时），或比较 `offset + lines.length - 1` 与 `totalLines`（续读时）。

> 这条订正了 `teaching-agent-ecosystem-v2.md` §2.4 的一处描述：该笔记记「`limit=10000` 时返回 `nextOffset: 1`」。本宿主当前的 `read` **根本不返回 `nextOffset` 字段**。差异可能是当时用了另一个工具面（`Read` 的另一种封装）或该字段已移除；本轮以当前 `read` 的实际返回为准。**不影响该笔记的结论，只影响「怎么续读」的操作细节。**

### R3.5 字节上限

| 口径 | 值 | 来源 |
|---|---:|---|
| 本轮首读实际返回 | **51,080 字节** | 本次实测 |
| d2 二分探测边界 | **51,180 ≤ 阈值 ≤ 51,200 字节** | d2 §2（复用，本轮未重测） |
| 判定 | 行为**一致**：51,080 未触顶但已贴近上限 | — |

**行长方差警告（直接影响「用行数估字节」的可信度）**：前 533 行里最长的一行是**第 99 行 = 1,156 字节**，其次第 3 行 = 953 字节，最短的是空行（0 字节）。平均 104.9 字节/行，但**单行可达平均值的 11 倍**。
→ **用「行数 × 平均字节」估算剩余可读量会系统性低估风险**；判断是否读全只能认 `lines.length vs totalLines`，不能看「读了多少行感觉差不多了」。

### R3.6 `handout-layout.md` 自 d2 以来已变化（票 48 引用 d2 时须注意）

| 口径 | d2（2026-11-10） | 本轮（2026-11-13） | 差 |
|---|---:|---:|---:|
| 行数 | 1,333 | **1,335** | +2 |
| 字节 | 138,743 | **140,077** | +1,334 |
| d2 记首读行数 | 533 | 533 | 0 |

**文件是移动目标**：任何「读 533 行够不够」的结论都带日期。字节台账若被票 48 当作硬指标，需注明版本。

### R3.7 结论：一条可执行纪律

> **读任何 `references/` 册子，先按默认参数读一次，拿 `totalLines`；若 `lines.length < totalLines`，立即以 `offset = 最后一行行号 + 1` 续读，循环到累计行数 = `totalLines` 为止。判断「读完了」只认 `lines.length vs totalLines` 这一条，不认「看起来结束了」，也不认「行数差不多」。续读前若文件可能被改过（跨会话/跨天），先重新取 `totalLines` 再算 offset。**

---

## R4｜「机读头」有没有既有约定

### R4.0 问题

找 2–3 个一手例子，看 reference 文件顶部是否写「读它的条件」；特别核实 `redhat-developer/rhdh-skills` 的 `architecture-patterns.md`。

### R4.1 例子 1（票面点名，**成立**）

**路径**：`redhat-developer/rhdh-skills` → `skills/meta/skill-authoring/references/architecture-patterns.md`
**URL**：`https://raw.githubusercontent.com/redhat-developer/rhdh-skills/main/skills/meta/skill-authoring/references/architecture-patterns.md`（HTTP 200，17,670 字节）
**第 1–5 行逐字**：

> `# Architecture patterns`
>
> Read this when a skill needs more than a linear workflow: a precondition it
> cannot produce for itself, project context every branch shares, behaviour that
> varies by task type, or output another skill consumes.

**判定：有。票面说法成立。** 且形态是最强的那个：`Read this when <条件枚举>` —— 四个条件用冒号并列，全部是**可判定的任务特征**，不是「关于架构」这种主题描述。

同文件还给了**写法判据**（第 ~44 行逐字）：

> Word the pointer so it names the material and the condition for reaching it —
> "Read `references/openshift.md` when the target cluster is OpenShift" beats "see
> `references/` for details". A table is fine when several pointers share a shape,
> as long as every row names a load condition and every …

（该句在抓取窗口末尾被截断，末词不完整，**故只引到完整句为止**。）

### R4.2 例子 2（同仓另一册，形态更弱）

**路径**：`redhat-developer/rhdh-skills` → `skills/meta/skill-authoring/references/anti-patterns.md`
**第 3 行逐字**：

> Common failures and how to fix them. Read this during Phase 2 (drafting) to avoid known pitfalls.

**判定**：有「读它的**时机**」（Phase 2），但没有「读它的**条件**」。属于半形态。

### R4.3 例子 3（同仓第三册，**没有**机读头）

**路径**：`redhat-developer/rhdh-skills` → `skills/plugins/rhdh-plugin-authoring/references/development-patterns.md`
**第 1–4 行逐字**：

> `# RHDH Plugin Development Patterns`
>
> Patterns for Backstage and RHDH plugin development that agents need but can't
> reliably get from training data or codebase discovery alone. This covers what
> you'd learn after six months of getting burned by non-obvious conventions.

**判定**：**没有** `Read this when`，是导语式开头（讲「这册有什么」，不讲「何时读」）。

**→ 三个例子合起来说明：「机读头」在该仓内也不是统一约定**，是逐册手写的、强度不一的实践（强 / 半 / 无各一例）。

### R4.4 本仓对照（这一条才是票 48 要的判断）

`SKILL.md` 的 `## 参考文件（按需加载）` 表（第 137 行起）共 9 条，逐条形态如下（摘录）：

> - `references/routing.md` —— 意图路由（a–f 决策树、S3 内场景判别）、快捷指令明细、生态分工。
> - `references/workflow.md` —— 闸口协议、S0–S5 各阶段、节律、覆盖率审计。
> - `references/handout-layout.md` —— 讲义流水线与版面排印合一册：单元 schema、支持级、六套风格、……

**判定：9 条全部是「这是什么」，0 条写「何时读」。** 且：

- 该节标题自称「按需加载」，但**没有任何一条给出加载条件**——「按需」的判据只存在于标题里。
- 节内唯一一条与加载有关的纪律是「加载失败怎么办」（指针缺失/不可读/anchor 不存在 → 停止运行），**管的是失败后，不是何时读**。
- `scripts/verify-doc-pointers.py` 只校验**指针可达**（d2 §5 记：229 个锚点、0 error、0 warning），**不校验有无加载条件**——机器闸口在这一项上是空的。

### R4.5 对「上下文预算」的意义

R4.1 的判据（`Read this when <可判定条件>`）**恰好是 R1 压缩风险的对冲**：
- 一个只有描述的目录表，压缩掉就没了，且**不可重建**；
- 一个带条件的目录表，压缩掉后模型仍可能从「当前任务特征」反推出「该读哪本」——即便指令没了，**判据还在任务里**。

**但注意边界（不过度声称）**：这是**推测的韧性**，本轮**没有实测**「压缩后模型能否凭条件反推」。列在 §3 未核实。

---

## 3. 未核实清单（禁止推测补全）

| # | 项 | 状态 | 影响 |
|---|---|---|---|
| 1 | **真实 tokenizer**：`SKILL.md` 与 `handout-layout.md` 的真实 token 数 | **未核实**。全部 token 数字是 d2 比率（0.6764 token/字符）外推，误差 ±30%（该误差界由 `teaching-agent-ecosystem-v2.md` §七.5 给出） | **唯一影响 R1.4 结论强度的一条**。5,000 tokens ≈ 16,218 字节是估算；但「表在 93% 处、砍点在 ≤70%」的**相对位置**在误差带内仍成立（除最低端点） |
| 2 | `anthropics/skills` 的 reference 是否写机读头 | **未核实**。`raw.githubusercontent.com/anthropics/skills/main/skills/mcp-builder/references/evaluation.md` 返回 **404**；仓库根 tree 取到（HTTP 200）但未展开到该路径 | 少一个「官方仓库」级例子；R4 结论仍由 rhdh 三例支撑 |
| 3 | `code.claude.com/docs/en/skills.md` **第 100,000 字符之后**的内容 | **未核实**。单次抓取在 100,000 字符处 `truncated: true` | `### Skill content lifecycle` 在页面第 606 行（远在窗口内）已完整取到，**不影响 R1**；但「页面后半是否另有相关条款」未知 |
| 4 | 该页的**发布/更新日期** | **未核实**。页面正文无日期字符串（正则 `20\d\d-\d\d-\d\d` 命中 0 次） | 只能证明「2026-11-13 抓取时条款仍在」，**不能**证明「2026 年内未改过」 |
| 5 | 「压缩后模型能否凭条件反推该读哪本」 | **未核实**。R4.5 的「韧性」是对冲推理，**无实测** | 不得作为票 48 的已证结论引用 |
| 6 | 本宿主 51,200 字节硬阈值 | **本轮未独立重测**。只观察到 `51,080 字节即停`，行为与 d2 一致；阈值的二分边界沿用 d2 | 若票 48 需要精确阈值，须回到 d2 §2 |
| 7 | `nextOffset` 字段是否存在过 | **未核实**。本轮 `read` 返回无此字段；`teaching-agent-ecosystem-v2.md` §2.4 记有 `nextOffset: 1` | 可能是工具面差异或字段已移除。R3.7 的纪律**不依赖**该字段，故不影响结论 |
| 8 | `rhdh-skills` 三册的**全文**是否还有别的机读头写法 | **未核实**。只读了三个文件的**顶部** | 「同仓不统一」的判定基于三例，样本小 |

---

## 4. 来源清单

| # | 来源 | URL | 抓取/实测日期 | 级别 |
|---|---|---|---|---|
| S1 | Claude Code — Extend Claude with skills（`### Skill content lifecycle`、`### Claude stops following a skill`、best practices 段） | https://code.claude.com/docs/en/skills.md | 2026-11-13 | **官方原文** |
| S2 | Agent Skills Specification（`## Progressive disclosure`、`## File references`、`### description field`） | https://agentskills.io/specification.md | 2026-11-13 | **官方原文** |
| S3 | Agent Skills Best Practices（"The key is telling the agent *when* to load each file"） | https://agentskills.io/skill-creation/best-practices.md | 2026-11-13 | **官方原文** |
| S4 | `rhdh-skills` / `architecture-patterns.md`（`Read this when …`） | https://raw.githubusercontent.com/redhat-developer/rhdh-skills/main/skills/meta/skill-authoring/references/architecture-patterns.md | 2026-11-13 | **官方仓库源码** |
| S5 | `rhdh-skills` / `anti-patterns.md`（`Read this during Phase 2`） | https://raw.githubusercontent.com/redhat-developer/rhdh-skills/main/skills/meta/skill-authoring/references/anti-patterns.md | 2026-11-13 | **官方仓库源码** |
| S6 | `rhdh-skills` / `development-patterns.md`（无机读头，反例） | https://raw.githubusercontent.com/redhat-developer/rhdh-skills/main/skills/plugins/rhdh-plugin-authoring/references/development-patterns.md | 2026-11-13 | **官方仓库源码** |
| S7 | `rhdh-skills` 仓库文件树（385 个文件，用于定位上述三册） | https://api.github.com/repos/redhat-developer/rhdh-skills/git/trees/main?recursive=1 | 2026-11-13 | **官方仓库源码** |
| S8 | `references/handout-layout.md` 读取行为（默认 533 行 / 51,080 字节；续读 534–733；全量 1,335 行 / 140,077 字节） | 本地 `references/handout-layout.md` | 2026-11-13 | **实测** |
| S9 | `SKILL.md` 加载表位置（第 137 行 / 字节 21,553 / 全文 93.0%） | 本地 `SKILL.md` | 2026-11-13 | **实测** |
| S10 | `docs.claude.com` → `code.claude.com` 跨域 301（等价页面判定依据） | https://docs.claude.com/en/docs/claude-code/skills.md | 2026-11-13 | **实测**（抓取器报错原文） |
| — | 复用未重做：51,200 字节二分边界、27 册字节台账 | `docs/research/d2-doc-set-split-measurements.md` | 2026-11-10 | 实测（转引） |
| — | 复用未重做：官方四数字、输出预算 20–27K 字符、±30% token 误差界 | `docs/research/teaching-agent-ecosystem-v2.md` | 2026-11-10 | 实测（转引） |

**未采用为证据**：本轮用 `firecrawl_developer_search` 检索 "Read this file when" 时返回的 `explainx.ai`、`zo.computer`、`jwynia/agent-skills` 等命中，**均未逐条打开核验**，只作线索，**不作为任何结论的依据**。R4 的三例全部来自 S4–S7 的一手仓库源码。

---

## 5. 给票 48 的三条可执行推论（不超出本节证据）

1. **把加载路由表挪进前 5,000 tokens**（R1.4：现处 93%，砍点在 ≤70%）。这是压缩下唯一能保住「按需加载」的位置约束，代价是 body 变长——需与 R2.3 的 5,000 tokens 建议一起权衡：**两个约束指向同一处**（越靠前越安全，且总长越短越安全）。
2. **给每条指针补「何时读」条件**（R2.2 官方要求 + R4.1 强形态样例）。这既是官方成文要求，也是对冲压缩后指令丢失的唯一手段——判据留在任务特征里，不在被砍的那段文本里。
3. **把「续读」写成纪律而不是靠模型自觉**（R3.7：`lines.length vs totalLines` 是唯一可靠判据，`read` 不给 truncated 标记）。本仓当前对该场景零规则（`teaching-agent-ecosystem-v2.md` §2.4 已证：`offset`/分页/续读相关规则命中 0 条）。

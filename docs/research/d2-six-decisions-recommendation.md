## 六条未拍板决定的推荐（2026-11-11，按最优架构 + 联网复核）

### 一、联网复核（本轮已恢复，抓到新的第一手依据）

**新抓到的关键材料**：`redhat-developer/rhdh-skills` 的 `skill-authoring/references/architecture-patterns.md`（红帽官方技能库的架构规范）。三条直接命中本票：

> **The sub-command router is retired**：一个套路由 45 个 references 分成七块、彼此几乎没有引用边，最大的路由到 7,784 行——结果是「调用方必须先学会它落进七套词汇里的哪一套」。这是 **shallow module**：接口成本 ≈ 它隐藏的东西。

> **Conditional references, not routes**：条件指针由**请求已经确定的事实**触发；路由是去**问**。指针要写清材料名与到达条件——「Read `references/openshift.md` when the target cluster is OpenShift」胜过「see `references/` for details」。

> **Shared material inside one skill**：多个分支共用的规则，**在 SKILL.md 里写一次**，分支指向它。**信号是：当你把同一段文字复制进第二个分支文件、并意识到改一次要改两处的那一刻。**

**另一条**：`drvoss/.../skill-writing-best-practices.md` 的「Domain-Based Conditional References」——多平台技能按域拆 references（`aws.md` / `gcp.md` / `azure.md` / `common.md`），每个文件顶部写 **Read this file when: [condition]**。

### 二、这两条新依据直接改掉我上一轮的两个推荐

**U2 改判：应该并**。上一轮我说「不并，因为读的时机不同」。但红帽规范的原话是「`common.md` ← Read when shared concepts apply」——**共享概念就该有一个 `common`**，而 `subjects-common.md` 正是学科层的 common。**更关键的是**：它是 7 群切片 + 12 学科包共用的总则，按「共享材料在唯一处写一次」的规则，它必须有一个明确的家，且不该被并进一个和它读的时机不同的册里——但它也**不该孤立**，因为孤立意味着 SKILL.md 要多一条指针去讲「这册什么时候读」。

**修正后的推荐**：`subjects-common.md` **独立成册**，但册名改为 `subjects-index.md`，顶部写死「Read this file when: 已认到学科族、要取 7 群切片或 12 学科包时」——它成为学科层的**唯一入口**，19 个学科文件不再各自挂 SKILL.md 指针。这比「并进 routing」和「孤立保留」都好：既符合 common 必须有家的规则，又满足「条件指针写在入口」。

**U1 改判：ops 不该按「失败 vs 脚本」切**。红帽规范点名一条反模式：「**A row maps one-to-one onto a sub-command of a bundled script, so the table is a second copy of `--help`**」。我实测了 `contracts/scripts-contract.json`——它已经逐脚本列了 `usage` / `default_behavior` / `exit_codes` / `schema` / `notes`。`references/ops.md` 的「脚本操作、契约与验证」7,759 字节，**正是这份契约的手抄本**。把它单独拆成 `ops-scripts.md`，等于把 `--help` 的第二份抄本升格成一册。

**修正后的推荐**：`ops-scripts` **不单独成册**。脚本用法从 `references/ops.md` **删掉**（只留一句「脚本契约见 `contracts/scripts-contract.json`」），省下 7,759 字节。`ops.md` 从 43,858 降到约 36,099，仍超 35,000 一点——再削「跨机制组合规则」6,101 中的重复表述即可。**册数从 20 降到 19，且不新增任何册。**

### 三、修正后的六条推荐

| # | 推荐 | 与上一轮的差异 |
|---|---|---|
| **U1** | **不拆 ops**：删掉脚本手册（7,759 → 指向 `contracts/scripts-contract.json`），`ops.md` 降到约 36,099，再合并重复表述到 35,000 以内 | **推翻上一轮**：原推荐拆两册 |
| **U2** | `subjects-common.md` 独立成 `subjects-index.md`，作为学科层唯一入口，顶部写「Read when: 已认到学科族」 | **修正**：仍不并进 routing，但改成学科层入口 |
| **U3** | 维持并列，但 19 个学科文件**不再各自挂 SKILL.md 指针**，统一由 `subjects-index.md` 扇出 | **加强**：解决「SKILL.md 要列 19 条」的问题 |
| **U4** | **单开 `knowledge-artifacts.md`** | 不变 |
| **U5+U6** | 两条机检都加 | 不变 |
| **U7** | 归 `gates.md`，册名改「闸口与排产」 | 不变 |

### 四、修正后的册表（19 册，比上一轮少 1）

| # | 册 | 字节 | 说明 |
|---:|---|---:|---|
| 1 | `routing.md` | 20,173 | 入口路由 |
| 2 | `subjects-index.md` | 4,760 | 学科层唯一入口（原 subjects-common） |
| 3 | `intake.md` | 30,576 | S0/S1 |
| 4 | `intake-optional.md` | 5,575 | 协作协议可选 |
| 5 | `planning.md` | 21,572 | S2 |
| 6 | `gates.md`（闸口与排产） | 9,809 | 闸口 + 覆盖率 + 排产 + 节律 |
| 7 | `teaching-method.md` | 23,418 | 讲授质量 |
| 8 | `interaction.md` | 30,984 | 课内交互与六拍 |
| 9 | `lessons.md` | 20,354 | S3 逐目推进 |
| 10 | `assessment.md` | 31,491 | 判分与出题 |
| 11 | `review.md` | 18,658 | S4 复习 |
| 12 | `closeout.md` | 5,772 | S5 结课 |
| 13 | `handout-unit.md` | 33,639 | 讲义单元与体例 |
| 14 | `handout-pipeline.md` | 32,400 | 讲义流水线与自检 |
| 15 | `handout-forms.md` | 34,109 | 讲义形态与变体 |
| 16 | `handout-typography.md` | 32,862 | 排印与版面 |
| 17 | `handout-enhance.md` | 5,704 | P1 增强 |
| 18 | `ops.md` | ~35,000 | 失败处置（含脚本契约指向） |
| 19 | `registry.md` | ~10,466 | 规则编号 + 错误码 |
| 20 | `knowledge-artifacts.md` | ~6,000 | 知识产物（新建） |

**最大 34,109 字节，0 册超 35,000；19 本动作册 + 19 个学科文件。**

### 五、Q3 硬指标仍有冲突，必须解决

2 册 × 35,000 = 70,000 > 50,000。实测撞上三处（S3 写讲义 66,039 / S3 讲授 65,298 / S3 深讲 57,732）。

**推荐**：把「单动作 ≤3 册**且 ≤50,000**」改成「单动作 ≤3 册，**每册 ≤35,000**」。理由：50,000 想保证的「一次读得进」，单册 35,000 < 宿主上限 51,200 已经保证；加在动作总量上是把单次读取约束误升级成单次动作约束。

### 六、利弊与进退

- **U1 不拆的进退**：进——不新增册，且消掉一份 `--help` 手抄本（红帽点名的反模式）。退——「脚本怎么调」这件事从正本册挪到 JSON，人读起来不如 Markdown 顺。
- **U2 改名的进退**：进——学科层有了唯一入口，SKILL.md 只需 1 条指针而不是 19 条。退——`subjects-index.md` 这个名字是新的，要同步改所有引用它的地方。
- **U3 加强的进退**：进——加一门学科仍只加一个文件。退——`subjects-index.md` 成为单点，它挂了整个学科层都取不到。
- **U4**：进——`handout-forms` 不必破线。退——若 D5 产物少，这册会薄。
- **U5+U6**：进——硬指标从口号变断言。退——U5 要清 337 处互指才能全绿。
- **U7**：进——跨阶段规则集中。退——册名必须改。

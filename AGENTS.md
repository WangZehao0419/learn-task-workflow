# AGENTS.md

## Agent skills

### Issue tracker

Issues live in GitHub Issues (WangZehao0419/learn-task-workflow); use the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Specs and research (源码即事实源)

**规格与研究产物住在仓库里，不住在 issue 里。**

- 事实源 = `docs/research/*.md` 与 `docs/specs/**`，随仓库入库、由 Git 管理版本。
- issue 承载需求、讨论、裁决与结论；正文可以是产物副本，但**副本落后不算错**，冲突时以仓库文件为准。
- **不要**再写「issue 正文为事实源、本地为工作副本（落后合法、领先违规）」——该口径已于 2026-12-02 作废（票 #127）。
- 交付移交时用 canonical 指纹（UTF-8 / CRLF→LF）钉一次版本，只用于「交的是哪一版」，不用于判断两个载体谁新。
- 仍不入库：`outputs/`（真实学员数据）、`docs/research/_raw_*.txt`（第三方网页全文）、二进制快照。

### Triage labels

Default five-role triage vocabulary (needs-triage / needs-info / ready-for-agent / ready-for-human / wontfix), each label string equal to its role name. See `docs/agents/triage-labels.md`.

### Domain docs

single-context — one root GLOSSARY.md plus docs/adr/ at the repo root. See `docs/agents/domain.md`.

### Commit messages

**标题一行讲清「改了什么 + 为什么」，正文分段给证据。**前缀是版本锚点，不是票号位。

标题：`v<版本>：<改了什么>——<为什么 / 效果>（票 N）`

- **一票一个版本号**。同一张票（同一次改动线）的提交共用一号；做的不是同一张票，就**往上加一个小版本**（9.23.0 → 9.23.1 → 9.23.2）。**不要拿整个交付的目标版本号套住所有中间票**——六条提交全叫 9.23.0，等于没记版本。
- **该升版就真升版**：升版不是给标题贴个号，是**五处锚点齐改**——`SKILL.md` `metadata.version`、`contracts/rules.json` `version`、`references/ops.md`「当前核验」（连同核验日期）、`README.md` 版本行、`evals/evals.json` `applies_to_version`（与 `updated_at` 同提交）。改完跑 `python -B scripts/verify_version_anchors.py`，rc=0 才算升成。
- **一票内的中间提交沿用该票的号**，等该票收口那一次再齐改锚点；同一票的补丁、评审收口、补用例都不另起新号。
- 前缀写`v<版本>：`，**票号放尾部括号**。不要写 `票 N：` 或 `fix:` 类型前缀——历史 159 条里这两类合计 5 条，与本仓体例不符。
- **一个标题只讲一件主改动**。并列多件事用顿号或 `+` 堆进去就退化成清单，其余进正文。
- **必须有「为什么」**。`——` 之后写动机、代价或效果；只写动词短语（`删除 XXX 判据`）等于没说清删了会怎样。
- **点名真实对象**：文件名、函数名、判据编号、错误码，不写「若干处」「相关逻辑」。
- **票号放尾部括号**，放开头会占掉版本前缀位。
- 长度控制在一行读得完（历史中位数 56 字，别越过 70）。

正文按需取段，段名固定：

```
问题：<当前哪里不对，附证据：文件:行号、实测数字、报错原文>
改动：<逐条列真实落点：改了哪个文件的什么>
为什么…：<这个选择换来了什么，或排除了哪个替代方案>
验收：<实跑的命令 + 真实的 rc / 计数，不写「应该没问题」>
未采纳：<判断项与不采纳的理由，没有就整段省略>
边界：<已知限制、没覆盖的范围，照实写，不粉饰>
```

- **验收必须是跑过的**。「全量 31/31 全绿 rc=0」「反证：改回旧值 → rc=1，还原 → rc=0」。没跑的写「未验证」并说明原因——本仓最忌假绿。
- **反证优先**：能证明断言真会红的，把反证过程写进验收。
- 单行标题能说清的琐碎提交可只写标题；但凡动了闸口、判据、契约、发版锚点，正文四段齐给。


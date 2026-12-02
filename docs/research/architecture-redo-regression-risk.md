# 架构重做回归风险基线（证据化）

> 日期：2026-11-08（Asia/Shanghai）。
> 状态：本文件由主会话亲自执行与量化后落盘。两个后台调研 agent 被中断前未写入任何文件；其临终自述「目录已建 / 立即写入」不构成交付证据。
> 严禁据此修改任何既有仓库文件；本报告只用于讨论。

## 一、实测证据（命令 + 退出码）

执行环境：Windows / MSYS Bash / Python 3.13.5 / git 2.103.3；工作区 D:\me\learn-task-workflow。

### 1.1 结构闸口（只读，全部通过）

| 命令 | 退出码 | 输出要点 |
|---|---|---|
| python -B scripts/rule_contract.py --topology | 0 | {"ok": true, "issues": []} |
| python -B scripts/rule_contract.py --coverage --strict-pointers | 0 | 通过 |
| python -B scripts/rule_contract.py --audit-strict | 0 | counts: {pointer:0, contract:0, loadability:216} |
| python -B scripts/rule_contract.py --check-tables | 0 | 通过 |
| python -B evals/report-load-footprint.py --check | 0 | 通过 |
| python -B evals/verify-formula-typesetting.py | 0 | 通过 |
| git diff --check | 0 | 干净 |

--audit-strict 日志里出现 E-POINTER-LOAD: ... 行但 issues=[]、pointer:0、退出码 0——这些是 loadability 报告项（216 条），按 .workbuddy/memory/MEMORY.md「loadability 是导航成本、不参与退出码」的现行约定，不是闸口失败。

### 1.2 脚本 --selftest：6/8 返回 1，但已用实验证明是执行环境边界，不是仓库回归

| 命令 | 退出码 | 失败形态 |
|---|---|---|
| rule_contract.py --selftest | 1 | 6 个夹具报 [WinError 5] 拒绝访问: ...tmp... |
| task_index.py --selftest | 1 | PermissionError: [WinError 5] 于 tempfile 目录 |
| progress_check.py --selftest | 1 | 同上 |
| scheduler.py --selftest | 1 | 同上 |
| verify_explanation.py --selftest | 1 | 前 28 项全 [OK]，写临时夹具时 PermissionError |
| prereq_check.py --selftest | 1 | 同上 |
| kp_sort.py --selftest | 0 | 通过 |
| check_environment.py --selftest | 0 | 通过 |
| evals/verify-marker-rules.py | 1 | PermissionError 于 tempfile 写夹具 |
| evals/verify-readability.py | 1 | 前 5 项 [OK]，shutil.copytree 时 PermissionError |

**归因实验（三步收敛，非原地打转）**：
1. 假设「系统 Temp 路径被沙盒拒」→ 设 TMP/TEMP/TMPDIR=$PWD/outputs/_selftest_tmp 重跑 → **仍 WinError 5**，假设被证伪。
2. 假设「Python 进程不能建目录」→ pinpoint：mkdir -p ... && echo > ... 成功；python -c "open('outputs/_selftest_tmp/plain.txt','w')" 成功；tempfile.mkdtemp(dir=...) **能建目录**但在该目录内 open(...,'w') 报 PermissionError: [Errno 13]。
3. 结论：沙盒允许 Python 写「已存在的目录」，拒绝 Python 写「自己刚创建的 tempfile 目录」。所有失败集中在 tempfile.TemporaryDirectory() 夹具写入，与业务断言无关。**这是执行环境边界，不是仓库回归**；换到正常终端（无此拦截）应全绿，但本会话未能在无拦截环境复跑，故不声称「8/8 全绿」。
4. 附带证据：verify_explanation 与 verify-readability 的失败点之前所有断言均 [OK]，说明被测逻辑本身未报错。

## 二、耦合面量化表（主会话 Node 脚本实测）

| 指标 | 数值 | 说明 |
|---|---|---|
| references 分册数 | 127 | 全部一层深目录下的 md |
| 分册总行数 / 字节 | 5540 行 / 614,139 B | 中位 35 行；26 册 ≤20 行；最短 11 行；≥100 行仅 3 册 |
| 带 owns 头 | 127/127 | 每册都有 |
| 带 must-not-define 头 | 127/127 | 每册都有 |
| <!-- intent: --> 标记 | 43 | 契约 intents 有 45 条 |
| 「何时读」提示 | 41 | 分册正文里的加载条件提示 |
| 带 ## 目录 | 6 | 官方建议 >300 行才加；本仓仅 3 册 ≥100 行 |
| references/...md 指针出现次数 | **1864** | 扫描全仓 md/json/py（排除 .git、__pycache__、outputs、.audit-tmp*） |
| 去重指针目标 | 181 | 其中 48 个指向**已不存在**的历史路径 |
| 指向不存在文件的死链 | 48 | 含 references/handout.md、workflow.md、assessment.md、data.md、teaching.md、routing.md、failure.md、evidence.md、composition.md、formulas.md、ops/formulas.md、ops/literature.md、teaching/presentation.md、teaching/round-layout.md、handout/reader-path.md、handout/print-a11y.md 等；另有 __missing__.md、empty.md、a.md、b.md、big.md、xxx/yyy.md 等**夹具名**（来自脚本 selftest 字符串，非运行时死链） |
| 契约 files / rules / intents / scenes | 127 / 74 / 45 / 21 | retired_rule_ids: 11；constants: 19 键 |
| 场景 core+补读去重（含模板展开） | 127 | 恰好等于分册总数：**0 孤儿** |
| 不在场景可达集但被别处指针引用 | 40 | 全是 disciplines/*(+12) 与 subjects/{group}-*(7 群 ×4 切片 =28)；靠 {group}/{discipline} 模板展开才可达 |
| 场景 core 文件数 | 1-18 | 最大 s3-handout 18 册 |
| 最大单场景 core 字符量 | **57,667 字符** | s3-handout；s3-handout-revise 49,979；s3-teach 34,642 |
| 补读条目 / 叠加条目 | 84 / 52 | 来自 scenes[*].supplements / stack |
| group_slugs | 7 | 数学与统计 / 实验科学 / 语言 / 计算与技术 / 人文社科 / 医学与健康 / 艺术与技能 |
| discipline_slugs | 12（键为 "0".."11"） | 实为数组被 JSON 对象化后的数字键 |
| 版本锚点 | 5 处 | constants.version_anchors；--topology 强制一致性 |
| 脚本 / evals 脚本 | 10 py（约 8800 行）/ 4 py | 8 CLI 带 --selftest + 2 内部模块 |

## 三、重复 / 近义概念簇（证据，不下删除结论）

| 簇 | 文件（行数） | 互指 / owns 证据 |
|---|---|---|
| 讲解质量四册 | teaching/explain-quality.md(52) · explanation-craft.md(13) · explanation-depth.md(31) · explanation-density.md(34) · lesson-flow.md(72) · lesson-prep.md(54) | explain-quality 的 must-not-define 点名 density / lesson-flow / interaction；explanation-craft 点名 notation / 六拍 / 深度 / 密度；lesson-flow 开头一段列 7 个正本指针 |
| 支持级双册 | handout/support-levels.md(24, §7) · support-levels-core.md(36, §6) | 两册互指「相关正本」；前者 owns 学习者状态层、后者 owns L1/L2/L3 定义，实为同一机制的 §6/§7 两节 |
| 读者路径双册 | layout/reader-path.md(32, §8) · handout-reader-path.md(18, §11) | 后者「按本册 §8 执行，格式不在此重复」；前者 must-not-define 含「章节层」，而 §11 正是章节层 |
| 讲义流水线周边 | handout/pipeline.md(272) · templates.md(35) · unit-schema.md(65) · quality.md(83) · self-check.md(71) · answer-box.md(76) · styles.md(36) · style-*.md(6 册各 13-26 行) | 每册头部 4-6 行导航；pipeline.md §0 一段列 5 个去处 |
| 版面族 | layout/handout-page.md(79) · handout-elements.md(58) · char-typography.md(83) · block-structure.md(40) · formulas.md(129) · formula-subjects.md(42) · handout-print-a11y.md(31) · handout-figures.md(27) · handout-examples.md(27) | char-typography.md 开头声明自己是「字级排印唯一事实源」并把版面、元素、公式三处指给别册 |
| 学科切片 | subjects/*-{plan,teach,practice,review}.md 28 册 + common.md + disciplines/* 12 册 | 每群 4 切片结构高度同构；靠模板令牌展开 |

## 四、孤儿与死内容

- **0 个完全孤儿**：127 册全部落在场景可达集（含 {group}/{discipline} 展开）或被指针引用。差异在「可达」的定义：40 册只靠模板展开可达，不是显式的场景表行。
- **48 个死指针目标**：其中约 42 个是 v6-v9 历次改名/拆册前的旧路径，散布在 CREDITS.md 版本说明、evals/replay-*.md 回放记录、.zcode/plans/* 往期计划、scripts/* selftest 夹具字符串里；另有 6 个是夹具占位名。**运行时正本（SKILL.md 与 references/ 现行分册）未发现死链**——--audit-strict 的 pointer:0 与此一致。
- evals/fixtures/ 7 个 md/svg 与 evals/evals.json 20 例的 fixture 字段为**自由文本**，无机器级对应关系校验。
- .zcode/plans/ 28 份、.trae/specs/ 8 份、.codex/ 2 份、.workbuddy/memory/ 8 份均在 .gitignore，属本地过程档案，不进分发包。

## 五、重做时必然会断的机器闸口

| 动作 | 会炸的闸 | 失败信号（依据） |
|---|---|---|
| 删 / 并 / 改名任一 reference | rule_contract --topology（files[] 与磁盘不一致）、--coverage（场景可达集）、--check-tables（SKILL.md 三张派生表逐字比对） | references/ops/scripts.md「--coverage 在拓扑之上加场景覆盖、SKILL.md 三张派生表与契约逐字一致」 |
| 改 SKILL.md 任一张派生表的措辞 | --check-tables / --coverage | SKILL.md:130/148 标注「本表由 rule_contract.py --emit-tables 从契约生成，勿手改」 |
| 改 frontmatter description | --topology 的 E-TOPOLOGY-DESCRIPTION（落宿主 catalog 窗口内 / 单一 description） | rules.json 契约描述 + CREDITS.md v7.0.0 记录「单份 ≤1024 字符」 |
| 改 version | 五方同步 E-TOPOLOGY-VERSION | constants.version_anchors（SKILL.md / rules.json / skill-dependencies.json / evals.json / ops/scripts.md 适用版本行） |
| 增删错误码 | --topology 四向检查（used ⊆ declared、error-codes.md 双向、declared ⊆ 代码字面量 ∪ 家族根） | .workbuddy/memory/MEMORY.md 控制面约定 |
| 动 contracts/rules.json 键 | 8 脚本 fail-closed（E-CONTRACT-MISSING / E-CONTRACT-INVALID），prereq_check/check_environment 例外 | references/ops/scripts.md:30 |
| 删 owns / must-not-define 文件头 | --topology 职责头齐全检查 + files[].owns 与文件头逐字核对 | SKILL.md:245、rule_contract.py |
| 删脚本 | contracts/scripts-contract.json 8 CLI 清单、references/ops/scripts.md 脚本清单、skill-dependencies.json selftest 清单 | 三处登记 |
| 让 rule_contract.py 退役 | 上表全部闸口同时失效（含版本五方一致、错误码、指针闭合） | 生成器与校验器是同一文件 |
| 改 {group}/{discipline} 模板 | --topology 令牌展开、report-load-footprint --check | constants.group_slugs/discipline_slugs |

## 五之二、蓝军自查发现的 P0（2026-11-08 补记，主会话亲自核实）

**发现**：若把「编译层整体退役」粗暴执行为「删 rules.json 的 files/rules/scenes/intents 键 + 删除 rule_contract.py」，会当场打断 7 个行为脚本——这不是推测，是 import 与常量加载的硬事实：

| 证据 | 原文位置 |
|---|---|
| rule_contract.py 被 7 个脚本依赖 | scripts/ltw_parse.py:16 `import rule_contract`；progress_check.py:89、scheduler.py:82、task_index.py:43、verify_explanation.py:145 同；kp_sort.py:35 经 `from ltw_parse import ...` 间接依赖 |
| 脚本运行时读取 constants | ltw_parse.py:18 / progress_check.py:96 / scheduler.py:91 / task_index.py:48 / verify_explanation.py:149 均为 `_C = rule_contract.load_or_exit()["constants"]` |
| 删除索引键会触发 fail closed | rule_contract.py:23 `REQUIRED_TOP = ("schema", "version", "files", "rules", "constants", "scenes")`；:80 逐键校验；缺失即结构化失败 |
| 实际被脚本消费的 constants 键 | phases / types / subject_families / review_origin_phases / starts / gates / kp / restatement / schemas / headings / reader / scheduler / grading / budget / handout（以及嵌套 grade_base/init_s/default_s 等） |
| 不被业务脚本消费、仅服务索引机检的键 | group_slugs / discipline_slugs / intent_semantics / files / rules / scenes / intents / retired_rule_ids；errors 主要供 --topology 四向校验 |
| check_environment 的另一份清单 | check_environment.py:4 读 skill-dependencies.json（manifest schema 2），与 rules.json 不是同一份；退役时不能漏 |

**修正后的退役边界（Q6-R，待用户拍板）**：
- **退役（索引层）**：scenes(21) / intents(45) / files(127) / rules(74) / retired_rule_ids(11)；constants 里 group_slugs、discipline_slugs、intent_semantics；rule_contract.py 的 --emit-tables/--topology/--coverage/--check-tables/--audit-strict 与 SKILL.md 三张派生表、21 场景三层加载协议、45 个 intent 标记与 R/T/F 机器登记；脚本三重登记收敛为 SKILL.md 的 Available scripts + 各脚本 --help。
- **保留并瘦身（行为层，Q2 硬约束）**：constants 里业务键照留；rule_contract.py 保留为**纯常量加载器**（可更名以正名，如 contract.py），`REQUIRED_TOP` 收窄到 ("schema","version","constants")；skill-dependencies.json 作为 check_environment 的 manifest 保留；7 个业务脚本解析语义与 .learning/ 数据形态零改动。
- **边界待定**：constants.errors 的去留（主要服务 --topology 校验，脚本只按字面量发码）第三轮随「回归闸门一次改齐」定，不夹带在本层。

**补充核对：constants 四个未归类键（2026-11-08，主会话核查）**——Q6-R「保留清单」的颗粒度据此再收窄一次：

| 键 | 真实消费方 | 归类 |
|---|---|---|
| grading | rule_contract.py:187 `g = c["grading"]`（只是索引机检的 schema 校验） | 随索引机检退役；**但牵出一处文实矛盾**：progress_check.py:177 注释称「正确性四态唯一来源 = 契约 grading.values」，实际 L318–324 硬编码 `return "correct"/"incorrect"/"partial"/"ungraded"`，从未读 `_C["grading"]`。四态本身是行为语义，第三轮「回归闸门」需把枚举来源与注释对齐（真读契约 或 删假注释），不夹带本层 |
| budget | 仅 rule_contract.py:204 `budget = c["budget"]`（校验用） | 随索引机检退役 |
| handout | 全仓 0 引用 | **死键**，直接删 |
| errors | 契约表主要供 rule_contract.py --topology 四向校验；progress_check.py 里约 39 处 `"errors"` 绝大多数是**输出 JSON 的字段名**（如 L878 `"errors": [{"code": ...}]`），不是读契约表 | Q6-R 判断成立，但须区分「脚本按字面量发码」与「输出字段名」，第三轮定 |

**结论**：Q6-R 的保留清单应精确表述为「7 个脚本实际消费的 22 个 constants 键」（phases/types/subject_families/review_origin_phases/starts/gates/kp/restatement/schemas/headings/reader/scheduler + 嵌套 grade_base/init_s/default_s/default_d/r_min/r_max/d_min/d_max/d_drift/s_max），而非「constants 全部业务键照留」。这是第二次收窄，证据来自 import 与字面量逐行核对，不是改方案改上瘾。

**教训沉淀**：`rule_contract.py` 名字叫「契约校验器」，实际身兼两职——索引生成器 + 运行时常量加载器。按名字退役会误伤；按职责拆分才安全。这正是「机检」必须拆成「索引机检 / 行为机检」两义（Q5）的实证理由。

## 五之三、版本锚点文实核对（2026-11-08 补记，收口项，不再展开）

README.md:39 与 .workbuddy/memory/MEMORY.md 称「版本号五方同步…锚点声明在 contracts/rules.json → constants.version_anchors」。实测：

- rules.json 顶层键仅 schema / version / retired_rule_ids / files / rules / constants / scenes / intents；constants 的 19 键里**没有 version_anchors**（全仓 grep 该词在 *.py 中 0 命中）。
- 真实实现：scripts/rule_contract.py:300–336 `check_versions(skill_version, contract_version, deps_path, evals_path, scripts_md_path)` 把 5 个路径硬编码在 Python 里（SKILL.md frontmatter / rules.json version / skill-dependencies.json dependencies[0].setup.applies_to_version / evals.json applies_to_version / ops/scripts.md「适用版本：」行），由 :979 在 --topology 调用。
- 判定：**功能未丢，是文档/记忆把环境复述成缓存后漂移**。与 Q14「删掉 owns/must-not-define/何时读 等无人维护的声明」同构，支持「单一事实源靠写作纪律而非机检声明」的取向；实施期随 Q9 的 README 计数更新一并改口径即可，不新增闸口、不改 check_versions 行为。

## 六、无人护栏、只有人肉约定的部分

- README.md 的「127 册 / 45 条意图 / 10 个脚本」等计数；CREDITS.md 300 行版本说明与证据档案（维护侧、机检不可见）。
- docs/agents/*.md 的 issue-tracker / triage-labels / domain 约定；GLOSSARY.md 与 docs/adr/ 当前**不存在**（domain.md 说按需创建）。
- .gitignore 中「过程文档不入库」的约定本身无校验。
- 教学/排版语义的正确性：evals.json 20 例是 kind: human 回放，evidence_policy 明确「静态/行为级证据不是真人教学回放」；19 通过 / 1 未验证。
- 触发准确率：无 trigger eval、无 baseline 对比（官方评测规范见调研笔记）。

## 七、历史回归信号

| 版本 / 计划 | 当时结论 | 是否复发 |
|---|---|---|
| v7.0.0 审查报告 | 「架构对、内容债；12 分册 + owns 头 + 契约 fail-closed 属先进做法」，**不动分册架构**；P1/P2/P3 清零、handout ≤600 行目标放弃 | 复发：后续仍持续拆册 |
| v8.0.0 计划 | 全类别重组为 28 文件 + 场景注册表；自定「不做两层嵌套、co-load ≤5 文件、≤25k 字符」 | 复发：v9.18.0 到 126/127 册 |
| v9.16.1 计划 | 用户**三度否决拆册**、不做合并轮、路由维持；真实病灶是同事实多处写且无机检 | 复发：v9.18.0「按职责拆册 95→126 + 加载预算机制整体退役」 |
| v9.12.0 / v9.13.x / v9.14.x / v9.19.x | 连续「全量去重收敛 / 合并重复表述 / 同文件去重 / 结构评审收尾 / 块级结构正本收口」 | 同一类「重复与漂移」问题跨 7+ 个版本反复出现 |
| v10.0.0 计划 | 三簿拆分，**无旧版兼容 + 两个真实任务数据迁移 + 先备份** | 提供了「破坏性重做 + 数据迁移」的既有先例 |

**一句话**：既有笔记能回答「在现有架构内怎么去重」，**不能回答「按最优架构全量重做」**——它们恰恰证明「边跑边收敛」这条路走了 7+ 个版本仍在收敛，是本次要换轴的原因。

## 八、结论：重做时最小安全切面建议（只列证据支持的选项，不替用户拍板）

1. 先冻结当前结构闸口输出作为基线（--topology/--coverage/--audit-strict/--check-tables 全 0，已实测）。
2. 若整体退役 rule_contract.py 生成器，需一次性同步处理：SKILL.md 三张表、rules.json 的 scenes/intents/files、ops/scripts.md 的自测清单、scripts-contract.json、版本五锚点——**这五处是同一份编译关系的不同投影**。
3. 数据层 .learning/ 与 8 个脚本的解析语义绑定；若只重排文档不改数据格式，可沿用比 v10.0.0 更轻的路径；若改格式，必须走「备份 + 真实任务迁移 + 四脚本全跑」。
4. 评测缺口（触发率 / baseline / 机器断言）应作为「重做成功」的验收，而不是事后补。
5. 本会话 selftest 的 6 个失败是执行环境边界，**不得**作为「仓库已坏」或「改测试让它过」的依据；按红线，禁止为通过而改测试/评分/契约。
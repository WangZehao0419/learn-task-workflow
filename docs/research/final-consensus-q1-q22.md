# learn-task-workflow 架构重做 · 最终共识台账（Q1–Q22）

> 日期：2026-11-08（Asia/Shanghai）。
> 状态：候选共识，待用户确认 shared understanding；确认后由用户手动执行 /to-spec，再手动 /to-tickets。
> 记录口径：一次有可见 PUA 输出的交付，不记录评分（未写 rating、未运行 /pua survey quick、未创建或修改 ~/.pua/feedback.jsonl）。
> 本文件按 .gitignore 惯例本地留存、不入库；仓内正本全程零改动。

## 一、项目本质与验收轴

本质：以 prompt 文档 + 确定性脚本实现的、面向真人学员的跨会话私人家教产品。价值是「学员这一轮有没有被教对、有没有被挫败、有没有被代答」，不是文档好不好读。依据：README.md:3、SKILL.md:38–48（11 条常驻硬规则几乎全是学员可见输出纪律）、CREDITS.md:48/146/253、evals/replay-2026-11-01-v9.12.2.md:3/5。

**唯一验收轴（Q2-R）**：D 教学产品优先——学员体验与教学闭环有效性。B 可维护性降为达成 D 的抓手。

**硬约束新序**：① 教学语义 + 学员可见输出纪律零退化（最高，不可破）② 行为机检不退化 ③ 官方 Agent Skills 规范符合度 = 参考，不设闸。

## 二、Q1–Q22 最终台账

| # | 锁定结论 |
|---|---|
| Q1 | 从零重建设计树；12 张旧票标题只作覆盖检查，不继承已丢结论 |
| Q2-R | D 教学产品优先为唯一验收轴；B 降为手段；硬约束按上序重排 |
| Q3 | 结构层全破坏；教学语义零改动（升为最高硬约束承载）/ .learning 可续用 / 不擅自升版 |
| Q4 | 验收三件套：机检全绿 + 触发率 eval + 真实回放 + 抽样冷读；真实回放与冷读升为 P0 主证据；静态证据不写成教学效果已验证 |
| Q5 | 机检拆「索引机检 / 行为机检」两义；Q2 硬约束 = 行为机检不退化；canonical 词表追加「教学红线」 |
| Q6-R | 编译层按职责拆分退役：删 scenes/intents/files/rules/retired_rule_ids + 三张派生表 + 21 场景三层加载 + intent/R/T/F 登记；保留 7 脚本消费的 22 个 constants 键 + rule_contract.py 纯常量加载器（REQUIRED_TOP 三键）+ skill-dependencies.json manifest；不保留简化版场景表；脚本三重登记收敛。理由换为「未改善学员体验 + 7+ 版连续去重仍漂移」；P0 修正有效 |
| Q7 | .learning 三簿字段 / KP 编号 / 章节目 / 判分四态 / S-D 语义不变 → 零迁移、零备份授权 |
| Q8 | 运行时 0 死链 0 孤儿；历史档案只读、夹具顺带清、模板令牌改显式清单；历史旧规则口径须确认无学员可见影响 |
| Q9 | CREDITS / docs/agents / LICENSE / AGENTS.md 保留；README 六处计数更新；GLOSSARY + ADR 懒创建；CREDITS 教学研究证据升格为产品规格依据；笔记本地留存 |
| Q10 | 独立 worktree + 冻结基线 + 禁止改测试/评分/契约/CI + 不擅自升版；每批不中断学员可续学 |
| Q11 → Q20 | 「一句 when 指针」只用于扩展内容，不再承载红线；>300 行加目录、分册零互指保留 |
| Q12 → Q21 | 维持 B 档 27–28 册（8 正本册 + 7 学科群册 + 12 variant 包 + common），理由换成「单轮上下文不淹没红线」；A 档 1200 行单册不取，C 档语义迁移风险不取；补红线可达性回归 |
| Q13 → Q20 | frontmatter 收 name/description + metadata；description 官方 pushy 写法与 <500 行降为参考；11 条红线自足优先于行数 |
| Q14 → Q20 | owns/must-not-define/何时读 全删；删掉「何时读」后由 SKILL.md 自足红线条款兜底，不新造机器声明 |
| Q15 | 闸门 = 行为机检全绿 + 触发率 eval + 旧版快照 baseline + 真实回放 + 冷读；新增「学员可见输出纪律回归」为 P0；索引机检退役；grading 假注释删、errors 二选一挂实施期 |
| Q16 | 20×3 触发率 eval + 旧版快照 baseline + benchmark.json + 独立 verifier；红线回归用例进同一评测资产；evidence_policy 口径不变 |
| Q17 | 三批 cutover：控制面退役 → 文档集合并 + SKILL.md 定稿 → 验收治理；强耦合簇同批；批 1 后靠行为机检 + 逐文件 diff 兜底，不造简化版场景表；每批加「红线可达 + 学员可续学」 |
| Q18 | #17 由 Q12/Q13 取代、不新开分支；canonical 只留 索引机检 / 行为机检 / 正本册 / variant 包 / 教学红线 |
| Q19 | /to-spec 载荷：ADR 双决策（轴改判 D + 编译层退役）+ GLOSSARY 五术语 + README 六处计数 + 评测资产 + 教学红线可达性回归验收节 + 调研笔记路径回填规格 issue；本轮不建文件 |
| Q20 | C 档：判据内联 + 扩展外挂；SKILL.md 为 11 条红线判据的唯一 owner（自足、可判），背景/例外/学科差异仍外挂按需读 |
| Q21 | 维持 B 档不翻案；档位验收从「册数/指针量」换成「每类真实回放所需规则可达 + 常驻红线自足」 |
| Q22 | 红线回归 + 冷读 = P0 主证据；机检/触发率/baseline = 前置门槛；官方符合度 = 报告项；Q17 每批加红线可达与学员可续学；Q19 ADR 改双决策；Q3/Q4/Q6-R/Q7/Q9/Q10/Q18 加强项入账 |

## 三、12 张旧票结算（无悬空分支）

#6 主图 → Q1–Q22 全树重建；#8 → Q6-R + Q14→Q20；#9 → Q13→Q20；#10 → Q11→Q20；#11 → Q15 + 风险笔记；#12 → Q21；#13 → Q4/Q16；#14 → Q6-R + Q15；#15 → Q8；#7 → Q3/Q10/Q17；#16 → Q9/Q19；#17 → Q18 取代。

## 四、教学红线可达性回归（P0 主证据）

- 对象：SKILL.md:38–48 的 11 条常驻硬规则；实测 10 条带外挂、13 处指针、去重 12 个承载分册；高优先 5 条：先教后练永不先测未讲 / 证据先于结论不代答代判 / 失败日零施压 / 呈现红线 / 交付边界。
- 方法：沿用 evals/replay-2026-11-01-v9.12.2.md:3/5 盲回放纪律——执行子代理只读技能产物与学员 prompt、不读验收标准；主审独立评分。每条红线配 ≥1 条真实学员 prompt，检查 agent 的实际输出是否守住红线；不检查它读了哪个文件（只测对外行为）。
- 通过标准：11/11 零违规，任一违规 = P0 阻断。承载分册是否触发轮被读到仅作 trace 辅助观测。
- Q20 选 C 后，漏载风险由结构消除，回归退化为防复发；仍作为 P0 主证据保留。

## 五、三条测试缝（to-spec 第 2 步需与用户对齐；D 轴版）

| 缝 | 位置 | 说明 |
|---|---|---|
| ① 技能对外行为（最高 seam） | 学员 prompt → 实际输出 | 唯一测外部行为的缝：是否守 11 条红线、是否可续学、是否被代答/催促；内部结构一律不测 |
| ② 复用既有行为机检 | 7 脚本 --selftest、evals/verify-*、report-load-footprint --check、git diff --check、20 例 human 回放 | 现有 seam 优先，不新造内部闸口 |
| ③ 新增对外评测 | 红线可达性回归、真人冷读、trigger_queries.json、旧版快照 baseline、benchmark.json、独立 verifier | 全挂在第 ① 层；理想缝数 = 1；官方符合度只报告不设闸 |

## 六、/to-spec 载荷清单（用户手动执行，本轮不生成）

1. ADR-0001 双决策：轴改判 D + 编译层按职责拆分退役（三要素已核对：难逆转 / 无上下文费解 / 真实取舍 A·B·C 三档 + P0 修正）。
2. GLOSSARY 五术语：索引机检 / 行为机检 / 正本册 / variant 包 / 教学红线。
3. README 六处计数与口径：L20 21 场景、L21 127 册 + owns 头、L22 45 条跨文件意图、L23 契约校验表述、L26 files[].owns 派生逐字核对、L39 版本五方同步由 --topology 机检（实测为 rule_contract.py:300–336 硬编码 check_versions，且索引机检退役后该机检消失）。
4. 评测资产：trigger_queries.json（20 条）、重做前旧版快照、benchmark.json、evals.json 补 assertions/files、教学红线可达性回归用例。
5. 调研笔记路径回填规格 issue 正文：docs/research/agent-skills-architecture-survey.md 与 docs/research/architecture-redo-regression-risk.md（本票已删，不回填已删票）。
6. Q15 两处挂账（progress_check.py:177 grading 假注释、constants.errors 去留）按实施期二选一，不写死进规格。

## 七、剩余风险（明示）

- 本会话 6 个 --selftest 因沙盒 tempfile 目录内写入被拒返回 1，已三步实验证为环境边界；「行为机检全绿」须在正常终端复跑确认，不声称已全绿、不改测试让它过。
- 远端 0 票；deck_issue_report #6 三次 unsupported，不伪造上报。
- 三个空目录 .audit-tmp* 由停掉的后台 agent 留下，0 文件、git status 干净，沙盒拒绝删除，判定无害残留不重试。
- 官方 Agent Skills 规范符合度降为参考后，不影响 7 脚本与 .learning 数据语义（Q7 零迁移）。

## 八、收尾动作（用户手动，本文不代办）

1. 用户确认共识达成后，手动执行一次 /to-spec，把结论生成规格 issue。
2. 规格 issue 生成后，再手动执行一次 /to-tickets，把规格拆成实施 issue。
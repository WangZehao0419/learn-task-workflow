# FSRS-6 默认参数：一手事实与迁移代价

> 目的：为决策票「学员模型——掌握语义从哪来」补上 `docs/research/ai-edu-products-and-curriculum-v2.md` §2.3 的空洞（那里只写了「可抄·结构」，没给值）。
> 范围：只查 FSRS-6 默认参数、optimizer 与默认值的边界、与本仓 `S/D` 双参数的结构差异。不评本仓调度器缺陷，不重做 ALEKS/KST。
> 抓取时间：2026-11-10。引用的仓库 SHA 见 §5，便于复现。

## ① 三行结论摘要

1. **FSRS-6 默认参数是 21 个**（`w0..w20`），是一个 21 元浮点数组；`w20=0.1542` 是遗忘曲线的可训练衰减指数，其余 20 个分别落在初始 S、初始 D、难度更新、成功回忆 S 增幅、遗忘后 S、同日复习 S 六个公式里。取值见 §2 表。 `[一手：awesome-fsrs wiki The-Algorithm.md#L20-L27；py-fsrs scheduler.py#L32-L54；fsrs-rs inference_v6.rs#L1-L26]`
2. **默认值不是「每个用户的初值」，而是跨用户全局拟合的一组常数**——官方原话：默认参数由 optimizer 在「several hundred million reviews from ~10k users」上跑出来，用户复习量不够时就用它。它**同时**是 optimizer 训练的初始化先验（fsrs-rs 训练起点就是默认参数）。「跳过 optimizer」被官方明确允许，代价是没有个性化，官方称即便如此仍优于 SM-2。 `[一手：ABC-of-FSRS.md#L15；fsrs-rs training.rs#L559]`
3. **单学员 + 无 optimizer 是官方支持的用法，但官方没有给「几十条复习」的正向保证**；Anki 手册只把「少于几百条复习」列为「FSRS 可能表现不佳」的原因之一，同时 FAQ 又说 24.06.3 起 optimizer「可用任意条数复习」。这两句在官方文档内并存，本文件按「软门槛、非硬要求」记录，不替官方下结论。 `[一手：deck-options.mdx#L491；docs.ankiweb.net FAQ Q6]`

---

## ② 21 参数逐项表

### 2.1 逐项取值与语义

来源：取值 `[一手：https://raw.githubusercontent.com/wiki/open-spaced-repetition/awesome-fsrs/The-Algorithm.md#L25]`（与 `py-fsrs/scheduler.py#L32`、`fsrs-rs/inference_v6.rs#L4` 逐值一致，三处交叉核对无差异）。
语义按公式位置归纳，公式本身 `[一手：fsrs-rs model_v6.rs#L28-L98；py-fsrs scheduler.py#L662-L800]`。
上下界 `[一手：py-fsrs scheduler.py#L57-L105]`（fsrs-rs 的 `parameter_clipper_v6.rs#L22` 另有动态收紧，见 2.4）。

| # | 默认值 | 语义（在公式里的位置） | 下界 | 上界 |
|---|---|---|---|---|
| w0 | 0.212 | 首次评 **Again** 的初始稳定度 S0(1)，单位天 | 0.001 | 100 |
| w1 | 1.2931 | 首次评 **Hard** 的 S0(2) | 0.001 | 100 |
| w2 | 2.3065 | 首次评 **Good** 的 S0(3) | 0.001 | 100 |
| w3 | 8.2956 | 首次评 **Easy** 的 S0(4) | 0.001 | 100 |
| w4 | 6.4133 | 初始难度锚点：`D0(G)=w4−e^{w5(G−1)}+1`，故 w4=D0(1) | 1.0 | 10 |
| w5 | 0.8334 | 初始难度随评分上升的指数斜率 | 0.001 | 4 |
| w6 | 3.0194 | 难度线性阻尼步长：`ΔD=−w6·(G−3)` | 0.001 | 4 |
| w7 | 0.001 | 难度均值回归权重（向 D0(4) 回归），0.001≈几乎不回归 | 0.001 | 0.75 |
| w8 | 1.8722 | 成功回忆的 S 增幅尺度（公式里是 `e^{w8}`≈6.50） | 0 | 4.5 |
| w9 | 0.1666 | 成功回忆的 S 幂衰减：`S^{−w9}` | 0 | 0.8 |
| w10 | 0.796 | 成功回忆对「可提取强度亏空」(1−R) 的敏感度 | 0.001 | 3.5 |
| w11 | 1.4835 | 遗忘后 S 的尺度系数 | 0.001 | 5 |
| w12 | 0.0614 | 遗忘后 S 对难度的幂：`D^{−w12}` | 0.001 | 0.25 |
| w13 | 0.2629 | 遗忘后 S 对旧 S 的幂：`(S+1)^{w13}−1` | 0.001 | 0.9 |
| w14 | 1.6483 | 遗忘后 S 对 (1−R) 的敏感度 | 0 | 4 |
| w15 | 0.6014 | **Hard 惩罚乘子**（仅 G=2 时乘上，<1 表示压缩增幅） | 0 | 1 |
| w16 | 1.8729 | **Easy 奖励乘子**（仅 G=4 时乘上，>1 表示放大增幅） | 1 | 6 |
| w17 | 0.5425 | 同日复习（ΔT=0）的 S 增幅尺度 | 0 | 2（动态，见 2.4） |
| w18 | 0.0912 | 同日复习的评分偏移：`e^{w17(G−3+w18)}` | 0 | 2（动态） |
| w19 | 0.0658 | 同日复习的 S 幂衰减：`S^{−w19}` | 0 | 0.8 |
| w20 | 0.1542 | **遗忘曲线衰减指数**：`R=(1+factor·t/S)^{−w20}`，`factor=0.9^{−1/w20}−1` | 0.1 | 0.8 |

### 2.2 六个公式（默认参数各落在哪）

`[一手：https://raw.githubusercontent.com/wiki/open-spaced-repetition/awesome-fsrs/The-Algorithm.md#L20-L46；fsrs-rs model_v6.rs#L28-L98]`

| 用途 | 公式 | 用到的 w |
|---|---|---|
| 遗忘曲线（可提取强度） | `R(t,S)=(1+factor·t/S)^{−w20}`，`factor=0.9^{−1/w20}−1` | w20 |
| 下次间隔（由目标保持率反解） | `I(r,S)=S/factor·(r^{1/(−w20)}−1)` | w20 + 外部 desired_retention |
| 初始稳定度 | `S0(G)=w_{G−1}` | w0–w3 |
| 初始难度 | `D0(G)=w4−e^{w5(G−1)}+1` | w4, w5 |
| 难度更新 | `ΔD=−w6(G−3)`；`D′=D+ΔD·(10−D)/9`；`D″=w7·D0(4)+(1−w7)·D′` | w4,w5,w6,w7 |
| 成功回忆后 S | `S′=S·(1+e^{w8}·(11−D)·S^{−w9}·(e^{w10(1−R)}−1)·w15^{[G=2]}·w16^{[G=4]})` | w8–w10, w15, w16 |
| 遗忘后 S | `S_f′=min(w11·D^{−w12}·((S+1)^{w13}−1)·e^{w14(1−R)},\ S/e^{w17·w18})` | w11–w14, w17, w18 |
| 同日复习后 S | `S′=S·e^{w17(G−3+w18)}·S^{−w19}`（G≥2 时强制增幅≥1） | w17–w19 |

### 2.3 由默认值直接算出的量（便于本仓对照）

`[推导：用 Python 按上述公式代入 21 个默认值算出，未调用第三方库]`

| 量 | 结果 | 读法 |
|---|---|---|
| `factor` | 0.980346 | 遗忘曲线形状常数，仅由 w20 决定 |
| D0(1)/D0(2)/D0(3)/D0(4) | 6.4133 / 5.1122 / 2.1181 / **−4.7716（夹到 1）** | 首次评 Easy 的原始难度为负，靠 clamp 到 [1,10] 兜底 |
| S0(1..4)（天） | 0.212 / 1.2931 / 2.3065 / 8.2956 | 首次评 Good 只给约 2.3 天 |
| 首次间隔@90% | 同 S0，再取整且下限 1 天 | 故 Again 首次 = 1 天（不是 0） |
| SInc（good，D=3，R=0.9） | S=1→5.31；S=10→3.94；S=100→3.00；S=365→2.61 | 稳定度越大，单次复习的相对增幅越小 |
| SInc（easy / hard，同上） | S=100 时 4.75 / 2.20 | w16/w15 的乘子作用 |
| 遗忘后 S（D=3，R=0.9） | S=1→0.33；S=10→1.44；S=100→3.87；S=365→6.08 | 与「S×常数」的乘法衰减完全不同 |

### 2.4 两套参考实现对参数边界的差异（易被忽略）

| 项 | py-fsrs 6.3.2 | fsrs-rs（Anki 内核） |
|---|---|---|
| 参数个数校验 | 长度必须 = 21，否则 `ValueError` `[一手：scheduler.py#L190-L199]` | 接受 17/19/21/34，缺位自动补齐（17→补 4 个、19→补 2 个）`[一手：inference.rs#L25；model_v6.rs#L7-L22]` |
| w19 下界 | 0 `[一手：scheduler.py#L57]` | 启用同日复习时抬到 0.01 `[一手：parameter_clipper_v6.rs#L20-L22]` |
| w17/w18 上界 | 固定 2.0 | 按再学习步数与 w11/w13/w14 动态收紧，上限 2.0 `[一手：parameter_clipper_v6.rs#L7-L18]` |
| S 值域 | `STABILITY_MIN=0.001`、`INITIAL_STABILITY_MAX=100` `[一手：scheduler.py#L56,81]` | `S_MIN=0.0001`、`S_MAX=36500` `[一手：simulation.rs#L199-L202]` |
| D 值域 | [1, 10] `[一手：scheduler.py#L106-L107]` | [1, 10] 同上 |

> 本仓若要「照抄默认参数」，必须同时选定一套**边界**，否则同一个数组会算出不同结果。建议以 fsrs-rs 为准（Anki 实际在用的那套）。

---

## ③ optimizer 与默认值的边界

### 3.1 默认值从哪来

| 事实 | 原文/位置 | 等级 |
|---|---|---|
| 默认参数是**跨用户全局拟合**的常数 | 「They have been found by running the FSRS optimizer on several hundred million reviews from ~10k users.」 | `[一手：awesome-fsrs ABC-of-FSRS.md#L15]` |
| 复习量不足时**直接使用默认参数** | 「If a user doesn't have enough reviews yet, the default parameters are used instead.」 | `[一手：同上#L15]` |
| 即便用默认参数，官方称仍优于 SM-2 | 「Even with the default parameters, FSRS is better than SM-2 algorithm.」 | `[一手：同上#L15]` |
| 默认值**同时**是 optimizer 的训练起点 | 初始化时 `initial_parameters.unwrap_or_else(|| initial_stability.chain(FSRS6_DEFAULT_PARAMETERS[4..]))` | `[一手：fsrs-rs training.rs#L559-L563]` |
| 官方禁止手工改参数 | 「Do not change the parameters manually or copy them from someone else.」 | `[一手：Anki 手册 deck-options.mdx#L463]` |

**回答「是全局常数还是每用户初值」**：主身份是**全局常数**（population prior），次身份是 optimizer 的初始化先验。对本仓（单学员、无 optimizer）而言，只有第一个身份可用——**它就是一条「群体平均学员」的先验，不是这个学员的画像**。

### 3.2 「跳过 optimizer」的代价（官方说法）

- 官方**允许**跳过：默认参数在复习量不足时是设计内的兜底路径（ABC-of-FSRS#L15）。
- 官方**承认**代价在参数不适配，但没有给出量化损失；能查到的量化只有「FSRS vs SM-2 少 20–30% 复习量」这一条，且注明来自模拟（「2026-02-12 udpate: the figure is based on simulation results」）`[一手：ABC-of-FSRS.md#L15]`。
- Anki 手册把「参数是否适配」的检查做成可选功能（Check health when optimizing），并把「少于几百条复习」列为可能不适配的原因之一 `[一手：deck-options.mdx#L487-L493]`。
- **没有查到**官方对「用默认参数 vs 用本人拟合参数」的精度对照数字。→ 记入 §5 未核实。

### 3.3 「需要多少次复习才能优化」——官方文档内部不一致

| 来源 | 说法 | 等级 |
|---|---|---|
| Anki 手册 | 「the optimizer requires several reviews to fine-tune the parameters」（无具体数字） | `[一手：deck-options.mdx#L469]` |
| Anki 手册 Health Check | 「Low number of reviews (less than a few hundred). As a machine learning algorithm, FSRS needs data to learn from.」 | `[一手：deck-options.mdx#L491]` |
| Anki FAQ Q6 | 「That was the case in earlier versions of Anki. In Anki 24.06.3 (and newer versions), the optimizer can be used with any number of reviews.」 | `[一手：https://docs.ankiweb.net/faqs/frequently-asked-questions-about-fsrs → Q6]` |
| Anki 源码注释 | 「Note this does not return an error if there are less than 400 items - the caller should instead check the fsrs_items count」 | `[一手：ankitects/anki rslib/src/scheduler/fsrs/params.rs#L78-L80]` |
| fsrs-rs 训练门槛 | `MIN_ITEMS_TO_TRAIN = 64`；训练项 < 64 时**直接返回初始化参数、不训练**；< 8 时直接返回默认参数 | `[一手：training.rs#L44, L545, L564]` |
| py-fsrs | 参数拟合**无条数门槛**；只有 `compute_optimal_retention` 要求 ≥512 条 ReviewLog | `[一手：optimizer.py#L156, L634]` |

**结论（按证据强度分层）**：
- `[一手]` 硬门槛：fsrs-rs 是 64 个训练项（不是复习条数），低于此不训练、原样返回初始化参数。
- `[一手]` 软门槛：Anki 手册把「几百条以下」列为效果可能不佳的原因；FAQ 明确 24.06.3 起不设硬门槛。
- `[未核实]` 「400 条」这个数字：只在 Anki 源码注释里作为历史说明出现，**不是**当前拒绝条件。既有笔记 §5 N4 写的「官方教程写明 400 条 / 1000 条」**与当前一手证据不符**（见 §5 第 1 条），建议该票不要沿用。

### 3.4 对本仓（单学员、几十条记录）的直接含义

| 问题 | 一手证据支持的答案 |
|---|---|
| 默认参数能不能直接用？ | 能，且这是官方设计的冷启动路径（ABC-of-FSRS#L15）。 |
| 几十条复习够不够 optimizer？ | 够「跑」，但不构成「拟合可靠」——官方只承诺不报错，不承诺精度（FAQ Q6 + 手册#L491）。 |
| 能不能声称「这是本学员的模型」？ | 不能。默认参数是 ~10k 用户的群体先验（ABC-of-FSRS#L15），本仓无法把它变成个人参数。 |
| 参数该不该手调？ | 官方禁止（deck-options.mdx#L463）。本仓若改任何一个 w，必须在文档里写明「偏离官方默认值」。 |

---

## ④ 与本仓自研双参数的结构差异与迁移代价

### 4.1 结构对照

本仓一侧 `[一手：contracts/rules.json#L159-L184；scripts/scheduler.py#L48-L60, L203-L205]`；FSRS-6 一侧见 §2。

| 维度 | 本仓 `scheduler.py` | FSRS-6 | 是否冲突 |
|---|---|---|---|
| 状态变量 | S（天）+ D（1–5，0.5 粒度） | S（天）+ D（1–10，连续） | **冲突**：D 值域与粒度 |
| 「R」的语义 | `clamp(elapsed/S, 0.25, 2.0)` 的**相对时间比** | `(1+factor·t/S)^{−w20}` 的**回忆概率**（0–1） | **冲突**：同名不同义，必须改名 |
| 评分档位 | again / hard / good / easy（4 档） | 1=again / 2=hard / 3=good / 4=easy（4 档，且 Hard 是「通过」） | 不冲突（命名与语义可对齐） |
| 成功档 S 更新 | `S′=max(S·grade_base·(1+0.35(R−1))·(1.3−0.1D), S+0.5)` | `S′=S·(1+e^{w8}(11−D)S^{−w9}(e^{w10(1−R)}−1)·w15·w16)` | **冲突**：本仓是「档位常数×线性修正」，FSRS 是「乘法增幅随 S 递减」 |
| 失败档 S 更新 | `S′=max(1.0, 0.3S)`，与 D、R 无关 | `min(w11 D^{−w12}((S+1)^{w13}−1)e^{w14(1−R)},\ S/e^{w17w18})` | **冲突**：本仓与 elapsed 无关，FSRS 依赖 R |
| 同日复习 | `elapsed==0` 特判为「只刷新召回、不涨 S」 | 有独立公式 `S·e^{w17(G−3+w18)}·S^{−w19}` | 半冲突：可保留特判，但会放弃 w17–w19 |
| 间隔 | `round_half_up(S′)`，直接由 S 得出 | `I=S/factor·(r^{1/(−w20)}−1)`，由**目标保持率 r** 反解 | **冲突**：本仓没有 desired_retention 这个旋钮 |
| 上限 | `s_max=365` 天 | `maximum_interval` 默认 36500 天；`S_MAX=36500` | 冲突（取值策略，可自选） |
| 舍入 | `int(x+0.5)`（0.5 进位） | `round()`（银行家舍入）+ 间隔下限 1 天 | 冲突（细节，需固定一套） |
| 随机性 | 全确定，同输入同输出 | `enable_fuzzing=True` 默认给间隔加 ±随机抖动 | **冲突**：直接违背本仓确定性契约 |
| 学习步 | 无 | Learning/Relearning + step 计数（默认 1m/10m 与 10m） | 缺失字段 |
| 常数个数 | 10 项 | 21 项 + desired_retention | 契约替换 |
| 复习日志 | progress.md 里的 `S=/D=/last=/due=` 文本 | 需要 (rating, delta_t) 序列才能拟合 | 缺失结构（本仓暂不需要） |

### 4.2 要「照抄」需新增/改动的字段

| 字段 | 现状 | 需要变成 | 风险 |
|---|---|---|---|
| `S` | progress.md `S=`，值域 (0,365] | 语义相同（天），值域需放宽到 (0,36500] 或继续自设 365 | 低：可沿用旧值 |
| `D` | `D=`，1–5，0.5 粒度 | 1–10 连续 | **中**：需一次性换算（如 `1+(d−1)·9/4`），且 `d_min/d_max` 与「0.5 粒度」校验都要改 |
| `R`（内部量） | `elapsed/S` 夹紧 | 概率 `(1+factor·t/S)^{−w20}` | **中**：变量名必须换（如 `rel_time` vs `retrievability`），否则读代码的人会把两个 R 当成一个 |
| `desired_retention` | 无 | 新增常数，默认 0.9 | 低：一个常量，但它决定全部间隔尺度 |
| `state` / `step` | 无 | Learning/Review/Relearning + step | 中：只在抄完整 FSRS 时才需要；只抄公式主干可省 |
| `w0..w20` | 无（现有 10 项常数） | 新增 21 项 | 低：纯常量 |
| `grade_base` / `init_s` / `d_drift` | 现有 | 被 w 系列取代 | 低：可保留作 A/B 分支 |
| `r_min` / `r_max` | 0.25 / 2.0 | FSRS 无对应物 | **冲突**：删掉即改变行为，保留则不是 FSRS |
| 抖动 | 无 | FSRS 默认开 | **冲突**：抄 FSRS 必须显式关掉 fuzzing，否则破坏幂等 |
| `maximum_interval` | 365 | 36500（FSRS 默认） | 低：可自选，但要在文档里说明偏离 |

### 4.3 迁移代价的净判断（判断，不是文献结论）

- **纯公式替换（不抄状态机）**：只需 21 个 w + desired_retention + R 改名 + D 值域迁移 + 关 fuzzing，改动集中在 `contracts/rules.json#L159-L184` 与 `scripts/scheduler.py` 的 `next_interval`。**不新增文件字段**。
- **抄完整 FSRS（含 Learning/Relearning 与 optimizer）**：需要新增 `state`/`step` 与 (rating, delta_t) 复习日志，且 optimizer 在本仓条件下拿不到足够数据（§3.4），**收益为零**。
- **最大的隐性代价不是代码，是语义**：本仓现在无法回答「这个间隔承诺的保持率是多少」；换 FSRS 后可以回答（`desired_retention`），代价是要对所有已有 `D` 做一次换算，且换算后首次间隔会跳变。

---

## ⑤ 未核实清单（不假装已解决）

1. **「400 条复习才能优化」的出处**：只在 Anki 源码注释里作为历史说明出现（`params.rs#L78`），当前 FAQ 明确 24.06.3 起无硬门槛。既有笔记 `ai-edu-products-and-curriculum-v2.md` §5 N4 的「400 条（Anki 24.04）/1000 条（更早）」**未能核到对应原文**，本文件不采信该数字。 `[未核实]`
2. **FSRS-6 的学术出处**：能核到的是 IEEE TKDE 2023 的 `Optimizing Spaced Repetition Schedule by Capturing the Dynamics of Memory`（Su, Ye 等），arXiv 上未检索到 FSRS-6 专门的 21 参数论文；arXiv 2610.10548 是第三方模型 SBD 的论文，不是 FSRS 官方论文。**未读到 TKDE 正文**。 `[未核实]`
3. **Anki FAQ Q1「首次 Good 间隔 3–5 天」与默认 S0(3)=2.3065（≈2.3 天）的差异**：未查到 Anki 是否在原生实现里对首次间隔做了额外处理。 `[未核实]`
4. **「默认参数 vs 本人拟合参数」的精度对照数字**：官方只给了 FSRS vs SM-2 的 20–30%（且注明来自模拟），没有给默认参数 vs 拟合参数的对照。 `[未核实]`
5. **w7=0.001（几乎不回归）是否为拟合到的边界值**：数值落在下界 0.001 上，怀疑是优化器贴边，但未查到官方说明。 `[未核实]`
6. **py-fsrs 与 fsrs-rs 的参数边界不一致是否会影响既有笔记 §6 的实测结论**：本次未重跑探针，只记录了差异存在。 `[未核实]`

### 引用锚点（可复现）

| 来源 | 抓取对象 | 版本 |
|---|---|---|
| awesome-fsrs wiki | `The-Algorithm.md` / `ABC-of-FSRS.md` | repo HEAD `1b1eade5`（2026-11-03） |
| py-fsrs | `fsrs/scheduler.py` / `optimizer.py` / `card.py` | `9446cb06`（2026-08-09），包版本 6.3.2 |
| fsrs-rs | `src/model_v6.rs` / `inference_v6.rs` / `training.rs` / `parameter_clipper_v6.rs` / `simulation.rs` | `47b8a16f`（2026-11-10） |
| Anki 手册 | `docs-site/manual/deck-options.mdx` | `d64812b6`（2026-10-09） |
| Anki 源码 | `rslib/src/scheduler/fsrs/params.rs` | main HEAD（抓取日） |

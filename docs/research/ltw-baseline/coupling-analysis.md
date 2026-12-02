# 三批 cutover 强耦合簇清单与悬空指针风险（票 #20 交付物）

> 数据来源：对 `baseline/v9.19.2-pre-redo` 的 127 个 `references/**.md` 做全量指针扫描，
> 按「指针源目录 → 指针目标目录」统计。**不是照抄票面分簇，是实测出来的**。
> 日期：2026-11-08。

## 1. 为什么要实测

票面（#23/#24/#25）把批次二拆成三个「强耦合簇」，隐含前提是：
**每一簇内部互指密集、簇之间引用稀疏，因此可以分批合并而不产生悬空指针。**

这个前提需要用数据检验。方法是把 127 册按目录聚成 10 个能力域，统计跨域指针：

| 能力域 | 册数 | 行数 |
|---|---|---|
| `workflow` | 12 | — |
| `assessment` | 12 | — |
| `teaching` | 15 | — |
| `data` | 9 | — |
| `ops` | 7 | — |
| `handout` | 17 | — |
| `layout` | 11 | — |
| `subjects` | 29 | — |
| `disciplines` | 12 | — |
| `routing` | 3 | — |
| **合计** | **127** | **5,413** |

## 2. 实测结果：簇并不闭合

按票面分簇归并后统计跨簇引用：

| 簇（票面） | 能力域 | 册数 | 行数 | 出边 | 入边 |
|---|---|---|---|---|---|
| A 工作流/判分/讲授/数据/运维（#23） | workflow, assessment, teaching, data, ops | 55 | 1,859 | 31 | 57 |
| B 讲义流水线/版面排印（#24） | handout, layout | 28 | 1,417 | 35 | 31 |
| C 学科群/variant（#25） | subjects, disciplines | 41 | 1,978 | 21 | 4 |
| D 路由（#26 同批定稿） | routing | 3 | 159 | 13 | 8 |

簇内引用（同批必须一起改，这部分票面判断正确）：

| 簇 | 簇内互指条数 |
|---|---|
| A | 145 |
| B | 35 |
| C | 17 |

**但簇与簇之间还有 100 条引用**，前 12 名：

| 条数 | 方向 | 跨簇 |
|---|---|---|
| 12 | handout → teaching | B → A |
| 10 | teaching → handout | A → B |
| 9 | handout → assessment | B → A |
| 9 | subjects → assessment | C → A |
| 7 | subjects → handout | C → B |
| 4 | handout → workflow | B → A |
| 3 | layout → teaching | B → A |
| 3 | routing → assessment | D → A |
| 3 | routing → workflow | D → A |
| 3 | routing → handout | D → B |
| 3 | subjects → teaching | C → A |
| 3 | teaching → subjects | A → C |

其余 88 条为长尾（每条 1–3 次），完整清单可用 `diff-baseline.py --cluster` 复查。

## 3. 结论：分批合并的正确姿势

**「任一批单独合并都不产生悬空指针」这个前提不成立。** 100 条跨簇引用意味着：
只要 B 簇（#24）把 `handout/*` 合并成一册并删掉旧文件，A 簇（#23）里那 12 条
`teaching → handout` 的指针立刻变成死链——而 A 簇在 #23 已经合并完了，不会回头改。

因此每批必须遵守：

1. **只合并本簇内的册**，跨簇指针**原样保留**，继续指向尚未合并的旧分册；
2. **不删除任何被跨簇引用的旧文件**，直到 #26（入口文档定稿）统一收口；
3. 每批结束时跑一次 `diff-baseline.py --semantic`，确认跨簇指针数量**没有增加**；
4. 收口只在 #26 做一次：所有正本册成形后，把跨簇指针一次性改指新册，然后才允许删旧册。

这条纪律替代了票面隐含的「簇闭合」假设，是 #23/#24/#25 执行时的硬约束。

## 4. 每批的准入检查（可直接执行）

```bash
# 1. 教学语义面改动必须逐条有理由
python docs/research/ltw-baseline/diff-baseline.py --semantic

# 2. 计划外变更闸口（把本批允许改的路径列进 --allow）
python docs/research/ltw-baseline/diff-baseline.py --strict \
  --allow references/handout/ --allow references/layout/

# 3. 行为机检在正常终端全绿
bash outputs/_baseline/run-matrix.sh
```

## 5. 逐文件指针热点（合并时优先看这些）

按「入边 + 出边」排序的前 15 册，是合并时最容易漏掉指向的地方：

| 总计 | 入边 | 出边 | 文件 |
|---|---|---|---|
| 37 | 15 | 22 | `references/handout/pipeline.md` |
| 30 | 8 | 22 | `references/teaching/lesson-flow.md` |
| 28 | 15 | 13 | `references/workflow/s3-block.md` |
| 28 | 15 | 13 | `references/handout/answer-box.md` |
| 24 | 17 | 7 | `references/assessment/scoring.md` |
| 22 | 9 | 13 | `references/ops/failure.md` |
| 22 | 6 | 16 | `references/ops/composition.md` |
| 21 | 9 | 12 | `references/layout/handout-page.md` |
| 20 | 9 | 11 | `references/handout/style-standard.md` |
| 20 | 7 | 13 | `references/workflow/s4-review.md` |
| 18 | 12 | 6 | `references/layout/char-typography.md` |
| 18 | 8 | 10 | `references/teaching/lesson-prep.md` |
| 18 | 8 | 10 | `references/handout/unit-schema.md` |
| 17 | 6 | 11 | `references/handout/quality.md` |
| 17 | 4 | 13 | `references/workflow/s3-cycle.md` |

`assessment/scoring.md` 入边 17 条，是全仓被指向最多的正本之一——合并判分域时，
必须先把这 17 条来源逐一登记，否则一定漏。

## 6. 与规格的差异（需要在 #23/#24/#25 落地时知会）

规格 #19 的 Implementation Decisions 写的是「强耦合簇同批」，但没说清「跨簇怎么办」。
本文件把这件事量化了：**跨簇 100 条，必须靠「保留旧册 + 收口延后到 #26」解决，
不能靠「簇足够闭合」这个未经检验的假设。**

# 票 68 · reader 图注检查坐标系回归用例（假闸口收口）

- 基线：`6674348`（v9.20.18）
- 类型：bug 修复（假闸口收口），走压缩路径，不落七态工单

## Reproduction

修复本身早在 `df81904`（v9.20.17，票 66 Spec 轴复审）落地：`check_caption` 已改读可见行
（`scripts/ltw_typography.py:632` `finditer(vis[i])`）。但把这一行单行回退成 `finditer(ln)`
（即恢复原始行坐标系）后，全仓检查仍全绿：

```
$ python -B scripts/verify_explanation.py --selftest      -> rc=0，:1951 仍 [OK]
$ python -B evals/verify-readability.py                   -> 18/18 OK
$ references/ops.md「自测」19 条                          -> 全 rc=0
```

即：没有任何一条用例会因这次回退变红。

## Root Cause

`scripts/verify_explanation.py:1948` 的回归夹具只有 code span、没有真图：

```python
span_md = ("# 第 1 节 · 示例\n\n写法示例：`![](assets/bad.svg)` 这样引用。\n")
```

`has_image_ref`（`scripts/ltw_typography.py:581`）读 `vis` 判「有没有图」，code span 已被
`compute_visible` 抹成空格 → 判为无图 → `verify_explanation.check_text` 里的
`if has_image_ref(...): check_image_rules(...)` 整块不执行 → `check_caption` 一次都没跑。

用例恒过，与修没修无关。

## Fix

回归夹具改为「每份文档先放一张真图 + 正确图注」，让 `has_image_ref` 为真、
`check_image_rules` 真的被调用；再在其后追加待测样本。共补 7 条断言（5 条行为 + 2 条夹具前置）：

1. 【前置】图检查确实被触发——`compute_visible` + `has_image_ref` 为真（夹具一退化先红）
2. code span 内图片 → 0 条 `W-READER-CAPTION`（原有用例，改到新夹具上）
3. 同一份含真图文档 → 0 条 CAPTION（证明触发真图后自身不误报）
4. 【前置】真图确实落盘且无死链——`ok.png` 存在 + 无 `E-IMG-DEADLINK`（防被当废文件清掉）
5. 围栏代码块内图片 → 0 条
6. 表格内图片 → 0 条
7. 反向：删图注 → 恰 1 条，且 code span 不凑数

> 第 3/5/6 条是**豁免回归**用例，不是闸口（坐标系回退时它们仍绿，属预期）；真正的闸口是第 1 条（锁触发）、第 2 条与第 7 条（锁坐标系）、第 4 条（锁夹具落盘）。

仅改 `scripts/verify_explanation.py` 的 selftest，不动 `ltw_typography.py` 与被测行为。

## Regression Test

变异测试（单行回退）必须 FAIL，实测：

```
$ sed -i 's/finditer(vis\[i\])/finditer(ln)/' scripts/ltw_typography.py
$ python -B scripts/verify_explanation.py --selftest
[FAIL] code span 里引述的图片语法不报 W-READER-CAPTION
[FAIL] 真图缺图注仍恰报 1 条,code span 不凑数
FAIL verify_explanation --selftest
rc=1
```

未回退时同文件 rc=0，19 条自测清单全 rc=0。

## Out of Scope

- 不改 `check_caption` 实现（行为已在 `df81904` 修复，本次只补闸口）
- 不改 `W-READER-ALT` / `W-READER-SVG` 判定
- 不重做 reader 全套豁免架构
- 不处理 `compute_visible` 转义反引号配对错位（`df81904` 自述残留，根因在配对逻辑，
  牵动 ALT / DEADLINK 两个已绿圈）
## 补充：自防护断言

实施中发现夹具本身也会退化：若后人删掉夹具里的真图，code span 那条断言会**重新变成恒过**且无人报警。因此补一条前置断言，用 `compute_visible` + `ltw_typography.has_image_ref` 钉死「图检查确实被触发」。

变异测试三种形态实测：

| 变异 | 结果 |
|---|---|
| A 未变异 | `A_rc=0` 全绿 |
| B 回退坐标系 `finditer(ln)` | `B_rc=1`，2 条 FAIL |
| C 夹具退化成无真图 | `C_rc=1`，2 条 FAIL（含自防护那条） |
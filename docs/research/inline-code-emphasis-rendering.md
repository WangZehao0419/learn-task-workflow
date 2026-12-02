# 行内代码里的加粗会不会渲染（一手核实）

> 用途：为「呈现红线 10 的判据该按源码还是按渲染写」提供渲染事实。只记录可核对的渲染事实，不含设计决策。

## 结论

| # | 结论 | 来源 | 证据等级 |
|---|---|---|---|
| 1 | **行内代码（code span）内部的 `**` 不参与强调解析**，原样输出为字面字符。CommonMark 规范原文：「Code span backticks have higher precedence than any other inline constructs except HTML tags and autolinks.」并直接给了反例：`*foo\`*\`` 渲染为 `*foo*` 而非强调 | CommonMark Spec 0.31.2 §6.1 Code spans（https://spec.commonmark.org/0.31.2/ ，正文原文抓取） | A（规范正文） |
| 2 | code span 的内容只做两种规范化：换行转空格；首尾同为空格时各去掉一个。**没有任何一步会再解析内部标记** | 同上，§6.1 | A |
| 3 | 反斜杠转义在 code span 内不生效，「All backslashes are treated literally」 | 同上，§6.1 | A |
| 4 | DSH 应用包内确实带了 `marked` 的构建产物，其 `codespan()` 分词器返回 `{type:"codespan", raw, text}`，**不带 `tokens` 字段**——即内容不会再进 inline 解析 | `app.asar` 内 `dsh/node_modules/@deepseek-ai/dsh-experimental-inspector/lib/devtools/chunks/marked-CGxJO_CC.js` | A（源码） |

## 未核实项（不得当作已知）

- **聊天界面的 MarkdownText 用哪个解析器，我没有确认。** 调用链已定位到 `AssistantMarkdown.tsx` → `MarkdownText`（来自 `@deepseek-ai/dsh-client-ui-primitives`），但该包的构建产物在 asar 里未按预期路径找到，扫描未命中。
- 因此「DSH 聊天界面渲染本仓库教学消息时，code span 内的 `**` 一定显示为字面星号」这条**只有规范与同类实现支持，缺宿主实测**。
- 要闭合这一条，最省的办法不是继续翻包，是**直接在 GUI 里发一条含 `\`the **red** apple\`` 的消息看渲染结果**——一次目视即可判定，成本远低于逆向 bundle。

## 对 learn-task-workflow 的直接含义（只列事实推出的结论）

1. 现红线 10 的六条判据全部约束 **Markdown 源码形态**（有没有 `**`、有没有 `--`、中英之间有没有空格），没有一条约束 **学员屏幕上看到什么**。规范事实 1 说明这两者在 code span 内必然分叉：源码完全合规，渲染结果是不加粗的字面星号。
2. 因此「按源码判」与「按渲染判」不是风格偏好，是**两个不同的判定对象**。前者可机检，后者对齐学员体验，二者在本类样本上结论相反。
3. 真实样本（2026-11-15 英语状语讲授轮）中，21 个表格行里的 12 处 `**` 全在 code span 内：源码层判据判它合规，学员看到的是星号。这是判据层的漏报，不是执行层的疏忽。

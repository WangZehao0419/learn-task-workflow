# 聊天界面渲染裁决：行内代码内的 ** 与 4 列表格

> 用途：闭合规格 #109 里两项「只查了规范、没查宿主」的判据。
> **2026-11-15 更新**：结论一已从「源码推断」升级为「**实测运行**」——把宿主前端真实打包产物加载进 Node，直接跑出了 HTML 输出。结论二仍为源码级。

---

## 结论一：行内代码内的 ** 渲染成**字面星号**

**证据强度：实测运行（不是规范推断，也不是源码推断）。**

### 一句话

宿主聊天正文走 **micromark + mdast-util-from-markdown**（CommonMark 兼容实现）。反引号在 micromark 里由 `codeText` 构造优先消费，反引号内的 `**` 成为 `codeTextData` 的字面字符；随后 mdast 里它是 `inlineCode` 节点，**只有 `value`、没有 `children`**；React 渲染分支 `case"inlineCode"` 只读 `e.value`，从不递归子节点。因此不存在任何路径能把它变成 `<strong>`。

### 实测输出（决定性证据）

把 asar 里的真实打包产物解出来，按浏览器同样的入口加载（补 DOM 桩），用宿主自己的解析与渲染函数跑同一段输入：

```
输入: the `**red**` apple
mdast: {"type":"root","children":[{"type":"paragraph","children":[
         {"type":"text","value":"the "},
         {"type":"inlineCode","value":"**red**"},
         {"type":"text","value":" apple"}]}]}
输出: <p>the <code>**red**</code> apple</p>
```

对照组（证明这套管线确实会加粗，排除「解析器没生效」的假阳性）：

```
输入: plain **red** apple        →  <p>plain <strong>red</strong> apple</p>
输入: **`not code`**            →  <p><strong><code>not code</code></strong></p>
输入: a `x **y** z` b          →  <p>a <code>x **y** z</code> b</p>
输入: see `a*b*c` vs *a*b*c*   →  <p>see <code>a*b*c</code> vs <em>a</em>b<em>c</em></p>
```

**流式（streaming）路径同结论**——聊天在生成过程中走的是另一条增量渲染分支（`pK`），单独实测：

```
the `**re          → <p>the `**re</p>          （未闭合时退化为字面）
the `**red**`      → <p>the <code>**red**</code></p>
the `**red**` apple → <p>the <code>**red**</code> apple</p>
```

### 证据链（文件 + 行号）

所有路径都在 `E:/DeepSeek Harness/resources/app.asar` 内。该 bundle 是压缩后的单行文件，行号意义有限，故**同时给出字符偏移**（`offset`，可直接 `slice` 复核）。

| 环节 | 文件 | 位置 |
| --- | --- | --- |
| 聊天正文调用渲染组件 | `dsh/node_modules/@deepseek-ai/dsh-client-ui-chat/lib/client.js` | line 18, col 5324：`jsx(...ui_primitives.MarkdownText,{text:block.text,streaming,labels,...})` |
| 组件源码（可读版） | `dsh/node_modules/@deepseek-ai/dsh-client-ui-chat/src/client/chat/AssistantMarkdown.tsx` | line 5 import；line 86 `<MarkdownText key={i} text={block.text} streaming={streaming} .../>` |
| primitives 包无独立目录，打进前端主包 | `dsh/node_modules/@deepseek-ai/dsh-web-frontend/dist/assets/index-Ciz7DZxv.js` | 1,065,938 B；line 194 col 4 是 `const DK=Object.freeze(...)` 导出表，其中 `MarkdownText:Bp` |
| `MarkdownText` 组件本体 | 同上 | line 179, col 63：`const Bp=x.memo(function({text,streaming,...}){ ... r?pK.render(t):fK(t,...) })` |
| 非流式渲染入口 | 同上 | line 175, col 5420：`function fK(e,t,r,i,n){const o=EW(e),...}` |
| 解析入口（带扩展） | 同上 | line 161, col 7522：`function EW(e){return Pb(u9(e,{extensions:[d9(Fb),Ab(),zW(),iC()],mdastExtensions:[f9(),dC(),Ub()]}),e)}` |
| 流式解析入口 | 同上 | line 161, col 7433：`function Vb(e){return Pb(u9(e,{extensions:[d9(Fb),Ab()],mdastExtensions:[f9(),Ub()]}),e)}` |
| mdast → React 分派 | 同上 | line 173：`case"strong": return m.jsx("strong",{children:Kn(e.children,r)})`；`case"inlineCode":{const i=e.value.replace(...); ... m.jsx("code",{children:i})}`（col 202） |
| 流式增量渲染器 | 同上 | line 176, col 7：`var pK=class{... parser=new hW(Vb) ...}` |
| micromark / mdast-util 实现 | `dsh/node_modules/@deepseek-ai/dsh-web-frontend/dist/assets/vendor-BUMdD3V7.js` | line 154, col 1697：`function y5(e,t,n){...yf(n).document().write(wf()(e,t,!0))}`（= `fromMarkdown`）；col 36809：`function x5(e){return _0([vg(),Mg(),Fg(e),jg(),Wg()])}`（= `micromark` 扩展装配） |
| codespan 分词逻辑 | 同上 | line 152, col 259209：`function t1(e,t,n){...}`，见下方原文 |

### 分词逻辑原文（不依赖运行也能论证）

`codeText` 构造（`vendor-BUMdD3V7.js` line 152, col 259209 起）：

```js
function t1(e, t, n) {
  let r = 0, a, i;
  return s;
  function s(h) { return e.enter("codeText"), e.enter("codeTextSequence"), o(h) }
  function o(h) { return h === 96 ? (e.consume(h), r++, o) : (e.exit("codeTextSequence"), l(h)) }
  function l(h) {
    return h === null ? n(h)
      : h === 32 ? (e.enter("space"), e.consume(h), e.exit("space"), l)
      : h === 96 ? (i = e.enter("codeTextSequence"), a = 0, c(h))
      : X(h) ? (e.enter("lineEnding"), e.consume(h), e.exit("lineEnding"), l)
      : (e.enter("codeTextData"), u(h))
  }
  function u(h) {
    return h === null || h === 32 || h === 96 || X(h)
      ? (e.exit("codeTextData"), l(h))
      : (e.consume(h), u)          // ← 星号落在这里：原样 consume 成 codeTextData
  }
  function c(h) {
    return h === 96 ? (e.consume(h), a++, c)
      : a === r ? (e.exit("codeTextSequence"), e.exit("codeText"), t(h))
      : (i.type = "codeTextData", u(h))
  }
}
```

关键点：进入 `codeText` 后，除反引号、空格、换行外**没有任何字符被特殊对待**——`*` 走 `u()` 的默认分支被原样 `consume`。强调（attention）解析在 micromark 里是**另一个构造**，且 `codeText` 是它的前置拦截器（`previous: e1`，line 152 col 258551：`function e1(e){return e!==96 || ...}`），所以反引号内不会启动 emphasis。

之后 mdast 产出 `inlineCode` 节点（只有 `value`，无 `children`），渲染分支只读 `e.value`。

### 复核脚本（可重跑）

本次实测的执行方式（脚本留在 `D:/me/.tmp-renderer-forensics/`，属临时目录，不在仓库内）：

1. 按 asar 格式解析 `app.asar`：偏移 12 处读 `jsonSize`，其后 `jsonSize` 字节为 JSON 目录，文件数据从 `ceil((16+jsonSize)/4)*4` 起，按目录 `offset`/`size` 取文件。
2. 抽出 `dist/assets/index-Ciz7DZxv.js` 与 `vendor-BUMdD3V7.js`，把 `.js` 后缀改成 `.mjs` 并把 index 的 `from"./vendor-BUMdD3V7.js"` 改成 `.mjs`。
3. 在 index 里 `const Ma=globalThis.dshDesktopBoot` 处截断（跳过 `new nG(#root)` 的浏览器自举），追加 `export { Bp as MarkdownText, fK as renderMarkdownToElements, EW as parseMarkdownTree, X2 as renderMdast, pK as StreamingRenderer }`。
4. Node 里补最小 DOM 桩（`document/window/navigator/ResizeObserver` 等），`await import()` 两个 mjs。
5. `parseMarkdownTree(input)` → mdast；`renderMdast(...)` → React 元素树；再序列化成 HTML。

**判据 10⑦ 在本宿主上成立，无需降级。**

---

## 结论二：4 列是宿主的硬阈值，不是我们的经验值

**证据强度：源码级确定（本次未重跑，沿用上一轮结论）。**

表格渲染器在**运行时按列数决定是否开启横向滚动**：

```
function rK(e,t,r){
  const i=e.align??null,[n,...o]=e.children,
        l=(i===null? n?.children.length??0 : i.length)>=4 && r.inBlockquote!==!0;
  return m.jsx("div",{
    className:pe(Lt.tableScroll, l?"md-table-wide":Lt.tableFill),
    tabIndex:l?0:void 0,
    children:...
  },t)
}
```

读法：

- 列数 `>= 4` 时，加 `md-table-wide` 类并设 `tabIndex: 0`（可聚焦的滚动容器）
- 列数 `< 4` 时，走 `tableFill`（填满宽度，不滚动）

也就是说 **3 列是「不滚动」与「要滚动」的分界线**，正好是判据 ⑧ 定的上限。这个数字不是我们拍的经验值，是宿主渲染器里写死的行为。

**判据 10⑧「聊天轮表格不超过 3 列」在本宿主上成立，且有实现层依据。**

---

## 仍然未覆盖的

- **代码块（fenced code）**：本次仍未单独跑；结论一的推理链（字面节点 + 只读 `value`）对它同样适用，但本文件不为它背书。
- **公式分支**：未跑。
- **表格单元格内的行内代码**：单元格走 `Kn(d.children, n)`，与正文共用同一递归，因此同样成立——**这是推断，未单独实测**。
- **引用块内的表格**：`r.inBlockquote` 为真时**强制走 tableFill**，不滚动。所以引用块里的宽表不会横向滚动，而是挤压。判据 ⑧ 未区分这个分支。
- **本轮未验证**：宿主是否在别处（例如非 web 前端、桌面端另一套 renderer）对同一段文本走了不同管线。本次只覆盖 `dsh-web-frontend` 这一条实际提供聊天界面的产物。

## 环境

- 宿主版本：`@deepseek-ai/dsh-web-frontend@0.2.2-rc.3`（`dist/assets` 由 apps/web 的 vite build 产出）
- 包体：`E:/DeepSeek Harness/resources/app.asar`，209,021,953 B，21,717 个条目
- 取证日期：2026-11-15

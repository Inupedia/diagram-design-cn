# 导出模块注册表（`--registry`）

把「可追溯模块分解图」里的 `data-block-*` 元数据导出成机器可读的 `.registry.json` 旁挂文件。**只在手动要求时执行——绝不主动运行，且只响应 `--registry`。**

## 触发

以下情况加载本文：

- 用户调用 `/diagram-design-cn:export-diagram <html 文件> --registry`（单独使用，或与 `--svg-only` / `--png-only` / `--scale` / `--output` 组合）。
- 用户用自然语言索要可追溯模块分解图（见 [`semantic-patterns.md` § 8](semantic-patterns.md)）背后的模块元数据、ID 列表、注册表或追溯数据，并且要的是结构化数据而不是图片。

本文只管 `--registry`。SVG / PNG / PDF 导出是另一套流程——见 [`export.md`](export.md)。两者可以在同一次命令里一起执行，但不共享逻辑；把本文当作独立流程，而不是那份文档的扩展。

## 范围

注册表只收录源 HTML 的 `data-block-*` 属性里已经写好的内容（定义见 [`semantic-patterns.md` § 8](semantic-patterns.md)）——仅此而已。它是**投影，不是第二个事实来源**：JSON 里的每个值都必须能追溯到文件里字面存在的属性值。本流程绝不根据图中文字、节点位置或自己的判断去推断、概括或补充某个模块的记录。

只适用于使用可追溯模块分解模式的图（树节点带 `data-block-id`）。其他图——包括没用这个模式的普通树图——没有可提取的模块；见「边界情况」。

## JSON 结构

```json
{
  "source": "example-tree-block-decomposition.html",
  "blocks": [
    {
      "id": "PAY-001",
      "name": "支付网关",
      "output": "已结算的交易记录",
      "constraint": "每笔交易恰好进入一个终态",
      "impl": "src/payments/gateway/"
    },
    {
      "id": "PAY-001-01",
      "parent": "PAY-001",
      "name": "银行卡授权",
      "input": "收银台传来的原始卡信息",
      "output": "授权令牌或拒绝",
      "constraint": "绝不持久化原始卡号",
      "assumption": "运行在 PCI 合规边界之内",
      "impl": "src/payments/authorization/"
    }
  ]
}
```

- `source`——生成注册表所用 HTML 文件的文件名（不含目录）。
- `blocks`——每个带 `data-block-id` 的节点一条，按文档顺序：即匹配节点在源文件中出现的顺序，绝不按父子关系重排。按行编写的树（先写所有第 1 层节点，再写所有第 2 层节点）就按行序导出；只有深度优先编写的树才按深度优先导出。
- `id`、`name`——始终存在；该模式下每个模块都必须有这两个属性。
- `parent`——只在非根模块上出现，与 `data-block-parent`「缺省即根」的约定一致。根模块直接省略该键，绝不写 `null`。
- `input`、`output`、`constraint`、`assumption`、`impl`——只在该节点有对应 `data-block-*` 属性时出现。属性不存在就整个省略该键，不写空字符串。

没有其他键，也没有生成时间戳：注册表应按需重新生成、在版本控制里做 diff，带实时时钟的字段会让两次对同一源的运行产出不同结果。来源和日期由 git 历史提供，不写进文件内容。

## 流程

1. 读取源 HTML 文件。
2. 找出所有带 `data-block-id` 属性的元素。没有该属性的节点不属于这个模式——静默跳过，包括模式节点与非模式树节点混排的图。
3. 对每个匹配节点，读取 `data-block-id`、`data-block-parent`、`data-block-name`、`data-block-input`、`data-block-output`、`data-block-constraint`、`data-block-assumption`、`data-block-impl` 中存在的那些。`data-block-name` 映射为 JSON 键 `name`；其余去掉 `data-block-` 前缀映射。
4. 属性值逐字保留——除首尾空白外不做裁剪、不改大小写、不重排 `impl` 路径。中文值按 UTF-8 原样写出（不转成 `\uXXXX` 转义）。
5. 按上面「JSON 结构」定义的文档顺序组装 `blocks` 数组。
6. 写到源文件旁的 `<文件名>.registry.json`（如 `example-tree-block-decomposition.html` → `example-tree-block-decomposition.registry.json`）。用户给上层导出命令指定了 `--output` 路径时照办。

## 边界情况

- **源文件里没有任何 `data-block-id` 属性**：拒绝并告诉用户；不要写一个空的 `{"blocks": []}` 文件。这多半是对根本没用该模式的图请求了 `--registry`——直说。
- **`data-block-id` 重复**：按文档顺序输出每一条匹配项；不去重、不挑一个。重复 ID 是结构正确性问题，应由单独的结构校验发现，不该由导出悄悄解决。
- **`data-block-parent` 指向文件中不存在的 ID，或父链成环**：按原样输出数据，包括断掉或成环的引用。理由同上——导出只映照源文件；结构校验是另一个显式步骤，`--registry` 本身并不隐含它。
- **源文件是 `assets/index.html`**（画廊）：拒绝，与 SVG / PNG 导出一致——问用户要具体哪张图。
- **`--registry` 与 `--svg-only` 或 `--png-only` 组合**：两份独立产物——除了所请求的矢量 / 位图格式，再额外产出注册表 JSON。`--registry` 与 `--scale` 无关；它不产出图像。

## 本流程从不做的事

- 校验 ID 唯一性、父引用能否解析、是否成环。那是单独的结构校验步骤（本技能未随附对应脚本；需要时手工核对，或在自己的仓库 CI 里检查），不由导出隐含执行。
- 把模块元数据与其绘制位置或连线几何做对照。这完全不在注册表范围内，不是延后处理——JSON 是元数据投影，不是几何审计。
- 写入生成时间戳、工具版本，或任何不是直接来自 `data-block-*` 属性的字段。
- 修改源 HTML。
- 没有明确传入 `--registry` 就自动产出 `.registry.json`。每次都手动触发，与 SVG / PNG 导出一样。

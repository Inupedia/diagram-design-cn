<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="diagram-design-cn · 用中文描述，让编码智能体画图">
</p>

## 简介与用法

用中文告诉编码智能体你想画什么，它会生成一份**可离线打开的单文件 HTML 图表**，内含 SVG 和中文字体。支持架构图、流程图、时序图、甘特图和统计图，也可以导出 SVG、PNG 和 PDF。

在终端运行这条命令安装技能。

```bash
npx skills add https://github.com/Inupedia/diagram-design-cn --skill diagram-design-cn
```

装好后，把绘图需求直接发给智能体。

> 用 diagram-design-cn 画一张订单服务的生产架构图，标出 API 网关、订单服务、消息队列和数据库，以及它们之间的调用关系。

## 成品画廊

<p align="center">
  <a href="https://inupedia.github.io/diagram-design-cn/"><img src="./assets/readme/section-gallery.svg" width="100%" alt="打开在线画廊，可切换浅色、深色和讲解样式"></a>
</p>

画廊收录 56 种图表类型。点击缩略图查看对应示例。

<table>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#architecture"><img src="screenshots/architecture.png" alt="一条 AI 客服请求怎么走？" width="100%"><br><strong>架构图</strong></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#flowchart"><img src="screenshots/flowchart.png" alt="线上告警怎么处置？" width="100%"><br><strong>流程图</strong></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#sequence"><img src="screenshots/sequence.png" alt="扫码点单链路 · 从提单到取餐码" width="100%"><br><strong>时序图</strong></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#bar"><img src="screenshots/bar.png" alt="2026 年上半年各渠道新增用户" width="100%"><br><strong>柱状图</strong></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#packet-structure"><img src="screenshots/packet-structure.png" alt="数据包结构 · 每个字段都有固定的位范围" width="100%"><br><strong>包结构图</strong></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#exploded"><img src="screenshots/exploded.png" alt="应用三层结构：一个产品的拆解" width="100%"><br><strong>爆炸图</strong></a></td>
  </tr>
</table>

<details>
<summary>展开其余图例</summary>

<table>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#architecture-delta"><img src="screenshots/architecture-delta.png" alt="订单履约：改造前与改造后" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#deployment"><img src="screenshots/deployment.png" alt="结算服务 · 生产部署" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#state"><img src="screenshots/state.png" alt="文章生命周期 · 从草稿到归档" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#event-modeling"><img src="screenshots/event-modeling.png" alt="电影票选座下单：从命令到读模型" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#er"><img src="screenshots/er.png" alt="内容平台 · 数据模型" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#db-schema"><img src="screenshots/db-schema.png" alt="电商数据库 · 订单子系统" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#requirement-traceability"><img src="screenshots/requirement-traceability.png" alt="支付合规需求：从条款到证据" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#uml-class"><img src="screenshots/uml-class.png" alt="支付域 · 类图" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#data-flow"><img src="screenshots/data-flow.png" alt="数据平台 · 谁在哪个阶段碰数据" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#process"><img src="screenshots/process.png" alt="季度入户调查 · 从问卷设计到公开发布" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#swimlane"><img src="screenshots/swimlane.png" alt="采购审批流 · 谁在什么时候接手" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#service-blueprint"><img src="screenshots/service-blueprint.png" alt="线上挂号就诊——患者看不见的那一半" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#org-chart"><img src="screenshots/org-chart.png" alt="研发部责任图 · 谁拥有什么" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#tree"><img src="screenshots/tree.png" alt="订单系统模块分解" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#mindmap"><img src="screenshots/mindmap.png" alt="短视频账号运营" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#dependency"><img src="screenshots/dependency.png" alt="TypeScript 单仓 · 依赖结构" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#git-graph"><img src="screenshots/git-graph.png" alt="2.4 版本发版分支：功能合入、切发布、热修复回流" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#wardley"><img src="screenshots/wardley.png" alt="AI 助手产品 · Wardley 地图" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#nested"><img src="screenshots/nested.png" alt="数据访问边界" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#layers"><img src="screenshots/layers.png" alt="AI 应用技术栈 · 差异化到底发生在哪一层" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#fishbone"><img src="screenshots/fishbone.png" alt="查询 p99 延迟事故 · 根因分析" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#sbgn"><img src="screenshots/sbgn.png" alt="己糖激酶迈出糖酵解第一步" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#kanban"><img src="screenshots/kanban.png" alt="数据平台迭代看板 · 2026 W36" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#timeline"><img src="screenshots/timeline.png" alt="App 2.0 · 2025–2026 五个关键节点" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#steps"><img src="screenshots/steps.png" alt="个人所得税年度汇算：五步办完" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#journey"><img src="screenshots/journey.png" alt="协作工具试用转付费 · 第一周" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#story-map"><img src="screenshots/story-map.png" alt="报表工具 · 首个发布" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#gantt"><img src="screenshots/gantt.png" alt="App 2.0 重构 · 十二周排期" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#schedule-network"><img src="screenshots/schedule-network.png" alt="服务端接口有 2 天时差，其余四道工序决定 11 天工期" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#quadrant"><img src="screenshots/quadrant.png" alt="团队 AI 自动化机会 · 2026 H2" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#loop"><img src="screenshots/loop.png" alt="开发者工具的增长飞轮" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#pyramid"><img src="screenshots/pyramid.png" alt="用户参与金字塔 · 少数人创造多数价值" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#venn"><img src="screenshots/venn.png" alt="数据团队成员画像" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#waterfall"><img src="screenshots/waterfall.png" alt="云成本预算桥 · 2025 → 2026" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#line"><img src="screenshots/line.png" alt="近 12 周活跃用户趋势" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#scatter"><img src="screenshots/scatter.png" alt="广告计划：展示量 × 转化率" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#dumbbell"><img src="screenshots/dumbbell.png" alt="改版后，哪些自助流程更容易一次完成？" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#radar"><img src="screenshots/radar.png" alt="存储方案选型评估" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#polar"><img src="screenshots/polar.png" alt="在线课堂并发负载 · 分时段" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#sankey"><img src="screenshots/sankey.png" alt="流水线算力 · 一个月的构建分钟" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#treemap"><img src="screenshots/treemap.png" alt="对象存储占用分布" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#unit-grid"><img src="screenshots/unit-grid.png" alt="每 100 名新用户，38 名来自好友邀请" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#heatmap"><img src="screenshots/heatmap.png" alt="支付在迭代 4 出的事故" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#axonometric-plan"><img src="screenshots/axonometric-plan.png" alt="三层办公区：团队真正落座的地方" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#high-level"><img src="screenshots/high-level.png" alt="K8s 数据栈全景" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#medallion"><img src="screenshots/medallion.png" alt="五层奖章架构 · 季度调研数据" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#it-state"><img src="screenshots/it-state.png" alt="现行 IT 版图 · 数据平台建成之前" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#dp-integration"><img src="screenshots/dp-integration.png" alt="数据平台集成拓扑" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#dp-security-matrix"><img src="screenshots/dp-security-matrix.png" alt="平台访问矩阵" width="100%"></a></td>
    <td width="33%" align="center"><a href="https://inupedia.github.io/diagram-design-cn/#procedure-chart"><img src="screenshots/procedure-chart.png" alt="一张报销单等了一天才审核" width="100%"></a></td>
  </tr>
</table>

</details>

## 致谢

- 图表模板、导入和导出能力来自上游项目 [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)。
- 中文排版、字体嵌入、主题样式和可读性检查参考了 [patrick-xin/diagram-design-zh](https://github.com/patrick-xin/diagram-design-zh)。

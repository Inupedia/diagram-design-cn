### 类型路由（56）

类型或变体名不在下表时，用 `python3 <技能目录>/scripts/catalog.py <名称>` 查询 [资源清单](catalog.json)，只载入匹配的参考。

| 要画的是…… | 类型 | 参考 |
|---|---|---|
| 系统的组件与连接；管理域与流量域的嵌套作用域；DDD 限界上下文映射 | **架构图**（含包含作用域与上下文映射变体） | [type-architecture.md](type-architecture.md) |
| 同步的改造前 / 改造后拓扑对照，附变更台账 | **架构变更对比** | [type-architecture-delta.md](type-architecture-delta.md) |
| 现代化之前按阶段或部门的存量 IT 版图 | **IT 现状图** | [type-it-state.md](type-it-state.md) |
| 带分支的决策逻辑（审批 / 判定） | **流程图** | [type-flowchart.md](type-flowchart.md) |
| 参与者之间按时间的消息（调用链 / 请求响应） | **时序图** | [type-sequence.md](type-sequence.md) |
| 状态 + 转移 + 守卫（订单状态 / 生命周期） | **状态机** | [type-state.md](type-state.md) |
| 实体 + 字段 + 关系 | **ER / 数据模型** | [type-er.md](type-er.md) |
| 编号的简短方法步骤，配图标与一句说明 | **步骤图** | [type-steps.md](type-steps.md) |
| 时间轴上的事件（里程碑 / 路线图）；线性资产按比例标站点与跨度（线路条带） | **时间线** | [type-timeline.md](type-timeline.md) |
| 分支模型、发版与热修、回移、rebase 与 merge | **Git 分支图** | [type-git-graph.md](type-git-graph.md) |
| 跨职能流程与交接（长泳道支持重复背景道名） | **泳道图** | [type-swimlane.md](type-swimlane.md) |
| 双轴定位 / 优先级（2×2） | **象限图** | [type-quadrant.md](type-quadrant.md) |
| 多实体 × 3～5 项量化评分 | **雷达图** | [type-radar.md](type-radar.md) |
| 单序列环形类目（时辰 / 星期 / 月份） | **极坐标图** | [type-polar.md](type-polar.md) |
| 增强回路：末步喂首步，中心累积状态 | **飞轮** | [type-loop.md](type-loop.md) |
| 以包含关系表达层级 / 作用域 | **嵌套图** | [type-nested.md](type-nested.md) |
| 父子关系（分类树 / 文件树 / 块分解） | **树形图** | [type-tree.md](type-tree.md) |
| 发散整理（脑图 / 头脑风暴 / 知识框架） | **思维导图** | [type-mindmap.md](type-mindmap.md) |
| 人、智能体、团队的归属、汇报、路由与升级 | **组织架构图** | [type-org-chart.md](type-org-chart.md) |
| 抽象层级堆叠（技术栈 / OSI） | **分层堆叠** | [type-layers.md](type-layers.md) |
| 一个物体沿一个轴拆开：拆解、开箱、装配顺序 | **爆炸轴测图** | [type-exploded.md](type-exploded.md) |
| 一层楼或一个场地斜俯视：房间家具、分期楼栋 | **轴测平面图** | [type-axonometric-plan.md](type-axonometric-plan.md) |
| 集合交集 | **维恩图** | [type-venn.md](type-venn.md) |
| 等级层次或转化流失 | **金字塔 / 漏斗** | [type-pyramid.md](type-pyramid.md) |
| 跨类目的数量比较 | **柱状图** | [type-bar.md](type-bar.md) |
| 同一指标按类目比较两个值及其变化（改版前后 / 目标与实际） | **哑铃图** | [type-dumbbell.md](type-dumbbell.md) |
| 期初总量经带符号的分项走到期末（预算桥 / 人数增减） | **瀑布图** | [type-waterfall.md](type-waterfall.md) |
| 部分与整体，面积即故事；双向份额用马赛克变体 | **矩形树图** | [type-treemap.md](type-treemap.md) |
| 一个有界整体按 100 个等大单元计数；二维分类矩阵用圆面积编码频次（打孔卡变体） | **单元格图** | [type-unit-grid.md](type-unit-grid.md) |
| 交叉分类矩阵，格子填色编码数值 | **热力图** | [type-heatmap.md](type-heatmap.md) |
| 随时间的连续趋势；两态变化（斜率图）、每系列分布（山脊图）、多次排名变化（凹凸图） | **折线图** | [type-line.md](type-line.md) |
| 任务与阶段排在时间上 | **甘特图** | [type-gantt.md](type-gantt.md) |
| 由工期推出的任务先后、关键路径与总时差 | **进度网络图** | [type-schedule-network.md](type-schedule-network.md) |
| 两变量的相关或分布；气泡（三变量）、蜂群（一变量逐点）、箱线（每组五数概括） | **散点图** | [type-scatter.md](type-scatter.md) |
| 容器集群上的端到端数据栈 | **数据栈全景图** | [type-high-level.md](type-high-level.md) |
| 多角色串行流程与数据交接 | **流程** | [type-process.md](type-process.md) |
| 同一数据的多质量层级与访问策略 | **奖章架构** | [type-medallion.md](type-medallion.md) |
| 按角色划分的数据流：每步谁做什么 | **数据流** | [type-data-flow.md](type-data-flow.md) |
| 数据平台的接入拓扑：源 → 核心 → 消费 | **数据平台集成图** | [type-dp-integration.md](type-dp-integration.md) |
| 角色 / 组件的访问权限矩阵 | **数据平台安全矩阵** | [type-dp-security-matrix.md](type-dp-security-matrix.md) |
| 数量跨阶段分流与汇合，带宽即数量 | **桑基图** | [type-sankey.md](type-sankey.md) |
| 一个结果的多类原因（根因分析 / 复盘） | **鱼骨图** | [type-fishbone.md](type-fishbone.md) |
| 价值链 × 演进：自建、外购与正在移动的部分 | **Wardley 地图** | [type-wardley.md](type-wardley.md) |
| 按状态的在制工作，含 WIP 限与阻塞项 | **看板** | [type-kanban.md](type-kanban.md) |
| 一个人跨阶段的行为与感受 | **用户旅程** | [type-journey.md](type-journey.md) |
| 顾客所做 vs 服务隐藏的部分，跨阶段，带可见线 | **服务蓝图** | [type-service-blueprint.md](type-service-blueprint.md) |
| 软件实际落位：分区、主机、制品、副本、端口 | **部署图** | [type-deployment.md](type-deployment.md) |
| 树表达不了的扇入与环；弧线图变体（节点排一行，弧高即跨度） | **依赖图** | [type-dependency.md](type-dependency.md) |
| 类、操作、继承与组合 | **UML 类图** | [type-uml-class.md](type-uml-class.md) |
| 叙事主干按发布切片，带切线 | **用户故事地图** | [type-story-map.md](type-story-map.md) |
| 物理表：SQL 类型、约束、索引、列到列外键 | **数据库 schema** | [type-db-schema.md](type-db-schema.md) |
| 生物过程的物种/过程二部图 | **SBGN 生物过程图** | [type-sbgn.md](type-sbgn.md) |
| 需求、设计元素与测试以稳定 ID 相连，缺口显式标出 | **需求追溯** | [type-requirement-traceability.md](type-requirement-traceability.md) |
| 跨有序阶段的命令、产生的事件与读模型 | **事件建模** | [type-event-modeling.md](type-event-modeling.md) |
| 按绝对位偏移和位宽画固定宽度的报文或数据帧 | **数据包结构图** | [type-packet-structure.md](type-packet-structure.md) |
| 追踪行政或业务手续中的人员动作、单据交接、等待、核验和归档 | **办事流程图** | [type-procedure-chart.md](type-procedure-chart.md) |

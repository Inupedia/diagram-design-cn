# ADR 0005：类型超集（54 = 上游 52 + 2）

## 状态

已采纳

## 背景

上游提供 52 种视觉类型。中文参考版另有思维导图、哑铃图，且把架构变更对比等写进变体。需要一种清单让智能体按名发现参考与示例。

## 决策

- 对外宣称 **54** 种：上游 52 + `mindmap` + `dumbbell`。
- 上游后来把 dumbbell / arc / box-plot 等收为子语法或变体的，在 `catalog.json` 里用 `variants` 挂接，仍保留独立中文文档与示例以便发现。
- `architecture-delta` 等上游已独立成类型的，给独立 `type-*.md` 与路由行。

## 后果

- `catalog.py` 与 SKILL 类型表必须与 `catalog.json` 同步；`check_project.py` 校验计数与链接。

---
description: 保存、加载、查看、更新、重置或删除 diagram-design-cn 品牌样式档案
argument-hint: "[list|save|load|show|update|reset|delete] [name]"
---

从 Pi 公布的 `SKILL.md` 路径定位 `diagram-design-cn`（不要假设技能位于当前工作目录下），读取 `SKILL.md` 与相邻的 `references/profiles.md`，通过随包 `scripts/profiles.py` 管理品牌样式档案。存储路径、严格 slug 校验、元数据、项目 `.diagram-design` 标记优先解析、结构校验与错误处理，一律以该参考为唯一权威依据。

完整参数字符串：`$ARGUMENTS`

## 子命令路由

- 无参数 → `list`，并标出当前由项目 `.diagram-design` 标记或工作副本激活的档案。
- 只给 `<name>` 不带动作 / `switch <name>` → 等同于 `load <name>`。
- `save [name]`、`load [name]`、`list`、`show`、`update [name]`、`reset`、`delete [name]` → 按参考文档执行对应流程。
- 缺少必填档案名 → 列出可用档案并询问，绝不自行编造 slug。
- 未知子命令或多余参数 → 展示合法用法并停止，不写入任何文件。

## 必须行为

1. 将 `.diagram-design` 视为不可信输入，只接受参考文档规定的严格标记语法与规范化用户档案路径。
2. 覆盖已有档案、修改项目标记或删除档案前必须先向用户确认。
3. 使用项目标记选定档案时，直接读取生效档案，不改动已安装技能包的工作副本。
4. 写入或更新后重新读取核验，再汇报当前生效档案及受影响的文件或标记路径。

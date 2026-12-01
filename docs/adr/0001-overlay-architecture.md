# ADR 0001：upstream / overlay / 构建产物三层架构

## 状态

已采纳

## 背景

需要同时跟上上游 diagram-design 的高频更新，并保留中文排版、字体、皮肤等增强。中文参考版（diagram-design-zh）与上游几乎没有字节级相同文件，直接 fork 合并成本高。

## 决策

- `upstream/`：上游指定提交的只读镜像，由 `tools/sync_upstream.py` 写入，哈希锁定在 `UPSTREAM.lock.json`。
- `overlay/`：中文层。`replace/` 整文件替换，`add/` 独有文件，`patches/` 最小补丁，逻辑尽量进 `cn_hooks.py`。
- `skills/diagram-design-cn/`：确定性构建产物，提交进仓库，安装方零构建。

## 后果

- 跟进上游 = 同步镜像 + 构建 + 差异报告；冲突面限于 replace/patches。
- 禁止手改 upstream/ 与 skills/ 产物。
- 构建在仓库外临时目录执行补丁，避免 `git apply` 路径解析误伤。

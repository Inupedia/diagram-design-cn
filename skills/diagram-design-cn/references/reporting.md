## 13. 反馈技能问题

当技能本身出错或能力缺失时（随包脚本报错或误判、导入导出异常、文档与代码不一致、某类图表需求尚不支持），在当前对话里为用户起草一份本地 Issue 草稿。用户自己的输入失误或单纯的审美偏好差异不算缺陷，不必起草反馈。

1. 在对话中提供结构化草稿：缺陷草稿包含技能版本、涉及模块、最小复现步骤（使用脱敏的合成样例）、预期结果与实际结果；功能建议说明要表达的内容与适用范围。
2. 严格脱敏：只写入已经核实且适合公开的信息。**客户名称、本地目录路径、原始图表全文、原始错误日志、环境变量、IP 与凭证均不得进入草稿**。
3. 本安装包不内置自动上报脚本，**反馈流程仅限本地对话起草，禁止联网读取公开议题或调用外部接口自动提交**。请用户核对完整草稿后，由用户在对应仓库手动查重并提交：
   - 中文示例、中文排版、字体内嵌与覆盖层问题：[diagram-design-cn Issues](https://github.com/Inupedia/diagram-design-cn/issues)
   - 确定属于上游引擎、几何校验或提取器的问题：[diagram-design Issues](https://github.com/cathrynlavery/diagram-design/issues)
4. 每个独立问题单独起草一份议题。

绝不把疑似安全漏洞发成公开 Issue；对应的私有安全通报表单位于 https://github.com/cathrynlavery/diagram-design/security/advisories/new。

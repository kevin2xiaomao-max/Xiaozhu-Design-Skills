# 验证代码库

验证过的代码、参数与实验结论必须沉淀到这里；未验证的只能进候选，
被否的记 rejected 防重蹈。规则全文见 skills/verified-code-library。

- 索引：[registry.md](registry.md)
- 条目：entries/ 下每条一个 md，字段含状态/证据等级/来源/日期/适用与不适用/代码或参数。
- 证据等级：A 真机放行 / B CI+截图 / C agent 报告未独立验证。
- 没有确切源码时只写参数与结论，禁止伪造实现。
- 新条目用 templates/verified-code-entry.md，并登记 registry。

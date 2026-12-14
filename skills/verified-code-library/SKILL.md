---
name: verified-code-library
description: 复用旧代码/参数或把新验证结果入库时加载：证据等级 A/B/C、入库字段、候选与 rejected 管理、过期参数 superseded 标注。验证过的必须沉淀，未验证不得冒充。
---

# verified-code-library

## Purpose
让每款软件站在上一款的验证结果上：好代码带证据复用，坏方案留档防重蹈，参数过期有标注。

## When to Use
- 实施前查可复用实现/参数
- 批次验收后入库
- 方案被否后记 rejected

## Required Context
- verified-code/registry.md 索引
- 本次验证的证据材料

## Core Rules
- 证据等级：A 真机放行（用户确认）；B CI+截图独立核对；C agent 报告未独立验证。
- 状态：verified（A/B）/ candidate（未放行）/ rejected（被否）/ superseded（被新参数取代，注明取代者）。
- 入库字段：状态、证据等级、来源、日期、适用与不适用、代码或参数、复用注意。
- 没有确切源码时只写参数/结论与来源，禁止伪造 Swift 实现。
- 复用前先查目标软件 profile 适配（色彩/几何/业务差异），不整段照抄。
- 被否方案必须记否决理由与日期，防止换个 agent 再提案一遍。

## Workflow
1. 验收后按 templates/verified-code-entry.md 建条目。
2. 登记 registry.md 一行索引。
3. 复用时在任务提示词引用条目 id 与证据等级。
4. 参数更新时旧条目标 superseded 并链到新条目，不删历史。

## Forbidden Actions
- 禁把 candidate 写成 verified；禁 C 级证据宣称真机通过。
- 禁伪造代码细节、测试数字或用户放行记录。
- 禁删 rejected 条目（防重蹈的价值就在留档）。

## Verification
- 条目字段齐全、registry 已登记、validate-skills.py 通过。
- 引用条目时证据等级与原文一致。

## Related Skills
ios-qa-release、agent-workflow、app-style-profile

## References
- [证据等级判定](references/evidence-levels.md)

---
name: ios-qa-release
description: 测试、验收、发布时加载：编译、静态审计、深浅截图、真机验证、无障碍与回归的证据标准；报告严格区分 PASS/FAIL/BLOCKED/NOT RUN，未执行不推测通过。
---

# ios-qa-release

## Purpose
验收结论只认据：跑过的写结果，没跑的写 NOT RUN，真机感受与报告冲突时以真机为准。

## When to Use
- 批次验收、发版前检查、CI 结果解读
- 审查 agent 报告是否冒充通过

## Required Context
- 本批目标与验收标准（实施前写定）
- 真机、录屏、截图条件

## Core Rules
- 四态标记：PASS（实测通过）/ FAIL（实测失败）/ BLOCKED（被外部条件挡住，写明）/ NOT RUN（未执行）。
- 编译成功不等于功能通过；CI 全绿不等于真机可用；点按不等于手势。
- 截图逐张看、录屏逐段看；只看稳态不下动效结论。
- 报告含：改动文件、测试数字、证据路径、遗留问题、NOT RUN 清单。
- 构建产物记录版本、提交、校验信息；未签名包明确标注需自签。

## Workflow
1. 按验收标准逐项执行：编译→静态审计→深浅截图→真机→无障碍→回归。
2. 每项当场记四态与证据，不事后补记印象。
3. 汇总报告，遗留问题分级并给出下一步与责任方。
4. 用户真机放行后才升级结论（如 RC→正式）。

## Forbidden Actions
- 禁把 NOT RUN 写成通过或省略不报。
- 禁用 agent 自报代替独立验证后宣称收口。
- 禁在报告里把计划写成进度。

## Verification
- 报告四态齐全且每项有证据或缺口说明。
- 发布清单 templates/release-checklist.md 逐项勾选。

## Related Skills
agent-workflow、ios-performance、verified-code-library

## References
- [证据等级与报告要点](references/evidence-standards.md)

---
name: agent-workflow
description: 给外部 AI agent 派活、排批次、审回报时加载：Appwright/DeepSeek/Muse/xcross/agent-iphone/Codex 分工、步数限制、交接格式与用户最终放行权。
---

# agent-workflow

## Purpose
多 agent 协作秩序：用户定目标与放行，AI 分工执行，证据说话，不越闸、不叠任务、不冒充通过。

## When to Use
- 写实施/审计提示词、排批次队列
- 审 agent 报告与源码包
- 跨工具交接（手机端/Windows/GitHub）

## Required Context
- 目标软件 profile 与本批目标
- 各工具当前能力边界（见下）

## Core Rules
- 分工：Appwright 手机端 Swift 编码即时预览；DeepSeek 为其底座编码与编译验证；Muse 管 GitHub/文档/版本；xcross 在 Windows 编译签名装真机；agent-iphone 远程真机操作录屏截图；Codex 做架构审查、复审与裁决建议。
- Appwright 单次约 40 步：任务拆 15–25 步小批，一批一目标，先审计再实施，高风险区先只读后批准。
- DeepSeek 读不了 GitHub：任务必须附源码或本地 md 上下文，不只贴链接。
- 不在正在执行的任务中途追加新任务；新想法排下一块。
- thread.json 是 agent 正文：用户发来后直接提取、存本地、上 GitHub、同条回复贴地址，不等追问。
- Windows/PowerShell 命令发可复制文本，多步骤一次列全，不语音逐字拼符号。
- 用户拥有最终放行权；AI 不得自行宣布未完成批次通过。

## Workflow
1. 写任务：目标、范围、允许/禁止改动、护栏、验收证据、步数预算（用 templates/）。
2. 派发前自查：上下文是否自包含、参数是否过期、闸门是否越过。
3. 回报审查：代码+截图+录屏联合核对，定位到文件，查 NOT RUN 冒充。
4. 结论分已完成/进行中/排队/未开始，阻塞写原因与方案。

## Forbidden Actions
- 禁把登记候选/审计/原则通过升级为实施批准。
- 禁转发读不了源码的评审的修复提示。
- 禁在用户未放行时合并、发布或宣布收口。

## Verification
- 每批有 Build/测试/截图/改动文件/提交证据，缺口如实列。
- 交接记录可供新对话续跑（目标、状态、遗留、参数）。

## Related Skills
ios-qa-release、verified-code-library

## References
- [交接包要素](references/handoff-checklist.md)

---
name: privacy-ai-safety
description: 涉及 AI 解析、语音图片入账、API Key、分享卡、通知锁屏内容时加载：确认卡后才写入、本地规则不冒充真 AI、敏感经营信息不外露。
---

# privacy-ai-safety

## Purpose
AI 能力扩张不以数据安全与隐私为代价：解析可错，写入必须经人确认；敏感信息默认不离开 App。

## When to Use
- AI 文字/语音/图片解析与自动入账
- BYOK 密钥接入、模型选择
- 分享卡、通知、小组件、锁屏内容设计

## Required Context
- 目标软件 profile 的隐私红线与业务数据范围

## Core Rules
- 确认链：AI/语音/图片解析结果先进确认卡，用户确认后才写数据；可改可弃，未确认零写入。
- 诚实标注：本地规则解析不包装成真 AI；模型能力与限制如实说明。
- 密钥：BYOK 存 Keychain 等安全存储，不进聊天、日志、仓库；单独限额、可吊销。
- 敏感信息：营业额、利润、客户电话与地址不进锁屏、小组件、分享卡、通知正文。
- 分享卡只含汇总与提醒；电话地址在界面与日志中脱敏。
- 联网搜索/第三方 API 发送内容最小化，敏感字段先脱敏。

## Workflow
1. 画数据流：输入→解析→确认→写入→展示/分享，逐段标敏感字段。
2. 确认卡设计：原文对照、可编辑、置信低时明确提示。
3. 密钥接入走安全存储与限额，验证吊销路径。
4. 分享/通知/小组件逐字段核对红线清单后才发布。

## Forbidden Actions
- 禁解析结果直写账目；禁把规则引擎宣传为 AI。
- 禁敏感经营信息出现在锁屏/通知/分享卡/小组件。
- 禁密钥明文进代码、仓库、聊天记录。

## Verification
- 未确认不写入的证据；错例可改可弃；分享物逐字段核对记录。
- 密钥存储与吊销实测，未测标 NOT RUN。

## Related Skills
swiftui-engineering、ios-qa-release、agent-workflow

## References
- [敏感字段红线表](references/sensitive-fields.md)

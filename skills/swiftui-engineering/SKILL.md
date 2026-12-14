---
name: swiftui-engineering
description: 写、改、评审 SwiftUI 代码时加载：架构拆分、状态数据流、SwiftData、并发、内存生命周期、无障碍与测试的通用工程规则。通用建议不覆盖各软件 profile 的冻结规则。
---

# swiftui-engineering

## Purpose
通用 SwiftUI 工程能力，保证代码可维护、数据可靠、性能可测；项目专属约束查对应 profile。

## When to Use
- 新功能实施、重构、代码评审
- SwiftData 模型/迁移、并发与异步任务
- 拆大文件、治状态混乱

## Required Context
- 目标软件 profile（冻结规则、Schema/Repository 保护范围）
- 现有架构：先读再改，提出最小变更方案

## Core Rules
- 组件拆分：View 只管呈现，状态与副作用进 Observable/Repository 层；单文件过大（约 >800 行）优先拆分且只拆不改行为。
- 状态单一数据源：同一状态不双写；派生值用计算属性不用副本同步。
- SwiftData：禁 destructive migration；Schema 变更先影响分析；保存走统一 SaveHelper 式入口，禁静默 try? save 吞错误。
- 并发：UI 状态回主线程；长任务可取消；不在 View body 里做重计算或 I/O。
- 内存：图片降采样+缓存；列表懒加载；页面按需创建、保留状态。
- 无障碍：Dynamic Type 大字号不截断关键信息；图标按钮有标签；点击区 ≥44pt。
- 错误处理：失败要可见、可恢复，不吞异常、不伪造数据。

## Workflow
1. 只读摸清现有架构与调用链，列影响面。
2. 给最小变更方案与验证方法，高风险区（Schema/启动/主题）先批准再改。
3. 小步实施，每步可编译；补/改对应测试。
4. 报告附改动文件、测试结果、NOT RUN 项。

## Forbidden Actions
- 禁未经批准删除或重构现有功能、擅自扩大实施范围。
- 禁用通用最佳实践覆盖 profile 冻结规则。
- 禁静默吞保存错误、compactMap 静默丢行等数据丢失写法。

## Verification
- 编译通过 + 相关单元/UI 测试结果如实报。
- 数据路径有失败注入或回滚证据时才称可靠。

## Related Skills
ios-performance、ios-qa-release、agent-workflow

## References
- [SwiftData 与保存可靠性清单](references/swiftdata-safety.md)

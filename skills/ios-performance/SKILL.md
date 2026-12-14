---
name: ios-performance
description: 处理卡顿、内存、冷启动、壁纸/玻璃成本时加载：隔离实验方法、Instruments 与真机测量、回归记录。没有证据不删玻璃动画功能，不用全局 opacity 掩盖问题。
---

# ios-performance

## Purpose
用可复现的测量定位性能问题，区分相关与因果，保护已有功能与动画不被无证据牺牲。

## When to Use
- 冷启动慢/崩、峰值内存高、切页卡顿重影
- 壁纸、玻璃、模糊等合成成本评估
- 性能批次立项与验收

## Required Context
- 目标软件 profile 与历史实验结论（verified-code）
- 真机与采样方法（footprint、Instruments）

## Core Rules
- 冷启动只建首屏，其他页/侧栏按需创建且保留状态；壁纸降采样+缓存不阻塞首帧。
- 单变量隔离实验：一次只改一个因素，报峰值/稳态与采样时点；相关不等于因果，结论保留限定。
- 历史结论（Soda 实测）：壁纸合成实验约 65MB 内存增量，浅色 dawn 的 sheen plusLighter 为主嫌疑、MeshGradient 次之；玻璃实色隔离仅约 +0.3MB，非主要来源。
- Material/毛玻璃成本按实测说话；禁全卡实时 blur。
- 宿主环境因素（如 Appwright guest 累积 run）先排除，再归因 App 代码。

## Workflow
1. 先只读审计与基线采样（冷启动多次、峰值、稳态）。
2. 提出嫌疑排序与隔离实验设计，用户批准后实施。
3. 每轮报数字+方法+限定；有效优化入库 verified-code。
4. 验收：冷启动多次不崩、峰值/稳态目标、深浅截图、功能回归。

## Forbidden Actions
- 禁无证据删除玻璃、动画或现有功能换稳定。
- 禁全局 opacity 掩盖性能/渲染问题；禁吞异常、伪造数据。
- 禁用模拟器/单次采样冒充真机结论；禁把截图测量效应写成 App 涨幅。

## Verification
- 真机多次冷启动与峰值记录；实验前后同口径对比。
- 未测项标 NOT RUN，推断标明是推断。

## Related Skills
ios-motion、ios-theme-system、ios-qa-release

## References
- [隔离实验记录模板与历史数据](references/isolation-experiments.md)

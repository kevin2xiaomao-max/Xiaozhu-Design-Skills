---
name: ios-motion
description: 做 iOS 动效、手势、转场时加载：弹簧参数、matchedGeometryEffect、数字与符号过渡、滚动效果、触感与 Reduce Motion 降级；手势类必须真机录屏验证。
---

# ios-motion

## Purpose
统一动效语言：原生动画优先、可打断、跟手、有降级；参数可复用、验收有证据。

## When to Use
- 页面转场、侧栏开合、卡片展开
- 金额/数字变化、图标状态切换
- 手势跟随与吸附

## Required Context
- 目标软件 profile 的动效冻结项
- 真机录屏条件（手势验收必需）

## Core Rules
- 快速状态变化 .snappy；布局变化 .smooth；自定义弹簧 response 0.35、dampingFraction 0.85；.bouncy 少用。
- 共享元素 matchedGeometryEffect：同 id、状态变化包 withAnimation。
- 金额变化 .contentTransition(.numericText())；SF Symbol 用 symbolEffect / .contentTransition(.symbolEffect(.replace))。
- 滚动效果 scrollTransition；大列表只动画 offset/scaleEffect，不动画 frame。
- 触感：选择 .sensoryFeedback(.selection)，完成 .success，吸附 .impact(weight: .light)。
- Reduce Motion 开启时降级为透明度变化。
- 手势统一 progress 驱动、必须跟手；动画中段无重影叠字。

## Workflow
1. 先定义效果与参数，再写代码；参数写进任务提示词不靠感觉。
2. 实现后真机录屏完整过程（打开/关闭/中断/反向）。
3. 逐段看录屏核对跟手、重影、落点；报告手势项单独标 PASS/NOT RUN。
4. 验证过的参数组合入库 verified-code。

## Forbidden Actions
- 禁整页快照残影冒充转场；禁开屏淡出+首页淡入+壁纸延迟淡入叠层。
- 禁用点按通过冒充手势通过；禁静态截图宣布手势验收。
- 禁为凑几何数值做变形（拉伸/压扁）掩盖比例问题，报数值等裁决。

## Verification
- 真机录屏逐段核对；Reduce Motion 降级实测。
- 未实测项标 NOT RUN / NOT VERIFIED，不写已通过。

## Related Skills
ios-sidebar-navigation、ios-performance、ios-qa-release

## References
- [动效参数速查](references/motion-params.md)

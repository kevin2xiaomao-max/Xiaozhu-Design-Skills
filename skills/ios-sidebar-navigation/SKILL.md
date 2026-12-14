---
name: ios-sidebar-navigation
description: 做 Muse 式侧边栏/浮卡导航时加载：主页面与底栏整体缩小右移、侧栏独立前景、统一 CardMetrics 几何、手势分别真机验证。禁过期旧参数，禁自绘底栏。
---

# ios-sidebar-navigation

## Purpose
侧边栏作为独立前景浮层，主内容缩成圆角浮卡让位；几何一处定义、手势跟手、关闭路径齐全。

## When to Use
- 侧边栏新建/整改（几何、比例、手势）
- 浮卡式导航评审与验收

## Required Context
- 目标软件 profile 导航冻结项
- 真机录屏条件

## Core Rules
- 效果定义：打开时主页面与底部 Tab 胶囊整体一起缩小右移成圆角浮卡，侧栏独立浮于前景，Spring 开合；关闭精确恢复。
- 唯一原生 TabView，禁自绘底栏；已有加号对齐成果冻结不顺手改。
- 几何单一来源：同一 CardMetrics 公式驱动页面与底栏；侧栏约占屏宽 78–80%、scale 约 0.92、视觉重叠约 8–12pt 为 Soda 2-B 整改目标值（未真机放行，非通用定律）。
- 数值冲突（如 scale 与上下留白目标冲突）报数值等用户裁决，禁变形凑数。
- 手势：边缘右滑打开、左滑关闭、点卡关闭，统一 progress 跟手；透明收起层不得吞手势。
- 禁使用已过期旧参数（如 Soda 首版侧栏 228pt/scale 0.80）冒充当前实现。

## Workflow
1. 先复述几何比例、底栏是否跟随、关闭方式，与用户确认参考效果。
2. 只读检查现有实现与手势层级，再给整改方案。
3. 实施后真机录屏：边缘打开/左滑关闭/点卡关闭各一次，逐段核对。
4. 比例、留白等取舍项报数值请用户决定后才收口。

## Forbidden Actions
- 禁侧栏压底栏的旧方向（底栏不缩放方案已被用户废止，以 profile 为准）。
- 禁整 TabView 缩放裁剪叠字、整页快照残影。
- 禁未真机验证就宣布侧栏收口。

## Verification
- 真机录屏开合全过程 + 深浅截图；三条关闭/打开路径分别标 PASS/NOT RUN。
- Soda 当前状态：2-B 已实施未真机放行，点卡关闭未实测、上下留白待决定。

## Related Skills
ios-motion、xiaozhu-design、ios-qa-release

## References
- [几何公式与验收清单](references/sidebar-geometry.md)

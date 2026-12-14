---
name: xiaozhu-design
description: 小猪通用风格核心：设计或改版任何 iOS 界面、评审视觉方案、写界面提示词时加载。定义跨软件的视觉底线与决策纪律；具体软件的色彩与冻结规则以其 profiles 档案为准。
---

# xiaozhu-design

## Purpose
跨软件统一的视觉底线：iOS 原生、高级、安静、克制。每款软件在此底线上长出自己的风格（见 profiles/），但底线不随软件变化。

## When to Use
- 新页面、新软件视觉定调、改版评审
- 给 agent 写界面提示词前
- 判断一个参考/方案「像不像小猪的软件」时

## Required Context
- 目标软件的 profile（profiles/<app>.md）；没有档案先走 app-style-profile
- 用户给的参考图/录屏：图就是标准答案，先看全再下结论

## Core Rules
- 原生优先：系统组件能做的（TabView、NavigationStack、sheet、Material）不自绘替代。
- 单一强调色：品牌色只给选中、主操作、完成；警告色只给警告；金额中性，不红绿涨跌。
- 留白与层级靠间距、字阶、材质分层，不靠堆卡片、重阴影、彩色渐变。
- 参考必须带可复制提示词；只有截图没有提示词的参考不算合格输入，要先翻译成提示词。
- 精确图形（图标、Logo）用 Figma/矢量手绘，不用 AI 生成图。
- 用户裁决高于 AI 建议；AI 建议不得写成用户决定，引用决定注明来源日期。
- 用户只说「不行」时先问维度（造型/抽象/颜色/方向）或要参考图，不盲猜第二轮。

## Workflow
1. 读目标软件 profile，列出本页涉及的冻结规则。
2. 用组合公式写提示词：1 风格 + 1 布局 + 1 材质色彩 + 1 排版密度 + 1 约束 + profile 护栏 + 验收证据。
3. 状态点名：加载骨架、空态、错误态、控件禁用/完成态，不点名就不会生成。
4. 深浅色各出一版；小尺寸/大字号检查关键信息不截断。
5. 交付附截图与改动清单，未跑项标 NOT RUN。

## Forbidden Actions
- 禁金色、Android/Material 风格照搬、廉价玻璃、卡片墙、过度渐变、重阴影、紫蓝 AI 渐变、渐变文字、emoji 当图标（用 SF Symbols）、Lorem Ipsum。
- 禁擅自改变用户已确认的视觉方向；禁把 AI 建议描述为用户决定。
- 禁用全局 opacity、整页快照残影冒充转场或掩盖问题。

## Verification
- 深/浅色截图逐张看；录屏逐段看开合全过程，不只看稳态。
- 对照 profile 护栏逐条核；冲突时以用户裁决为准并记录。

## Related Skills
app-style-profile（新软件定风格）、ios-motion、ios-theme-system、ios-qa-release

## References
- [组合公式与防 AI 味约束](references/prompt-formula.md)
- [UI 修饰词精选（iOS 向）](references/ui-keywords.md)

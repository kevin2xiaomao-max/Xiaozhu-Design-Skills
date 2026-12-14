# 界面提示词组合公式

公式：1 个视觉风格 + 1 个布局 + 1 组材质色彩 + 1 条排版密度 + 1 条约束
+ 目标软件 profile 护栏 + 验收证据要求。不要混用冲突风格（如毛玻璃+新粗野）。

## 工具差异
- 代码类工具（Appwright agent、Claude、Codex、Cursor）：能读色值、类名、
  avoid 否定句，可放心用。
- 图像生成工具：不吃色值与否定句，只留风格/材质/氛围词，否定写进 negative prompt；
  精确图形不用它。

## 常用英文风格串（名字后必须跟特征词）
- Apple HIG style, iOS native aesthetic, generous whitespace, frosted glass,
  soft depth, squircle corners（默认基底）
- Liquid Glass style, translucent refractive surfaces, floating glass controls,
  dynamic highlights（工具理解不一致，必须跟特征词）
- Bento grid layout, modular asymmetric cards, uniform gutter spacing（概览页）
- Tabular numbers, right-aligned metrics（金额页必填，数字不跳动）

## 防 AI 味约束（整段可复制）
Avoid generic purple-blue AI gradients and oversaturated neon glows.
No heavy drop shadows, no decorative blobs, no unnecessary icons.
Use realistic domain-specific copy and metrics, no Lorem Ipsum.
Maximum 2 font families and 1 accent color, strict alignment.
No emoji as icons (use SF Symbols), no centered-everything layout.
No gradient text. Don't wrap everything in cards.

# UI 修饰词精选（iOS 向）

来源：OpenFabrica《AI 生成界面常用修饰词手册》
https://openfabrica.github.io/pstack-guide/ui-terms/
本页只精选对 iOS 有用的词并转述 SwiftUI 落地说法，不整册复制；
原手册以 Web/React 为主，技术栈词（Tailwind/shadcn 等）不适用于 SwiftUI，已剔除。

## 风格（一次只选一个，名字后跟特征词）
- Apple HIG style, iOS native aesthetic, generous whitespace, frosted glass,
  soft depth, squircle corners → 原生组件优先、大圆角、留白、Material 分层。默认基底。
- Liquid Glass style, translucent refractive surfaces, floating glass controls,
  dynamic highlights → 原生液态玻璃控件浮于内容上；各工具理解不一致，必须带特征词，
  并守玻璃纪律（同屏约 ≤6、禁叠玻璃）。

## 布局
- Bento grid layout, modular asymmetric cards, uniform gutter spacing
  → 便当盒网格：模块化不等大卡片、统一间距，概览/工作台页。
- Floating bottom dock, detached pill navigation bar
  → 悬浮胶囊底栏；小猪软件用原生 TabView 实现，不自绘。
- Mobile bottom tab bar, bottom sheet, safe-area padding
  → 底部标签栏+底部弹层+安全区；记一笔/确认卡走 sheet detents。

## 材质与光影（细边框与阴影只选一种分层）
- Glassmorphism, translucent cards, backdrop-blur, frosted surface
  → 毛玻璃：iOS 用原生 Material，不用 Gaussian/UIBlurEffect 第三档；禁全卡实时 blur。
- 1px hairline borders, subtle dividers, no heavy drop shadows → 极细分隔线代厚重阴影。
- Soft diffused elevation, multi-layered ambient shadows → 卡片轻浮起，克制使用。
- Consistent border radius scale → 统一圆角规格，禁止每卡一个圆角。

## 色彩
- Warm off-white background, charcoal text → 暖白底+炭黑字（Soda 浅色 Paper #F7F7F1）。
- Monochrome neutral palette with a single accent color → 中性灰阶+单一强调色。
- Support both light and dark themes via design tokens → 明暗双主题走 token，不写死颜色。
- Semantic status colors, WCAG AA contrast → 语义色+对比度达标；警告色只给警告。

## 排版与密度（留白与紧凑二选一）
- Clear type scale, consistent hierarchy → 固定字号阶梯，禁随手写字号；中文系统字体。
- Generous whitespace, airy padding, 8px spacing grid → 大留白、8pt 间距网格。
- Tabular numbers, right-aligned metrics → 等宽数字、金额右对齐，数字变化不跳动。

## 组件与状态（不点名就不会生成）
- Skeleton loading / Empty state with clear CTA / Toast notification → 状态三件套必点名。
- Segmented control / Pill-shaped tabs / Filter chips → 分段控件、胶囊标签、筛选片。
- Hover, active, focus, disabled, loading, error states for every control
  → 每控件状态齐全（iOS 读作按下/高亮/禁用/加载/错误/完成）。

## 动效与无障碍
- Spring animation + micro-interactions → 弹簧参数见 ios-motion（response 0.35、
  dampingFraction 0.85）；小反馈用 sensoryFeedback。
- Respect prefers-reduced-motion → Reduce Motion 降级为透明度变化。
- Touch targets at least 44px → 点击区 ≥44pt；图标按钮加无障碍标签。

## 禁用（防 AI 味，写进提示词约束段）
- Avoid generic purple-blue AI gradients, oversaturated neon glows（紫蓝渐变/霓虹光）
- No decorative blobs, no heavy drop shadows（装饰色块/重阴影）
- No emoji as icons（用 SF Symbols）、no gradient text（渐变文字）
- Don't wrap everything in cards（卡片套卡片）、no Lorem Ipsum（用真实感虚拟数据）
- 小猪追加：No gold accents. Amounts stay neutral, never red/green.

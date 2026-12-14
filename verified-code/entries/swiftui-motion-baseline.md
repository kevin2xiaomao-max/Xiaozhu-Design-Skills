# swiftui-motion-baseline · SwiftUI 动效参数基线
- 状态：verified
- 证据等级：B（已装 swiftui-motion skill 规范，Soda 多批次沿用）
- 来源：~/workspace/custom-skills/swiftui-motion/SKILL.md（2026-12-13 起）
- 适用：所有小猪软件动效默认值
- 不适用：需要特殊物理感的品牌动画（另行定参并真机验证）
## 参数
- 快速状态 .snappy；布局 .smooth；自定义 .spring(response: 0.35, dampingFraction: 0.85)。
- matchedGeometryEffect 共享元素；numericText 金额；symbolEffect 图标；
  scrollTransition 滚动；sensoryFeedback 触感；Reduce Motion 降级 opacity。
- 手势必须真机录屏验证，点按不算手势通过。

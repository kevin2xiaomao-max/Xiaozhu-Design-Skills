# 动效参数速查

| 场景 | 参数 |
| --- | --- |
| 快速状态变化 | withAnimation(.snappy) |
| 布局变化 | .smooth |
| 自定义弹簧 | .spring(response: 0.35, dampingFraction: 0.85) |
| 共享元素 | matchedGeometryEffect(id:in:) + withAnimation |
| 数字变化 | .contentTransition(.numericText()) |
| 符号切换 | .symbolEffect(.bounce, value:) / .contentTransition(.symbolEffect(.replace)) |
| 滚动入场 | scrollTransition 缩放 0.92 / 透明度 0.6 起 |
| 触感 | selection / success / impact(.light) |
| Reduce Motion | 全部降级 opacity |

性能：重图层用 drawingGroup 谨慎评估；粒子用 Canvas+TimelineView；
禁止对大列表动画 frame。

# 弹簧预设与确定性时间函数（网页端）

来源：d3motion-pro 技能包（用户 2026-12-16 上传，源站 d3motion.pro）
精选转述；参数为原包数值，本仓未实测，证据等级见
[verified-code 条目](../../../verified-code/entries/d3motion-web-motion.md)。
与 ios-motion 的 response/dampingFraction 不是同一模型，禁止互套。

## 交互弹簧预设（stiffness / damping）

| 预设 | 参数 | 用途 |
| --- | --- | --- |
| follow | 900 / 50 | 指针跟随、磁吸、拖拽把手：无过冲无滞后 |
| settle | 280 / 22 | 释放拖拽、吸附落点：一次轻微过冲 |
| soft | 260 / 24 | 大面板、弹窗、布局位移、形变岛 |
| lead | 620 / 36 | 拉伸胶囊/橡皮筋底栏的前缘 |
| trail | 190 / 19 | 同上后缘，滞后形成拉伸感 |
| pop | 520 / 16 | 图标弹跳、徽标计数、点赞 |
| fade | 420 / 32 | 透明度与 4–8px 小位移 |

积分方式：半隐式欧拉，子步上限 1/120s，保证不同帧率下手感一致。
力 = −stiffness×(x−target) − damping×v，先更新速度再更新位置。

审计提醒：原包 createSpring 的预设对象是共享引用，运行时改预设会
污染全局预设表；自写实现时先拷贝配置再改。原包 JS 未入库，
需要时按本表参数自写或回源站取，勿整文件复制进仓。

## 确定性时间缓动（p ∈ [0,1] 纯函数）

- spring(p)：静止起步阻尼弹簧，ζ≈0.55、约 12% 过冲，归一化 spring(1)=1；
  初速度为零，120 FPS 首帧不抖。管位移：把手、滑块、圆环、数字、卡片。
  形式：1 − e^(−6.5p)·(cos(9.86p) + (6.5/9.86)·sin(9.86p))，再除以 p=1 处的值。
- soft(p)：临界阻尼、无过冲、零初速；管交叉淡化、主题翻转、变色、复位。
  形式：1 − e^(−7p)·(1+7p)，同样归一化。
- expo(p)：ease-out expo，只许小面积透明度 0→1；大色块用会闪，禁用。
- io(p)：五次进出（quintic），管长距离镜头平移与缩放拉远。

## 时间线助手（概念转述）

- 周期定位 st(t, P, offset)：返回第几周期、周期内秒数、是否未开始；
  每张卡独立周期 P（2.2–7.5s）与相位错开，循环首尾状态必须衔接。
- 周期轮换 tw：每 P 秒在值序列间用 dur 秒平滑过渡。
- 关键帧 kf(t, keys)：分段插值，段内用 soft 缓动。
- 里程表 roll：逐位数字列（overflow hidden、行高 1.2em）自左向右
  stagger 滚动；非数字位交叉淡化。拼 HTML 时只许喂可信数字串。
- xswap：状态切换两层叠放，opacity 1−p 与 p 交叉，禁硬切。

## 导出钩子（未实测）

window.d3Motion = { duration, fps（60/120）, width, height, renderAt(t, canvas) }；
renderAt 对任意 t 幂等，画布直绘返回 true、DOM 更新返回 false。
预览用 rAF 驱动同一 renderAt，外部导出驱动时停 rAF 防双写。
d3motion.pro 逐帧导出 MP4 的链路本仓未实测，标 NOT RUN，
不得写成已验证；实测后回填 verified-code 条目升等级。

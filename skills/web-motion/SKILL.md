---
name: web-motion
description: 做网页/HTML 界面动效、微交互、产品演示动画或逐帧导出视频时加载：弹簧物理预设、确定性 draw(t) 时间函数、27 类微交互配方与导出钩子；原生 iOS 动效仍走 ios-motion。
---

# web-motion

## Purpose
给网页端补一套与 ios-motion 对应的动效语言：交互用真实弹簧物理，
演示/视频用确定性时间函数，参数可复用、验收可逐帧核对。
来源：用户 2026-12-16 上传的 d3motion-pro 技能包（源站 d3motion.pro），
本仓为审计后精选转述，未整册复制原文，JS 运行时未入库、未实测。

## When to Use
- 网页/空间/落地页的按钮、滑杆、菜单、弹窗等微交互
- 产品演示动画、便当盒动效网格、光标引导演示
- 需要逐帧导出 MP4（60/120 FPS）的 HTML/CSS/Canvas 动画
- 不适用：SwiftUI 原生界面（走 ios-motion + 目标软件 profile）

## Required Context
- 目标软件 profile 的色彩与强调色冻结项（冲突时以 profile 为准，见下）
- 交付形态：交互网页 / 单文件 HTML / 逐帧导出视频，三者写法不同
- 网站/页面视觉方向须用户先定，本 skill 只管动效与令牌参考，不擅自定风格

## Core Rules
- 物理 UI 禁 linear 与泛用 ease：用弹簧预设 follow 900/50（指针跟随）、
  settle 280/22（释放落点）、soft 260/24（大面板/布局）、
  lead 620/36 + trail 190/19（拉伸胶囊双边缘）、pop 520/16（图标弹出）、
  fade 420/32（透明度与小位移）；积分用半隐式欧拉、子步 ≤1/120s 保帧率无关。
- 演示/导出动画必须是时间 t 的纯函数 draw(t)：禁 Date.now、Math.random、
  rAF 累积增量与会漂移的 CSS keyframes；同一 t 任意顺序调用结果一致。
- 时间缓动分工：spring(p) 静止起步阻尼弹簧管位移（首帧不抖）；
  soft(p) 临界阻尼管交叉淡化/变色；expo(p) 只许小面积透明度出现，
  大色块禁用（会闪）；io(p) 五次进出管长距离镜头平移。
- 状态切换禁 p>0.5 硬切文本/图标：新旧两层叠放交叉淡化（xswap）。
- 动画数字必须 tabular-nums + 定宽或里程表逐位滚动，禁横向抖动。
- 同心圆角：innerRadius = max(4px, outerRadius − padding)，
  嵌套卡片圆角随内边距递减，不许内外同半径。
- 只动画 transform 与 opacity（clip-path/stroke-dashoffset 例外）；
  重 DOM 树不动画 width/height。
- 单文件 HTML 交付时 JS 助手内联进普通 script 标签，
  不用 ES module 本地 import（file:// 下被 CORS 拦）。

## 冲突处理（小猪规则优先）
- 强调色：原包默认皇家蓝 #2563EB/#3B82F6。小猪体系以品牌绿为单一强调，
  只给主操作/选中/完成，橙只给警告，金额中性不红绿；蓝色仅在用户
  为某页面明确选定后使用，不作默认。
- 底色令牌：原包深色 #09090B/#141417、浅色 #F7F7F5 为中性无蓝偏表面，
  仅作无档案网页场景参考；涉及具体软件时以其 profile 冻结值为准
  （如 Soda 档案 Paper 浅 #F7F7F1、深 #061A13），不得用原包令牌覆盖。
- 弹簧参数：本页 stiffness/damping 是网页物理模型，与 ios-motion 的
  response/dampingFraction 不是同一套数值，禁止互相套用或换算冒充。
- 原包「每卡一强调色、按领域配色」与小猪单一强调纪律冲突时，
  以单一强调为准；领域色须用户裁决后才引入。

## Workflow
1. 先分形态：交互 UI 走弹簧积分；演示/导出走 draw(t) 纯函数；
   两者可共存（rAF 预览 + renderAt 导出，导出时停 rAF）。
2. 定令牌：先套目标 profile 色彩，再借原包中性表面/圆角/字阶结构。
3. 选配方：微交互查 references/interaction-recipes.md 的分类清单，
   参数写进任务提示词，不靠感觉调。
4. 导出场景挂 window.d3Motion = { duration, fps, width, height, renderAt }，
   renderAt(t) 对任意 t 幂等；画布直绘返回 true，DOM 更新返回 false。
5. 验证后把实测参数组合入库 verified-code 并升证据等级；
   未实测前保持 candidate。

## Forbidden Actions
- 禁把原包皇家蓝/深色令牌写成小猪默认，或覆盖 profile 冻结色。
- 禁用网页弹簧数值替代 SwiftUI 原生参数，反之亦然。
- 禁宣称 MP4 导出已验证：导出链路（d3motion.pro）本仓未实测，标 NOT RUN。
- 禁整册复制原包原文/JS 入仓；引用参数与公式须注明来源。
- 禁在未做转义时把不可信字符串拼进里程表类 innerHTML 模板。

## Verification
- 交互：hover/press/drag/键盘 focus-visible 全查；
  prefers-reduced-motion 时降级为即时/淡入，关大视差与弹跳。
- 导出：核 t=0、t=0.5、中段、t=duration 四点无裁切/NaN/突变；
  乱序调用 renderAt（如先 3.2 后 0.4）结果一致；循环首尾状态衔接。
- JS 运行时与 MP4 导出均未实测，证据等级见 verified-code 条目，
  实测前一律标 NOT RUN / NOT VERIFIED。

## Related Skills
ios-motion（原生对应）、xiaozhu-design、verified-code-library

## References
- [弹簧预设与确定性时间函数](references/spring-and-deterministic.md)
- [微交互配方与演示模式清单](references/interaction-recipes.md)

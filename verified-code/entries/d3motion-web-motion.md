# d3motion-web-motion · 网页弹簧预设与确定性导出（候选）
- 状态：candidate（已审计整合，未实测）
- 证据等级：C（外部技能包静态审计，未独立验证；JS 运行时与 MP4 导出 NOT RUN）
- 来源：用户 2026-12-16 上传 d3motion-pro 技能包（源站 d3motion.pro），
  整合为 skills/web-motion，精选转述未整册复制
- 日期：2026-12-16
- 适用：网页/HTML 微交互弹簧参数、确定性 draw(t) 演示动画、
  window.d3Motion 导出钩子结构参考
- 不适用：SwiftUI 原生动效（参数模型不同，见 ios-motion）；
  原包皇家蓝强调与中性底色令牌不覆盖 profile 冻结色
## 代码或参数
- 弹簧预设（stiffness/damping）：follow 900/50、settle 280/22、
  soft 260/24、lead 620/36、trail 190/19、pop 520/16、fade 420/32；
  半隐式欧拉积分、子步 ≤1/120s。
- 时间缓动：spring(p) 静止起步阻尼（ζ≈0.55）、soft(p) 临界阻尼、
  expo(p) 仅小面积透明度、io(p) 五次进出；状态切换 xswap 交叉淡化。
- 审计发现：原包纯静态无网络/eval/存储；createSpring 预设为共享引用，
  运行时改预设会污染全局表，自写须先拷贝；里程表拼 HTML 只喂可信数字串。
## 验证记录
- 静态审计：6 文件通读，JS 无 fetch/WebSocket/eval/存储读写。
- 运行时实测：NOT RUN。MP4 逐帧导出：NOT RUN / NOT VERIFIED。
- 放行条件：任一真实网页或演示动画落地并逐帧核对后，
  按证据升 B；用户真机/浏览器确认后升 A。
## 复用注意
套用到具体软件的网页时先换 profile 色彩（品牌绿单一强调、
橙只警告、金额中性），弹簧数值可直接作起点但须实测手感再冻结。

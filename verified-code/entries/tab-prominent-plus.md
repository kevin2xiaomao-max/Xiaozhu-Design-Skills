# tab-prominent-plus · Tab prominent 加号对齐
- 状态：verified（核心项）
- 证据等级：A（核心对齐用户真机确认收口冻结，2026-12-14）
- 来源：Soda 第一批整改；整改一 PASS
- 适用：原生 TabView 中间 prominent 加号与左右 Tab 光学对齐
- 不适用：自绘底栏（本体系禁用）
## 参数与结论
- 用原生 TabRole.prominent 项承载加号，不自绘按钮叠加。
- 子项如实标注：安全区适配 NOT RUN；强调色热切换 NOT VERIFIED。
  核心 PASS 不掩盖子项未验，复用时须补验这两项。
## 复用注意
- 新软件套用前先核对 Tab 数量与加号语义；强调色走 profile 品牌色。

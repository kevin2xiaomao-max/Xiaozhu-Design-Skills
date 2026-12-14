# wallpaper-memory-finding · 壁纸合成内存实验结论
- 状态：verified（实验结论，非代码）
- 证据等级：B（真机采样隔离实验，2026-12-13/14；含推断限定）
- 来源：Soda 性能批次 Batch 1/2/3A/3B/3D-2
- 适用：壁纸/玻璃/渐变合成成本评估的方法与量级参考
- 不适用：当作其他设备/系统的定律
## 结论
- 壁纸合成差约 65MB（正常壁纸峰值约 104.28MB vs 轻量背景约 39.27MB）。
- 浅色 dawn 主嫌疑 sheen plusLighter，其次 MeshGradient；
  深色 glowInk 峰值仅约 64.55MB。
- 玻璃实色隔离约 +0.3MB：玻璃非主要内存来源，禁无证据删玻璃。
- 155MB 峰值判截图测量侧效应（推断，未严格 A/B）。
- 方法：单变量隔离 + baseline/peak/steady 同口径复测，见 ios-performance。

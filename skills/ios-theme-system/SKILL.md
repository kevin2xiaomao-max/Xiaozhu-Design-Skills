---
name: ios-theme-system
description: 做主题系统、深浅色、毛玻璃/实色、节日主题时加载：全局统一、两档材质、降级规则与切换性能验证。禁 Gaussian 与 UIBlurEffect 第三档，禁玻璃叠玻璃。
---

# ios-theme-system

## Purpose
全局主题统一管理：所有页面同色系同材质、深浅同步、降级可解释、切换不卡不闪。

## When to Use
- 主题中心立项/整改
- 深浅色不一致、冷启动闪色
- 节日主题、壁纸与材质档位调整

## Required Context
- 目标软件 profile 的色彩与材质冻结项
- 当前主题实施状态（如 Soda B1–B6 待复审，未正式验收）

## Core Rules
- 外观三档：system（默认）/ light / dark；材质两档：frosted（iOS 原生 Material，默认）/ solid（不透明背板）。
- 禁 Gaussian Blur、禁 UIBlurEffect 第三档；旧 glassEffect 只作历史基线与回滚。
- 玻璃纪律：同屏玻璃约 ≤6 个，禁玻璃叠玻璃，状态标签实色；solidPanel 与侧边栏可独立实色例外须在 profile 注明。
- Reduce Transparency 或省电降级 solid 并显示原因。
- 全局统一：首页/侧栏/底栏/卡片/设置同色系同材质，深浅同步，不许混搭。
- 节日主题可手动/自动，自动结束回退；配色守 profile 禁用色。
- 入口与布局不因主题中心擅自重做全部页面；预览用卡级样张，不新增整屏模糊。

## Workflow
1. 先审计现有 token 与页面一致性，列冲突清单。
2. 文档先行且全文一致（枚举/示例/表格/批次依赖/验收/回滚逐节核对），不追加说明掩盖冲突章节。
3. 分批实施：token 层→组件→页面，每批深浅截图+冷启动首帧检查。
4. 切换性能与内存单独采样；真实系统深色跟随必须实测。

## Forbidden Actions
- 禁把未验收的主题批次写成已通过（Soda B1–B6 待外部复审裁决追认/回滚）。
- 禁越过批准闸门实施下一批；代码已写不等于放行。
- 禁为主题改壁纸系统或整屏模糊。

## Verification
- 深浅色全页截图、冷启动无闪色、跟随系统实测、降级原因可见。
- 未验项（如真实系统深色跟随）标 NOT RUN。

## Related Skills
xiaozhu-design、ios-performance、ios-qa-release

## References
- [主题两档与降级规则](references/material-tiers.md)

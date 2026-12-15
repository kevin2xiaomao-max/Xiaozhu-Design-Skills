# 小猪设计 Skills（Xiaozhu-Design-Skills）

小猪个人跨软件设计体系：以后开发第二、第三款软件时，每款软件有自己的风格，
同时沉淀验证过的代码，不从零开始，也不照抄上一款。

## 三层结构

1. **通用核心**（`skills/`）：可复用于任何 SwiftUI / iOS 项目的小猪风格与工程能力。
2. **软件风格档案**（`profiles/`）：每款软件一份独立档案，记录它自己的色彩、材质、
   业务边界与冻结规则。Soda 小苏打是第一个档案；新软件用
   [profiles/TEMPLATE.md](profiles/TEMPLATE.md) 新建，与已有软件保持家族感但不照抄。
3. **验证代码库**（`verified-code/`）：验证过的代码、参数与实验结论必须入库，
   带证据等级；未验证的进候选区，被否的记 rejected 防重蹈。规则见
   [verified-code/README.md](verified-code/README.md)。

## 优先级规则（不可违反）

- 用户明确决定高于所有 AI 建议。
- 某款软件档案里的冻结规则高于通用 Skill。
- 用户批准的实施范围高于 AI 自行扩展的想法。
- Skill 不能自动批准新功能、设计变更或高风险实施；登记候选、审计、原则通过
  都不等于批准实施。
- 不得把尚未验证的功能写成已通过；没有实际执行的测试写 NOT RUN。
- 不得把 AI 提出的建议写成用户已经确认的决定；引用决定时注明来源与日期。

## Skill 路由表

| 任务类型 | 加载的 Skill | 另加 |
| --- | --- | --- |
| 任何新界面 / 改版 | xiaozhu-design | 该软件 profile |
| 给新软件定风格 | app-style-profile + xiaozhu-design | 新建 profile |
| 写 / 改 SwiftUI 代码 | swiftui-engineering | 该软件 profile |
| 动效、手势、转场 | ios-motion | ios-qa-release（真机验证） |
| 网页动效 / 演示动画 / 逐帧导出 | web-motion | 该软件 profile（色彩优先） |
| 卡顿、内存、冷启动 | ios-performance | ios-motion（如涉及动画） |
| 主题、深浅色、玻璃/实色 | ios-theme-system | 该软件 profile |
| 侧边栏 / 浮卡导航 | ios-sidebar-navigation | ios-motion |
| AI 解析、隐私、分享 | privacy-ai-safety | 该软件 profile |
| 测试、验收、发布 | ios-qa-release | agent-workflow |
| 给外部 agent 派活 / 审回报 | agent-workflow | 对应专项 skill |
| 复用旧代码 / 入库新验证 | verified-code-library | verified-code/registry.md |

每个 Skill 的详细规则在各自 `references/` 里，按需加载，不要一次读全部。

## 三层对应关系（全局 / 页面 / 提示词）

| 层 | 载体 | 管什么 |
| --- | --- | --- |
| 全局规范 | skills/xiaozhu-design（含 references/ui-keywords.md 修饰词精选） | 跨软件视觉底线与关键词 |
| 页面规范 | profiles/<app>.md | 每款软件自己的色彩、冻结规则与业务边界 |
| AI 提示词 | templates/ | 把全局+档案拼成可直接派发的任务文本 |

写任何界面任务时三层一起用：全局定底线，档案定本软件参数，模板负责拼装与验收。

## 如何给新软件建档案

1. 复制 [profiles/TEMPLATE.md](profiles/TEMPLATE.md) 为 `profiles/<app>.md`。
2. 按 [app-style-profile](skills/app-style-profile/SKILL.md) 的流程先定
   「与已有软件的差异」和「家族感来源」，再定色彩/字体/材质/动效/图标。
3. 用户确认后才把条目标为「冻结」；AI 提案一律标「建议，待确认」。

## 如何入库验证代码

按 [verified-code-library](skills/verified-code-library/SKILL.md) 的证据等级
（A 真机放行 / B CI+截图 / C agent 报告未独立验证）填写
[templates/verified-code-entry.md](templates/verified-code-entry.md)，
存入 `verified-code/entries/` 并登记 [verified-code/registry.md](verified-code/registry.md)。

## 目录

- `skills/`：12 个 Agent Skill，每个含 SKILL.md 与 references/
- `profiles/`：每款软件的风格档案（soda.md 为首个）
- `verified-code/`：验证代码库（registry 索引 + entries 条目）
- `templates/`：实施/审计/审查/发布/新档案/入库模板
- `scripts/validate-skills.py`：本地校验，`python3 scripts/validate-skills.py`
- `site/`：网站的 React 工程（见下），构建产物输出到 `docs/` 由 GitHub Pages 发布

## 网站

https://kevin2xiaomao-max.github.io/Xiaozhu-Design-Skills/

React + Vite + Tailwind CSS v4 工程在 `site/`，液态玻璃组件逐字复制自
[bilalgursen/liquid-glass](https://github.com/bilalgursen/liquid-glass)
（MIT，基准 commit `eb79ea7`，许可见 `site/src/components/liquid-glass/LICENSE`），
只复制实际用到的 GlassButton / GlassTabs / GlassBadge / GlassCard 及其引擎文件，
`index.ts` 为只导出已复制组件的精简版。Skill 卡片与验证代码库表格在构建时由
`site/scripts/generate-data.mjs` 从 `skills/*/SKILL.md` frontmatter 与
`verified-code/registry.md` 生成，不硬编码清单。

重建并发布（改 Skill / registry 内容后重跑，再提交 `docs/` 的变化）：

```bash
cd site && npm install && npm run build
```

旧的 `scripts/build-site.py` 静态生成流程已被取代并删除，避免两套流程互相覆盖
`docs/index.html`；历史版本在 Git 记录里。

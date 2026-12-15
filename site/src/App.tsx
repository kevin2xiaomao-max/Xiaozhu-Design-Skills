import { useState } from 'react'

import { GlassBadge, GlassButton, GlassCard, GlassTabs } from '@/components/liquid-glass'
import data from '@/generated/data.json'

const REPO = 'https://github.com/kevin2xiaomao-max/Xiaozhu-Design-Skills'

// Presentation-only grouping for the filter tabs. The skill list itself is
// generated at build time from skills/*/SKILL.md; a skill not listed here
// still shows under 全部.
const CATEGORIES: Record<string, string> = {
  'xiaozhu-design': 'design',
  'app-style-profile': 'design',
  'ios-motion': 'design',
  'ios-sidebar-navigation': 'design',
  'ios-theme-system': 'design',
  'web-motion': 'design',
  'swiftui-engineering': 'engineering',
  'ios-performance': 'engineering',
  'agent-workflow': 'engineering',
  'ios-qa-release': 'quality',
  'privacy-ai-safety': 'quality',
  'verified-code-library': 'quality',
}

const LAYERS = [
  { no: '01 · 通用核心', text: 'skills/ — 跨软件的小猪风格与工程能力。' },
  { no: '02 · 风格档案', text: 'profiles/ — 每款软件一份，Soda 是第一个，新软件新建不照抄。' },
  { no: '03 · 验证代码库', text: 'verified-code/ — 带证据等级入库，未验证进候选，被否记 rejected。' },
]

const SWATCHES = [
  { bg: '#FAFAFA', label: 'Paper #FAFAFA', dark: false },
  { bg: '#0A0A0A', label: 'Deep #0A0A0A', dark: true },
  { bg: '#262626', label: '石墨 #262626', dark: true },
  { bg: '#EDEDED', label: '雾灰 #EDEDED', dark: false },
]

const SODA_IMAGES = [
  { src: 'assets/soda-sidebar.png', alt: 'Soda 侧边栏浮卡示意', cap: '侧边栏浮卡：主页面缩小右移，侧栏独立前景' },
  { src: 'assets/soda-home.png', alt: 'Soda 首页示意', cap: 'Soda 首页：经营卡第一焦点，原生底栏+加号' },
  { src: 'assets/soda-report.png', alt: 'Soda 经营报告示意', cap: '经营报告：毛利口径 + 等宽数字' },
]

function Backdrop() {
  return (
    <div aria-hidden className="pointer-events-none fixed inset-0 -z-10 overflow-hidden bg-paper">
      {/* Neutral grey glows and bubbles for the glass to bend: light and shade only, no colour. */}
      <div className="absolute -top-40 -right-32 size-[34rem] rounded-full bg-mist opacity-90 blur-3xl" />
      <div className="absolute top-[38%] -left-48 size-[30rem] rounded-full bg-smoke/30 blur-3xl" />
      <div className="absolute -right-40 bottom-[-12rem] size-[32rem] rounded-full bg-graphite/15 blur-3xl" />
      <div className="bubble-drift absolute top-24 left-[8%] size-24 rounded-full border-[6px] border-smoke/50" />
      <div className="bubble-drift absolute top-[52%] right-[6%] size-16 rounded-full border-[5px] border-graphite/25 [animation-delay:-3s]" />
      <div className="bubble-drift absolute bottom-[16%] left-[14%] size-10 rounded-full bg-smoke/35 [animation-delay:-5s]" />
      <div className="absolute top-[78%] right-[22%] size-6 rounded-full bg-graphite/25" />
    </div>
  )
}

export default function App() {
  const [category, setCategory] = useState('all')
  const skills = data.skills.filter((s) => category === 'all' || CATEGORIES[s.name] === category)

  return (
    <>
      <Backdrop />
      <main className="mx-auto max-w-6xl px-4 pt-5 pb-16 sm:px-6">
        <header className="mb-4 flex items-center justify-between gap-3">
          <p className="m-0 text-sm font-semibold tracking-wide">
            小猪设计 <span className="text-ink">Skills</span>
          </p>
          <div className="flex gap-2">
            <GlassButton size="md" asChild>
              <a href="#skills">Skill 列表</a>
            </GlassButton>
            <GlassButton size="md" material="tinted" className="bg-ink text-white" asChild>
              <a href={REPO}>GitHub</a>
            </GlassButton>
          </div>
        </header>

        <div className="grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-4">
          <section className="relative col-span-2 overflow-hidden rounded-[28px] bg-deep p-6 text-paper sm:p-10 lg:col-span-3">
            <svg
              aria-hidden
              className="absolute top-4 right-4 h-auto w-20 opacity-70 sm:top-8 sm:right-8 sm:w-[130px] sm:opacity-90"
              width="130"
              height="104"
              viewBox="0 0 150 120"
              fill="none"
              stroke="#D4D4D4"
              strokeWidth="5"
            >
              <circle cx="112" cy="34" r="24" />
              <circle cx="66" cy="66" r="15" />
              <circle cx="126" cy="92" r="10" fill="#D4D4D4" stroke="none" />
              <circle cx="30" cy="100" r="7" fill="#D4D4D4" stroke="none" />
            </svg>
            <p className="m-0 text-xs tracking-[0.18em] text-smoke">XIAOZHU DESIGN SKILLS</p>
            <h1 className="mt-3 mb-3 text-4xl leading-[1.12] font-bold sm:text-[54px]">小猪设计 Skills</h1>
            <p className="m-0 max-w-[560px] text-[#a3a3a3]">
              个人跨软件设计体系：第二、第三款软件有自己的风格，验证过的代码沉淀入库。不从零开始，也不照抄上一款。
            </p>
            <div className="relative mt-6 flex flex-wrap items-center gap-2">
              <GlassButton size="lg" material="tinted" className="bg-white text-ink" asChild>
                <a href="#skills">看 {data.skills.length} 个 Skill</a>
              </GlassButton>
              <GlassButton size="lg" asChild>
                <a href={REPO}>GitHub 仓库</a>
              </GlassButton>
              {/* Upstream badge defaults to 64x22px for one short word ("New")
                  with flowing text; at that size "Glass" showed half-cut, and
                  letters resting at the rim get eaten by its refraction.
                  Pad the phrase with spaces so the glyphs sit clear of both
                  rims, size the badge for exactly one complete repeat, and
                  hold the flow still (speed 0). Wider (148px) exposed the
                  neighbouring repeats half-cut at both rims. */}
              <GlassBadge speed={0} className="h-[26px]! w-[108px]! bg-graphite text-white">
                {'  Liquid Glass  '}
              </GlassBadge>
            </div>
          </section>

          <GlassCard className="flex flex-col justify-center p-5 sm:p-6">
            <b className="text-[44px] leading-none text-ink">{data.skills.length}</b>
            <span className="mt-2 text-sm text-muted">
              个 Skill
              <br />
              按任务加载
            </span>
          </GlassCard>

          {LAYERS.map((layer) => (
            <GlassCard key={layer.no} className="p-5 sm:p-6">
              <b className="text-ink">{layer.no}</b>
              <p className="mt-2 mb-0 text-sm text-muted">{layer.text}</p>
            </GlassCard>
          ))}

          <GlassCard className="flex flex-col justify-center p-5 sm:p-6">
            <b className="text-[44px] leading-none text-ink">{data.registryRows.length}</b>
            <span className="mt-2 text-sm text-muted">
              条验证条目
              <br />
              A / B / 候选 / 已否
            </span>
          </GlassCard>

          <section className="tile col-span-2 p-5 sm:p-6">
            <h2 className="mt-1 mb-3.5 text-2xl font-bold">色彩地基</h2>
            <div className="flex gap-2.5">
              {SWATCHES.map((sw) => (
                <div
                  key={sw.label}
                  className="relative h-16 flex-1 rounded-[14px] border border-line"
                  style={{ background: sw.bg }}
                >
                  <i
                    className="absolute bottom-2 left-2.5 font-mono text-[11px] not-italic"
                    style={{ color: sw.dark ? '#FAFAFA' : '#111111' }}
                  >
                    {sw.label}
                  </i>
                </div>
              ))}
            </div>
            <p className="mt-3.5 mb-0 text-sm text-muted">近白打底、近黑压阵，强调靠明暗对比，不用彩色；金额中性。</p>
          </section>

          {SODA_IMAGES.map((img, i) => (
            <figure key={img.src} className={`tile m-0 p-4 ${i === 2 ? 'col-span-2 lg:col-span-1' : ''}`}>
              <img src={img.src} alt={img.alt} className="block h-auto w-full rounded-[14px]" loading="lazy" />
              <figcaption className="mx-0.5 mt-2.5 text-[13px] text-muted">{img.cap}</figcaption>
            </figure>
          ))}

          <section className="tile col-span-2 p-5 sm:p-6 lg:col-span-1">
            <h2 className="mt-1 mb-3.5 text-2xl font-bold">优先级</h2>
            <ul className="m-0 list-disc space-y-2 pl-5 text-muted">
              <li>
                <b className="text-ink">用户决定</b>高于 AI 建议
              </li>
              <li>档案冻结规则高于通用 Skill</li>
              <li>
                未验证不写已通过，没跑写 <b className="text-ink">NOT RUN</b>
              </li>
              <li>AI 建议不冒充用户决定</li>
            </ul>
          </section>

          <section className="tile col-span-2 p-5 sm:p-6">
            <h2 className="mt-1 mb-3.5 text-2xl font-bold">同一界面，四种风格</h2>
            <img src="assets/style-board.png" alt="同一界面四种风格对照" className="block h-auto w-full rounded-[14px]" loading="lazy" />
            <p className="mx-0.5 mt-2.5 mb-0 text-[13px] text-muted">
              学 ui-terms 手册的方法：同一任务屏只换风格词对照。Soda 定版为 Apple HIG 方向，不照搬其他风格。
            </p>
          </section>

          <section className="tile col-span-2 p-5 sm:p-6">
            <h2 className="mt-1 mb-3.5 text-2xl font-bold">图标集 · 深浅底检查</h2>
            <img src="assets/icon-set.png" alt="UI 图标集深浅底对照" className="block h-auto w-full rounded-[14px]" loading="lazy" />
            <p className="mx-0.5 mt-2.5 mb-0 text-[13px] text-muted">
              学 icon-design 的方法：同一组图标在浅/深底、使用尺寸下检查。正式图标用 SF Symbols，自定义只补缺口。
            </p>
          </section>
        </div>

        <section id="skills" className="scroll-mt-6">
          <div className="mt-10 mb-4 flex flex-wrap items-center justify-between gap-3">
            <h2 className="m-0 text-2xl font-bold">
              {data.skills.length} 个 Skill
              <span className="ml-2 text-sm font-normal text-muted">当前显示 {skills.length} 个</span>
            </h2>
            <GlassTabs
              aria-label="Skill 分类"
              size="lg"
              value={category}
              onValueChange={setCategory}
              options={[
                { value: 'all', label: '全部' },
                { value: 'design', label: '设计' },
                { value: 'engineering', label: '工程' },
                { value: 'quality', label: '质量' },
              ]}
            />
          </div>
          <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 sm:gap-4 lg:grid-cols-4">
            {skills.map((skill) => (
              <a
                key={skill.name}
                href={skill.url}
                className="tile block p-5 text-inherit no-underline transition-colors hover:border-graphite/40 sm:p-6"
              >
                <span className="font-mono text-[12.5px] text-ink">{skill.name}</span>
                <h3 className="mt-1.5 mb-1.5 text-[17px] font-bold">{skill.title}</h3>
                <p className="m-0 text-[13.5px] text-muted">{skill.description}</p>
              </a>
            ))}
          </div>
        </section>

        <section className="tile mt-4 p-5 sm:p-6">
          <h2 className="mt-1 mb-3.5 text-2xl font-bold">验证代码库</h2>
          <div className="overflow-x-auto">
            <table className="w-full min-w-[680px] border-collapse text-[13.5px]">
              <thead>
                <tr>
                  {data.registryHeader.map((h) => (
                    <th key={h} className="border-b border-line px-2.5 py-2 text-left text-ink">
                      {h}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {data.registryRows.map((row) => (
                  <tr key={row[0]}>
                    {row.map((cell, i) => (
                      <td
                        key={i}
                        className={`border-b border-line px-2.5 py-2 align-top ${
                          i === 0 ? 'font-semibold text-ink' : 'text-muted'
                        }`}
                      >
                        {cell}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        <footer className="mt-7 text-[13.5px] text-muted">
          <p className="m-0">
            源码与完整规范在{' '}
            <a className="font-medium text-ink underline decoration-smoke underline-offset-2" href={REPO}>
              GitHub 仓库
            </a>
            ；本地校验 <code>python3 scripts/validate-skills.py</code>，网站由 <code>site/</code> 的 React 工程构建（
            <code>cd site &amp;&amp; npm install &amp;&amp; npm run build</code>）。MIT License。
          </p>
          <p className="mt-2 mb-0">
            液态玻璃组件来自{' '}
            <a className="font-medium text-ink underline decoration-smoke underline-offset-2" href="https://github.com/bilalgursen/liquid-glass">
              bilalgursen/liquid-glass
            </a>{' '}
            原版文件（MIT，Copyright (c) 2026 Bilal Abdullah Gürşen），组件说明见{' '}
            <a className="font-medium text-ink underline decoration-smoke underline-offset-2" href="https://liquidglass.onemorethink.dev">
              liquidglass.onemorethink.dev
            </a>
            。
          </p>
        </footer>
      </main>
    </>
  )
}

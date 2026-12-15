#!/usr/bin/env node
// Generates src/generated/data.json from the repo's source of truth:
//   skills/*/SKILL.md frontmatter (name/description) + first H1 title
//   verified-code/registry.md table rows
// Run automatically by `npm run dev|build|typecheck`. Standard library only.
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

const siteRoot = join(dirname(fileURLToPath(import.meta.url)), '..')
const repoRoot = join(siteRoot, '..')

function frontmatter(text) {
  const m = text.match(/^---\n([\s\S]*?)\n---/)
  const d = {}
  if (m) {
    for (const line of m[1].split('\n')) {
      const mm = line.match(/^([\w-]+):\s*(.+)$/)
      if (mm) d[mm[1]] = mm[2].trim().replace(/^["']|["']$/g, '')
    }
  }
  return d
}

const skillsDir = join(repoRoot, 'skills')
const skills = readdirSync(skillsDir, { withFileTypes: true })
  .filter((e) => e.isDirectory())
  .map((e) => e.name)
  .sort()
  .flatMap((dir) => {
    let text
    try {
      text = readFileSync(join(skillsDir, dir, 'SKILL.md'), 'utf8')
    } catch {
      return []
    }
    const fm = frontmatter(text)
    const title = text.match(/^#\s+(.+)$/m)
    return [
      {
        name: fm.name || dir,
        title: title ? title[1].trim() : dir,
        description: fm.description || '',
        url: `https://github.com/kevin2xiaomao-max/Xiaozhu-Design-Skills/blob/main/skills/${dir}/SKILL.md`,
      },
    ]
  })

const registryLines = readFileSync(join(repoRoot, 'verified-code/registry.md'), 'utf8').split('\n')
const tableLines = registryLines.filter((l) => l.trim().startsWith('|'))
const parseRow = (l) =>
  l
    .trim()
    .replace(/^\||\|$/g, '')
    .split('|')
    .map((c) => c.trim().replace(/\[([^\]]+)\]\([^)]+\)/g, '$1'))
const registryHeader = tableLines.length ? parseRow(tableLines[0]) : []
const registryRows = tableLines
  .slice(1)
  .filter((l) => !/^\|[\s|:-]+\|$/.test(l.trim()))
  .map(parseRow)
  .filter((cells) => cells.length >= 3)

const out = join(siteRoot, 'src/generated/data.json')
mkdirSync(dirname(out), { recursive: true })
writeFileSync(out, JSON.stringify({ skills, registryHeader, registryRows }, null, 2) + '\n')
console.log(`generated data.json: ${skills.length} skills, ${registryRows.length} registry rows`)

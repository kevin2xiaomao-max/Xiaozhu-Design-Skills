#!/usr/bin/env python3
"""Generate docs/index.html from skills/*/SKILL.md frontmatter + verified-code/registry.md.
Standard library only. Run: python3 scripts/build-site.py"""
import html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    d = {}
    if m:
        for line in m.group(1).splitlines():
            mm = re.match(r"^(\w[\w-]*):\s*(.+)$", line)
            if mm:
                d[mm.group(1)] = mm.group(2).strip().strip("\"'")
    return d

skills = []
for p in sorted((ROOT / "skills").glob("*/SKILL.md")):
    fm = frontmatter(p.read_text(encoding="utf-8"))
    title = re.search(r"^#\s+(.+)$", p.read_text(encoding="utf-8"), re.M)
    skills.append((fm.get("name", p.parent.name),
                   title.group(1) if title else p.parent.name,
                   fm.get("description", "")))

registry_rows = []
for line in (ROOT / "verified-code/registry.md").read_text(encoding="utf-8").splitlines():
    if line.startswith("|") and "---" not in line and "条目" not in line:
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) >= 3:
            registry_rows.append(cells)

skill_cards = "\n".join(
    f'<a class="card" href="https://github.com/kevin2xiaomao-max/Xiaozhu-Design-Skills/blob/main/skills/{html.escape(n)}/SKILL.md">'
    f'<span class="slug">{html.escape(n)}</span><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></a>'
    for n, t, d in skills)
reg_rows = "\n".join(
    "<tr>" + "".join(f"<td>{html.escape(re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\\1', c))}</td>" for c in r) + "</tr>"
    for r in registry_rows)

page = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>小猪设计 Skills</title>
<meta name="description" content="小猪个人跨软件设计体系：通用风格核心 + 每款软件独立风格档案 + 验证代码库。">
<style>
:root{{--bg:#061A13;--panel:#0B2A1F;--line:#1C4636;--cream:#F7F7F1;--muted:#A9BDB2;--mint:#7ED3B2;--brand:#1B7A5A}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--cream);
font-family:-apple-system,"PingFang SC","Noto Sans SC",sans-serif;line-height:1.65}}
main{{max-width:1080px;margin:0 auto;padding:64px 24px 80px}}
.eyebrow{{color:var(--mint);letter-spacing:.18em;font-size:13px}}
h1{{font-size:clamp(38px,7vw,64px);line-height:1.12;margin:14px 0 16px}}
.lede{{color:var(--muted);font-size:18px;max-width:720px}}
h2{{font-size:28px;margin:56px 0 18px}}h3{{margin:6px 0 8px;font-size:19px}}
.layers{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:36px}}
.layer{{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:22px}}
.layer b{{color:var(--mint)}}.layer p{{color:var(--muted);margin:8px 0 0}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}}
.card{{display:block;background:var(--panel);border:1px solid var(--line);border-radius:20px;
padding:20px;color:inherit;text-decoration:none}}
.card:hover{{border-color:var(--brand)}}.card p{{color:var(--muted);margin:0;font-size:14px}}
.slug{{color:var(--mint);font-family:ui-monospace,monospace;font-size:13px}}
table{{width:100%;border-collapse:collapse;font-size:14px}}
th,td{{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{color:var(--mint);font-weight:600}}td{{color:var(--muted)}}td:first-child{{color:var(--cream)}}
.rules{{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:8px 26px}}
.rules li{{margin:12px 0;color:var(--muted)}}.rules b{{color:var(--cream)}}
footer{{margin-top:64px;color:var(--muted);font-size:14px;border-top:1px solid var(--line);padding-top:24px}}
a{{color:var(--mint)}}
</style></head><body><main>
<p class="eyebrow">XIAOZHU DESIGN SKILLS</p>
<h1>小猪设计 Skills</h1>
<p class="lede">个人跨软件设计体系：以后开发第二、第三款软件时，每款软件有自己的风格，
同时沉淀验证过的代码。不从零开始，也不照抄上一款。</p>

<div class="layers">
<div class="layer"><b>01 · 通用核心</b><p>skills/ — 可复用于任何 SwiftUI / iOS 项目的小猪风格与工程能力。</p></div>
<div class="layer"><b>02 · 风格档案</b><p>profiles/ — 每款软件一份独立档案。Soda 小苏打是第一个，新软件新建、不照抄。</p></div>
<div class="layer"><b>03 · 验证代码库</b><p>verified-code/ — 验证过的代码必须入库带证据等级；未验证进候选，被否记 rejected。</p></div>
</div>

<h2>优先级规则</h2>
<div class="rules"><ul>
<li><b>用户明确决定</b>高于所有 AI 建议。</li>
<li>软件档案的<b>冻结规则</b>高于通用 Skill。</li>
<li>Skill 不能自动批准新功能或高风险实施；登记候选、审计、原则通过都不等于批准。</li>
<li>未验证不写已通过；没执行的测试写 <b>NOT RUN</b>。</li>
<li>AI 建议不得写成用户已确认的决定。</li>
</ul></div>

<h2>11 个 Skill</h2>
<div class="grid">{skill_cards}</div>

<h2>验证代码库</h2>
<table><tr><th>条目</th><th>状态</th><th>证据</th><th>来源</th><th>复用范围</th></tr>{reg_rows}</table>

<footer>源码与完整规范在
<a href="https://github.com/kevin2xiaomao-max/Xiaozhu-Design-Skills">GitHub 仓库</a>；
本地校验 <code>python3 scripts/validate-skills.py</code>。MIT License。</footer>
</main></body></html>
"""

out = ROOT / "docs"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(page, encoding="utf-8")
(out / ".nojekyll").write_text("", encoding="utf-8")
print(f"wrote docs/index.html ({len(page)} bytes, {len(skills)} skills, {len(registry_rows)} registry rows)")

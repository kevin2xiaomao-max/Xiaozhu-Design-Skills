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
    f'<a class="tile card" href="https://github.com/kevin2xiaomao-max/Xiaozhu-Design-Skills/blob/main/skills/{html.escape(n)}/SKILL.md">'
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
:root{{--paper:#F7F7F1;--ink:#12261E;--muted:#5C6B62;--line:#E2E6DC;--mint:#DCEFE6;--brand:#146B52;--deep:#061A13}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);
font-family:-apple-system,"PingFang SC","Noto Sans SC",sans-serif;line-height:1.6}}
main{{max-width:1120px;margin:0 auto;padding:40px 20px 64px}}
.bento{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}
.tile{{background:#fff;border:1px solid var(--line);border-radius:24px;padding:24px;overflow:hidden}}
.hero{{grid-column:span 3;background:var(--deep);color:#F7F7F1;border:none;position:relative}}
.eyebrow{{color:#7ED3B2;letter-spacing:.18em;font-size:12px;margin:0}}
h1{{font-size:clamp(34px,6vw,54px);line-height:1.12;margin:12px 0 12px}}
.lede{{color:#A9BDB2;margin:0;max-width:560px}}
.bubbles{{position:absolute;right:26px;top:22px;opacity:.9}}
.stat{{display:flex;flex-direction:column;justify-content:center}}
.stat b{{font-size:44px;line-height:1;color:var(--brand)}}
.stat span{{color:var(--muted);font-size:14px;margin-top:8px}}
.layer b{{color:var(--brand)}}.layer p{{color:var(--muted);margin:8px 0 0;font-size:14px}}
.wide{{grid-column:span 2}}.full{{grid-column:span 4}}
h2{{font-size:24px;margin:6px 0 14px}}h3{{margin:6px 0 6px;font-size:17px}}
.card{{display:block;color:inherit;text-decoration:none}}
.card:hover{{border-color:var(--brand)}}.card p{{color:var(--muted);margin:0;font-size:13.5px}}
.slug{{color:var(--brand);font-family:ui-monospace,monospace;font-size:12.5px}}
.swatches{{display:flex;gap:10px;margin-top:14px}}
.sw{{flex:1;height:64px;border-radius:14px;border:1px solid var(--line);position:relative}}
.sw i{{position:absolute;left:10px;bottom:8px;font-style:normal;font-size:11px;font-family:ui-monospace,monospace}}
.phone{{width:118px;height:218px;border:2px solid var(--ink);border-radius:26px;margin:6px auto;position:relative;background:var(--paper)}}
.phone .side{{position:absolute;left:10px;top:34px;width:52px;height:120px;border-radius:10px;background:var(--mint)}}
.phone .main{{position:absolute;right:8px;top:26px;width:58px;height:150px;border-radius:14px;background:#fff;border:1px solid var(--line);box-shadow:-6px 8px 18px rgba(6,26,19,.12)}}
.phone .dock{{position:absolute;left:22px;right:22px;bottom:12px;height:20px;border-radius:10px;background:var(--deep)}}
.rules ul{{margin:0;padding-left:20px;color:var(--muted)}}.rules li{{margin:9px 0}}.rules b{{color:var(--ink)}}
table{{width:100%;border-collapse:collapse;font-size:13.5px}}
th,td{{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{color:var(--brand)}}td{{color:var(--muted)}}td:first-child{{color:var(--ink);font-weight:600}}
.tile img{{width:100%;height:auto;display:block;border-radius:14px}}
.imgcap{{color:var(--muted);font-size:13px;margin:10px 2px 0}}
footer{{margin-top:28px;color:var(--muted);font-size:13.5px}}a{{color:var(--brand)}}
@media(max-width:820px){{.bento{{grid-template-columns:repeat(2,1fr)}}
.hero,.wide,.full{{grid-column:span 2}}}}
</style></head><body><main>
<div class="bento">
<section class="tile hero">
<svg class="bubbles" width="150" height="120" viewBox="0 0 150 120" fill="none" stroke="#7ED3B2" stroke-width="5">
<circle cx="112" cy="34" r="24"/><circle cx="66" cy="66" r="15"/><circle cx="126" cy="92" r="10" fill="#7ED3B2" stroke="none"/><circle cx="30" cy="100" r="7" fill="#7ED3B2" stroke="none"/></svg>
<p class="eyebrow">XIAOZHU DESIGN SKILLS</p><h1>小猪设计 Skills</h1>
<p class="lede">个人跨软件设计体系：第二、第三款软件有自己的风格，验证过的代码沉淀入库。不从零开始，也不照抄上一款。</p></section>
<div class="tile stat"><b>{len(skills)}</b><span>个 Skill<br>按任务加载</span></div>
<div class="tile layer"><b>01 · 通用核心</b><p>skills/ — 跨软件的小猪风格与工程能力。</p></div>
<div class="tile layer"><b>02 · 风格档案</b><p>profiles/ — 每款软件一份，Soda 是第一个，新软件新建不照抄。</p></div>
<div class="tile layer"><b>03 · 验证代码库</b><p>verified-code/ — 带证据等级入库，未验证进候选，被否记 rejected。</p></div>
<div class="tile stat"><b>7</b><span>条验证条目<br>A / B / 候选 / 已否</span></div>
<div class="tile wide"><h2>色彩地基</h2>
<div class="swatches">
<div class="sw" style="background:#F7F7F1"><i>Paper #F7F7F1</i></div>
<div class="sw" style="background:#061A13"><i style="color:#F7F7F1">Deep #061A13</i></div>
<div class="sw" style="background:#146B52"><i style="color:#F7F7F1">品牌绿</i></div>
<div class="sw" style="background:#DCEFE6"><i>薄荷泡</i></div>
</div><p style="color:var(--muted);font-size:14px">暖白纸感打底，绿色只做强调；金额中性，不要金色。</p></div>
<div class="tile"><img src="assets/soda-sidebar.png" alt="Soda 侧边栏浮卡示意"><p class="imgcap">侧边栏浮卡：主页面缩小右移，侧栏独立前景</p></div>
<div class="tile"><img src="assets/soda-home.png" alt="Soda 首页示意"><p class="imgcap">Soda 首页：经营卡第一焦点，原生底栏+加号</p></div>
<div class="tile"><img src="assets/soda-report.png" alt="Soda 经营报告示意"><p class="imgcap">经营报告：毛利口径 + 等宽数字</p></div>
<div class="tile"><h2>优先级</h2><div class="rules"><ul>
<li><b>用户决定</b>高于 AI 建议</li><li>档案冻结规则高于通用 Skill</li>
<li>未验证不写已通过，没跑写 <b>NOT RUN</b></li><li>AI 建议不冒充用户决定</li></ul></div></div>
</div>
<div class="bento" style="margin-top:14px">
<section class="tile wide"><h2>同一界面，四种风格</h2><img src="assets/style-board.png" alt="同一界面四种风格对照">
<p class="imgcap">学 ui-terms 手册的方法：同一任务屏只换风格词对照。Soda 定版为 Apple HIG + 深墨绿，不照搬其他风格。</p></section>
<section class="tile wide"><h2>图标集 · 深浅底检查</h2><img src="assets/icon-set.png" alt="UI 图标集深浅底对照">
<p class="imgcap">学 icon-design 的方法：同一组图标在浅/深底、使用尺寸下检查。正式图标用 SF Symbols，自定义只补缺口。</p></section>
</div>
<h2 style="margin-top:34px">{len(skills)} 个 Skill</h2>
<div class="bento">{skill_cards}</div>
<div class="bento" style="margin-top:14px"><section class="tile full"><h2>验证代码库</h2>
<table><tr><th>条目</th><th>状态</th><th>证据</th><th>来源</th><th>复用范围</th></tr>{reg_rows}</table></section></div>
<footer>源码与完整规范在 <a href="https://github.com/kevin2xiaomao-max/Xiaozhu-Design-Skills">GitHub 仓库</a>；
本地校验 <code>python3 scripts/validate-skills.py</code>，网站由 <code>scripts/build-site.py</code> 生成。MIT License。</footer>
</main></body></html>
"""

out = ROOT / "docs"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(page, encoding="utf-8")
(out / ".nojekyll").write_text("", encoding="utf-8")
print(f"wrote docs/index.html ({len(page)} bytes, {len(skills)} skills, {len(registry_rows)} registry rows)")

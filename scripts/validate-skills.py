#!/usr/bin/env python3
"""小猪设计 Skills 本地校验（标准库 only）。

检查：12 个 skill 存在、frontmatter 完整、name=目录名、description 非空、
md 非空、references 引用存在、重复 name、内部相对链接有效、
verified-code 条目含状态字段。输出 PASS/FAIL 明细，失败 exit 非 0。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = [
    "xiaozhu-design", "app-style-profile", "swiftui-engineering", "ios-motion",
    "ios-performance", "ios-theme-system", "ios-sidebar-navigation",
    "privacy-ai-safety", "ios-qa-release", "agent-workflow",
    "verified-code-library", "web-motion",
]
SECTIONS = ["Purpose", "When to Use", "Required Context", "Core Rules",
            "Workflow", "Forbidden Actions", "Verification",
            "Related Skills", "References"]

errors, oks = [], []


def check(cond, label):
    (oks if cond else errors).append(label)


names = {}
for name in EXPECTED:
    skill_md = ROOT / "skills" / name / "SKILL.md"
    check(skill_md.is_file(), f"skill exists: {name}")
    if not skill_md.is_file():
        continue
    text = skill_md.read_text(encoding="utf-8")
    check(len(text.strip()) > 200, f"{name}: SKILL.md non-trivial")
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    check(m is not None, f"{name}: frontmatter present")
    if m:
        fm = dict(re.findall(r"^(\w[\w-]*):\s*(.+)$", m.group(1), re.M))
        check(fm.get("name") == name, f"{name}: frontmatter name == dir")
        check(bool(fm.get("description", "").strip()),
              f"{name}: description non-empty")
        if fm.get("name") in names:
            errors.append(f"duplicate skill name: {fm.get('name')}")
        names[fm.get("name")] = name
    for sec in SECTIONS:
        check(f"## {sec}" in text, f"{name}: section {sec}")
    refs = list((ROOT / "skills" / name / "references").glob("*.md"))
    check(len(refs) >= 1, f"{name}: has references")

# all markdown non-empty + internal relative links valid
link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
for md in sorted(ROOT.rglob("*.md")):
    # site/node_modules is installed third-party code, not repo content.
    if "node_modules" in md.relative_to(ROOT).parts:
        continue
    text = md.read_text(encoding="utf-8")
    check(bool(text.strip()), f"non-empty: {md.relative_to(ROOT)}")
    for target in link_re.findall(text):
        target = target.strip()
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        path = target.split("#")[0]
        if not path or "<" in path:
            continue
        check((md.parent / path).exists(),
              f"link ok: {md.relative_to(ROOT)} -> {target}")

# verified-code entries carry status + evidence fields
for entry in sorted((ROOT / "verified-code" / "entries").glob("*.md")):
    text = entry.read_text(encoding="utf-8")
    check("状态：" in text, f"entry status: {entry.name}")
    check("证据等级：" in text, f"entry evidence: {entry.name}")

for label in oks:
    print(f"PASS  {label}")
for label in errors:
    print(f"FAIL  {label}")
print(f"\n{len(oks)} passed, {len(errors)} failed")
sys.exit(1 if errors else 0)

#!/usr/bin/env python3
"""Check every skills/*/SKILL.md against the Agent Skills rules this repo follows.

Usage:
    python scripts/check_skills.py [ROOT]

ROOT is the repo root. It defaults to the folder above this script.
Exit code 0 means every check passed. Exit code 1 means at least one failed.
"""

import re
import sys
from pathlib import Path

import yaml

EXPECTED_SKILLS = 4
ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
NAME_MAX = 64
DESC_MAX = 1024
MAX_BYTES = 20000
MAX_LINES = 500
EM_DASH = "\u2014"
LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_PATTERN = re.compile(r"^(```|~~~).*?^\1", re.S | re.M)


def read_frontmatter(text):
    """Return (frontmatter dict, error). The file must open with a --- line."""
    lines = text.split("\n")
    if lines[0] != "---":
        return None, "line 1 is not ---"
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None, "frontmatter has no closing ---"
    try:
        data = yaml.safe_load("\n".join(lines[1:end]))
    except yaml.YAMLError as exc:
        return None, f"frontmatter does not parse: {exc}"
    if not isinstance(data, dict):
        return None, "frontmatter is not a mapping"
    return data, None


def is_relative(target):
    return not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) and not target.startswith("#")


def check_skill(folder):
    errors = []
    skill_md = folder / "SKILL.md"
    raw = skill_md.read_bytes()
    text = raw.decode("utf-8")
    name_dir = folder.name

    data, err = read_frontmatter(text)
    if err:
        errors.append(err)
        data = {}

    extra = set(data) - ALLOWED_FIELDS
    if extra:
        errors.append(f"fields not allowed: {sorted(extra)}")

    name = data.get("name")
    if not isinstance(name, str):
        errors.append("name is missing or not a string")
    else:
        if name != name_dir:
            errors.append(f"name {name!r} does not equal folder {name_dir!r}")
        if not NAME_PATTERN.match(name):
            errors.append(f"name {name!r} does not match {NAME_PATTERN.pattern}")
        if len(name) > NAME_MAX:
            errors.append(f"name is {len(name)} characters, max {NAME_MAX}")
        if "claude" in name.lower() or "anthropic" in name.lower():
            errors.append("name contains a reserved word")

    desc = data.get("description")
    if not isinstance(desc, str):
        errors.append("description is missing or not a string")
        desc = ""
    else:
        if not desc.startswith("Use when"):
            errors.append("description does not start with 'Use when'")
        if not 1 <= len(desc) <= DESC_MAX:
            errors.append(f"description is {len(desc)} characters, allowed 1 to {DESC_MAX}")
        if "<" in desc or ">" in desc:
            errors.append("description contains < or >")

    if len(raw) >= MAX_BYTES:
        errors.append(f"SKILL.md is {len(raw)} bytes, must be under {MAX_BYTES}")
    line_count = len(text.splitlines())
    if line_count >= MAX_LINES:
        errors.append(f"SKILL.md is {line_count} lines, must be under {MAX_LINES}")

    for md in sorted(folder.rglob("*.md")):
        md_text = md.read_text(encoding="utf-8")
        rel = md.relative_to(folder)
        for number, line in enumerate(md_text.split("\n"), start=1):
            if EM_DASH in line:
                errors.append(f"em dash in {rel}:{number}")
        for target in LINK_PATTERN.findall(FENCE_PATTERN.sub("", md_text)):
            if not is_relative(target):
                continue
            path = target.split("#", 1)[0]
            if path and not (md.parent / path).resolve().exists():
                errors.append(f"broken relative link in {rel}: {target}")

    return desc, errors


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    folders = sorted(p.parent for p in (root / "skills").glob("*/SKILL.md"))
    failed = False

    if len(folders) != EXPECTED_SKILLS:
        print(f"FAIL: found {len(folders)} skills, expected {EXPECTED_SKILLS}")
        failed = True

    for folder in folders:
        desc, errors = check_skill(folder)
        status = "FAIL" if errors else "ok"
        print(f"[{status}] {folder.name}")
        print(f"  description length: {len(desc)}")
        print(f"  first 200 characters: {desc[:200]}")
        for e in errors:
            print(f"  error: {e}")
        failed = failed or bool(errors)

    print("RESULT: FAIL" if failed else f"RESULT: PASS ({len(folders)} skills)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

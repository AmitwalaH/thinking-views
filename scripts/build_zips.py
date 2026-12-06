#!/usr/bin/env python3
"""Build one claude.ai upload ZIP per skill, with the skill folder at the ZIP root.

This does the same as, for each skill:
    cd skills && zip -r ../dist/<name>.zip <name> -x '*.DS_Store'
It uses Python's zipfile, so the zip tool is not needed.

Usage:
    python scripts/build_zips.py
"""

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {".DS_Store", "Thumbs.db"}


def build(skill_dir, out_path):
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted([skill_dir, *skill_dir.rglob("*")]):
            if path.name in SKIP or "__MACOSX" in path.parts:
                continue
            arcname = path.relative_to(skill_dir.parent).as_posix()
            if path.is_dir():
                zf.write(path, arcname + "/")
            else:
                zf.write(path, arcname)


def check(out_path, name):
    with zipfile.ZipFile(out_path) as zf:
        names = zf.namelist()
        bad = [n for n in names if not n.startswith(name + "/")]
        if bad or f"{name}/SKILL.md" not in names or zf.testzip() is not None:
            raise SystemExit(f"bad zip {out_path}: outside root={bad}")
        return names


def main():
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
        name = skill_md.parent.name
        out = dist / f"{name}.zip"
        build(skill_md.parent, out)
        names = check(out, name)
        print(f"{out.relative_to(ROOT)}: {out.stat().st_size} bytes, entries: {', '.join(names)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

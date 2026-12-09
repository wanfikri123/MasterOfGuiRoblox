#!/usr/bin/env python3
"""Validate a universal root-skill installation and every bundled specialist resource."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SPECIALISTS = (
    "skills/ui-art-direction/SKILL.md",
    "skills/roblox-ui-engineering/SKILL.md",
    "skills/motion-feedback/SKILL.md",
    "skills/visual-intelligence/SKILL.md",
)
REQUIRED = (
    "SKILL.md",
    *SPECIALISTS,
    "references/SAFE-UI-CHANGE-PROTOCOL.md",
    "references/STUDIO-TOOL-CATALOG.md",
    "references/ROBLOX-STUDIO-MCP-TOOL-CATALOG.md",
    "references/roblox-studio-tool-registry.json",
    "library/PRODUCTION-QUALITY-GATES.md",
    "library/GOOD-BAD-PATTERN-DATABASE.md",
    "assets/ASSET-DATABASE.json",
    "assets/QUALITY-PATTERN-DATABASE.json",
    "templates/SCREEN-REVIEW.md",
    "templates/TEST-PLAN.md",
    "examples/luau/TweenDirector.luau",
    "scripts/lint_roblox_ui.py",
    "scripts/validate_skill_package.py",
)
RESOURCE_RE = re.compile(
    r"(?<![A-Za-z0-9_./-])((?:\.\./){0,3}(?:library|references|assets|templates|examples|scripts|skills)/[A-Za-z0-9_./-]+)"
)


def validate_package(package_root: Path) -> list[str]:
    root = package_root.resolve()
    errors: list[str] = []
    if not root.is_dir():
        return [f"Package directory does not exist: {root}"]
    for relative in REQUIRED:
        if not (root / relative).is_file():
            errors.append(f"Missing required bundled resource: {relative}")
    root_skill = root / "SKILL.md"
    if not root_skill.is_file():
        return errors
    root_text = root_skill.read_text(encoding="utf-8")
    for marker in ("Mandatory skill-resource loading gate", "SAFE-UI-CHANGE-PROTOCOL.md", "fail-closed", "Do not destroy/recreate a live ScreenGui"):
        if marker.casefold() not in root_text.casefold():
            errors.append(f"Root skill is missing mandatory loading/safety marker: {marker}")
    for relative in ("SKILL.md", *SPECIALISTS):
        skill_path = root / relative
        if not skill_path.is_file():
            continue
        text = skill_path.read_text(encoding="utf-8")
        for match in RESOURCE_RE.finditer(text):
            raw = match.group(1).rstrip(".,;:")
            candidate = (skill_path.parent / raw).resolve()
            try:
                candidate.relative_to(root)
            except ValueError:
                errors.append(f"Resource path escapes installed package: {relative} -> {raw}")
                continue
            if not candidate.is_file():
                errors.append(f"Broken installed resource: {relative} -> {raw}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package_root", nargs="?", default=".", help="Installed master-of-gui-roblox skill directory")
    args = parser.parse_args(argv)
    errors = validate_package(Path(args.package_root))
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"FAILED: {len(errors)} package integrity error(s).", file=sys.stderr)
        return 1
    print(f"OK: universal skill package is complete; {len(REQUIRED)} required resources and all specialist links resolve.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

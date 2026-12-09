#!/usr/bin/env python3
"""Install the five portable Agent Skills into a supported agent directory."""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

SKILLS = {
    "master-of-gui-roblox": "SKILL.md",
    "ui-art-direction": "skills/ui-art-direction/SKILL.md",
    "roblox-ui-engineering": "skills/roblox-ui-engineering/SKILL.md",
    "motion-feedback": "skills/motion-feedback/SKILL.md",
    "visual-intelligence": "skills/visual-intelligence/SKILL.md",
}
SUPPORT = ("library", "references", "assets", "templates", "examples", "scripts")
TARGETS = {
    "opencode": (".opencode", Path(".config/opencode")),
    "claude": (".claude", Path(".claude")),
    "cursor": (".cursor", Path(".cursor")),
    "windsurf": (".windsurf", Path(".codeium/windsurf")),
    "cline": (".cline", Path(".cline")),
}
PATH_PREFIX = re.compile(r"(?<![A-Za-z0-9_./-])(library|references|assets|templates|examples|scripts)/")


def target_base(target: str, scope: str, project_root: Path) -> Path:
    project_folder, global_folder = TARGETS[target]
    if scope == "project":
        return project_root / project_folder
    return Path.home() / global_folder


def portable_skill_text(text: str) -> str:
    """Rewrite repository-root paths to the shared support directory beside skills/."""
    return PATH_PREFIX.sub(r"../../\1/", text)


def gather_source_files(repo_root: Path) -> dict[Path, Path]:
    files: dict[Path, Path] = {}
    for skill_id, relative in SKILLS.items():
        source = repo_root / relative
        if not source.is_file():
            raise FileNotFoundError(f"Required skill file missing: {source}")
        files[source] = Path("skills") / skill_id / "SKILL.md"
    for folder in SUPPORT:
        source_dir = repo_root / folder
        if not source_dir.is_dir():
            raise FileNotFoundError(f"Required support directory missing: {source_dir}")
        for source in source_dir.rglob("*"):
            if source.is_file():
                files[source] = Path(folder) / source.relative_to(source_dir)
    return files


def install(
    repo_root: Path,
    target: str,
    scope: str,
    project_root: Path,
    force: bool = False,
    dry_run: bool = False,
) -> list[Path]:
    base = target_base(target, scope, project_root)
    sources = gather_source_files(repo_root)
    destinations = [(source, base / relative) for source, relative in sources.items()]
    conflicts = [destination for _source, destination in destinations if destination.exists()]

    if conflicts and not force:
        sample = "\n".join(str(path) for path in conflicts[:8])
        raise FileExistsError(
            "Installation would overwrite existing files. Re-run with --force to create timestamped backups:\n"
            + sample
        )

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    planned: list[Path] = []
    for source, destination in destinations:
        planned.append(destination)
        if dry_run:
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists() and force:
            backup = destination.with_name(destination.name + ".backup-" + timestamp)
            shutil.copy2(destination, backup)
        text_suffix = source.name in ("SKILL.md",)
        if text_suffix:
            raw = source.read_text(encoding="utf-8")
            destination.write_text(portable_skill_text(raw), encoding="utf-8")
        else:
            shutil.copy2(source, destination)

    return planned


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install MasterOfGuiRoblox skills and shared references.")
    parser.add_argument("--target", choices=sorted(TARGETS), default="opencode")
    parser.add_argument("--scope", choices=("project", "global"), default="global")
    parser.add_argument("--project-root", type=Path, default=Path.cwd())
    parser.add_argument("--force", action="store_true", help="Back up conflicting files before replacing them.")
    parser.add_argument("--dry-run", action="store_true", help="List planned output paths without writing files.")
    args = parser.parse_args(argv)

    repo_root = Path(__file__).resolve().parents[1]
    project_root = args.project_root.expanduser().resolve()
    if args.scope == "project" and not project_root.is_dir():
        print(f"ERROR: project root is not a directory: {project_root}", file=sys.stderr)
        return 2

    try:
        paths = install(repo_root, args.target, args.scope, project_root, args.force, args.dry_run)
    except (FileNotFoundError, FileExistsError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    verb = "Would install" if args.dry_run else "Installed"
    print(f"{verb} {len(SKILLS)} skills for {args.target} ({args.scope} scope).")
    print(f"Skill directory: {target_base(args.target, args.scope, project_root) / 'skills'}")
    print(f"Shared resources: {', '.join(SUPPORT)}")
    for path in paths:
        print(path)
    if not args.dry_run:
        print("Restart the agent and confirm that all five skill IDs are discoverable.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Install the five MasterOfGuiRoblox roles into Agent Skills host directories."""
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

# Values are the directory immediately above the host's skills/ directory.
# The registry mirrors native locations documented by the Vercel skills CLI.
# Some agents intentionally share .agents/skills; duplicate paths are de-duplicated.
TARGETS: dict[str, tuple[Path, Path | None]] = {
    "aider-desk": (Path(".aider-desk"), Path(".aider-desk")),
    "agents": (Path(".agents"), Path(".config/agents")),
    "amp": (Path(".agents"), Path(".config/agents")),
    "antigravity": (Path(".agents"), Path(".gemini/config")),
    "antigravity-cli": (Path(".agents"), Path(".gemini/config")),
    "autohand-code": (Path(".autohand"), Path(".autohand")),
    "augment": (Path(".augment"), Path(".augment")),
    "bob": (Path(".bob"), Path(".bob")),
    "claude": (Path(".claude"), Path(".claude")),
    "claude-code": (Path(".claude"), Path(".claude")),
    "cline": (Path(".cline"), Path(".cline")),
    "codex": (Path(".agents"), Path(".agents")),
    "codearts-agent": (Path(".codeartsdoer"), Path(".codeartsdoer")),
    "codebuddy": (Path(".codebuddy"), Path(".codebuddy")),
    "codemaker": (Path(".codemaker"), Path(".codemaker")),
    "codestudio": (Path(".codestudio"), Path(".codestudio")),
    "command-code": (Path(".commandcode"), Path(".commandcode")),
    "continue": (Path(".continue"), Path(".continue")),
    "copilot": (Path(".agents"), Path(".copilot")),
    "crush": (Path(".crush"), Path(".config/crush")),
    "cortex": (Path(".cortex"), Path(".snowflake/cortex")),
    "cursor": (Path(".cursor"), Path(".cursor")),
    "deepagents": (Path(".agents"), Path(".deepagents/agent")),
    "dexto": (Path(".agents"), Path(".agents")),
    "devin": (Path(".devin"), Path(".config/devin")),
    "droid": (Path(".agents"), Path(".factory")),
    "firebender": (Path(".agents"), Path(".firebender")),
    "forgecode": (Path(".forge"), Path(".forge")),
    "fx": (Path(".agents"), Path(".agents")),
    "gemini-cli": (Path(".agents"), Path(".gemini")),
    "github-copilot": (Path(".agents"), Path(".copilot")),
    "goose": (Path(".goose"), Path(".config/goose")),
    "grok": (Path(".grok"), Path(".grok")),
    "hermes-agent": (Path(".hermes"), Path(".hermes")),
    "iflow-cli": (Path(".iflow"), Path(".iflow")),
    "inference-sh": (Path(".inferencesh"), Path(".inferencesh")),
    "jazz": (Path(".jazz"), Path(".jazz")),
    "junie": (Path(".junie"), Path(".junie")),
    "kilo": (Path(".agents"), Path(".kilo")),
    "kimi-code-cli": (Path(".agents"), Path(".agents")),
    "kimchi": (Path(".kimchi"), Path(".config/kimchi/harness")),
    "kiro-cli": (Path(".kiro"), Path(".kiro")),
    "kode": (Path(".kode"), Path(".kode")),
    "lingma": (Path(".lingma"), Path(".lingma")),
    "loaf": (Path(".agents"), Path(".agents")),
    "mcpjam": (Path(".mcpjam"), Path(".mcpjam")),
    "minimax-code": (Path(".minimax"), Path(".minimax")),
    "mistral-vibe": (Path(".vibe"), Path(".vibe")),
    "moxby": (Path(".moxby"), Path(".moxby")),
    "mux": (Path(".mux"), Path(".mux")),
    "neovate": (Path(".neovate"), Path(".neovate")),
    "opencode": (Path(".opencode"), Path(".config/opencode")),
    "openhands": (Path(".openhands"), Path(".openhands")),
    "ona": (Path(".ona"), Path(".ona")),
    "pi": (Path(".agents"), Path(".agents")),
    "posit-assistant": (Path(".posit/assistant"), Path(".posit/assistant")),
    "pochi": (Path(".pochi"), Path(".pochi")),
    "qoder": (Path(".qoder"), Path(".qoder")),
    "qoder-cn": (Path(".qoder"), Path(".qoder-cn")),
    "qwen-code": (Path(".qwen"), Path(".qwen")),
    "reasonix": (Path(".reasonix"), Path(".reasonix")),
    "replit": (Path(".agents"), Path(".config/agents")),
    "rovodev": (Path(".rovodev"), Path(".rovodev")),
    "roo": (Path(".roo"), Path(".roo")),
    "sarvam-code": (Path(".agents"), Path(".agents")),
    "tabnine-cli": (Path(".tabnine/agent"), Path(".tabnine/agent")),
    "terramind": (Path(".terramind"), Path(".terramind")),
    "tinycloud": (Path(".tinycloud"), Path(".tinycloud")),
    "trae": (Path(".trae"), Path(".trae")),
    "trae-cn": (Path(".trae"), Path(".trae-cn")),
    "universal": (Path(".agents"), Path(".config/agents")),
    "warp": (Path(".agents"), Path(".agents")),
    "windsurf": (Path(".windsurf"), Path(".codeium/windsurf")),
    "zcode": (Path(".zcode"), Path(".zcode")),
    "zencoder": (Path(".zencoder"), Path(".zencoder")),
    "zenflow": (Path(".zencoder"), Path(".zencoder")),
    "zed": (Path(".agents"), Path(".agents")),
}

PATH_PREFIX = re.compile(r"(?<![A-Za-z0-9_./-])(library|references|assets|templates|examples|scripts)/")


def target_base(target: str, scope: str, project_root: Path) -> Path:
    project_folder, global_folder = TARGETS[target]
    if scope == "project":
        return project_root / project_folder
    if global_folder is None:
        raise ValueError(f"{target} supports project scope only")
    return Path.home() / global_folder


def target_bases(target: str, scope: str, project_root: Path) -> tuple[list[Path], list[str]]:
    """Resolve target aliases to unique physical install roots."""
    selected = list(TARGETS) if target == "all" else [target]
    bases: dict[str, Path] = {}
    skipped: list[str] = []
    for name in selected:
        try:
            base = target_base(name, scope, project_root)
        except ValueError:
            skipped.append(name)
            continue
        bases.setdefault(str(base.resolve()), base)
    return list(bases.values()), skipped


def portable_skill_text(text: str, skill_id: str | None = None) -> str:
    """Rewrite repository paths for the five-skill sibling install layout."""
    converted = PATH_PREFIX.sub(r"../../\1/", text)
    if skill_id == "master-of-gui-roblox":
        converted = re.sub(
            r"(?<![A-Za-z0-9_./-])skills/(ui-art-direction|roblox-ui-engineering|motion-feedback|visual-intelligence)/SKILL\.md",
            r"../\1/SKILL.md",
            converted,
        )
    return converted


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
    if target != "all" and target not in TARGETS:
        raise ValueError(f"Unknown target: {target}")
    bases, _skipped = target_bases(target, scope, project_root)
    if not bases:
        raise ValueError(f"No targets support {scope} scope")
    sources = gather_source_files(repo_root)
    destinations = [(source, base / relative) for base in bases for source, relative in sources.items()]
    conflicts = [destination for _source, destination in destinations if destination.exists()]

    if conflicts and not force:
        sample = "\n".join(str(path) for path in conflicts[:12])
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
        if source.name == "SKILL.md":
            raw = source.read_text(encoding="utf-8")
            skill_id = destination.parent.name
            destination.write_text(portable_skill_text(raw, skill_id), encoding="utf-8")
        else:
            shutil.copy2(source, destination)

    return planned


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Install MasterOfGuiRoblox into supported Agent Skills directories."
    )
    parser.add_argument(
        "--target",
        choices=("all", *sorted(TARGETS)),
        default="opencode",
        help="Agent target; all installs to every known native target directory.",
    )
    parser.add_argument("--scope", choices=("project", "global"), default="global")
    parser.add_argument("--project-root", type=Path, default=Path.cwd())
    parser.add_argument("--force", action="store_true", help="Back up conflicting files before replacing them.")
    parser.add_argument("--dry-run", action="store_true", help="List planned output paths without writing files.")
    parser.add_argument("--list-targets", action="store_true", help="List all built-in target IDs and exit.")
    args = parser.parse_args(argv)

    if args.list_targets:
        print(f"{len(TARGETS)} built-in target IDs:")
        for name in sorted(TARGETS):
            project_path, global_path = TARGETS[name]
            print(f"{name:20} project={project_path / 'skills'} global={global_path / 'skills' if global_path else 'unsupported'}")
        return 0

    repo_root = Path(__file__).resolve().parents[1]
    project_root = args.project_root.expanduser().resolve()
    if args.scope == "project" and not project_root.is_dir():
        print(f"ERROR: project root is not a directory: {project_root}", file=sys.stderr)
        return 2

    try:
        bases, skipped = target_bases(args.target, args.scope, project_root)
        paths = install(repo_root, args.target, args.scope, project_root, args.force, args.dry_run)
    except (FileNotFoundError, FileExistsError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    verb = "Would install" if args.dry_run else "Installed"
    print(f"{verb} {len(SKILLS)} skills for {args.target} ({args.scope} scope).")
    print(f"Unique agent skill directories: {len(bases)}")
    for base in bases:
        print(f"  {base / 'skills'}")
    if skipped:
        print("Project-only targets skipped for global scope: " + ", ".join(skipped))
    print(f"Shared resources per target: {', '.join(SUPPORT)}")
    print(f"Files planned: {len(paths)}")
    if not args.dry_run:
        print("Restart the agent and confirm that all five skill IDs are discoverable.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

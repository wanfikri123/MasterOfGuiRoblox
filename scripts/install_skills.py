#!/usr/bin/env python3
"""Install the five MasterOfGuiRoblox roles into Agent Skills host directories."""
from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
import tempfile
import uuid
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
        bases.setdefault(os.path.normcase(os.path.abspath(base)), base)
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


def _is_relative_to(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def _assert_no_symlink_components(path: Path, anchor: Path, *, include_leaf: bool = True) -> None:
    """Reject symlinks in an install path instead of following them."""
    anchor = anchor.absolute()
    path = path.absolute()
    if not _is_relative_to(path, anchor):
        raise ValueError(f"Path escapes its trusted root: {path}")
    relative = path.relative_to(anchor)
    current = anchor
    parts = relative.parts if include_leaf else relative.parts[:-1]
    for part in parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"Symlinked install path component is not allowed: {current}")
        if current.exists() and current != path and not current.is_dir():
            raise NotADirectoryError(f"Install path component is not a directory: {current}")


def gather_source_files(repo_root: Path) -> dict[Path, Path]:
    """Collect regular source files without traversing symlinks or escaping the repository."""
    root = repo_root.resolve(strict=True)
    files: dict[Path, Path] = {}
    for skill_id, relative in SKILLS.items():
        source = root / relative
        if source.is_symlink() or not source.is_file():
            raise FileNotFoundError(f"Required skill file missing or symlinked: {source}")
        if not _is_relative_to(source.resolve(strict=True), root):
            raise ValueError(f"Source escapes repository: {source}")
        files[source] = Path("skills") / skill_id / "SKILL.md"

    for folder in SUPPORT:
        source_dir = root / folder
        if source_dir.is_symlink() or not source_dir.is_dir():
            raise FileNotFoundError(f"Required support directory missing or symlinked: {source_dir}")
        for source in sorted(source_dir.rglob("*")):
            if source.is_symlink():
                raise ValueError(f"Symlinked source is not allowed: {source}")
            if source.is_dir():
                continue
            if not source.is_file():
                raise ValueError(f"Non-regular source is not allowed: {source}")
            resolved = source.resolve(strict=True)
            if not _is_relative_to(resolved, root):
                raise ValueError(f"Source escapes repository: {source}")
            files[source] = Path(folder) / source.relative_to(source_dir)
    return files


def _validate_destination(destination: Path, trusted_root: Path) -> None:
    """Validate existing path components before any write is attempted."""
    destination = destination.absolute()
    trusted_root = trusted_root.resolve()
    _assert_no_symlink_components(destination, trusted_root)
    parent = destination.parent
    if parent.exists() and not parent.is_dir():
        raise NotADirectoryError(f"Destination parent is not a directory: {parent}")
    if destination.exists() and not destination.is_file():
        raise IsADirectoryError(f"Destination exists but is not a regular file: {destination}")
    if destination.is_symlink():
        raise ValueError(f"Destination symlink is not allowed: {destination}")


def _atomic_write(destination: Path, data: bytes, mode: int = 0o644) -> None:
    """Write bytes to a sibling temp file and atomically replace the destination."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(prefix=f".{destination.name}.tmp-", dir=destination.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.chmod(temporary, mode)
        except OSError:
            pass
        os.replace(temporary, destination)
    finally:
        try:
            temporary.unlink(missing_ok=True)
        except OSError:
            pass


def _make_backup(destination: Path, timestamp: str) -> Path:
    """Create a unique timestamped backup without overwriting an earlier copy."""
    backup = destination.with_name(
        destination.name + ".backup-" + timestamp + "-" + uuid.uuid4().hex[:12]
    )
    # UUID collision is extraordinarily unlikely; exclusive creation makes it impossible
    # to silently overwrite a previous backup if it does occur.
    try:
        with destination.open("rb") as source, backup.open("xb") as target:
            shutil.copyfileobj(source, target)
            target.flush()
            os.fsync(target.fileno())
        shutil.copystat(destination, backup, follow_symlinks=False)
        return backup
    except Exception:
        backup.unlink(missing_ok=True)
        raise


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

    repo_root = repo_root.resolve(strict=True)
    project_root = project_root.resolve(strict=True)
    bases, _skipped = target_bases(target, scope, project_root)
    if not bases:
        raise ValueError(f"No targets support {scope} scope")

    sources = gather_source_files(repo_root)
    destinations = [(source, base / relative) for base in bases for source, relative in sources.items()]
    trusted_roots: dict[Path, Path] = {}
    for base in bases:
        anchor = project_root if scope == "project" else Path.home().resolve()
        trusted_roots[base] = anchor
        _assert_no_symlink_components(base, anchor)
        if base.exists() and not base.is_dir():
            raise NotADirectoryError(f"Install root is not a directory: {base}")

    # Complete preflight: validate every source and destination before creating anything.
    conflicts: list[Path] = []
    for source, destination in destinations:
        if source.is_symlink() or not source.is_file():
            raise ValueError(f"Source changed or is not a regular file: {source}")
        if not _is_relative_to(source.resolve(strict=True), repo_root):
            raise ValueError(f"Source escapes repository: {source}")
        base = next(base for base in bases if _is_relative_to(destination.absolute(), base.absolute()))
        _validate_destination(destination, trusted_roots[base])
        if destination.exists():
            conflicts.append(destination)

    if conflicts and not force:
        sample = "\n".join(str(path) for path in conflicts[:12])
        raise FileExistsError(
            "Installation would overwrite existing files. Re-run with --force to create unique backups:\n"
            + sample
        )

    planned = [destination for _source, destination in destinations]
    if dry_run:
        return planned

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    # Journal entries are added before replacing a destination so any later failure
    # can restore the prior state. Newly created files are removed during rollback.
    journal: list[tuple[Path, Path | None]] = []
    try:
        for source, destination in destinations:
            base = next(base for base in bases if _is_relative_to(destination.absolute(), base.absolute()))
            _validate_destination(destination, trusted_roots[base])
            destination.parent.mkdir(parents=True, exist_ok=True)
            _validate_destination(destination, trusted_roots[base])

            backup: Path | None = None
            if destination.exists():
                if not force:
                    raise FileExistsError(f"Destination appeared after preflight: {destination}")
                backup = _make_backup(destination, timestamp)
            journal.append((destination, backup))

            if source.name == "SKILL.md":
                raw = source.read_text(encoding="utf-8")
                payload = portable_skill_text(raw, destination.parent.name).encode("utf-8")
            else:
                payload = source.read_bytes()
            mode = source.stat().st_mode & 0o777
            _atomic_write(destination, payload, mode or 0o644)
            _validate_destination(destination, trusted_roots[base])
    except Exception as install_error:
        rollback_errors: list[str] = []
        for destination, backup in reversed(journal):
            try:
                if backup is None:
                    destination.unlink(missing_ok=True)
                else:
                    if not backup.is_file() or backup.is_symlink():
                        raise RuntimeError(f"Backup missing or unsafe: {backup}")
                    _atomic_write(destination, backup.read_bytes(), backup.stat().st_mode & 0o777)
            except Exception as rollback_error:
                rollback_errors.append(f"{destination}: {rollback_error}")
        if rollback_errors:
            raise RuntimeError(
                f"Installation failed ({install_error}); rollback was incomplete: "
                + "; ".join(rollback_errors)
            ) from install_error
        raise RuntimeError(f"Installation failed; all modified files were rolled back: {install_error}") from install_error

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
    except (FileNotFoundError, FileExistsError, NotADirectoryError, ValueError, RuntimeError) as exc:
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

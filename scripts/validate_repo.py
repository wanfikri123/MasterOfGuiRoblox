#!/usr/bin/env python3
"""Repository contract validator for MasterOfGuiRoblox V3.9.0."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SKILLS = {
    "SKILL.md": "master-of-gui-roblox",
    "skills/ui-art-direction/SKILL.md": "ui-art-direction",
    "skills/roblox-ui-engineering/SKILL.md": "roblox-ui-engineering",
    "skills/motion-feedback/SKILL.md": "motion-feedback",
    "skills/visual-intelligence/SKILL.md": "visual-intelligence",
}
MAX_ROOT_LINES = 349
MAX_SPECIALIST_LINES = 249
ALLOWED_ASSET_STATUSES = {
    "source-reviewed-verify-download",
    "source-reviewed",
    "verify-per-icon-source-revision",
    "verify-per-source-revision",
    "verify-per-family",
    "verify-per-asset",
    "verify-per-item",
}


def add_error(errors: list[str], message: str) -> None:
    errors.append(message)


def parse_frontmatter(path: Path, errors: list[str]) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT).as_posix()
    if not text.startswith("---\n"):
        add_error(errors, f"Missing YAML frontmatter: {rel}")
        return {}
    close = text.find("\n---\n", 4)
    if close < 0:
        add_error(errors, f"Unclosed YAML frontmatter: {rel}")
        return {}
    metadata: dict[str, str] = {}
    for line in text[4:close].splitlines():
        match = re.match(r"^([A-Za-z][A-Za-z0-9_/-]*):\s*(.*?)\s*$", line)
        if match:
            value = match.group(2).strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
                value = value[1:-1]
            metadata[match.group(1)] = value
    for field in ("name", "description"):
        if not metadata.get(field):
            add_error(errors, f"Missing frontmatter field {field}: {rel}")
    name = metadata.get("name", "")
    if name and (len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)):
        add_error(errors, f"Invalid skill name format: {rel} ({name})")
    description = metadata.get("description", "")
    if len(description) > 1024:
        add_error(errors, f"Skill description exceeds 1024 characters: {rel}")
    if re.search(r"</?[A-Za-z][^>]*>", text):
        add_error(errors, f"XML/HTML tags are not allowed in portable SKILL.md: {rel}")
    return metadata


def validate_skill_set(root: Path, errors: list[str]) -> None:
    actual = {
        path.relative_to(root).as_posix()
        for path in root.rglob("SKILL.md")
        if ".git" not in path.parts
    }
    expected = set(EXPECTED_SKILLS)
    if actual != expected:
        add_error(errors, f"Skill set must be exactly {sorted(expected)}; found {sorted(actual)}")

    names: list[str] = []
    for rel, expected_name in EXPECTED_SKILLS.items():
        path = root / rel
        if not path.is_file():
            add_error(errors, f"Missing skill: {rel}")
            continue
        metadata = parse_frontmatter(path, errors)
        if metadata.get("name") != expected_name:
            add_error(errors, f"Wrong skill name in {rel}: expected {expected_name}, found {metadata.get('name')}")
        if metadata.get("name"):
            names.append(metadata["name"])
        if rel != "SKILL.md" and not re.search(r"(?m)^  internal:\s*true\s*$", path.read_text(encoding="utf-8")):
            add_error(errors, f"Specialist playbook must be marked internal for universal skill packaging: {rel}")
        lines = path.read_text(encoding="utf-8").splitlines()
        limit = MAX_ROOT_LINES if rel == "SKILL.md" else MAX_SPECIALIST_LINES
        if len(lines) > limit:
            add_error(errors, f"Skill exceeds {limit} line budget: {rel} ({len(lines)} lines)")
        if len(names) != len(set(names)):
            add_error(errors, "Skill names must be unique")

    root_text = (root / "SKILL.md").read_text(encoding="utf-8")
    for marker in ("## Step 0", "## Deterministic intent router", "## Definition of Done"):
        if marker not in root_text:
            add_error(errors, f"Root skill missing required contract section: {marker}")
    for marker in ("[VERIFIED: RUNTIME]", "[VERIFIED: STATIC]", "[UNVERIFIED: NO STUDIO BRIDGE]"):
        if marker not in root_text:
            add_error(errors, f"Root skill missing evidence mode: {marker}")
    if "Do not activate for unrelated" not in root_text:
        add_error(errors, "Root skill must include negative trigger guidance")

    visual_path = root / "skills/visual-intelligence/SKILL.md"
    if visual_path.is_file():
        visual = visual_path.read_text(encoding="utf-8")
        for marker in (
            "context: fork",
            "UX / Cognitive Load",
            "Roblox Layout / Safe Area",
            "2D Motion / Tactile",
            "Luau Architecture / Performance",
            "Anti-Slop / Regression",
            "at most three repair iterations",
        ):
            if marker not in visual:
                add_error(errors, f"Visual Intelligence missing judge contract: {marker}")


def validate_quality_rubric(root: Path, errors: list[str]) -> None:
    path = root / "library/PRODUCTION-QUALITY-GATES.md"
    if not path.is_file():
        add_error(errors, "Missing canonical Production Quality Gates")
        return
    content = path.read_text(encoding="utf-8")
    for marker in ("## Hard gates", "## Five-persona review requirement", "## Canonical score /100", "## Defects and verdict"):
        if marker not in content:
            add_error(errors, f"Quality gate document missing section: {marker}")
    section = content.split("## Canonical score /100", 1)[-1].split("## Defects and verdict", 1)[0]
    rows = re.findall(r"^\|\s*([^|]+?)\s*\|\s*(\d+)\s*\|\s*$", section, re.M)
    categories = [(name.strip(), int(points)) for name, points in rows if name.strip() != "**Total**"]
    total = sum(points for _, points in categories)
    if not categories or total != 100:
        add_error(errors, f"Canonical quality rubric must total 100; found {total}")
    if len({name for name, _ in categories}) != len(categories):
        add_error(errors, "Canonical quality rubric contains duplicate categories")


def validate_asset_database(root: Path, errors: list[str]) -> None:
    path = root / "assets/ASSET-DATABASE.json"
    if not path.is_file():
        add_error(errors, "Missing assets/ASSET-DATABASE.json")
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        add_error(errors, f"Invalid asset database JSON: {exc}")
        return
    if data.get("schemaVersion") != 1:
        add_error(errors, "Asset database schemaVersion must be 1")
    records = data.get("records")
    if not isinstance(records, list) or not records:
        add_error(errors, "Asset database records must be a non-empty list")
        return
    required = (
        "id", "name", "category", "creator", "sourceUrl", "styleTags",
        "format", "useCases", "platform", "licence", "licenceEvidenceUrl",
        "attribution", "licenceStatus", "robloxPermission", "allowedUse",
        "fallback", "lastChecked",
    )
    ids: set[str] = set()
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            add_error(errors, f"Asset record {index} is not an object")
            continue
        for field in required:
            if field not in record or record[field] in ("", None, []):
                add_error(errors, f"Asset record {index} missing {field}")
        record_id = record.get("id")
        if isinstance(record_id, str):
            if record_id in ids:
                add_error(errors, f"Duplicate asset record id: {record_id}")
            ids.add(record_id)
        for field in ("sourceUrl", "licenceEvidenceUrl"):
            value = record.get(field)
            if isinstance(value, str) and not value.startswith("https://"):
                add_error(errors, f"Asset record {record_id} {field} must use HTTPS")
        if record.get("licenceStatus") not in ALLOWED_ASSET_STATUSES:
            add_error(errors, f"Unknown licenceStatus for asset {record_id}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(record.get("lastChecked", ""))):
            add_error(errors, f"Invalid lastChecked date for asset {record_id}")


def validate_pattern_database(root: Path, errors: list[str]) -> None:
    path = root / "assets/QUALITY-PATTERN-DATABASE.json"
    if not path.is_file():
        add_error(errors, "Missing machine-readable quality pattern database")
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        add_error(errors, f"Invalid quality pattern database: {exc}")
        return
    patterns = data.get("patterns")
    if data.get("schemaVersion") != 1 or not isinstance(patterns, list):
        add_error(errors, "Quality pattern database schema or patterns are invalid")
        return
    ids: set[str] = set()
    domains: set[str] = set()
    for index, pattern in enumerate(patterns):
        if not isinstance(pattern, dict):
            add_error(errors, f"Pattern {index} must be an object")
            continue
        for field in ("id", "domain", "bad", "good", "test"):
            if not isinstance(pattern.get(field), str) or not pattern[field].strip():
                add_error(errors, f"Pattern {index} missing {field}")
        if pattern.get("id") in ids:
            add_error(errors, f"Duplicate pattern id: {pattern.get('id')}")
        ids.add(pattern.get("id", ""))
        domains.add(pattern.get("domain", ""))
    for required in ("gui", "ux", "motion", "engineering", "qa"):
        if required not in domains:
            add_error(errors, f"Pattern database missing domain: {required}")
    if len(patterns) < 30:
        add_error(errors, "Quality pattern database should contain at least 30 evidence-backed patterns")


def validate_design_knowledge_base(root: Path, errors: list[str]) -> None:
    path = root / "assets/DESIGN-KNOWLEDGE-BASE.json"
    if not path.is_file():
        add_error(errors, "Missing searchable design knowledge base")
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        add_error(errors, f"Invalid design knowledge base JSON: {exc}")
        return
    records = data.get("records")
    if data.get("schemaVersion") != 1 or not isinstance(records, list):
        add_error(errors, "Design knowledge base schema/records invalid")
        return
    if data.get("recordCount") != len(records) or len(records) < 48:
        add_error(errors, f"Design knowledge base must declare and contain at least 48 records; found {len(records)}")
    required_domains = {"visual", "ux", "layout", "motion", "engineering", "accessibility", "asset", "qa"}
    ids, domains = set(), set()
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            add_error(errors, f"Design record {index} must be an object")
            continue
        for field in ("id", "domain", "context", "decision", "avoid", "test", "tags"):
            if not record.get(field):
                add_error(errors, f"Design record {index} missing {field}")
        rid = record.get("id")
        if rid in ids:
            add_error(errors, f"Duplicate design record ID: {rid}")
        ids.add(rid)
        domains.add(record.get("domain"))
        if not isinstance(record.get("tags"), list) or not all(isinstance(tag, str) for tag in record.get("tags", [])):
            add_error(errors, f"Design record {rid} tags must be strings")
    missing = required_domains - domains
    if missing:
        add_error(errors, f"Design knowledge base missing domains: {sorted(missing)}")


def validate_studio_catalog(root: Path, errors: list[str]) -> None:
    path = root / "references/STUDIO-TOOL-CATALOG.md"
    if not path.is_file():
        add_error(errors, "Missing Roblox Studio tool catalog")
        return
    content = path.read_text(encoding="utf-8")
    for marker in ("Explorer", "Properties", "Toolbox", "Asset Manager", "Output", "Command Bar", "Script Analysis", "Developer Console", "MicroProfiler", "Device Emulator", "Server & Clients", "VirtualInput", "Multi-instance safety"):
        if marker not in content:
            add_error(errors, f"Studio tool catalog missing: {marker}")


def validate_roblox_tool_registry(root: Path, errors: list[str]) -> None:
    registry_path = root / "references/roblox-studio-tool-registry.json"
    catalog_path = root / "references/ROBLOX-STUDIO-MCP-TOOL-CATALOG.md"
    if not registry_path.is_file():
        add_error(errors, "Missing machine-readable Roblox Studio MCP tool registry")
        return
    if not catalog_path.is_file():
        add_error(errors, "Missing human-readable Roblox Studio MCP tool catalog")
        return
    try:
        data = json.loads(registry_path.read_text(encoding="utf-8"))
    except Exception as exc:
        add_error(errors, f"Invalid Roblox Studio tool registry JSON: {exc}")
        return
    tools = data.get("tools")
    if data.get("schemaVersion") != 1 or not isinstance(tools, list):
        add_error(errors, "Roblox Studio tool registry schema or tools array is invalid")
        return
    names: list[str] = []
    for index, tool in enumerate(tools):
        if not isinstance(tool, dict):
            add_error(errors, f"Roblox Studio tool record {index} must be an object")
            continue
        name = tool.get("name")
        domain = tool.get("domain")
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", name):
            add_error(errors, f"Roblox Studio tool record {index} has an invalid exact name")
            continue
        if not isinstance(domain, str) or not domain:
            add_error(errors, f"Roblox Studio tool record {index} has no domain: {name}")
        names.append(name)
    if len(names) != len(set(names)):
        add_error(errors, "Roblox Studio tool registry contains duplicate names")
    if data.get("toolCount") != len(names) or len(names) != 292:
        add_error(errors, f"Roblox Studio tool registry must contain 292 unique names; found {len(names)}")

    catalog = catalog_path.read_text(encoding="utf-8")
    missing = [name for name in names if f"**{name}**" not in catalog]
    if missing:
        add_error(errors, f"Human-readable tool catalog is missing names: {', '.join(missing[:12])}")

    root_skill = root / "SKILL.md"
    if root_skill.is_file():
        skill_text = root_skill.read_text(encoding="utf-8")
        for marker in ("ROBLOX-STUDIO-MCP-TOOL-CATALOG.md", "roblox-studio-tool-registry.json", "Roblox Studio tool execution contract"):
            if marker not in skill_text:
                add_error(errors, f"Root skill does not route agents to tool registry: {marker}")


def validate_review_template(root: Path, errors: list[str]) -> None:
    path = root / "templates/SCREEN-REVIEW.md"
    if not path.is_file():
        add_error(errors, "Missing templates/SCREEN-REVIEW.md")
        return
    content = path.read_text(encoding="utf-8")
    for marker in ("## Overall verdict", "## Five-Persona Gate Table", "## [Defects & Severity]", "### P0/P1 blockers", "## Remediation instructions", "## Canonical score"):
        if marker not in content:
            add_error(errors, f"Screen review template missing exact section: {marker}")


def validate_tween_example(root: Path, errors: list[str]) -> None:
    path = root / "examples/luau/TweenDirector.luau"
    if not path.is_file():
        add_error(errors, "Missing TweenDirector Luau example")
        return
    source = path.read_text(encoding="utf-8")
    for marker in ("--!strict", "self._active[instance]", "instance.Destroying", "Enum.PlaybackState.Completed", "function TweenDirector.Cancel", "function TweenDirector.Destroy", "record.completedConnection", "record.destroyingConnection"):
        if marker not in source:
            add_error(errors, f"TweenDirector missing lifecycle marker: {marker}")


def validate_linter_example(root: Path, errors: list[str], warnings: list[str]) -> None:
    # When executed as "python scripts/validate_repo.py", sys.path[0] is scripts/.
    # Add the repository root so the sibling scripts namespace resolves consistently.
    root_string = str(root.resolve())
    if root_string not in sys.path:
        sys.path.insert(0, root_string)
    try:
        from scripts.lint_roblox_ui import lint_source
    except Exception as exc:
        add_error(errors, f"Cannot import UI linter: {exc}")
        return
    path = root / "examples/luau/TweenDirector.luau"
    if not path.is_file():
        return
    findings = lint_source(path.read_text(encoding="utf-8"), "examples/luau/TweenDirector.luau")
    for finding in findings:
        if finding.severity in ("P0", "P1"):
            add_error(errors, f"UI linter blocking finding in bundled example: {finding.render()}")
        else:
            warnings.append(f"UI linter review warning: {finding.render()}")


def validate_one_hop_skill_references(root: Path, errors: list[str]) -> None:
    """Validate resource links from each installed skill directory."""
    for rel in EXPECTED_SKILLS:
        skill_path = root / rel
        if not skill_path.is_file():
            continue
        content = skill_path.read_text(encoding="utf-8")
        skill_dir = skill_path.parent
        for match in re.finditer(r"(?<![A-Za-z0-9_./-])((?:\.\./){0,2}(?:library|references|assets|templates|examples|scripts)/[A-Za-z0-9_./-]+)", content):
            raw = match.group(1).rstrip(".,;:")
            candidate = (skill_dir / raw).resolve()
            try:
                candidate.relative_to(root.resolve())
            except ValueError:
                errors.append(f"Skill reference escapes repository: {rel} -> {raw}")
                continue
            if not candidate.exists():
                errors.append(f"Broken one-hop skill reference: {rel} -> {raw}")


def validate_markdown_links(root: Path, errors: list[str]) -> None:
    pattern = re.compile(r"\]\(([^)]+)\)")
    base = root.resolve()
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        content = path.read_text(encoding="utf-8")
        for raw in pattern.findall(content):
            destination = raw.strip().strip("<>")
            if destination.startswith(("https://", "http://", "mailto:", "data:", "#")):
                continue
            local = destination.split("#", 1)[0].split("?", 1)[0]
            if not local:
                continue
            target = (path.parent / local).resolve()
            try:
                target.relative_to(base)
            except ValueError:
                add_error(errors, f"Markdown link escapes repository: {path.relative_to(root)} -> {destination}")
                continue
            if not target.exists():
                add_error(errors, f"Broken local Markdown link: {path.relative_to(root)} -> {destination}")


def validate_json_files(root: Path, errors: list[str]) -> None:
    for path in sorted(root.rglob("*.json")):
        if ".git" in path.parts:
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            add_error(errors, f"Invalid JSON {path.relative_to(root)}: {exc}")


def validate_universal_installer(root: Path, errors: list[str]) -> None:
    path = root / "scripts/install_skills.py"
    if not path.is_file():
        add_error(errors, "Missing scripts/install_skills.py")
        return
    content = path.read_text(encoding="utf-8")
    for marker in ("def target_bases", '"all"', '"--list-targets"', "timestamped backup"):
        if marker not in content:
            add_error(errors, f"Universal installer missing contract marker: {marker}")
    try:
        root_string = str(root.resolve())
        if root_string not in sys.path:
            sys.path.insert(0, root_string)
        from scripts.install_skills import TARGETS
        if len(TARGETS) < 60:
            add_error(errors, f"Built-in installer must cover at least 60 target IDs; found {len(TARGETS)}")
        for required in ("claude-code", "codex", "cursor", "windsurf", "opencode", "gemini-cli", "github-copilot", "cline", "roo", "kiro-cli"):
            if required not in TARGETS:
                add_error(errors, f"Built-in installer missing target ID: {required}")
    except Exception as exc:
        add_error(errors, f"Cannot inspect installer target registry: {exc}")

    readme = root / "README.md"
    if readme.is_file():
        readme_text = readme.read_text(encoding="utf-8")
        for marker in (
            "npx skills add wanfikri123/MasterOfGuiRoblox --all",
            "--target all",
            "Vercel Skills supported-agent registry",
        ):
            if marker not in readme_text:
                add_error(errors, f"README missing universal install instruction: {marker}")



def validate_installer_security(root: Path, errors: list[str]) -> None:
    path = root / "references/INSTALLER-SECURITY.md"
    if not path.is_file():
        add_error(errors, "Missing references/INSTALLER-SECURITY.md")
        return
    content = path.read_text(encoding="utf-8")
    for marker in (
        "## Threat model",
        "## Enforced controls",
        "Source containment",
        "Destination containment",
        "Unique backups",
        "Atomic file replacement",
        "Exception rollback",
        "## Adversarial test coverage",
        "## Explicit limitations",
        "Power loss / process termination",
        "Same-user TOCTOU",
    ):
        if marker not in content:
            add_error(errors, f"Installer security model missing: {marker}")
    installer = root / "scripts/install_skills.py"
    if installer.is_file():
        source = installer.read_text(encoding="utf-8")
        for marker in ("def _assert_no_symlink_components", "def _atomic_write", "def _make_backup", "journal: list", "all modified files were rolled back"):
            if marker not in source:
                add_error(errors, f"Installer security implementation missing: {marker}")

def validate_skill_package_contract(root: Path, errors: list[str]) -> None:
    root_string = str(root.resolve())
    if root_string not in sys.path:
        sys.path.insert(0, root_string)
    try:
        from scripts.validate_skill_package import validate_package
    except Exception as exc:
        add_error(errors, f"Cannot import installed skill package validator: {exc}")
        return
    for error in validate_package(root):
        add_error(errors, f"Skill package contract: {error}")


def validate_release_metadata(root: Path, errors: list[str]) -> None:
    version_file = root / "VERSION"
    if not version_file.is_file():
        add_error(errors, "Missing VERSION file")
        return
    version_value = version_file.read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version_value):
        add_error(errors, f"Invalid semantic version in VERSION: {version_value}")
        return

    version_label = "V" + version_value
    tag = "v" + version_value
    notes = root / f"releases/{tag}.md"
    if not notes.is_file():
        add_error(errors, f"Missing {notes.relative_to(root)}")
    else:
        content = notes.read_text(encoding="utf-8")
        markers = [version_label, "292 exact tool identifiers", "Roblox Studio MCP tool catalog", "built-in Python installer"]
        if version_value == "3.9.0":
            markers.extend(("Professional Roblox UI", "Design Knowledge Base", "2D motion", "full-package ZIP", "SHA-256"))
        if version_value == "3.5.0":
            markers.extend(("Safe UI Change Protocol", "complete skill loading", "anti-slop", "Vercel Skills CLI"))
        for marker in markers:
            if marker.lower() not in content.lower():
                add_error(errors, f"{tag} release notes missing: {marker}")

    workflow = root / f".github/workflows/publish-{tag}.yml"
    if not workflow.is_file():
        add_error(errors, f"Missing {workflow.relative_to(root)}")
    else:
        content = workflow.read_text(encoding="utf-8")
        for marker in (tag, "contents: write", "persist-credentials: false"):
            if marker not in content:
                add_error(errors, f"{tag} publish workflow missing: {marker}")


def validate_repository(root: Path = ROOT) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    validate_skill_set(root, errors)
    validate_skill_package_contract(root, errors)
    validate_quality_rubric(root, errors)
    validate_asset_database(root, errors)
    validate_pattern_database(root, errors)
    validate_design_knowledge_base(root, errors)
    validate_studio_catalog(root, errors)
    validate_roblox_tool_registry(root, errors)
    validate_review_template(root, errors)
    validate_tween_example(root, errors)
    validate_linter_example(root, errors, warnings)
    validate_universal_installer(root, errors)
    validate_installer_security(root, errors)
    validate_one_hop_skill_references(root, errors)
    validate_markdown_links(root, errors)
    validate_json_files(root, errors)
    validate_release_metadata(root, errors)
    return errors, warnings


if __name__ == "__main__":
    errors, warnings = validate_repository()
    for warning in warnings:
        print(f"WARNING: {warning}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        sys.exit(1)
    print(f"OK: V{(ROOT / 'VERSION').read_text(encoding='utf-8').strip()} five-role architecture, universal multi-agent installer, professional design knowledge base, 100-point rubric, Studio catalog, asset/pattern databases, TweenDirector lifecycle, UI linter, Markdown links, JSON and release metadata passed.")

from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MAX_SKILL_WORDS = 1800
EXPECTED_SKILLS = {
    "SKILL.md": "master-of-gui-roblox",
    "skills/ui-art-direction/SKILL.md": "ui-art-direction",
    "skills/roblox-ui-engineering/SKILL.md": "roblox-ui-engineering",
    "skills/motion-feedback/SKILL.md": "motion-feedback",
    "skills/visual-intelligence/SKILL.md": "visual-intelligence",
}
REQUIRED_SECTIONS = {
    "SKILL.md": [
        "## Five-skill routing",
        "## Preserve-first / anti-regression contract",
        "## Backup and recovery",
    ],
    "skills/ui-art-direction/SKILL.md": [
        "## 1. Discover the game before designing",
        "## 4. Design system",
        "## 8. Design handoff",
    ],
    "skills/roblox-ui-engineering/SKILL.md": [
        "## 3. Layout and rendering",
        "## 4. Luau architecture and contracts",
        "## 7. Testing and acceptance",
    ],
    "skills/motion-feedback/SKILL.md": [
        "## 2. Motion language",
        "## 4. Tween engineering",
        "## 7. Test and report",
    ],
    "skills/visual-intelligence/SKILL.md": [
        "## 2. Baseline and evidence",
        "## 4. No-regression review",
        "## 6. Defects, severity and scoring",
    ],
}
REQUIRED_QUALITY_SECTIONS = [
    "## Baseline and scope",
    "## Hard gates",
    "## Anti-template and anti-slop review",
    "## Canonical score /100",
    "## Defects and verdict",
]
ALLOWED_ASSET_STATUSES = {
    "source-reviewed",
    "source-reviewed-verify-download",
    "verify-per-family",
    "verify-per-asset",
}


def mask_luau_comments_and_strings(source: str) -> str:
    """Blank comments and strings while preserving line breaks for static scans."""
    out = list(source)
    length = len(source)
    i = 0

    def blank(start: int, end: int) -> None:
        for index in range(start, end):
            if out[index] != "\n":
                out[index] = " "

    while i < length:
        if source.startswith("--", i):
            block = re.match(r"--\[(=*)\[", source[i:])
            if block:
                opener = block.group(0)
                closer = "]" + block.group(1) + "]"
                close_at = source.find(closer, i + len(opener))
                end = length if close_at < 0 else close_at + len(closer)
            else:
                newline = source.find("\n", i)
                end = length if newline < 0 else newline
            blank(i, end)
            i = end
            continue

        if source[i] in ("'", '"', "`"):
            quote = source[i]
            start = i
            i += 1
            while i < length:
                if source[i] == "\\":
                    i += 2
                    continue
                if source[i] == quote:
                    i += 1
                    break
                i += 1
            blank(start, min(i, length))
            continue

        long_string = re.match(r"\[(=*)\[", source[i:])
        if long_string:
            opener = long_string.group(0)
            closer = "]" + long_string.group(1) + "]"
            close_at = source.find(closer, i + len(opener))
            end = length if close_at < 0 else close_at + len(closer)
            blank(i, end)
            i = end
            continue

        i += 1

    return "".join(out)


def scan_luau_source(source: str) -> tuple[list[str], list[str]]:
    """Return blocking findings and manual-review warnings. Not a Luau compiler."""
    code = mask_luau_comments_and_strings(source)
    errors: list[str] = []
    warnings: list[str] = []

    blocked = [
        (r"\bloadstring\s*\(", "dynamic code execution (loadstring)"),
    ]
    review = [
        (r"\brequire\s*\(\s*\d+\s*\)", "numeric asset/module require"),
        (
            r"\bHttpService\s*[:.]\s*(?:GetAsync|PostAsync|RequestAsync)\s*\(",
            "outbound HTTP request",
        ),
        (r"\bInsertService\s*:\s*LoadAsset\s*\(", "runtime asset loading"),
        (r"\b(?:getfenv|setfenv)\s*\(", "environment introspection"),
    ]

    for pattern, label in blocked:
        if re.search(pattern, code):
            errors.append(label)
    for pattern, label in review:
        if re.search(pattern, code):
            warnings.append(label)
    return errors, warnings


def read_skill_metadata(path: Path, root: Path, errors: list[str]) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(root).as_posix()
    if not text.startswith("---\n"):
        errors.append(f"Missing YAML frontmatter: {rel}")
        return {}

    close = text.find("\n---\n", 4)
    if close < 0:
        errors.append(f"Unclosed YAML frontmatter: {rel}")
        return {}

    metadata: dict[str, str] = {}
    for line in text[4:close].splitlines():
        match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*?)\s*$", line)
        if match:
            metadata[match.group(1)] = match.group(2).strip().strip('"')

    for field in ("name", "description"):
        if not metadata.get(field):
            errors.append(f"Missing frontmatter field '{field}': {rel}")

    if len(text.split()) > MAX_SKILL_WORDS:
        errors.append(f"Skill exceeds {MAX_SKILL_WORDS} words: {rel}")
    if len(metadata.get("description", "")) > 240:
        errors.append(f"Skill description exceeds 240 characters: {rel}")
    return metadata


def validate_skill_set(root: Path, errors: list[str]) -> None:
    actual = {
        p.relative_to(root).as_posix()
        for p in root.rglob("SKILL.md")
        if ".git" not in p.parts
    }
    expected = set(EXPECTED_SKILLS)
    if actual != expected:
        errors.append(
            f"Skill set must be exactly {sorted(expected)}; found {sorted(actual)}"
        )

    names: list[str] = []
    for rel, expected_name in EXPECTED_SKILLS.items():
        path = root / rel
        if not path.is_file():
            continue
        metadata = read_skill_metadata(path, root, errors)
        if metadata.get("name") != expected_name:
            errors.append(
                f"Wrong skill name in {rel}: expected {expected_name!r}, "
                f"found {metadata.get('name')!r}"
            )
        if metadata.get("name"):
            names.append(metadata["name"])
        content = path.read_text(encoding="utf-8")
        for heading in REQUIRED_SECTIONS[rel]:
            if heading not in content:
                errors.append(f"Missing required section in {rel}: {heading}")

    if len(names) != len(set(names)):
        errors.append("Skill frontmatter names must be unique")


def validate_quality_rubric(root: Path, errors: list[str]) -> None:
    path = root / "library" / "PRODUCTION-QUALITY-GATES.md"
    if not path.is_file():
        errors.append("Missing canonical Production Quality Gates")
        return
    content = path.read_text(encoding="utf-8")
    for heading in REQUIRED_QUALITY_SECTIONS:
        if heading not in content:
            errors.append(f"Missing quality gate section: {heading}")

    if "## Canonical score /100" not in content:
        errors.append("Missing canonical 100-point score")
        return
    score_section = content.split("## Canonical score /100", 1)[1].split(
        "## Defects and verdict", 1
    )[0]
    rows = re.findall(r"^\|\s*([^|]+?)\s*\|\s*(\d+)\s*\|\s*$", score_section, re.M)
    categories = [
        (name.strip(), int(points))
        for name, points in rows
        if name.strip() != "**Total**"
    ]
    total = sum(points for _, points in categories)
    if not categories or total != 100:
        errors.append(f"Quality rubric must total 100 points; found {total}")
    if len({name for name, _ in categories}) != len(categories):
        errors.append("Quality rubric contains duplicate categories")


def validate_design_system(root: Path, errors: list[str]) -> None:
    path = root / "templates" / "DESIGN-SYSTEM.json"
    if not path.is_file():
        errors.append("Missing templates/DESIGN-SYSTEM.json")
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Invalid design-system JSON: {exc}")
        return

    if data.get("schemaVersion") != 2:
        errors.append("Design-system schemaVersion must be 2")
    tokens = data.get("tokens")
    if not isinstance(tokens, dict):
        errors.append("Design-system tokens must be an object")
        return

    colours = tokens.get("colour", {})
    if not isinstance(colours, dict) or not colours:
        errors.append("Design-system colour tokens must be a non-empty object")
    else:
        for name, value in colours.items():
            if not isinstance(value, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", value):
                errors.append(f"Invalid design-system colour token: {name}")

    for token_group in ("spacing", "radius", "stroke", "elevation"):
        group = tokens.get(token_group)
        if not isinstance(group, dict) or not group:
            errors.append(f"Design-system {token_group} tokens must be a non-empty object")
            continue
        for name, value in group.items():
            if not isinstance(value, (int, float)) or value < 0:
                errors.append(f"Invalid {token_group} token: {name}")

    typography = tokens.get("typography", {})
    sizes = typography.get("sizes", {}) if isinstance(typography, dict) else {}
    if not isinstance(sizes, dict) or not sizes:
        errors.append("Design-system typography sizes must be defined")
    elif any(not isinstance(v, (int, float)) or v <= 0 for v in sizes.values()):
        errors.append("Design-system typography sizes must be positive numbers")

    if not isinstance(data.get("components"), list):
        errors.append("Design-system components must be a list")


def validate_asset_registry(root: Path, errors: list[str]) -> None:
    path = root / "assets" / "ASSET-REGISTRY.json"
    if not path.is_file():
        errors.append("Missing assets/ASSET-REGISTRY.json")
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Invalid asset registry JSON: {exc}")
        return

    if data.get("schemaVersion") != 2:
        errors.append("Asset registry schemaVersion must be 2")
    entries = data.get("entries")
    if not isinstance(entries, list):
        errors.append("Asset registry entries must be a list")
        return

    seen: set[str] = set()
    required = (
        "id", "name", "creator", "url", "licence", "licenceEvidenceUrl",
        "attribution", "allowedUse", "status", "lastChecked",
    )
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            errors.append(f"Asset registry entry {index} must be an object")
            continue
        for field in required:
            if not isinstance(entry.get(field), str) or not entry[field].strip():
                errors.append(f"Asset registry entry {index} missing {field}")
        asset_id = entry.get("id")
        if isinstance(asset_id, str):
            if asset_id in seen:
                errors.append(f"Duplicate asset registry id: {asset_id}")
            seen.add(asset_id)
        for field in ("url", "licenceEvidenceUrl"):
            value = entry.get(field)
            if isinstance(value, str) and not value.startswith("https://"):
                errors.append(f"Asset registry {asset_id or index} {field} must use HTTPS")
        if entry.get("status") not in ALLOWED_ASSET_STATUSES:
            errors.append(f"Unknown asset status for {asset_id or index}")
        checked = entry.get("lastChecked")
        if isinstance(checked, str) and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", checked):
            errors.append(f"Invalid lastChecked date for {asset_id or index}")


def validate_tween_example(root: Path, errors: list[str]) -> None:
    path = root / "examples" / "luau" / "TweenDirector.luau"
    if not path.is_file():
        errors.append("Missing TweenDirector Luau example")
        return
    source = path.read_text(encoding="utf-8")
    required = (
        "self._active[instance]",
        "instance.Destroying",
        "Enum.PlaybackState.Completed",
        "function TweenDirector.Cancel",
        "function TweenDirector.Destroy",
        "record.completedConnection",
        "record.destroyingConnection",
    )
    for marker in required:
        if marker not in source:
            errors.append(f"TweenDirector missing lifecycle guarantee: {marker}")


def validate_markdown_links(root: Path, errors: list[str]) -> None:
    pattern = re.compile(r"\]\(([^)]+)\)")
    resolved_root = root.resolve()
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        content = path.read_text(encoding="utf-8")
        for raw in pattern.findall(content):
            destination = raw.strip().strip("<>")
            if not destination or destination.startswith(
                ("https://", "http://", "mailto:", "data:", "#")
            ):
                continue
            local = destination.split("#", 1)[0].split("?", 1)[0]
            if not local:
                continue
            target = (path.parent / local).resolve()
            try:
                target.relative_to(resolved_root)
            except ValueError:
                errors.append(
                    f"Markdown link escapes repository in {path.relative_to(root)}: {destination}"
                )
                continue
            if not target.exists():
                errors.append(
                    f"Broken local Markdown link in {path.relative_to(root)}: {destination}"
                )


def validate_accessibility_api_guidance(root: Path, errors: list[str]) -> None:
    accessibility = root / "library" / "ACCESSIBILITY-AND-LOCALISATION.md"
    motion = root / "skills" / "motion-feedback" / "SKILL.md"
    engineer = root / "skills" / "roblox-ui-engineering" / "SKILL.md"
    references = root / "references" / "REFERENCES.md"

    required = {
        accessibility: (
            "GuiService.ReducedMotionEnabled",
            "GuiService.PreferredTextSize",
            "GuiService.PreferredTransparency",
        ),
        motion: ("GuiService.ReducedMotionEnabled", "HapticEffect"),
        engineer: ("GuiService.PreferredTextSize", "GuiService.PreferredTransparency"),
        references: (
            "HapticEffect (preferred for new work)",
            "HapticService (deprecated; legacy reference only)",
        ),
    }
    for path, markers in required.items():
        if not path.is_file():
            errors.append(f"Missing accessibility/API guidance file: {path.relative_to(root)}")
            continue
        content = path.read_text(encoding="utf-8")
        for marker in markers:
            if marker not in content:
                errors.append(
                    f"Missing current Roblox accessibility guidance in {path.relative_to(root)}: {marker}"
                )


def validate_release_metadata(root: Path, errors: list[str]) -> None:
    version_file = root / "VERSION"
    if not version_file.is_file() or version_file.read_text(encoding="utf-8").strip() != "2.5.0":
        errors.append("VERSION must contain 2.5.0")

    release_file = root / "releases" / "v2.5.0.md"
    if not release_file.is_file():
        errors.append("Missing releases/v2.5.0.md")
    else:
        notes = release_file.read_text(encoding="utf-8")
        for required in ("V2.5.0", "five-skill", "No new skill beyond the five defined roles"):
            if required.lower() not in notes.lower():
                errors.append(f"V2.5.0 release notes missing: {required}")

    workflow = root / ".github" / "workflows" / "publish-v2.5.0.yml"
    if not workflow.is_file():
        errors.append("Missing V2.5.0 publishing workflow")
    else:
        content = workflow.read_text(encoding="utf-8")
        for required in ("v2.5.0", "contents: write", "persist-credentials: false"):
            if required not in content:
                errors.append(f"V2.5.0 workflow missing: {required}")


def validate_repository(root: Path = ROOT) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    validate_skill_set(root, errors)
    validate_quality_rubric(root, errors)
    validate_design_system(root, errors)
    validate_asset_registry(root, errors)
    validate_tween_example(root, errors)
    validate_accessibility_api_guidance(root, errors)
    validate_markdown_links(root, errors)
    validate_release_metadata(root, errors)

    for path in sorted(root.rglob("*.json")):
        if ".git" in path.parts:
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON {path.relative_to(root)}: {exc}")

    for pattern in ("*.lua", "*.luau"):
        for path in sorted(root.rglob(pattern)):
            if ".git" in path.parts:
                continue
            try:
                source = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                warnings.append(f"Could not scan non-UTF-8 source: {path.relative_to(root)}")
                continue
            blocked, review = scan_luau_source(source)
            for finding in blocked:
                errors.append(f"{finding} in {path.relative_to(root)}")
            for finding in review:
                warnings.append(f"Manual security review: {finding} in {path.relative_to(root)}")

    return errors, warnings


if __name__ == "__main__":
    errors, warnings = validate_repository()
    for warning in warnings:
        print(f"WARNING: {warning}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        sys.exit(1)

    print(
        "OK: exact five-skill architecture, frontmatter/size/sections, 100-point rubric, "
        "design tokens, asset provenance, TweenDirector lifecycle, local links, release "
        "metadata, JSON and Luau security patterns passed."
    )

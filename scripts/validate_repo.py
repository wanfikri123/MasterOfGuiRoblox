from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MAX_SKILL_WORDS = 1800

EXPECTED_SKILLS = {
    "SKILL.md": "master-of-gui-roblox",
    "skills/studio-production/SKILL.md": "studio-production",
    "skills/visual-intelligence/SKILL.md": "visual-intelligence",
}

REQUIRED_HEADINGS = {
    "SKILL.md": ["## Modes", "## Preserve before improve", "## Recovery", "## Evidence and quality"],
    "skills/studio-production/SKILL.md": ["## 2. Art direction", "## 7. Code quality and anti-slop", "## 9. Acceptance"],
    "skills/visual-intelligence/SKILL.md": ["## 1. Inventory and baseline", "## 3. Code and non-regression review", "## 6. Defects and verdict"],
}

REQUIRED_QUALITY_GATES = [
    "## Baseline and no-regression gate",
    "## Hard acceptance gates",
    "## Anti-template / anti-slop review",
]


def mask_luau_comments_and_strings(source: str) -> str:
    """Blank Luau comments/strings while preserving newlines for static scans."""
    out = list(source)
    length = len(source)
    i = 0

    def blank(start: int, end: int) -> None:
        for index in range(start, end):
            if out[index] != "\\n":
                out[index] = " "

    while i < length:
        if source.startswith("--", i):
            block = re.match(r"--\\[(=*)\\[", source[i:])
            if block:
                opener = block.group(0)
                closer = "]" + block.group(1) + "]"
                end_start = source.find(closer, i + len(opener))
                end = length if end_start < 0 else end_start + len(closer)
            else:
                newline = source.find("\\n", i)
                end = length if newline < 0 else newline
            blank(i, end)
            i = end
            continue

        if source[i] in ("'", '"', "`"):
            quote = source[i]
            start = i
            i += 1
            while i < length:
                if source[i] == "\\\\":
                    i += 2
                    continue
                if source[i] == quote:
                    i += 1
                    break
                i += 1
            blank(start, min(i, length))
            continue

        long_string = re.match(r"\\[(=*)\\[", source[i:])
        if long_string:
            opener = long_string.group(0)
            closer = "]" + long_string.group(1) + "]"
            end_start = source.find(closer, i + len(opener))
            end = length if end_start < 0 else end_start + len(closer)
            blank(i, end)
            i = end
            continue

        i += 1

    return "".join(out)


def scan_luau_source(source: str) -> tuple[list[str], list[str]]:
    """Return (blocking findings, manual-review warnings); not a Luau compiler."""
    code = mask_luau_comments_and_strings(source)
    errors = []
    warnings = []

    blocked = [
        (r"\\bloadstring\\s*\\(", "dynamic code execution (loadstring)"),
    ]
    review = [
        (r"\\brequire\\s*\\(\\s*\\d+\\s*\\)", "numeric asset/module require"),
        (
            r"\\bHttpService\\s*[:.]\\s*(?:GetAsync|PostAsync|RequestAsync)\\s*\\(",
            "outbound HTTP request",
        ),
        (r"\\bInsertService\\s*:\\s*LoadAsset\\s*\\(", "runtime asset loading"),
        (r"\\b(?:getfenv|setfenv)\\s*\\(", "environment introspection"),
    ]

    for pattern, label in blocked:
        if re.search(pattern, code):
            errors.append(label)
    for pattern, label in review:
        if re.search(pattern, code):
            warnings.append(label)
    return errors, warnings


def read_skill_metadata(path: Path, errors: list[str]) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT).as_posix()
    if not text.startswith("---\\n"):
        errors.append(f"Missing YAML frontmatter: {rel}")
        return {}

    close = text.find("\\n---\\n", 4)
    if close < 0:
        errors.append(f"Unclosed YAML frontmatter: {rel}")
        return {}

    metadata = {}
    for line in text[4:close].splitlines():
        match = re.match(r"^([a-zA-Z][a-zA-Z0-9_-]*):\\s*(.*?)\\s*$", line)
        if match:
            metadata[match.group(1)] = match.group(2).strip().strip('"')

    for key in ("name", "description"):
        if not metadata.get(key):
            errors.append(f"Missing frontmatter field '{key}': {rel}")

    word_count = len(text.split())
    if word_count > MAX_SKILL_WORDS:
        errors.append(f"Skill exceeds {MAX_SKILL_WORDS} words: {rel} ({word_count})")
    return metadata


def validate_skill_contracts(errors: list[str]) -> None:
    actual = set()
    for path in ROOT.rglob("SKILL.md"):
        if ".git" not in path.parts:
            actual.add(path.relative_to(ROOT).as_posix())

    expected = set(EXPECTED_SKILLS)
    if actual != expected:
        errors.append(
            f"Skill set must remain exactly {sorted(expected)}; found {sorted(actual)}"
        )

    for rel, expected_name in EXPECTED_SKILLS.items():
        path = ROOT / rel
        if not path.is_file():
            continue
        metadata = read_skill_metadata(path, errors)
        if metadata.get("name") != expected_name:
            errors.append(
                f"Unexpected skill name in {rel}: expected {expected_name!r}, "
                f"found {metadata.get('name')!r}"
            )
        content = path.read_text(encoding="utf-8")
        for heading in REQUIRED_HEADINGS[rel]:
            if heading not in content:
                errors.append(f"Missing required operating section in {rel}: {heading}")


def validate_quality_rubric(errors: list[str]) -> None:
    path = ROOT / "library" / "PRODUCTION-QUALITY-GATES.md"
    if not path.is_file():
        errors.append("Missing canonical Production Quality Gates")
        return

    content = path.read_text(encoding="utf-8")
    for heading in REQUIRED_QUALITY_GATES:
        if heading not in content:
            errors.append(f"Missing quality gate section: {heading}")

    if "## Score /100" not in content:
        errors.append("Missing canonical /100 quality rubric")
        return

    score_section = content.split("## Score /100", 1)[1].split("## Defects and verdict", 1)[0]
    rows = re.findall(r"^\\|\\s*([^|]+?)\\s*\\|\\s*(\\d+)\\s*\\|\\s*$", score_section, re.M)
    categories = [(name.strip(), int(points)) for name, points in rows if name.strip() != "**Total**"]
    total = sum(points for _, points in categories)
    if not categories or total != 100:
        errors.append(f"Canonical quality rubric must total 100 points; found {total}")
    if len({name for name, _ in categories}) != len(categories):
        errors.append("Canonical quality rubric contains duplicate categories")


def validate_tween_director_contract(errors: list[str]) -> None:
    path = ROOT / "examples" / "luau" / "TweenDirector.luau"
    if not path.is_file():
        errors.append("Missing lifecycle-safe TweenDirector example")
        return

    source = path.read_text(encoding="utf-8")
    required = [
        "self._active[instance]",
        "instance.Destroying",
        "function TweenDirector.Cancel",
        "function TweenDirector.Destroy",
        "record.completed:Disconnect()",
        "record.destroying:Disconnect()",
    ]
    for marker in required:
        if marker not in source:
            errors.append(f"TweenDirector example missing lifecycle contract: {marker}")


def validate_markdown_links(errors: list[str]) -> None:
    pattern = re.compile(r"!?\\[[^\\]]*\\]\\(([^)]+)\\)")
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for destination in pattern.findall(text):
            destination = destination.strip().strip("<>")
            if not destination or destination.startswith(
                ("https://", "http://", "mailto:", "data:")
            ):
                continue
            local = destination.split("#", 1)[0].split("?", 1)[0]
            if not local:
                continue
            target = (path.parent / local).resolve()
            if not target.exists():
                errors.append(
                    f"Broken local Markdown link in {path.relative_to(ROOT)}: {destination}"
                )


def validate_repository() -> tuple[list[str], list[str]]:
    errors = []
    warnings = []

    validate_skill_contracts(errors)
    validate_quality_rubric(errors)
    validate_tween_director_contract(errors)

    for path in sorted(ROOT.rglob("*.json")):
        if ".git" in path.parts:
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON {path.relative_to(ROOT)}: {exc}")

    registry = ROOT / "assets" / "ASSET-REGISTRY.json"
    if registry.is_file():
        try:
            data = json.loads(registry.read_text(encoding="utf-8"))
            entries = data.get("entries", [])
            if not isinstance(entries, list):
                errors.append("Asset registry entries must be a list")
                entries = []

            ids = []
            for index, entry in enumerate(entries):
                if not isinstance(entry, dict):
                    errors.append(f"Asset registry entry {index} must be an object")
                    continue
                asset_id = entry.get("id")
                if not isinstance(asset_id, str) or not asset_id.strip():
                    errors.append(f"Asset registry entry {index} has no id")
                else:
                    ids.append(asset_id)
                for field in ("name", "creator", "url", "license", "status"):
                    if not isinstance(entry.get(field), str) or not entry[field].strip():
                        errors.append(f"Asset registry entry {asset_id or index} missing {field}")
                if isinstance(entry.get("url"), str) and not entry["url"].startswith("https://"):
                    errors.append(f"Asset registry entry {asset_id or index} URL must use HTTPS")
            if len(ids) != len(set(ids)):
                errors.append("Duplicate asset registry IDs")
        except Exception as exc:
            errors.append(f"Could not validate asset registry: {exc}")

    validate_markdown_links(errors)

    for pattern in ("*.lua", "*.luau"):
        for path in sorted(ROOT.rglob(pattern)):
            if ".git" in path.parts:
                continue
            try:
                source = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                warnings.append(f"Could not scan non-UTF-8 source: {path.relative_to(ROOT)}")
                continue
            blocked, review = scan_luau_source(source)
            for finding in blocked:
                errors.append(f"{finding} in {path.relative_to(ROOT)}")
            for finding in review:
                warnings.append(f"Manual security review: {finding} in {path.relative_to(ROOT)}")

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
        "OK: exact skill set, word limits, frontmatter, operating contracts, "
        "quality rubric, TweenDirector lifecycle contract, Markdown links, "
        "JSON, asset registry and Luau security pattern checks passed."
    )

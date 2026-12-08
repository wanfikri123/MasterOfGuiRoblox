from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
warnings = []

# One root operator skill plus at most two specialist skills.
master = ROOT / "SKILL.md"
specialists = sorted((ROOT / "skills").glob("*/SKILL.md"))
expected = ([master] if master.is_file() else []) + specialists
all_skill_docs = sorted(
    path for path in ROOT.rglob("SKILL.md")
    if ".git" not in path.parts and "__pycache__" not in path.parts
)

if not master.is_file():
    errors.append("Missing root master SKILL.md")
if not 1 <= len(specialists) <= 2:
    errors.append(
        f"Expected 1–2 specialist SKILL.md files under skills/, found {len(specialists)}"
    )
if not 2 <= len(all_skill_docs) <= 3:
    errors.append(
        f"Expected 2–3 SKILL.md files in total, found {len(all_skill_docs)}"
    )
if set(all_skill_docs) != set(expected):
    unexpected = sorted(
        str(path.relative_to(ROOT)) for path in set(all_skill_docs) - set(expected)
    )
    errors.append(
        "SKILL.md files must be root SKILL.md or skills/<name>/SKILL.md; "
        f"unexpected: {unexpected}"
    )


def validate_frontmatter(path: Path) -> None:
    content = path.read_text(encoding="utf-8")
    relative = path.relative_to(ROOT)
    if not content.startswith("---\n"):
        errors.append(f"Missing YAML frontmatter: {relative}")
        return

    closing = content.find("\n---\n", 4)
    if closing < 0:
        errors.append(f"Unclosed YAML frontmatter: {relative}")
        return

    frontmatter = content[4:closing]
    for field in ("name", "description"):
        if not re.search(rf"^{field}:\s*\S", frontmatter, re.MULTILINE):
            errors.append(f"Missing required frontmatter field '{field}': {relative}")

    words = len(content.split())
    if words > 3000:
        errors.append(f"Skill exceeds 3000 words: {relative} ({words} words)")


for path in expected:
    if path.is_file():
        validate_frontmatter(path)

# Parse every repository JSON file.
for path in sorted(ROOT.rglob("*.json")):
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Invalid JSON {path.relative_to(ROOT)}: {exc}")

# Validate required asset registry fields and unique stable IDs.
registry = ROOT / "assets" / "ASSET-REGISTRY.json"
if registry.is_file():
    try:
        data = json.loads(registry.read_text(encoding="utf-8"))
        entries = data.get("entries", [])
        if not isinstance(entries, list):
            errors.append("Asset registry 'entries' must be a list")
            entries = []

        ids = []
        for index, entry in enumerate(entries):
            if not isinstance(entry, dict):
                errors.append(f"Asset registry entry {index} must be an object")
                continue

            asset_id = entry.get("id")
            if not isinstance(asset_id, str) or not asset_id.strip():
                errors.append(f"Asset registry entry {index} has no valid id")
            else:
                ids.append(asset_id)

            for field in ("name", "creator", "url", "license", "status"):
                if not isinstance(entry.get(field), str) or not entry[field].strip():
                    errors.append(
                        f"Asset registry entry {asset_id or index} missing '{field}'"
                    )
            url = entry.get("url")
            if isinstance(url, str) and not url.startswith("https://"):
                errors.append(
                    f"Asset registry entry {asset_id or index} must use HTTPS"
                )

        if len(ids) != len(set(ids)):
            errors.append("Duplicate asset registry IDs")
    except Exception as exc:
        errors.append(f"Could not validate asset registry: {exc}")

# Fail closed on high-risk executable patterns in Luau source.
# HTTP, asset loading and environment APIs are warnings requiring manual review.
luau_files = sorted(
    path
    for pattern in ("*.lua", "*.luau")
    for path in ROOT.rglob(pattern)
    if ".git" not in path.parts
)
blocked_patterns = [
    (re.compile(r"\bloadstring\s*\("), "dynamic code execution (loadstring)"),
    (re.compile(r"\brequire\s*\(\s*\d{5,}\s*\)"), "numeric asset require"),
]
review_patterns = [
    (re.compile(r"\b(?:getfenv|setfenv)\s*\("), "environment introspection"),
    (
        re.compile(
            r"\bHttpService\s*[:.]\s*(?:GetAsync|PostAsync|RequestAsync)\s*\("
        ),
        "outbound HTTP request",
    ),
    (
        re.compile(r"\bInsertService\s*:\s*LoadAsset\s*\("),
        "runtime asset loading",
    ),
]
for path in luau_files:
    try:
        source = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        warnings.append(
            f"Could not scan non-UTF-8 Luau source: {path.relative_to(ROOT)}"
        )
        continue

    active_lines = "\n".join(
        line.split("--", 1)[0] for line in source.splitlines()
    )
    for pattern, label in blocked_patterns:
        if pattern.search(active_lines):
            errors.append(f"Review required: {label} in {path.relative_to(ROOT)}")
    for pattern, label in review_patterns:
        if pattern.search(active_lines):
            warnings.append(
                f"Manual security review required: {label} in {path.relative_to(ROOT)}"
            )

if warnings:
    print("\n".join(f"WARNING: {item}" for item in warnings))
if errors:
    print("\n".join(f"ERROR: {item}" for item in errors))
    sys.exit(1)

print(
    f"OK: {len(all_skill_docs)} skills (maximum 3), frontmatter valid, "
    "JSON/asset registry valid, Luau high-risk patterns checked."
)

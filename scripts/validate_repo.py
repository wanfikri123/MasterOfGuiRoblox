from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
if len(skill_files) != 4:
    errors.append(f"Expected exactly 4 specialist skills under skills/, found {len(skill_files)}")
if not (ROOT / "SKILL.md").is_file():
    errors.append("Missing root master SKILL.md")

for path in ROOT.rglob("*.json"):
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Invalid JSON {path.relative_to(ROOT)}: {exc}")

for path in skill_files + [ROOT / "SKILL.md"]:
    content = path.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        errors.append(f"Missing YAML frontmatter: {path.relative_to(ROOT)}")
    if len(content.split()) > 1800:
        errors.append(f"Skill exceeds 1800 words; consider splitting reference material: {path.relative_to(ROOT)}")

registry = ROOT / "assets" / "ASSET-REGISTRY.json"
if registry.exists():
    data = json.loads(registry.read_text(encoding="utf-8"))
    ids = [entry.get("id") for entry in data.get("entries", [])]
    if len(ids) != len(set(ids)):
        errors.append("Duplicate asset registry IDs")

if errors:
    print("\n".join(f"ERROR: {e}" for e in errors))
    sys.exit(1)

print(f"OK: {len(skill_files) + 1} skills, JSON valid, asset IDs unique.")

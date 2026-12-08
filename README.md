# MasterOfGuiRoblox

**Principal-level Roblox GUI/UX design, engineering, motion and quality system.**

A compact five-skill agent framework backed by reusable asset indexes, UX patterns, motion recipes, design templates, Luau examples and automated repository checks.

## Five skills only

| Skill | Responsibility |
|---|---|
| [Master](SKILL.md) | Orchestration, standards, asset routing and release authority |
| [Visual UX](skills/visual-ux/SKILL.md) | Player journeys, UX architecture, visual identity and design systems |
| [UI Engineering](skills/ui-engineering/SKILL.md) | Luau architecture, responsive UI, state, security and performance |
| [Motion & Cinematics](skills/motion-cinematics/SKILL.md) | UX animation, transitions, timelines and cutscene UI |
| [Visual Intelligence](skills/visual-intelligence/SKILL.md) | Screenshot/frame audits, scoring, comparison and QA |

## Included production libraries

- `assets/` — curated UI/icon/font/audio discovery index, provenance registry and licensing rules.
- `library/UX-PATTERNS.md` — reusable game UX patterns for HUD, inventory, shop, onboarding, settings, feedback and more.
- `library/MOTION-RECIPES.md` — interaction and transition timing/easing recipes with failure cases.
- `templates/` — design tokens, component spec and screen-review report.
- `examples/luau/` — reusable lifecycle-aware TweenDirector example.
- `references/` — Roblox primary docs, accessibility standards and visual QA lab.
- `.github/workflows/` — CI checks for skill count, frontmatter, JSON and registry integrity.

## Token-efficient use

Read [Master](SKILL.md) first. Then load only the specialist skill and one relevant library page. Do not load the entire repository for routine tasks.

## Asset and licence policy

This repository indexes third-party sources; it does not mirror their art or grant additional rights. Each asset must be checked at its original source. Record creator, exact licence/version, attribution, modifications, source URL and Roblox asset ID before shipping. See [Asset Library](assets/ASSET-LIBRARY.md) and [Asset Registry](assets/ASSET-REGISTRY.json).

## Validation

Run locally:

```bash
python scripts/validate_repo.py
```

GitHub Actions runs the same checks on pushes and pull requests. CI validates repository structure and metadata; it does not compile Luau or test Roblox Studio runtime behaviour.

## Scope and limitations

This is an agent skill and production-reference repository—not a Roblox Studio plugin, hosted asset CDN, automatic screenshot vision engine or game runtime. Actual visual inspection requires image access; functional/device testing requires Roblox Studio or an equivalent test environment. The agent must report those evidence limits honestly.

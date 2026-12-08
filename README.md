# MasterOfGuiRoblox

**Autonomous Roblox Studio interface production, perception and QA.**

**Release line: [V2.0.0](releases/v2.0.0.md)** — three-specialist architecture, independent visual intelligence, non-regression gates and tested validation. The maintained V2.0.0 source is on the `main` branch; the published `v2.0.0` tag remains the original immutable release snapshot.

## Three skills maximum

| Skill | Job |
|---|---|
| [Master Operator](SKILL.md) | Tool authority, execution, snapshots, rollback, security and honest evidence |
| [Studio Production](skills/studio-production/SKILL.md) | AAA UI/UX art direction, Roblox implementation, interaction and motion |
| [Visual Intelligence & QA](skills/visual-intelligence/SKILL.md) | Whole-game screen inventory, screenshot/audio inspection, scoring, defect triage and regression |

All three slots are used. Each skill is a concise operating contract; deep procedures stay in load-on-demand libraries.

## Libraries

- `library/UX-PATTERNS.md` — screen/player-flow patterns.
- `library/MOTION-RECIPES.md` — timing, easing, choreography and interruption.
- `library/ROBLOX-UI-ENGINEERING.md` — surface selection, responsive layouts, input, layering and lifecycle.
- `library/PRODUCTION-QUALITY-GATES.md` — audit coverage, evidence, score and P0–P3 acceptance.
- `library/SECURITY-AND-RECOVERY.md` — backup transactions, rollback, untrusted code and server trust.
- `library/PERCEPTION-QA.md` — screenshot/audio evidence and test matrix.
- `assets/` — asset discovery, icon map, provenance and licence registry.
- `templates/` and `examples/` — reusable specs, tokens and lifecycle-safe Luau.
- `references/` — official Roblox and accessibility documentation.

## Operating principle

Granted full Studio access means autonomous normal edits inside the selected project—no repeated approval per edit. Existing GUI roots must be snapshotted once before first mutation, with a delta journal for later edits and new checkpoints for risky structural batches. Publishing, purchases and unrelated external actions remain governed by explicit scope and platform authorization.

## Perception and trust

The agent must use actual screenshots and actual audio playback when available, and distinguish source inspection, rendered inspection, interaction tests, device tests and listening. It cannot invent missing tools or claim to hear/see what it did not inspect. Imported scripts/models/packages are untrusted until reviewed; server-side validation protects all important state.

## Validation

Run:

    python3 -m unittest discover -s tests -v
    python3 scripts/validate_repo.py

CI configures Git's SHA-256 object format before checkout, runs unit tests and validates skill count/size/frontmatter, local Markdown links, JSON/asset registry and suspicious Luau patterns. Static checks are not a malware guarantee or a Roblox runtime test.

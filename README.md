# MasterOfGuiRoblox

**A compact, autonomous Roblox Studio UI production and quality system.** It directs an AI agent to inspect, design, build, repair, animate, test and verify production interfaces inside the connected Roblox Studio environment.

## Two skills only

| Skill | Responsibility |
|---|---|
| [Master Operator](SKILL.md) | Tool discovery, full-access execution, project integrity, backups/rollback, security boundaries and truthful capability reporting |
| [Studio Production](skills/studio-production/SKILL.md) | AAA-calibre game UI/UX, interface animation, Roblox-native engineering, full UI audits, visual/audio QA, integration and testing |

The repository intentionally keeps **two SKILL.md files**. The third slot is unused. Deep technical checklists live in focused Markdown libraries so the agent loads only the material needed for a task.

## Production libraries

- library/UX-PATTERNS.md — HUD, navigation, inventory, shop, onboarding, feedback and player-flow patterns.
- library/MOTION-RECIPES.md — timing, easing, choreography, interruption, reduced motion and failure cases.
- library/PRODUCTION-QUALITY-GATES.md — full-game screen inventory, evidence levels, /100 rubric, P0–P3 triage and acceptance gates.
- library/SECURITY-AND-RECOVERY.md — full-access boundaries, mandatory snapshots, rollback, malicious-code review and Roblox security checks.
- library/PERCEPTION-QA.md — screenshot-based vision, runtime interaction, animation inspection and actual audio-listening evidence.
- assets/ — curated asset discovery, provenance and licence registry.
- templates/ — design tokens, component specifications and screen review templates.
- examples/luau/ — lifecycle-aware Luau examples.
- references/ — official Roblox engine, UI, accessibility, audio and security documentation.

## Full-access execution and recoverability

When the user grants full Studio access, the agent should execute normal in-scope project edits without repeatedly requesting approval. It must inspect first and create a verified rollback snapshot before destructive or structural changes. It must inspect the entire UI of an existing game when asked to improve the finished experience, then fix, test and re-check the result. The permission applies to the selected Studio project and tools actually available; it does not bypass Roblox restrictions or authorise unrelated account, payment or public-release actions.

## Seeing and hearing

The skill requires actual screenshots/runtime captures for visual claims and real playback/listening for audio claims when the connected tools support them. Reading source or SoundId metadata is not the same as seeing or hearing the result. Missing capabilities must be reported accurately.

## Security and asset licensing

Treat external skills, plugins, packages, models, scripts and asset IDs as untrusted until inspected. Do not use opaque loaders, hidden backdoors, arbitrary remote execution or unexplained data exfiltration. The asset registry is an index, not a bundle of third-party artwork or a blanket reuse licence. Verify each asset's current terms and attribution before shipping.

## Validation

Run this command:

    python3 scripts/validate_repo.py

The GitHub Actions workflow configures Git's SHA-256 object format before checkout because this repository uses SHA-256 Git objects. Validation checks the two/three-skill limit, frontmatter, word limits, JSON/asset registry integrity and high-risk Luau execution patterns. Static checks are not proof that a Roblox experience is secure or that Studio runtime behaviour is correct.

## Important capability boundary

A skill cannot grant Roblox permissions, install missing connectors, create unavailable Studio tools or bypass Roblox restrictions. The runtime agent must have a supported Studio integration, plugin, CLI or other execution surface. The agent must inspect that surface and use it directly; it must not fabricate tool results or claim unavailable visual/audio perception.

# MasterOfGuiRoblox V3.9.0

**Professional Roblox UI / UX / GUI / 2D motion design, engineering and evidence-based QA.**

A five-role Agent Skills package for building and improving real Roblox interfaces—not generic dashboard mock-ups.

## Five production roles

| Role | Responsibility |
|---|---|
| Master Operator | Scope, capability discovery, sequencing, backups, rollback and honest handoff |
| UI Art Director | Player journeys, art direction, composition, typography, visual identity and assets |
| Roblox UI Engineer | ScreenGui, layouts, Luau, input/focus, state, security, lifecycle and performance |
| Motion & Feedback Designer | 2D choreography, TweenService, timing, interruption, reduced motion and cleanup |
| Visual Intelligence & QA | Evidence-first critique, regression, hard gates and acceptance |

The root skill is the single public entry. Four specialist playbooks are bundled internal resources and must be loaded when routed.

## V3.9.0 — Professional Design Intelligence

- Professional design-to-production playbook for UI, UX, GUI, visual design and 2D motion.
- Searchable knowledge base: 88 contextual records across eight domains.
- Game-specific art direction, composition, hierarchy, typography, iconography, content and asset provenance.
- Roblox responsive layout, safe areas, constraints, text preferences and multi-input behaviour.
- Motion choreography, tween ownership, cancellation, reduced-motion and rendering performance.
- Token-efficient retrieval: query matching domain/tag/context and cite IDs; do not paste the full database into every task.
- CI checks database schema, unique IDs, all eight domains and minimum record count.
- Release automation creates a complete versioned ZIP plus SHA-256 checksum.

## Install

Recommended universal Skills CLI (Node.js and internet required):

~~~bash
npx skills add wanfikri123/MasterOfGuiRoblox --all
~~~

One agent:

~~~bash
npx skills add wanfikri123/MasterOfGuiRoblox -a opencode -y
~~~

Built-in Python installer (Python 3.11+):

~~~bash
python scripts/install_skills.py --target all --scope global --dry-run
python scripts/install_skills.py --target all --scope global
python scripts/install_skills.py --list-targets
~~~

The Python installer supports 77 target IDs. Read `references/INSTALLER-SECURITY.md` before forced/shared installs. Backups and rollback reduce risk but do not guarantee crash recovery or eliminate same-user filesystem races.

Vercel Skills supported-agent registry: https://github.com/vercel-labs/skills/blob/main/docs/agents.md

## Roblox Studio connection

This package does not install Studio, connect MCP or grant permissions. Connect your authorised Studio integration, then ask the agent to enumerate live tools and read exact schemas. The catalog lists 292 exact tool identifiers but is not proof that every tool is connected.

For multiple Studio places/windows, verify window/process, place name, PlaceId, UniverseId, file path and edit/play state before writes. Never rely on window order/focus.

## Production method

1. Inspect game identity, screens, player journey and actual connected tools.
2. Define task, information architecture and states.
3. Establish game-specific visual thesis, tokens and composition.
4. Specify responsive rules, component/data contracts and input/focus.
5. Define motion purpose, choreography, ownership and interruption.
6. Implement with safe, reversible changes and real interactions.
7. Test actual native-size render (E2), executed interaction (E3), and named device/emulator (E4) where claimed.
8. Review all five QA domains; evidence before gates and scores.
9. Save/read back, compare baseline and report unresolved risks.

## Databases and playbooks

- `library/PRO-DESIGN-PLAYBOOK.md` — complete professional method.
- `assets/DESIGN-KNOWLEDGE-BASE.json` — 88 searchable design decisions in visual, UX, layout, motion, engineering, accessibility, asset and QA domains.
- `assets/ASSET-DATABASE.json` — asset discovery/provenance index, not a licence grant.
- `assets/QUALITY-PATTERN-DATABASE.json` — machine-readable quality examples.
- `library/GOOD-BAD-PATTERN-DATABASE.md` — human-readable pattern diagnosis.
- `library/PRODUCTION-QUALITY-GATES.md` — canonical 100-point rubric and 12 hard gates.
- `references/ROBLOX-STUDIO-MCP-TOOL-CATALOG.md` and `references/roblox-studio-tool-registry.json` — 292 exact tool names and routing.
- `references/SAFE-UI-CHANGE-PROTOCOL.md` — allowlists, snapshots, rollback and stop-loss.
- `templates/SCREEN-REVIEW.md` — evidence-locked review report.

## Judging integrity

Five headings are not five independent agents. PASS requires five isolated reviewer contexts, evidence-backed findings, all 12 hard gates, E2/E3 proof, no P0/P1/regression and verified rollback for existing UI. Sequential reviews are non-independent and cannot PASS. The report validator checks structure and artifact hashes but cannot prove that a reviewer truly inspected an artifact.

## Validation

Python 3.11+:

~~~bash
python3 -m compileall -q scripts tests
python3 -m unittest discover -s tests -v
python3 scripts/validate_repo.py
python3 scripts/validate_skill_package.py .
python3 scripts/lint_roblox_ui.py examples/luau/TweenDirector.luau
~~~

CI also compiles bundled Luau examples with a pinned official compiler. Static checks do not prove Roblox runtime behaviour or visual quality.

## Limits

- Runtime/render/interaction/device evidence requires connected Studio/device tools.
- WCAG and Apple HIG are cross-platform references, not Roblox certification.
- Asset entries require per-item licence and Roblox permission verification.
- No skill can guarantee error-free output, universal compatibility or AAA quality.

## Links

- Repository: https://github.com/wanfikri123/MasterOfGuiRoblox
- Latest release: https://github.com/wanfikri123/MasterOfGuiRoblox/releases/tag/v3.9.0
- Skills CLI: https://github.com/vercel-labs/skills
- Roblox Creator Hub: https://create.roblox.com/docs

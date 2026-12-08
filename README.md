# MasterOfGuiRoblox

**Five-role production system for Roblox UI/UX, Luau engineering, motion, perception and regression QA.**

<badge>Version 2.5.0</badge>

MasterOfGuiRoblox is an agent skill system for building and improving real Roblox interfaces without replacing working game behaviour with generic redesigns. It routes design, code, animation and independent QA to separate specialists, with shared production contracts and evidence-based acceptance.

## The five skills

| Skill | Responsibility |
|---|---|
| [Master Operator](SKILL.md) | Scope, tools, authority, baseline, backups, orchestration, rollback and delivery |
| [UI Art Director](skills/ui-art-direction/SKILL.md) | Player journeys, information architecture, visual identity, design systems, content and asset direction |
| [Roblox UI Engineer](skills/roblox-ui-engineering/SKILL.md) | Roblox DataModel, Luau, component/state architecture, input, security and runtime performance |
| [Motion & Feedback Designer](skills/motion-feedback/SKILL.md) | Motion language, transitions, tween lifecycle, input feedback, UI audio and interruption |
| [Visual Intelligence & QA](skills/visual-intelligence/SKILL.md) | Whole-game inventory, visual/code review, interaction/device tests, anti-slop and no-regression acceptance |

The five slots have distinct responsibilities. Do not load all five for every task. Master Operator routes only the specialists needed.

## Production principles

1. **Preserve before improving.** Record working screens and journeys, retain a known-good snapshot, and compare before/after under matched conditions.
2. **Real functionality over screenshots.** Every visible control must perform its actual action and reflect authoritative state.
3. **Design for the game.** Art direction must fit the genre, identity and player task; avoid generic templates and decorative noise.
4. **Server truth.** Client UI can request actions, not authorise purchases, currency, inventory, rewards or permissions.
5. **Motion has a job.** Animation must clarify feedback, hierarchy, orientation or emotion, and survive interruption/destruction.
6. **Independent QA.** The builder does not approve its own unverified work. P0/P1, failed hard gates or regressions block acceptance.
7. **Evidence before claims.** Source review, static checks, Studio runtime, visual captures, device tests and audio listening are separate evidence.

## Repository map

```text
MasterOfGuiRoblox/
├── SKILL.md
├── VERSION
├── skills/
│   ├── ui-art-direction/SKILL.md
│   ├── roblox-ui-engineering/SKILL.md
│   ├── motion-feedback/SKILL.md
│   └── visual-intelligence/SKILL.md
├── library/
│   ├── WORKFLOW-AND-HANDOFF.md
│   ├── DESIGN-SYSTEMS.md
│   ├── STATE-AND-DATA-PATTERNS.md
│   ├── ROBLOX-UI-ENGINEERING.md
│   ├── UX-PATTERNS.md
│   ├── MOTION-RECIPES.md
│   ├── ACCESSIBILITY-AND-LOCALISATION.md
│   ├── PERCEPTION-QA.md
│   ├── PRODUCTION-QUALITY-GATES.md
│   └── SECURITY-AND-RECOVERY.md
├── assets/
│   ├── ASSET-LIBRARY.md
│   ├── ASSET-REGISTRY.json
│   └── ICON-MAP.md
├── references/
│   ├── REFERENCES.md
│   └── GUI-VISION-LAB.md
├── templates/
│   ├── DESIGN-SYSTEM.json
│   ├── COMPONENT-SPEC.md
│   ├── SCREEN-REVIEW.md
│   ├── UI-ARCHITECTURE-SPEC.md
│   └── TEST-PLAN.md
├── examples/luau/TweenDirector.luau
├── scripts/validate_repo.py
├── tests/test_validate_repo.py
└── releases/v2.5.0.md
```

## Installation

### Clone the release

```bash
git clone --branch v2.5.0 --depth 1 https://github.com/wanfikri123/MasterOfGuiRoblox.git
```

For the latest maintained V2.5.0 line, use the main branch:

```bash
git clone --branch main --depth 1 https://github.com/wanfikri123/MasterOfGuiRoblox.git
```

### Register all five skills

Your AI platform must support Markdown skill/instruction files and allow the master skill to load its specialists and local references. Register these five files using the platform's supported convention:

- `SKILL.md`
- `skills/ui-art-direction/SKILL.md`
- `skills/roblox-ui-engineering/SKILL.md`
- `skills/motion-feedback/SKILL.md`
- `skills/visual-intelligence/SKILL.md`

Keep the shared `library/`, `assets/`, `references/`, `templates/` and `examples/` directories available beside the root skill. If the platform requires separate skill folders, install each file accordingly while preserving its access to the shared resources.

### Connect Roblox Studio

Connect an authorised Roblox Studio integration (MCP, plugin/automation bridge, CLI or supported project filesystem tooling). This repository supplies instructions and examples; it does not install Studio integrations or grant account permissions.

The agent must inspect its actual tool capabilities. Screenshot, device-emulation, audio playback, filesystem and Studio runtime access cannot be assumed.

### Activation prompt

```text
Read and activate MasterOfGuiRoblox V2.5.0.

Use SKILL.md as the operating contract.
Route UI/UX design to UI Art Director.
Route Roblox implementation and Luau to Roblox UI Engineer.
Route transitions and interface feedback to Motion & Feedback Designer.
Use Visual Intelligence & QA as an independent reviewer.

Inspect the available Studio tools and use only real capabilities.
Preserve existing working features and visual identity.
Establish a baseline and verified snapshot before editing.
Build actual functional UI, not a mock-up or disconnected code.
Test client/server behaviour, target inputs and regressions where tools allow.
Do not claim tests, screenshots, audio or success that were not verified.
Load only the relevant libraries and references for the task.
```

## Validation

With Python 3.11+:

```bash
python3 -m compileall -q scripts tests
python3 -m unittest discover -s tests -v
python3 scripts/validate_repo.py
```

CI additionally downloads the official Luau compiler at a pinned version with a verified SHA-256 digest and compiles the bundled Luau examples. This verifies Luau syntax for those examples; it does not provide Roblox API-aware type analysis or a Studio runtime test.

For actual UI work, test in Roblox Studio using the relevant Test/Test Here/Run, Client/Server, Server & Clients and Device Emulator modes. Use physical devices when they are required and available.

## What a PASS means

A PASS requires all applicable hard gates in `library/PRODUCTION-QUALITY-GATES.md`, including functional correctness, code integrity, no regression, security/data integrity, visual usability, responsive/input coverage, asset rights and runtime/performance checks. Missing essential evidence is NOT VERIFIED. A numerical score cannot override a failed gate or P0/P1 defect.

## Limitations

- Output quality depends on the game project, actual AI model, tool access, implementation and test coverage.
- CI validates the repository and bundled examples; it does not certify every future generated Luau script or Roblox place.
- Static scans cannot prove a place/plugin is malware-free.
- Device Emulator evidence is not physical-device evidence.
- This system does not guarantee error-free, universally compatible or AAA outcomes. It provides stricter processes for producing and verifying them.

## Links

- Repository: https://github.com/wanfikri123/MasterOfGuiRoblox
- Issues: https://github.com/wanfikri123/MasterOfGuiRoblox/issues
- Roblox Creator documentation: https://create.roblox.com/docs

**MasterOfGuiRoblox V2.5.0 — Five specialised roles. One production workflow. Preserve first. Verify everything.**

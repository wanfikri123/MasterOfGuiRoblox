# MasterOfGuiRoblox V3.0.0

**A five-role production skill system for Roblox 2D GUI, UX, motion, Luau engineering and adversarial QA.**

Version 3.0.0 upgrades the skill system from broad instruction files into a portable, progressively loaded production workflow. It adds tool discovery, Roblox Studio operation catalogues, a structured asset/provenance database, searchable good/bad quality patterns, five adversarial judges, a bounded repair loop, a Python UI linter and platform-aware installation.

## What this system does

The system guides an agent to inspect the existing experience, preserve what works, make evidence-backed decisions, implement real Roblox UI, and test the actual result. It is not a promise that any model can autonomously control every Studio feature or produce error-free games.

### Five skill roles

| Skill ID | Responsibility |
|---|---|
| **master-of-gui-roblox** | Tool pre-flight, scope, intent routing, safety, backups, sequencing, rollback and handoff |
| **ui-art-direction** | Player journeys, UX, visual thesis, hierarchy, design tokens, responsive design and assets |
| **roblox-ui-engineering** | Roblox DataModel, ScreenGui/layout, Luau, input/focus, state, security, lifecycle and performance |
| **motion-feedback** | 2D motion intent, TweenService ownership, interruption, accessibility, audio and haptics |
| **visual-intelligence** | Evidence-first QA, five adversarial judges, defects, regressions and acceptance |

There are exactly five skill entry files. Shared material is loaded only when needed.

## Install

Python 3.11 or newer is required. The installer uses the Python standard library only.

### OpenCode — global installation (recommended for reuse)

From the cloned repository root:

~~~powershell
python scripts/install_skills.py --target opencode --scope global
~~~

Or in a shell with Python 3:

~~~bash
python3 scripts/install_skills.py --target opencode --scope global
~~~

### OpenCode — this project only

~~~powershell
python scripts/install_skills.py --target opencode --scope project --project-root .
~~~

OpenCode project skills are installed under **.opencode/skills/skill-id/SKILL.md**; global skills are installed under **~/.config/opencode/skills/skill-id/SKILL.md**. Restart OpenCode and check its available skills list. Use **@master-of-gui-roblox** to explicitly invoke the master skill when needed.

### Other Agent Skills hosts

The installer also supports these target directories. Confirm the current host version and configured discovery paths before global use.

| Target | Project skills directory | Global skills directory |
|---|---|---|
| OpenCode | .opencode/skills/ | ~/.config/opencode/skills/ |
| Claude Code | .claude/skills/ | ~/.claude/skills/ |
| Cursor | .cursor/skills/ | ~/.cursor/skills/ |
| Windsurf | .windsurf/skills/ | ~/.codeium/windsurf/skills/ |
| Cline | .cline/skills/ | ~/.cline/skills/ |

Example for Cursor:

~~~powershell
python scripts/install_skills.py --target cursor --scope project --project-root .
~~~

### Updating an existing installation

The installer refuses to overwrite existing files by default. To replace them, use **--force**; every overwritten file receives a timestamped backup. Preview paths first with **--dry-run**.

~~~powershell
python scripts/install_skills.py --target opencode --scope global --dry-run
python scripts/install_skills.py --target opencode --scope global --force
~~~

The installer places five separate skill folders in the host's skills directory and shared **library**, **references**, **assets**, **templates**, **examples** and **scripts** folders beside the skills root. Skill paths are rewritten to resolve from each installed skill directory. It does not install Roblox Studio, grant plugin permissions, add MCP tools or connect a Studio session.

## Connect Roblox Studio

Connect an authorised Studio integration: MCP server, plugin/automation bridge, project filesystem or other supported tooling. Then ask the agent to inspect its actual tool list and schemas. Do not treat a catalogue entry as proof that the active connection exposes that capability.

Use **references/STUDIO-TOOL-CATALOG.md** to understand:
- Ribbon tabs: Home, Model, Avatar, UI, Script and Plugins.
- Explorer, Properties, Viewport, Toolbox, Asset Manager, Output, Script Analysis, Command Bar and debugger.
- Developer Console, MicroProfiler, Device Emulator and test modes.
- Test, Test Here, Run, Client/Server, Server & Clients, VirtualInput and Studio-only programmatic testing services.
- Safe call ordering and identity verification when several Studio windows are open.

For LOBBY, JAPAN DIMENSION and NETHER DIMENSION, the agent must enumerate live Studio windows and verify each PlaceId, UniverseId, local file and expected hierarchy before editing. Window order or focus is not proof of place identity.

## How the agent works

1. Discover capabilities and exact tool schemas.
2. Route the request to only the relevant specialist(s).
3. Inspect the game and reproduce the current player journey.
4. Capture a matched baseline and verify a backup/restore path.
5. Make the smallest justified change.
6. Run the static linter and available compiler/Studio checks.
7. Review using all five adversarial judge personas.
8. Repair confirmed defects for at most three iterations.
9. Re-test existing paths, save and read back the saved state.
10. Report exact evidence, tests, unresolved risks and what remains unverified.

### The five adversarial judges

1. UX, Cognitive Load and Multi-Input Ergonomics.
2. Roblox Layout, Safe Area and Device Resilience.
3. 2D Motion, Tactile Feedback and Interruption Safety.
4. Luau Architecture, Performance and Server Authority.
5. Anti-Slop, Regression and Evidence Integrity.

Each judge reports evidence, defects/severity, binary gate verdict, remediation and only then a score. P0/P1 defects force FAIL. Missing evidence is NOT VERIFIED. **context: fork** is a host-specific isolation hint; if the platform cannot launch separate reviewer contexts, the skill requires separately labelled sequential passes and forbids claiming they were independent.

## Databases and references

- **assets/ASSET-DATABASE.json** — searchable discovery/provenance records with categories, style tags, formats, use cases, source, licence evidence, Roblox permission checks and fallback.
- **assets/QUALITY-PATTERN-DATABASE.json** — machine-readable GUI, UX, motion, engineering, asset and QA good/bad examples.
- **library/GOOD-BAD-PATTERN-DATABASE.md** — human-readable diagnoses and retest criteria.
- **library/DECISION-ENGINE.md** — player, developer, designer, animator, maintainer, accessibility and QA conflict resolution.
- **library/PRODUCTION-QUALITY-GATES.md** — canonical 100-point rubric and hard acceptance gates.
- **references/STUDIO-TOOL-CATALOG.md** — Studio panes, services, test modes and tool discovery contract.
- **templates/SCREEN-REVIEW.md** — exact five-persona report contract.

The asset database is an index, not an asset bundle or blanket licence grant. Every individual asset and Roblox permission still needs verification.

## Static linter

Run against one Luau file or a directory:

~~~bash
python3 scripts/lint_roblox_ui.py path/to/ScreenController.luau
python3 scripts/lint_roblox_ui.py path/to/ui-folder/
~~~

The linter checks:
- Missing **--!strict** on UI-related scripts.
- Server-owned scripts that appear to tween PlayerGui/ScreenGui.
- Deprecated global **wait**, **spawn** and **delay**.
- Unbounded **while true** loops without visible yield or exit.
- CanvasGroup creation inside loops.
- Tween and event connection cleanup ownership.
- Custom button visual tweens without an explicit **AutoButtonColor=false** decision.
- Dynamic loader and suspicious import/network patterns for manual review.

P0/P1 findings return a failing exit code. P2 findings are review warnings by default; use **--strict-warnings** to make them fail CI. The linter is a heuristic static scanner, not a Luau parser, type checker, Roblox API validator, security proof or Studio runtime test. A valid project pattern may require a contextual manual decision.

## Verification

From repository root, Python 3.11+:

~~~bash
python3 -m compileall -q scripts tests
python3 -m unittest discover -s tests -v
python3 scripts/validate_repo.py
python3 scripts/lint_roblox_ui.py examples/luau/TweenDirector.luau
~~~

CI also verifies and compiles bundled Luau examples with a pinned official Luau compiler release and checksum. Compilation is syntax evidence; it is not Roblox API-aware type analysis or runtime evidence.

For actual interface acceptance, use Studio Script Analysis, playtest, client/server separation, Device Emulator, Output and physical devices where available. Evidence labels are defined in the skills and QA template.

## Research approach

The skill format follows the Agent Skills progressive-disclosure model: small discovery metadata, one focused instruction file per role, and on-demand references/assets/scripts. Examples used for research include the Roblox UI Designer skill and UI Animation skill listed in **references/REFERENCES.md**. Their useful patterns—explicit triggers, scope ownership, staged routing, context-specific references, motion intent and lifecycle—were adapted rather than copied wholesale.

## Limitations

- A skill cannot create tools, MCP permissions or Studio runtime access that the host does not expose.
- A screenshot, code scan or successful repository CI run cannot prove untested in-game interaction.
- Static regex checks can miss complex syntax and can flag legitimate contextual code.
- Asset listings and CC0/MIT/ISC labels do not replace verification of the exact item, source revision, attribution and Roblox usage permissions.
- The system cannot guarantee error-free output, universal device support or an AAA result on every game. It makes scope, decisions, evidence, regression and recovery explicit.

## Links

- Repository: https://github.com/wanfikri123/MasterOfGuiRoblox
- Release: https://github.com/wanfikri123/MasterOfGuiRoblox/releases/tag/v3.0.0
- Roblox Creator documentation: https://create.roblox.com/docs
- Agent Skills specification: https://agentskills.io/specification
- OpenCode Skills: https://opencode.ai/docs/skills

**Five specialist skills. One decision system. Judge the real result, not the generated code.**

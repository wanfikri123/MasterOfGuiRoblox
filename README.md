# MasterOfGuiRoblox V3.6.0

**A production-oriented Roblox GUI skill system with universal Agent Skills installation.**

MasterOfGuiRoblox gives compatible AI coding agents a five-role workflow for Roblox 2D GUI, UX, motion, Luau engineering and evidence-first adversarial QA. V3.6.0 adds a complete 292-name Roblox Studio MCP tool registry and task-to-tool routing while preserving universal Agent Skills installation across compatible hosts.

## What it installs

The package has exactly five role files:

| Role | Responsibility |
|---|---|
| **master-of-gui-roblox** | Master Operator: capability preflight, intent routing, tool permissions, sequencing, backups and rollback |
| **ui-art-direction** | Player journeys, UX, visual direction, hierarchy, assets and responsive composition |
| **roblox-ui-engineering** | Roblox UI architecture, strict Luau, layout, input, security, lifecycle and performance |
| **motion-feedback** | TweenService motion, tactile feedback, interruption, reduced-motion and cleanup |
| **visual-intelligence** | Five-persona adversarial review, evidence, defects, regressions and acceptance gates |

The master skill is the universal entry point. The four specialist files are bundled internal playbooks loaded by the master when needed. The `metadata.internal: true` flag hides them as separate discoverable skills; it does not make their files optional. The root skill package must retain all four specialist files and every referenced resource. A package validator and a real Vercel Skills CLI installation test verify this. The built-in Python installer can also install all five role folders as separate skills, with a separate resource-resolution test.

## V3.6.0 — evidence-backed judging

- Five personas are five domain responsibilities, not proof of five independent agents. Genuine isolation requires five distinct host-issued session IDs; otherwise use SEQUENTIAL_NOT_INDEPENDENT.
- Every evidence item has an ID, relative path, evidence level and SHA-256. The validator checks existence, path containment and digest integrity.
- E2 visual acceptance requires an actual image artifact. E3 functional acceptance requires executed journey output and reproducible steps.
- Each judge cites evidence, reports findings and a binary gate, supplies remediation, and only then scores canonical categories.
- P0/P1 forces BLOCK. Missing essential evidence forces NOT_VERIFIED. Score arithmetic is mechanically checked.
- The validator cannot prove that a reviewer inspected an artifact or that written observations are truthful.

Validate with `python3 scripts/validate_judgement.py report.json --evidence-root evidence/`.
A structure/integrity PASS is not a Roblox Studio QA PASS.

## V3.6.0 quality and safety upgrade

- **Complete-load gate:** the master must read the selected specialist and required one-hop references. Missing/truncated resources stop all mutation.
- **Safe UI mutation:** exact instance/property allowlists, baseline capture, verified restore route, patch-in-place default and explicit stop conditions for destructive root operations.
- **Game-specific art direction:** visual thesis, inspected game references and three meaningful identity/task decisions before restyling.
- **Anti-slop acceptance:** generic interchangeable templates, fabricated content and decorative noise fail visual QA; E2 render is required for visual approval.
- **Package verification:** the universal CLI package and Python five-skill layout are tested for missing or broken resources.

## Install on 70+ supported AI agents

### Recommended: universal Skills CLI

Requires Node.js 22.20+ and internet access. Run from the game project directory.

~~~bash
npx skills add wanfikri123/MasterOfGuiRoblox --all
~~~

This installs the package to the supported coding agents detected on the machine. The CLI maintains the host registry and native discovery paths. It supports Claude Code, Codex, Cursor, OpenCode, Gemini CLI, GitHub Copilot, Windsurf, Cline, Roo Code, Kiro CLI, Goose, Amp, Antigravity, OpenHands, Junie, Qwen Code, Trae and many more.

For a global user-level installation:

~~~bash
npx skills add wanfikri123/MasterOfGuiRoblox --all -g
~~~

List the skill before installing:

~~~bash
npx skills add wanfikri123/MasterOfGuiRoblox --list
~~~

Check or update installed skills later:

~~~bash
npx skills list
npx skills check
npx skills update
~~~

Choose the agents yourself:

~~~bash
npx skills add wanfikri123/MasterOfGuiRoblox -a claude-code -a codex -a cursor -a opencode -y
~~~

The Skills CLI is the preferred route for newly supported agents because its agent registry and native paths are maintained independently of this repository.

### Built-in Python installer (no Node.js required)

Requires Python 3.11+ only. It supports 70+ target IDs, installs all five role folders plus their shared library, references, assets, templates, examples and scripts directories, and deduplicates agents that share the same native .agents/skills directory.

Install to every built-in native target:

~~~powershell
python scripts/install_skills.py --target all --scope global --dry-run
python scripts/install_skills.py --target all --scope global
~~~

Project-local install to every built-in target:

~~~powershell
python scripts/install_skills.py --target all --scope project --project-root .
~~~

Install to one agent only:

~~~powershell
python scripts/install_skills.py --target codex --scope global
python scripts/install_skills.py --target claude-code --scope project --project-root .
python scripts/install_skills.py --target opencode --scope global
~~~

See every built-in target ID and its install path:

~~~powershell
python scripts/install_skills.py --list-targets
~~~

The installer preflights all source and destination paths, rejects symlink traversal and non-directory parents, and refuses to overwrite existing files unless --force is supplied. Forced replacements use unique timestamped backups and atomic per-file replacement; ordinary caught failures trigger rollback of all touched files. These controls do not provide crash recovery after power loss/process termination or eliminate same-user filesystem races. Read [Installer Security Model](references/INSTALLER-SECURITY.md) before using --force or installing to shared directories.

~~~powershell
python scripts/install_skills.py --target all --scope global --force
~~~

Windows PowerShell can use py -3 instead of python when multiple Python versions are installed. macOS/Linux can use python3.

## Supported Agent Skills hosts

The Vercel Skills CLI maintains the broadest live compatibility registry. The built-in Python fallback contains explicit native paths for the major Agent Skills hosts and shared-directory aliases. This list changes as agents add or alter native skill discovery.

Examples include:

- Anthropic Claude Code.
- OpenAI Codex.
- Cursor and Windsurf.
- OpenCode.
- Google Gemini CLI and Antigravity.
- GitHub Copilot.
- Cline and Roo Code.
- Kiro CLI.
- Goose and Amp.
- OpenHands and Junie.
- Qwen Code, Trae and many additional hosts.

A host must support the open Agent Skills format or read one of the standard skill directories. No installer can make a closed agent load skills when it has no skill-import mechanism. For the live agent IDs and paths, see the [Vercel Skills supported-agent registry](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

## Connect Roblox Studio

The installed skill package does not install Roblox Studio, grant plugin permissions, create MCP tools or connect a Studio session. Connect an authorised Studio integration: MCP server, plugin/automation bridge, project filesystem or other supported tooling. Then ask the agent to inspect its actual tool list and schemas.

Use references/STUDIO-TOOL-CATALOG.md to understand:
- Ribbon tabs: Home, Model, Avatar, UI, Script and Plugins.
- Explorer, Properties, Viewport, Toolbox, Asset Manager, Output, Script Analysis, Command Bar and debugger.
- Developer Console, MicroProfiler, Device Emulator and test modes.
- Test, Test Here, Run, Client/Server, Server & Clients, VirtualInput and Studio-only programmatic testing services.
- Safe call ordering and identity verification when several Studio windows are open.

For LOBBY, JAPAN DIMENSION and NETHER DIMENSION, the agent must enumerate live Studio windows and verify each PlaceId, UniverseId, local file and expected hierarchy before editing. Window order or focus is not proof of place identity.

## Roblox Studio MCP tool registry

V3.6.0 includes a complete catalog of **292 exact tool identifiers** supplied for the Roblox Studio integration. It groups the tools into Studio discovery, DataModel/instances, Luau scripts, UI, animation, assets, Blender/build, environment/lighting/physics, terrain, audio/VFX, runtime/playtest/debug, profiling, project/source-control and Open Cloud/text-chat domains.

- Human-readable routing guide: references/ROBLOX-STUDIO-MCP-TOOL-CATALOG.md
- Machine-readable registry: references/roblox-studio-tool-registry.json

The Master Operator reads the registry and maps each task to a suitable tool chain: identify the Studio session, inspect/read, snapshot, mutate, read back, test, capture evidence and save/verify. It is instructed to use relevant available tools rather than blindly call all 292.

**Important:** the registry records the exact names provided for this project; it does not itself connect an MCP server, grant permissions, or prove that every name is currently exposed. Every AI agent must enumerate its live connected tools and inspect the provider's actual description and argument schema. Missing tools are reported as unavailable instead of being simulated. Extended and camelCase names remain distinct until the provider verifies that their behavior is equivalent.

Before using the skill, connect the Roblox Studio MCP/plugin integration in the target AI agent and make sure the tools appear in that agent's tool list. Installation of the skill alone cannot create that connection.

## Safe UI changes and visual quality

Before changing an existing interface, the agent reads [Safe UI Change Protocol](references/SAFE-UI-CHANGE-PROTOCOL.md). The default is an in-place, allowlisted patch—not deletion and recreation. Structural changes require a verified snapshot and restore route. The agent must preserve working journeys and roll back unexpected regressions.

Visual work must be based on the actual game's screens, world, typography, assets and player journey. A generic dashboard/card layout with a palette swap is not considered original. Visual approval requires a native-size rendered result (E2); interaction approval requires an executed player journey (E3). Missing evidence is NOT VERIFIED.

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

### The five adversarial reviewer perspectives

1. UX, Cognitive Load and Multi-Input Ergonomics.
2. Roblox Layout, Safe Area and Device Resilience.
3. 2D Motion, Tactile Feedback and Interruption Safety.
4. Luau Architecture, Performance and Server Authority.
5. Anti-Slop, Regression and Evidence Integrity.

Each reviewer reports evidence, defects/severity, binary gate verdict, remediation and only then an evidence-linked score. P0/P1 defects force FAIL. Missing evidence is NOT VERIFIED. Five perspectives written by one model are not five independent judges. Independent review requires five isolated contexts with distinct recorded reviewer/session identities. Sequential passes are labelled non-independent, are capped at NOT VERIFIED and produce provisional scores only. A report validator checks evidence references, SHA-256 artifact integrity, all 12 hard gates and score arithmetic; it cannot cryptographically authenticate Studio capture provenance or prove reviewer isolation.

## Databases and references

- assets/ASSET-DATABASE.json — searchable discovery/provenance records with categories, style tags, formats, use cases, source, licence evidence, Roblox permission checks and fallback.
- assets/QUALITY-PATTERN-DATABASE.json — machine-readable GUI, UX, motion, engineering, asset and QA good/bad examples.
- library/GOOD-BAD-PATTERN-DATABASE.md — human-readable diagnoses and retest criteria.
- library/DECISION-ENGINE.md — player, developer, designer, animator, maintainer, accessibility and QA conflict resolution.
- library/PRODUCTION-QUALITY-GATES.md — canonical 100-point rubric and hard acceptance gates.
- references/STUDIO-TOOL-CATALOG.md — Studio panes, services and test modes.
- references/ROBLOX-STUDIO-MCP-TOOL-CATALOG.md and references/roblox-studio-tool-registry.json — 292 exact MCP tool identifiers, task routing and live-schema safety contract.
- templates/SCREEN-REVIEW.md — exact five-persona report contract.
- references/SAFE-UI-CHANGE-PROTOCOL.md — non-destructive edits, scope allowlists, rollback, visual originality and evidence gates.

The asset database is an index, not an asset bundle or blanket licence grant. Every individual asset and Roblox permission still needs verification.

## Static linter

Run against one Luau file or a directory:

~~~bash
python3 scripts/lint_roblox_ui.py path/to/ScreenController.luau
python3 scripts/lint_roblox_ui.py path/to/ui-folder/
~~~

The linter checks missing --!strict on UI-related scripts, server-owned scripts that appear to tween PlayerGui/ScreenGui, deprecated global wait/spawn/delay, unbounded loops, CanvasGroup creation inside loops, tween/connection cleanup, custom button feedback conflicts and suspicious dynamic loader/network patterns.

P0/P1 findings return a failing exit code. P2 findings are review warnings by default; use --strict-warnings to make them fail CI. The linter is a heuristic static scanner, not a Luau parser, type checker, Roblox API validator, security proof or Studio runtime test.

## Verification

From repository root, Python 3.11+:

~~~bash
python3 -m compileall -q scripts tests
python3 -m unittest discover -s tests -v
python3 scripts/validate_repo.py
python3 scripts/validate_skill_package.py .
python3 scripts/lint_roblox_ui.py examples/luau/TweenDirector.luau
~~~

CI also verifies and compiles bundled Luau examples with a pinned official Luau compiler release and checksum. Compilation is syntax evidence; it is not Roblox API-aware type analysis or runtime evidence.

## Limitations

- Agent Skills compatibility depends on the host's actual implementation and supported discovery paths.
- A skill cannot create tools, MCP permissions or Studio runtime access that the host does not expose.
- A screenshot, code scan or successful repository CI run cannot prove untested in-game interaction.
- Static regex checks can miss complex syntax and can flag legitimate contextual code.
- Asset listings and CC0/MIT/ISC labels do not replace verification of the exact item, source revision, attribution and Roblox usage permissions.
- The system cannot guarantee error-free output, universal device support or an AAA result on every game. It makes scope, decisions, evidence, regression and recovery explicit.
- Universal CLI installation is tested against the installed package contents; other hosts may still implement discovery/loading differently.

## Links

- Repository: https://github.com/wanfikri123/MasterOfGuiRoblox
- Latest release: https://github.com/wanfikri123/MasterOfGuiRoblox/releases/tag/v3.6.0
- Vercel Skills CLI: https://github.com/vercel-labs/skills
- Supported agent paths: https://github.com/vercel-labs/skills/blob/main/docs/agents.md
- Agent Skills specification: https://agentskills.io/specification
- Roblox Creator documentation: https://create.roblox.com/docs

**Five production roles. One universal entry skill. Native installation across the Agent Skills ecosystem.**

# Changelog

## [3.5.0] - 2026-12-09

### Fixed
- Added a fail-closed resource-loading contract: the master operator must read selected internal specialists and required one-hop references before mutation; missing package resources stop edits.
- Added a non-destructive UI change protocol with exact instance/property allowlists, verified snapshots, rollback requirements, staged rebuilds and stop-loss triggers.
- Strengthened Art Direction and Visual Intelligence to reject interchangeable template UI, fabricated content and meaningless decoration using observable game-specific criteria.
- Made E2 rendered evidence mandatory for visual approval and E3 interaction evidence mandatory for functional approval.

### Added
- Added `references/SAFE-UI-CHANGE-PROTOCOL.md` as the canonical existing-UI mutation and anti-slop workflow.
- Added an installed-package validator for the universal CLI layout and CI integration that installs the root skill with the Vercel Skills CLI and verifies bundled specialist/reference resources.
- Added exhaustive resource-resolution tests for the built-in Python five-skill installation layout.
- Added hard quality gates for preservation, rollback, game identity and visual originality.

### Changed
- Preserved the five-role architecture, 292 exact tool identifiers, 77 Python installer target IDs, universal Skills CLI entry point and 100-point score weighting.
- Kept specialist playbooks internal to discovery but mandatory as bundled resources of the root skill.
- Preserved V3.2.0 and earlier release tags/artifacts; V3.5.0 is a new quality release.

### Verification
- Full Python compile and unit-test suite.
- Repository/resource-link validation and installed-package validation.
- Real Vercel Skills CLI local-source installation test for OpenCode.
- Installer adversarial tests on Ubuntu, Windows and macOS.
- Pinned official Luau compiler against every bundled Luau example.
- No live Roblox Studio runtime verification is claimed by repository CI.

## [3.2.0] - 2026-12-09

### Added
- Complete Roblox Studio MCP inventory containing 292 exact tool names supplied for this integration, grouped into task domains in a readable catalog and machine-readable JSON registry.
- Master Operator tool-execution contract: discover live capabilities and schemas, map tasks to tools, verify Studio identity, snapshot before risky edits, read back writes and capture real runtime evidence.
- Repository validation and tests that ensure the complete 292-name inventory appears in both catalog formats and is referenced by the root skill.

### Changed
- Updated README and release metadata to explain the difference between a skill's tool registry and a real MCP connection. A listed name is not treated as proof of live availability or permission.
- Preserved all 77 native Python installer targets and universal Agent Skills CLI installation from V3.1.0.

### Preserved
- Exactly five roles, the five-persona QA system, Luau UI linter and existing production-quality gates.
- V3.1.0, V3.0.0 and V2.5.0 releases remain immutable.

## [3.1.0] - 2026-12-09

### Added
- Universal installation through the Vercel Skills CLI, using its maintained registry of 70+ Agent Skills hosts and native discovery paths.
- Built-in Python installer target registry expanded to 70+ IDs, with a deduplicated --target all mode for project and global scopes.
- Installer target listing through --list-targets and multi-directory preflight before any writes.
- Four specialist playbooks marked internal for universal package installation; the master skill remains the single top-level entry point while retaining the complete specialist source and shared references in its package.
- Expanded installer tests for major hosts, shared target paths, install-all behavior, conflict preflight and dry-run safety.

### Changed
- Reworked installation documentation around the universal Agent Skills CLI, while retaining the standard-library-only Python fallback.
- Updated repository validation to enforce the universal installer contract and dynamically validate the active release's metadata.
- Updated the CI validation workflow branding to V3.1.0.

### Preserved
- Exactly five role files and the V3.0.0 five-role architecture.
- The existing 100-point production rubric, UI linter, Studio catalog, asset provenance database and five-persona QA protocol.
- V3.0.0 and V2.5.0 releases remain immutable.

## [3.0.0] - 2026-12-09

### Added
- Three-tier progressive disclosure: compact root operator, four focused specialists and one-hop supporting references.
- Explicit positive/negative trigger descriptions, deterministic intent routing and verified/unverified tool capability tags.
- Roblox Studio tool catalogue covering current ribbon tabs, Explorer, Properties, Toolbox, Asset Manager, Script Editor, Output, Command Bar, Script Analysis, debugger, Developer Console, MicroProfiler, Device Emulator, playtest modes and safe MCP discovery.
- Multi-instance safety contract for distinct open Roblox Studio places.
- Searchable asset database with source, creator, category, style tags, formats, use cases, licence evidence, Roblox permissions, status and fallback fields.
- Machine-readable quality pattern database plus human-readable bad/good GUI, UX, motion, engineering, asset and QA examples.
- Multi-perspective decision engine covering player, designer, animator, developer, maintainer, accessibility and QA.
- Five-persona adversarial judge protocol with evidence-before-score order, P0/P1 binary gates and maximum-three repair iterations.
- Python 3.11+ standard-library Roblox UI linter, installer for common Agent Skills hosts and expanded unit tests.
- Exact five-persona review template and V3.0.0 release pipeline.

### Changed
- Rewrote the five role files with strict ownership boundaries, focused routing, concrete examples and shorter line budgets.
- Added nuanced API guidance for UIFlexItem, ScreenInsets, PreferredInput, CanvasGroup, AutoButtonColor, ScreenGui lifecycle and tween cleanup.
- Clarified that server-side world-object tweens are valid; only server-owned player 2D GUI tweening is flagged.
- Clarified that ResetOnSpawn depends on lifecycle; Sibling Z ordering depends on hierarchy; Linear easing is valid for progress/constant motion; CanvasGroup requires memory/clipping review.
- Added platform-aware skill installation paths and path rewriting so each installed skill resolves its shared references.
- Preserved the existing 100-point quality rubric while requiring evidence-backed reviewer gates.

### Fixed
- Specialist resource references no longer assume that the model loads the entire repository root as a single skill directory.
- Builder self-approval and score-first judging are blocked by the explicit reviewer output contract.
- Asset discovery is no longer just a source-directory list; it now has structured queryable metadata and per-source permission status.

### Preserved
- The five-role architecture and preserve-first/no-regression contract.
- Historical V2.0.0 and V2.5.0 releases remain immutable.
- Existing TweenDirector per-instance tween ownership and cancellation semantics.

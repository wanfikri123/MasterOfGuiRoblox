# Changelog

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

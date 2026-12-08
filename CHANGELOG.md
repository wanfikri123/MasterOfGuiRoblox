# Changelog

## [2.5.0] - 2026-12-08

### Added
- Five-role skill architecture: Master Operator, UI Art Director, Roblox UI Engineer, Motion & Feedback Designer, Visual Intelligence & QA.
- Workflow/handoff, design-system, state/data and accessibility/localisation libraries.
- UI architecture and test-plan templates.
- Official Roblox documentation index for current UI, input, motion, testing, security, asset and performance APIs.
- Luau compile step in CI using a pinned official compiler release and SHA-256 verification.

### Changed
- Reworked the root contract around preserve-first execution, baseline capture, bounded edits and independent acceptance.
- Split design, implementation, motion and QA into distinct specialist contracts.
- Tightened client/server trust, async lifecycle, responsive input, accessibility and asset provenance rules.
- Replaced aesthetic-only judgement with hard acceptance gates and a single 100-point rubric.
- Expanded repository validation to enforce the exact five-skill architecture, design-system schema, asset registry, code example lifecycle and Markdown links.

### Fixed
- TweenDirector key collision between separate target Instances.
- Tween cancellation being mistaken for successful completion.
- Tween connections not being deterministically cleaned up when a target/controller is destroyed.
- Ambiguous scoring/acceptance and insufficient protection against regressions.

### Preserved
- Existing Roblox UI/UX focus.
- V2.0.0 remains available as the historical immutable release.

# Changelog

## [3.6.0] - 2026-12-09
### Fixed
- Five reviewer headings or sequential LLM passes no longer count as five independent judges.
- Sequential/non-isolated reviews are capped at NOT VERIFIED; their scores are provisional.
- Reviewer verdicts, hard-gate PASS results, findings and score entries require evidence IDs.
- UX/motion require E3; layout/anti-slop require E2; engineering requires E1 plus executed tests/compiler evidence.
- Unsupported PASS, duplicate reviewer identities, missing artifacts, hash mismatches, score overages and inconsistent score totals are rejected.
### Added
- Standard-library evidence-locked report validator, SHA-256 artifact checks and adversarial unit tests.
- Fact/hypothesis/not-reproduced distinctions and 12 canonical hard-gate IDs.
### Verification
- Review-report adversarial tests, full Python tests, compile checks, package validation and Luau example compilation.
- No live Roblox Studio runtime verification is claimed by repository CI.

## [3.5.0] - 2026-12-09
### Fixed
- Fail-closed specialist/reference loading; missing resources stop edits.
- Non-destructive UI change protocol with allowlists, snapshots, rollback and stop-loss.
- Game-specific visual direction and anti-slop gates; E2 required for visual approval and E3 for functional approval.
### Added
- Safe UI Change Protocol, installed-package validator, universal CLI installation test and Python resource-resolution tests.
- Hard gates for preservation, rollback, game identity and originality.
### Changed
- Preserved five-role architecture, 292 exact tool identifiers, 77 Python installer targets and universal Skills CLI entry point.
- Internal specialists remain mandatory bundled resources.
### Verification
- Python tests, resource/package validation, Vercel Skills CLI installation, cross-platform installer tests and pinned Luau compiler.
- No live Roblox Studio runtime verification is claimed.

## [3.2.0] - 2026-12-09
### Added
- Complete Roblox Studio MCP inventory of 292 exact tool names, task routing and machine-readable registry.
- Master Operator execution contract for live tool discovery, Studio identity, snapshots, read-back and runtime evidence.
### Preserved
- Five-role architecture, five-persona QA system, Luau linter and production rubric.
- Earlier releases remain immutable.

# Changelog

## [3.6.0] - 2026-12-09

### Fixed
- Replaced persona-count theatre with a distinction between five review responsibilities and genuinely isolated reviewer sessions.
- Sequential reviews must be labelled SEQUENTIAL_NOT_INDEPENDENT; invented identities, sessions, observations, screenshots, logs and consensus are forbidden.
- Added fail-closed E2 render and E3 executed-journey artifact requirements.
- Added evidence-manifest integrity checks, stable finding IDs, severity-to-verdict consistency, canonical score arithmetic and rollback requirements.
- Clarified that validation cannot prove truthful observations or reviewer independence.

### Added
- Added scripts/validate_judgement.py for five-persona reports, evidence files, SHA-256 hashes, canonical categories, arithmetic and verdict consistency.
- Added adversarial tests for missing renders, tampered artifacts, P1 blockers, fake isolation claims and duplicate judges.
- Replaced the screen-review template with an evidence manifest and five domain-specific reviews.

### Verification
- Repository unit tests, judgement-validator adversarial tests and contract validation.
- Python compile checks.
- No live Roblox Studio judgement is claimed by repository CI.

## [3.5.0] - 2026-12-09

### Fixed
- Added fail-closed specialist/reference loading and non-destructive UI mutation gates.
- Strengthened game-specific art direction and anti-slop acceptance.
- Required E2 rendered evidence for visual approval and E3 interaction evidence for functional approval.

### Added
- Added safe UI change protocol and installed-package validation.
- Added universal CLI and Python installer resource-resolution tests.
- Added preservation, rollback, game identity and visual originality gates.

### Verification
- Python compile and unit tests; repository/resource-link validation.
- Vercel Skills CLI local-source installation test for OpenCode.
- Installer adversarial tests on Ubuntu, Windows and macOS.
- Pinned official Luau compiler against bundled examples.
- No live Roblox Studio runtime verification is claimed by repository CI.

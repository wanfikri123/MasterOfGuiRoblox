# Evidence-Backed Adversarial Screen Review

## Candidate identity and review execution
- Overall disposition: BLOCK / REVISE / PASS / NOT_VERIFIED
- Candidate commit / Studio place-build:
- Exact GUI path and player task:
- Reviewer execution: ISOLATED_SUBAGENTS / SEQUENTIAL_NOT_INDEPENDENT
- Isolation proof: five distinct host-issued session IDs, or "not available"
- Baseline/candidate conditions: viewport, orientation, input, UI scale, state, data
- Snapshot and verified restore route:

## Evidence manifest
| ID | Level | Relative artifact path | SHA-256 | Tool/test and exact result |
|---|---|---|---|---|
| | E1/E2/E3/E4/A0/A1 | | | |

E2 requires actual image artifacts. E3 requires executed journey output/trace/recording and exact reproduction steps. E4 identifies emulator or physical hardware. A claim without a verifiable artifact is NOT_VERIFIED.

## Five domain reviews — evidence and findings before score

### 1. UX / Cognitive Load / Multi-Input Ergonomics
- Evidence IDs and exact scope:
- Findings: stable ID, P0–P3, fact/hypothesis, path, impact, evidence IDs:
- Applicable hard gates and verdict: PASS / FAIL / NOT_VERIFIED
- Smallest remediation, owner, preserve constraints and exact retest:
- Score only after above: canonical categories, earned / possible; unassessed categories:

### 2. Roblox Layout / Safe Area / Device Resilience
- Evidence IDs and exact scope:
- Findings:
- Applicable hard gates and verdict:
- Smallest remediation, owner, preserve constraints and exact retest:
- Score only after above:

### 3. 2D Motion / Tactile Feedback / Interruption Safety
- Evidence IDs and exact scope:
- Findings:
- Applicable hard gates and verdict:
- Smallest remediation, owner, preserve constraints and exact retest:
- Score only after above:

### 4. Luau Architecture / Performance / Server Authority
- Evidence IDs and exact scope:
- Findings:
- Applicable hard gates and verdict:
- Smallest remediation, owner, preserve constraints and exact retest:
- Score only after above:

### 5. Anti-Slop / Regression / Evidence Integrity
- Evidence IDs and exact scope:
- Findings:
- Applicable hard gates and verdict:
- Smallest remediation, owner, preserve constraints and exact retest:
- Score only after above:

## Consolidated findings and disposition
| ID | Severity | Exact path/state | Fact or hypothesis | Player impact | Evidence IDs | Owner | Retest/result |
|---|---|---|---|---|---|---|---|

- P0/P1 blockers:
- Failed hard gates:
- Confirmed regressions:
- Unverified journeys/device classes:
- Iterations (maximum three):
- Saved state read back:
- Snapshot/rollback verified:
- Remaining risks:

## Canonical score — only after five gates
Use `library/PRODUCTION-QUALITY-GATES.md`. Do not invent categories or average persona ratings. Report assessed earned / assessed possible and list unassessed categories. Missing evidence is NOT_VERIFIED, not zero or full credit.

## Machine-readable report
Save the complete report as JSON accepted by `scripts/validate_judgement.py`. Include evidence paths and SHA-256 hashes. A validator PASS proves structure and artifact integrity only; it does not prove truthful observations or genuine reviewer independence.

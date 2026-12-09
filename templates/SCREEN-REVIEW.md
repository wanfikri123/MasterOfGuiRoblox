# Evidence-Locked Adversarial Review

Build the evidence package first. Store artifacts under a dedicated evidence directory and generate SHA-256 hashes. Validate with `python scripts/validate_review_report.py report.json --evidence-root ./review-evidence`.

## Overall verdict
- Verdict: FAIL / NOT_VERIFIED / PASS (PASS requires five isolated reviewers)
- Review ID; review mode: independent-subagents / sequential-not-independent
- Place name, PlaceId, UniverseId, build/commit, exact GUI path and player task
- Baseline/candidate viewport, orientation, UI scale, input, state and test data
- Snapshot ID and verified restore route

## Evidence manifest
| ID | Level | Kind | Artifact path | SHA-256 | Capture tool/provider | Capture/session ID | Timestamp | Place/build |
|---|---|---|---|---|---|---|---|---|
| EV-001 | E2 | render | | | | | | |

Every artifact must exist beneath evidence root. E2/E3/E4 require PlaceId, UniverseId and build ID. E2 also requires viewport, orientation, UI scale and state. Mock-ups/descriptions are not Studio render evidence.

## Reviewer execution record
Record actual reviewer IDs/session references; never invent them. Each reviewer sees the same frozen evidence and not the builder's score or other reviews.

| Perspective | Reviewer ID | Provider/session reference | Evidence IDs inspected | Isolation verified |
|---|---|---|---|---|
| UX / Cognitive Load / Multi-Input | | | | |
| Layout / Safe Area / Device Resilience | | | | |
| Motion / Tactile Feedback / Interruption | | | | |
| Luau / Performance / Server Authority | | | | |
| Anti-Slop / Regression / Evidence Integrity | | | | |

Sequential passes must be labelled non-independent and cannot yield overall PASS.

## Five-Persona Gate Table
For each perspective, report evidence first, defects second, gate verdict third, remediation fourth and score last.

## [Defects & Severity]
| ID | Severity | Exact path/state | Evidence IDs | Fact or hypothesis | Player impact | Confidence | Fix/owner/retest |
|---|---|---|---|---|---|---|---|

No evidence ID means invalid finding. Hypotheses must not be reported as confirmed defects.

### P0/P1 blockers

List every P0/P1 with evidence IDs, player impact, owner, repair and retest. Any P0/P1 blocks acceptance.

## Remediation instructions

| Priority | Finding IDs | Smallest safe patch | Owner | Preserve constraints | Retest evidence |
|---|---|---|---|---|---|

## Hard gates
| Gate ID | Gate | PASS / FAIL / NOT VERIFIED | Evidence IDs | Explanation |
|---|---|---|---|---|
| G01-player-outcome | Player outcome and game identity | | | |
| G02-functional-truth | Functional truth and visible controls | | | |
| G03-regression | Existing journeys and regressions | | | |
| G04-luau-lifecycle | Luau/API/lifecycle reliability | | | |
| G05-server-authority | Server authority and data integrity | | | |
| G06-layout-safe-area | Native-size layout and safe area | | | |
| G07-device-input | Device/input coverage | | | |
| G08-accessibility | Accessibility/localisation | | | |
| G09-asset-provenance | Asset provenance/permissions | | | |
| G10-runtime-performance | Runtime errors/performance | | | |
| G11-safe-mutation | Safe mutation/rollback | | | |
| G12-game-identity | Game-specific visual identity | | | |

## Canonical score — after verdicts only
Use `library/PRODUCTION-QUALITY-GATES.md`. Every row needs evidence IDs and rationale. Omit uninspected categories.

| Category | Earned | Possible | Evidence IDs | Rationale |
|---|---:|---:|---|---|
| Visual identity and consistency | | 8 | | |
| Composition and hierarchy | | 10 | | |
| Typography and content | | 7 | | |
| Colour, contrast and iconography | | 7 | | |
| Responsive/device behaviour | | 9 | | |
| Functional interaction and states | | 12 | | |
| Navigation, focus and input | | 8 | | |
| Accessibility and localisation | | 8 | | |
| Motion and feedback | | 6 | | |
| Asset quality and provenance | | 5 | | |
| Code integrity and reliability | | 8 | | |
| Runtime performance | | 5 | | |
| Security and data integrity | | 7 | | |
| **Total assessed** | | **100** | | |

## Final disposition
- Score: earned / assessed possible; provisional if sequential
- P0/P1 blockers; repairs and retest evidence
- Regression status; unverified tests/tools/device coverage
- Rollback status and remaining risks

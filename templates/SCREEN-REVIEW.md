# Screen Review Record

## Baseline identity
- Screen / exact UI path:
- Place revision:
- Player goal and behaviours to preserve:
- Device / viewport / orientation / input / text scale:
- UI state / test data:
- Baseline screenshot/source/log references:
- Pre-existing failures:

## After-change evidence
- Changed files/instances:
- Matched after capture:
- Visual: E0 / E1 / E2 / E3 / E4
- Audio: A0 metadata only / A1 actually heard / not applicable
- Static/type checks and Studio tests actually run:
- Unverified states/tools:

## No-regression gate
- [ ] Core paths that passed before still pass
- [ ] No feature/state disappeared
- [ ] No new Output or Script Analysis errors/warnings
- [ ] No material layout, accessibility or performance regression
- [ ] Shared components/data contracts remain intact
- [ ] Snapshot/rollback path verified

## Defects
| ID | P0–P3 | Evidence/path | Player impact | Cause/hypothesis | Fix | Backup ID | Retest/result |
|---|---|---|---|---|---|---|---|

## Canonical score
Use `library/PRODUCTION-QUALITY-GATES.md`; a score cannot override a hard gate.

| Category | Earned | Possible | Evidence / uncertainty |
|---|---:|---:|---|
| Identity/cohesion | | 10 | |
| Hierarchy/composition | | 12 | |
| Responsive layout | | 12 | |
| Typography/content | | 8 | |
| Colour/assets/contrast | | 8 | |
| Interaction/states | | 12 | |
| Navigation/input/flow | | 10 | |
| Motion/feedback | | 8 | |
| Accessibility/localisation | | 8 | |
| Performance/reliability | | 6 | |
| Security/data integrity | | 6 | |
| **Total assessed** | | **100** | |

- Verdict: BLOCK / REVISE / PASS / NOT VERIFIED
- Confidence:
- Hard-gate failures / P0/P1 blockers:
- Highest-value fixes:
- Regression results:

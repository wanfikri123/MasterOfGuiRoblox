# Screen Review and Regression Record

## Baseline identity
- Screen / exact UI path:
- Place/build revision:
- Player goal and feature behaviour to preserve:
- Owner/controller/data source:
- Viewport / orientation / device / input / text scale:
- UI state / test data:
- Baseline capture/source/log reference:
- Pre-existing defects:

## After-change record
- Changed instances/files:
- Design/implementation rationale:
- Matched after capture:
- Runtime modes and exact tests:
- Output/Script Analysis before and after:
- Performance measures before and after, where available:
- Unverified states/tools:

## Evidence
- Visual: E0 / E1 / E2 / E3 / E4
- Audio: A0 metadata only / A1 actually heard / not applicable
- Static/type check:
- Studio runtime / interaction / device checks:

## No-regression gates
- [ ] All previously passing core paths still pass
- [ ] No feature/state silently removed
- [ ] Data contracts, save formats and navigation preserved
- [ ] Shared components and neighbouring screens checked
- [ ] No new relevant Output/Script Analysis errors/warnings
- [ ] No material visual/accessibility/performance regression
- [ ] Snapshot and rollback route verified
- [ ] Saved state read back

## Defects
| ID | P0–P3 | Exact path/evidence | Player impact | Cause/hypothesis | Fix | Snapshot | Retest/result |
|---|---|---|---|---|---|---|---|

## Canonical score
Use library/PRODUCTION-QUALITY-GATES.md. Score cannot override hard gates.

| Category | Earned | Possible | Evidence / uncertainty |
|---|---:|---:|---|
| Visual identity and consistency | | 8 | |
| Composition and hierarchy | | 10 | |
| Typography and content | | 7 | |
| Colour, contrast and iconography | | 7 | |
| Responsive/device behaviour | | 9 | |
| Functional interaction and states | | 12 | |
| Navigation, focus and input | | 8 | |
| Accessibility and localisation | | 8 | |
| Motion and feedback | | 6 | |
| Asset quality and provenance | | 5 | |
| Code integrity and reliability | | 8 | |
| Runtime performance | | 5 | |
| Security and data integrity | | 7 | |
| **Total assessed** | | **100** | |

- Verdict: BLOCK / REVISE / PASS / NOT VERIFIED
- Confidence:
- Hard-gate failures / P0-P1 blockers:
- Fixes / rollback:
- Remaining risks and unknowns:

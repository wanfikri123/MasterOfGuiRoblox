# GUI Visual Intelligence Lab

Load for screenshot audits, frame reviews, A/B comparison or visual regression.

## Capture protocol
Record device class, viewport, orientation, input mode, UI state, text scale, build/revision and capture conditions. Compare matched captures only.

## Inspect
1. Whole-screen hierarchy and visual identity.
2. Alignment, grid, spacing, negative space and optical balance.
3. Typography, contrast, truncation, wrapping and localisation.
4. Icon meaning, component consistency, affordance and state coverage.
5. Safe areas, touch reach, focus order and responsive rearrangement.
6. Animation start/keyframes/mid/end, interruption, readability and skip.
7. Interaction and runtime only when actually tested.

## Score /100
Identity 10; hierarchy 10; composition 8; typography 8; colour/assets 7; usability 10; interaction 8; responsiveness 10; motion 8; accessibility 7; performance 7; technical/security 7. Score with evidence; mark unknowns unverified.

## Defect record
| Field | Required |
|---|---|
| ID/severity | Stable ID; P0 blocker / P1 major / P2 moderate / P3 polish |
| Evidence | Screenshot region, frame/time, code path or test |
| Impact | Player consequence |
| Cause | Confirmed or hypothesis |
| Fix | Specific correction |
| Retest | Exact state/device/action |

## Comparison
Compare same content, viewport, state and scale. Explain trade-offs; don't prefer novelty over clarity. No defensible winner is a valid result.

## Verdict
BLOCK / REVISE / PASS. Report total, unverified categories, top three fixes, confidence and residual risks. Critical defects block release regardless of score. Never claim AI authorship from appearance; report observable template-like defects only.

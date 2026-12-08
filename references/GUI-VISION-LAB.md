# GUI Visual Intelligence Lab

Use with `skills/visual-intelligence/SKILL.md`. This is a capture/inspection checklist, not a second scoring system. The canonical rubric is `library/PRODUCTION-QUALITY-GATES.md`.

## Capture contract

Record place/build revision, exact UI path, viewport, orientation, device/input, text scale, state, test data and capture conditions. Capture matching before/after conditions. Preserve baseline evidence before edits.

## Inspect

1. **Identity:** genre fit, visual thesis, material language, consistent asset/icon family.
2. **Hierarchy:** primary task, focal point, grouping, negative space and reading order.
3. **Geometry:** grid, baselines, spacing, alignment, optical balance, clipping and overlap.
4. **Typography/content:** native-size legibility, wrapping, long names, numbers, localisation and meaningful copy.
5. **Colour/assets:** contrast over real gameplay, status semantics, recognisable silhouettes and actual asset quality.
6. **Interaction:** affordance, focus, selected/disabled/loading/error/success states, hit target and input parity.
7. **Adaptation:** safe areas, topbar, aspect ratios, touch-control zones and composition changes.
8. **Motion:** purpose, origin, continuity, timing, interruption, reduced motion and final state.
9. **Runtime:** only claim behaviour that was actually executed and checked.
10. **Audio:** distinguish metadata/source inspection from actual playback heard in context.

## Comparison

Compare same content, viewport, state, input and scale. Explain player-impact trade-offs; do not choose novelty over clarity. No defensible winner is valid. Avoid "AI-generated" judgements—record observable template-like defects and why they harm the experience.

## Defect record

| Field | Required |
|---|---|
| ID/path | Stable ID and exact hierarchy path |
| Severity | P0/P1/P2/P3 |
| Evidence | Capture region, frame/time, source path or test |
| Impact | Player consequence and frequency |
| Cause | Confirmed cause or explicit hypothesis |
| Fix | Specific correction and backup ID |
| Retest | Exact viewport/state/input/action |
| Result | Pass / fail / not verified |

## Verdict

Use **BLOCK / REVISE / PASS** and the canonical quality-gate rubric. Report evidence E0–E4, audio A0/A1, score/denominator, unverified categories, P0/P1 blockers, top fixes and residual risk. A critical defect blocks PASS regardless of numeric score.

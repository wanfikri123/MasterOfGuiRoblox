# GUI Visual Intelligence Lab

Companion checklist for Visual Intelligence. The canonical quality score and hard gates live only in library/PRODUCTION-QUALITY-GATES.md.

## Capture contract

Record place/build revision, exact UI path, screen goal, viewport dimensions, orientation, device/emulator, input mode, text/UI scale, state, test data and capture conditions. Save baseline evidence before editing. Capture the same state after editing. Never compare different viewports or data without declaring the difference.

## Inspection passes

1. **Identity:** genre fit, visual thesis, material language, coherent typography/icon/asset family.
2. **Hierarchy:** player task, primary action, focal point, reading order, grouping and negative space.
3. **Geometry:** grid, baselines, spacing, optical alignment, clipping, overlap and touch zones.
4. **Content:** native-size legibility, wrapping, long names, numbers, localisation and truthful copy.
5. **Colour/assets:** contrast over live gameplay, semantic states, silhouette and actual quality.
6. **Interaction:** affordance, focus, selected/disabled/loading/error/success states, hit target and input parity.
7. **Adaptation:** safe areas, topbar, aspect ratios, orientation and composition changes.
8. **Motion:** purpose, origin, timing, interruption, retarget, reduced motion and final state.
9. **Runtime:** behaviour only when actually executed and checked.
10. **Audio:** metadata/source inspection versus playback actually heard in context.
11. **Code:** changed diff, type/Script Analysis, nil safety, async races, event cleanup and server trust.
12. **Regression:** preserved paths, shared components, data contracts, output messages and performance.

## Comparison rules

Compare identical content, viewport, orientation, input, state and scale. State the player impact of trade-offs. Do not choose novelty over clarity. “Preserve current design” is a valid recommendation.

## Defect record

| Field | Required |
|---|---|
| ID/path | Stable ID and exact hierarchy path |
| Severity | P0/P1/P2/P3 |
| Evidence | Capture/frame, source path or executed test |
| Impact | Player consequence, frequency and exposure |
| Cause | Confirmed cause or labelled hypothesis |
| Fix | Specific change and snapshot ID |
| Retest | Exact viewport/state/input/action |
| Result | Pass / fail / not verified |

## Verdict

Use BLOCK / REVISE / PASS / NOT VERIFIED. Report coverage, evidence E0–E4 and A0/A1, score/denominator, hard-gate results, blockers, regressions, fixes and unknowns. One screenshot, one client mode or a successful static scan cannot certify the whole experience.

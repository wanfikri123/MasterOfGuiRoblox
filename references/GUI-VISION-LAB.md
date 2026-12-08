# GUI Visual Intelligence Lab

Load only for screenshot audits, animation review, visual comparison or regression testing.

## Inspection protocol
1. Record viewport dimensions, device class, input mode, UI state and capture conditions.
2. Inspect full screen, then hierarchy, spacing/alignment, type, contrast, icon clarity, affordance, consistency and clipping.
3. Inspect critical controls in default/hover/pressed/selected/disabled/loading/error states.
4. For animation, sample start, key transitions, midpoint and end; check easing, continuity, readability, interruption and skip behavior.
5. Compare variants only at matched viewport, content, state and scale.
6. Check narrow/wide, portrait/landscape, text expansion, safe areas and controller focus.
7. Separate visual observations from code/runtime assumptions.

## Defect format
| Field | Required |
|---|---|
| ID | Stable short ID |
| Severity | P0 blocker / P1 major / P2 moderate / P3 polish |
| Evidence | Screenshot region, frame/time or code location |
| Impact | What the player experiences |
| Cause | Confirmed or hypothesis |
| Fix | Concrete change |
| Retest | Exact state/device to verify |

## Score report
- Overall: weighted score /100; state unverified categories.
- Category: score, evidence, defect IDs.
- Verdict: block / revise / pass.
- Top fixes: maximum three, ordered by impact.
- Comparison: winner and trade-offs, or no defensible winner.
- Confidence: high/medium/low with reason.

## Rules
Never infer responsiveness from one screenshot. Never infer working interaction from appearance. Never infer performance from static images. Never call an image AI-generated solely from visual style; report observable template-like defects instead. Preserve original captures and compare before/after under matched conditions.

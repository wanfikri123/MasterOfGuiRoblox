# Production Quality Gates

This is the single acceptance authority. Use it as a release gate, not a design template. A score cannot override a failed hard gate.

## Baseline and scope

Before modifying an existing screen/system, record place revision, exact UI paths, working journeys, relevant source/data contracts, baseline render, viewport/input/text scale/test data, existing Output/Script Analysis messages and available performance measures. Separate pre-existing defects from new defects. For new features, map untouched neighbours and integration boundaries.

After changes, repeat baseline conditions. Different viewport, state or data means the comparison is inconclusive.

## Hard gates

Every applicable gate must pass. Missing required evidence means NOT VERIFIED, not PASS.

1. **Player outcome:** solves the requested task and fits the game's identity.
2. **Functional truth:** every visible control performs its action; pending, success, rejection, cancel, retry, purchase and progress reflect authoritative state. No fake progress, fabricated data or placeholder flows.
3. **No regression:** passing journeys, feature parity, contracts, save formats, shared components and input routes remain intact.
4. **Code integrity:** changed Luau has no introduced syntax/type/Script Analysis errors; APIs are valid; async work is guarded; events/tweens are cleaned; errors handled at real boundaries.
5. **Security/data:** server validates client requests; purchases, currency, inventory, rewards, progression and permissions are authoritative. No unexplained loaders, backdoors, credential collection or data export.
6. **Visual usability:** no critical clipping, overlap, unreadable text, blocked targets, lost focus, safe-area collision or deceptive hierarchy.
7. **Responsive/input:** intended device classes and input modes remain usable; text expansion and supported orientations are tested.
8. **Accessibility:** focus, labels, non-colour status and reduced-motion behaviour are considered within platform capabilities.
9. **Asset rights:** shipped assets have verified source, creator, exact usage licence/permission, attribution and valid Roblox IDs.
10. **Runtime/performance:** no new relevant errors, leaks, runaway loops or material performance regression. Measure where tools permit.

Any P0/P1 or failed hard gate means BLOCK regardless of score. Missing essential evidence means NOT VERIFIED. Repository CI is not a Studio runtime test.

## Anti-template and anti-slop review

Judge observable craft, not presumed authorship. Reject genre-blind repeated templates; identical cards for unrelated data; random icon families; inconsistent type/spacing/stroke; fabricated stats/prices/loot/odds/timers; filler copy; placeholder assets; dead controls; meaningless effects; unreadable contrast; and interfaces that only look interactive.

Generated assets/code are not automatically defective. Judge fit, clarity, rights, correctness and player impact. Do not redesign only to demonstrate originality.

## Visual and UX criteria

**Identity:** visual thesis fits genre, world and established style.

**Hierarchy:** player goal and primary action are clear; secondary data is scannable; critical information is not obscured.

**Composition:** grid, spacing, alignment, grouping, focal point and negative space are deliberate.

**Content:** native-size readability; long/localised values wrap safely; units, prices, odds and limits are truthful.

**Colour/icons:** contrast survives gameplay backgrounds; status has non-colour cues; icon family is coherent.

**Responsive design:** layout recomposes; safe areas, topbar, control zones, aspect ratios and text scaling are tested.

**Interaction:** applicable idle/hover/pressed/focused/selected/disabled/loading/empty/locked/success/error states; real action, cancel, retry and return work.

**Navigation/input:** back/close and focus restoration work; intended touch, mouse/keyboard and gamepad routes work.

**Motion/audio:** purposeful motion, interruption, reduced-motion fallback and cleanup; audio balanced and non-fatiguing. Listening claims require actual playback.

## Canonical score /100

| Category | Points |
|---|---:|
| Visual identity and consistency | 8 |
| Composition and hierarchy | 10 |
| Typography and content | 7 |
| Colour, contrast and iconography | 7 |
| Responsive/device behaviour | 9 |
| Functional interaction and states | 12 |
| Navigation, focus and input | 8 |
| Accessibility and localisation | 8 |
| Motion and feedback | 6 |
| Asset quality and provenance | 5 |
| Code integrity and reliability | 8 |
| Runtime performance | 5 |
| Security and data integrity | 7 |
| **Total** | **100** |

Score only categories with evidence. Report earned/possible, unverified categories and confidence. Missing evidence is not zero. Bands: 90–100 production candidate; 80–89 strong; 70–79 revise; below 70 major repair. Bands never override gates.

## Defects and verdict

- **P0 Critical:** exploit/backdoor, data loss, purchase/security flaw or experience-wide blocker.
- **P1 Major:** primary journey blocked, core screen unusable, major regression or intended-device inaccessibility.
- **P2 Moderate:** common confusion, broken secondary path or meaningful accessibility/responsive failure.
- **P3 Polish:** minor spacing, alignment, copy, timing or consistency.

Prioritise severity × frequency × player impact × exposure. Record stable ID, exact path, severity, matched evidence, player consequence, confirmed cause or labelled hypothesis, fix, snapshot ID, retest and result.

**BLOCK:** P0/P1, failed hard gate or regression. **REVISE:** issues prevent acceptance. **PASS:** all applicable gates pass with sufficient evidence. **NOT VERIFIED:** evidence/tools insufficient.

Final report: scope/omissions, baseline, changes, tests/modes, evidence, score/denominator, gate results, defects, regressions, rollback status and unknowns.

# Production Quality Gates

Use this as a release gate, not an aesthetic template. Score evidence, not confidence or visual flash. **A high score never overrides a failed hard gate.**

## Baseline and no-regression gate

Before changing an existing screen/system, record its revision, source/hierarchy, working journeys, visual baseline, relevant Output/Script Analysis messages and available performance measures. Mark pre-existing failures separately. Choose the exact same viewport, state, input and test data for the after-check.

A change must improve a stated player outcome without breaking preserved behaviour. Keep a known-good screen when it already serves its task. Do not perform a full redesign or architecture rewrite for style preference alone. Prefer small, reversible diffs.

**Stop and repair/rollback** if a previously passing core flow fails, a feature/state disappears, data contracts change unintentionally, layout/legibility worsens, new runtime errors appear, or performance materially regresses. Do not continue layering changes over an unresolved regression. If baseline or after-testing is unavailable, label the result **NOT VERIFIED**; do not issue PASS.

## Hard acceptance gates

All applicable gates must pass:

1. **Functional correctness:** every visible control has a real action; state/feedback reflects the result; pending, success, rejection, cancellation and retry are truthful. No mock values, fake progress or placeholder flows.
2. **Code integrity:** changed Luau has no introduced syntax/type/Script Analysis errors; valid APIs/properties; clear state ownership; guarded async work; no leaked events/tweens or duplicate actions. Static regex checks alone do not satisfy this gate.
3. **Regression:** all affected previously passing core paths still pass. Unrelated screens, shared components, data contracts and input paths remain intact.
4. **Security/data:** server validates client requests; purchases, currency, inventory, rewards and permissions are server/platform-authoritative. No unexplained loader, backdoor or data export.
5. **Visual usability:** no critical clipping, overlap, unreadable text, blocked hit targets, lost focus, safe-area collision or deceptive hierarchy.
6. **Responsive/accessibility:** intended device/input modes remain usable; status is not colour-only; text expansion and reduced-motion needs are considered.
7. **Assets:** shipped assets have verified source, creator, exact usage licence, attribution and valid IDs. An asset catalogue is not permission to ship.
8. **Runtime/performance:** no new relevant Output errors/warnings, leaks, runaway loops or material performance regression. Measure with supported tools; do not guess.

P0/P1, any failed hard gate or a regression means **BLOCK**. Missing tools/evidence means **NOT VERIFIED**, not PASS. A repository validator is not a Studio test.

## Coverage inventory

List every project-owned ScreenGui, SurfaceGui, BillboardGui and relevant runtime state: source/template, trigger, owner, dependencies, navigation, target device/input and conditional variants. Cover HUD, menus, navigation, shop, inventory, progression, rewards, dialogue, onboarding, settings, notifications, prompts, loading/empty/error and gameplay overlays. Exclude Roblox-owned CoreGui. Find duplicate, orphaned, unreachable, permanently hidden and device-specific screens.

## Anti-template / anti-slop review

Judge outcomes, not presumed AI authorship. Reject defects with evidence: genre-blind repeated layouts, copy-pasted cards, random/mismatched icons, fabricated stats/prices/loot, filler copy, decorative effects without purpose, inconsistent type/spacing, placeholder assets or controls that only look interactive. Generated assets are not automatically defective, but they must fit art direction and pass quality, provenance and usage-rights checks. Never invent player data or game status.

## Visual and UX criteria

**Art direction:** coherent visual thesis; purposeful palette, shape, depth, typography, icon family and motion.

**Hierarchy:** obvious primary task, dominant focal point, scannable secondary information, consistent grid and no critical occlusion.

**Content:** native-size readability; robust wrapping/localisation; truthful units, prices, odds and limits; useful empty/error/recovery copy.

**Cross-device/accessibility:** responsive re-composition, safe areas/topbar, reachable touch targets, keyboard/gamepad focus, non-colour status, text scaling and reduced motion.

**Interaction:** open → action → result/failure → close/back → return; applicable idle/hover/pressed/focused/selected/disabled/loading/success/error states; no dead controls, fake progress, focus traps, deceptive purchases or stale async overwrite.

**Motion/audio:** purposeful motion with deterministic interruption/cleanup and reduced-motion alternative; frequent actions remain immediate. Audio is balanced and non-fatiguing; heard claims require actual playback.

## Score /100

| Category | Points |
|---|---:|
| Identity/cohesion | 10 |
| Hierarchy/composition | 12 |
| Responsive layout | 12 |
| Typography/content | 8 |
| Colour/assets/contrast | 8 |
| Interaction/states | 12 |
| Navigation/input/flow | 10 |
| Motion/feedback | 8 |
| Accessibility/localisation | 8 |
| Performance/reliability | 6 |
| Security/data integrity | 6 |
| **Total** | **100** |

Score only categories with evidence. Show assessed/possible points, unverified categories and confidence; missing evidence is not zero. 90–100 polished candidate; 80–89 strong; 70–79 revise; below 70 major repair. Bands do not override hard gates or blockers.

## Defects and verdict

- **P0 Critical:** exploit/backdoor, data loss, purchase/security flaw, unrecoverable UI or experience-wide blocker.
- **P1 Major:** primary flow blocked, core screen unusable, major regression or intended-device inaccessibility.
- **P2 Moderate:** confusing/common failure, broken secondary flow or meaningful responsiveness/accessibility gap.
- **P3 Polish:** minor spacing, alignment, timing or consistency defect.

Prioritise severity × frequency × player impact × exposure. Record stable ID/path, severity, matched evidence, player impact, confirmed cause or labelled hypothesis, fix, snapshot ID, retest and result.

Final report: coverage, preserved baseline, changes, E0–E4 visual evidence, A0/A1 audio evidence, score/denominator, hard-gate results, P0–P3, regression results and unknowns.

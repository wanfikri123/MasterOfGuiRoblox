# Production Quality Gates

Use for acceptance, not as an aesthetic template. Score evidence, not confidence or visual flash.

## Coverage inventory

List each user-owned ScreenGui, SurfaceGui, BillboardGui and runtime state: source/template path, trigger, owner, dependencies, open/close route, target device/input and conditional variants. Cover HUD, menus, navigation, shop, inventory, progression, rewards, dialogue, onboarding, settings, notifications, prompts, loading/empty/error and gameplay overlays. Exclude Roblox-owned CoreGui. Distinguish source templates from runtime clones; find orphaned, duplicate, unreachable and permanently hidden surfaces.

## Acceptance gates

**Art direction:** one coherent visual thesis; purposeful palette, shape, depth, typography, icon family and motion. Reject arbitrary gradients/glows, random radii, mismatched icon sets, generic dashboard/card stacks, emoji-as-production-icons and decorative clutter when they impair identity or clarity. Do not infer AI authorship.

**Hierarchy:** primary player task is obvious; one dominant focal point; secondary information is scannable; consistent alignment/spacing; no critical content obscured by gameplay, overlays, safe areas or controls.

**Content:** readable native-size type; robust wrapping/truncation/localisation; realistic data; clear units/prices/odds/limits; meaningful empty/error/recovery copy.

**Cross-device/accessibility:** responsive re-composition, not uniform shrinking; safe areas and topbar respected; touch targets reachable; keyboard/gamepad selection works; no colour-only status; text scaling and reduced motion supported.

**Interaction:** full open → action → result/failure → close/back → return journey; appropriate idle/hover/pressed/focused/selected/disabled/loading/success/error states; no dead controls, fake progress, focus traps, deceptive purchase states or stale async overwrite.

**Motion/audio:** motion has a purpose, deterministic interruption/cleanup and reduced-motion fallback; frequent actions remain immediate. Audio cues are intentional, balanced and non-fatiguing; heard claims require actual playback.

**Reliability/security:** no leaked connections, runaway loops, expensive full-tree rebuilds, unsafe client authority, unvalidated remotes or shipped unlicensed assets.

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

Score only categories with sufficient evidence. Show assessed points/possible points, unverified categories and confidence; missing evidence is not zero. 90–100 polished candidate; 80–89 strong; 70–79 revise; below 70 major repair. These bands never override blockers.

## Severity and verdict

- **P0 Critical:** exploit/backdoor, data loss, purchase/security flaw, unrecoverable UI or experience-wide blocker.
- **P1 Major:** primary flow blocked, core screen unusable, major regression or target-device inaccessibility.
- **P2 Moderate:** confusing/common failure, broken secondary flow, meaningful responsiveness/accessibility gap.
- **P3 Polish:** minor spacing, alignment, timing or consistency defect.

Prioritise severity × frequency × player impact × exposure. Any confirmed P0/P1 means **BLOCK**, whatever the score. Otherwise use **REVISE** or **PASS** based on evidence and acceptance.

For each defect record: stable ID/path, severity, capture/test evidence, player impact, confirmed cause or hypothesis, fix, snapshot ID, retest condition and result. Final report lists coverage, E0–E4 visual evidence, A0/A1 audio evidence, score/denominator, P0–P3, regression results and unknowns.

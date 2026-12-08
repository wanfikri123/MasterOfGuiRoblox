# Production Quality Gates

A reusable acceptance system for Roblox interface production. Use it for new screens and full audits of released/near-complete games. These are evidence gates, not a style template.

## 1. Audit inventory

Enumerate all user-owned UI roots and record: stable path, class, source/template, launch trigger, destination/close path, owner script, data dependencies, visible states, supported devices and input modes. Inspect StarterGui templates and runtime PlayerGui instances; include project-owned SurfaceGui and BillboardGui surfaces in Workspace and other known containers. Include HUD, navigation, menus, shop, inventory, loadout, rewards, progression, onboarding, dialogue, settings, notifications, interaction prompts, loading, empty and error states.

Do not edit Roblox-owned CoreGui. Distinguish source templates from runtime clones and do not mistake duplicate runtime instances for intentional screens. Find screens that are unreachable, orphaned, duplicated, permanently hidden or only visible after a conditional action.

## 2. Evidence levels

Assign each screen a visual/interaction evidence level and report audio evidence separately:

| Level | Meaning |
|---|---|
| E0 — Not inspected | No useful evidence collected |
| E1 — Source inspected | Hierarchy, properties and scripts read |
| E2 — Render inspected | Actual Studio/runtime screenshot reviewed |
| E3 — Interaction tested | Primary and failure paths executed |
| E4 — Device verified | Tested on the relevant device emulator/runtime and input mode |
| A0 — Metadata only | Sound tree/properties read; audio was not heard |
| A1 — Audio listened | Actual audio preview/playback heard in context |

Visual evidence levels E0–E4 are cumulative only when the underlying checks were performed. A source read is not a screenshot; a screenshot is not an interaction test. Audio evidence is separate: A0 means metadata/source inspection only; A1 means actual playback was heard in context. Reading SoundId is never A1. State viewport, orientation, input mode, UI state, build/revision and capture conditions.

## 3. Design and UX gates

**Identity and art direction**
- One clear visual thesis per game/interface system; screen-specific variation remains coherent.
- Palette, shape, depth, typography, icon family and motion all have semantic jobs.
- Use original/licensed assets with recorded provenance. Check assets at their actual display size.
- Reject arbitrary gradients, noisy glows, random radii, generic dashboard/card stacks, mismatched icons, emoji used as production iconography, decorative clutter and filler copy when they weaken clarity.
- Do not infer AI authorship. Judge observable craft and player impact.

**Hierarchy and composition**
- The primary task is immediately identifiable.
- One dominant focal point; secondary information is grouped and scannable.
- Consistent grid, spacing, baseline and optical alignment.
- Important content survives bright/dark and visually busy gameplay backgrounds.
- No critical text or controls hidden behind overlays, topbar, safe areas or touch controls.

**Typography, content and localisation**
- Display, heading, body, label and numeric roles are intentional and consistent.
- Text is readable at native device size; no clipping, unexpected wrap, truncation or unstable number width.
- Long player/item names, pluralisation, currency, translated copy and missing values are handled.
- Labels describe outcomes; empty/error copy says what happened and what action is available.

**Responsive behaviour and accessibility**
- Adapt composition for target phone, tablet, desktop and console; do not uniformly shrink a desktop layout.
- Test portrait/landscape as relevant, extreme aspect ratios, safe-area insets and Roblox topbar overlap.
- Touch targets are comfortably usable and outside thumbstick/jump zones.
- Keyboard/gamepad focus and selection order are deterministic; hover is never the only cue.
- Status is not conveyed by colour alone. Respect text scale and reduced-motion preferences.

**Interaction and flow**
- Every control has meaningful idle, hover, pressed, focused, selected, disabled, loading, success and error states where applicable.
- Complete open → action → success/failure → close/back → return-to-context paths.
- Test rapid re-entry, spam, cancellation, double input, stale async results, respawn, reconnect and server rejection.
- No dead controls, fake progress, misleading purchase success, focus traps or unhandled state.

**Motion and audio**
- Each transition improves feedback, orientation, hierarchy, continuity, pacing or delight.
- Enter/exit states, interruption, retargeting, cleanup and reduced-motion fallbacks are deterministic.
- Motion does not delay repeated actions or hide weak layout.
- UI sounds reinforce action and are not fatiguing; check actual levels, clipping, overlap, timing and asset availability when playback is available.

**Performance and reliability**
- No per-frame full-tree rebuilds, unbounded loops, leaked connections, orphaned instances or unnecessary large CanvasGroup effects.
- Hidden UI pauses decorative loops. Async updates cannot overwrite a newer screen state.
- Valuable state and purchases are server-authoritative; remotes validate data, context and rate.

## 4. Score /100

Score only categories with sufficient evidence. Report the inspected denominator and list unverified categories; never treat missing evidence as a zero or quietly claim a complete 100-point score.

| Category | Points |
|---|---:|
| Visual identity and cohesion | 10 |
| Information hierarchy and composition | 12 |
| Layout and responsive behaviour | 12 |
| Typography and content | 8 |
| Colour, contrast and asset craft | 8 |
| Interaction and state completeness | 12 |
| Navigation, input and flow | 10 |
| Motion and feedback | 8 |
| Accessibility and localisation | 8 |
| Performance and reliability | 6 |
| Security and data integrity | 6 |
| **Total** | **100** |

Interpretation: 90–100 = polished candidate; 80–89 = strong, with specific remaining work; 70–79 = revise; below 70 = major redesign or repair. These bands never override severity gates. Any confirmed P0/P1 defect blocks a PASS regardless of score. A low-confidence score must be labelled provisional.

## 5. Defect severity and remediation order

- **P0 — Critical:** exploit/backdoor, data loss, purchase/security vulnerability, unrecoverable UI failure or experience-wide blocker. Contain immediately and preserve evidence.
- **P1 — Major:** primary journey blocked, important screen unusable, controls inaccessible on a target device, or major regression.
- **P2 — Moderate:** confusing hierarchy, common visual defect, broken secondary path, meaningful responsiveness or accessibility gap.
- **P3 — Polish:** minor spacing, alignment, timing or decorative inconsistency.

Prioritise severity × frequency × player impact × exposure. Fix P0/P1 first, then high-impact P2, then P3. Make bounded changes, run focused and regression tests, and capture a matching after-state. Do not silently defer confirmed in-scope defects.

## 6. Standard review record

For each defect record:

| Field | Value |
|---|---|
| ID / Screen | Stable ID and exact hierarchy path |
| Severity | P0–P3 |
| Evidence | Screenshot region, source path, test step or audio capture |
| Player impact | What the player experiences |
| Cause | Confirmed cause or explicit hypothesis |
| Fix | Specific change and backup/snapshot ID |
| Retest | Exact device, state and action |
| Result | Pass / fail / not verified |

Final verdict: **BLOCK / REVISE / PASS**. Include score and denominator, evidence level, all P0/P1 items, top remaining fixes, regressions checked and unverified areas. A PASS means the declared scope was actually inspected and all release gates passed; it does not mean every possible device or state was tested.

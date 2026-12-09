# Multi-Lens Decision Engine

Unite player, designer, animator, developer, maintainer, accessibility and QA perspectives without sacrificing working systems.

## Seven inspection scales
1. Experience/place and identity.
2. Player journey: entry, orientation, decision, action, pending, result, recovery and return.
3. Screen hierarchy, density, safe areas and responsive composition.
4. Component API, variants, state, ownership, focus, layout and lifecycle.
5. Element bounds, anchor, alignment, label, icon, contrast, hitbox and layer.
6. Transition trigger, purpose, timing, easing, cancellation and reduced motion.
7. Runtime DataModel, API validity, authority, async, cleanup, security, memory and performance.

## Perspective contract
| Perspective | Ask | Reject when |
|---|---|---|
| Player | Is goal/action/cost/status/recovery clear at real speed? | Guessing or false feedback |
| Experienced player | Are frequent actions fast and unobtrusive? | Slow or noisy actions |
| Designer | Does hierarchy/type/icon/material fit the game? | Arbitrary or copied choices |
| Animator | Does motion communicate and settle? | Delays or desynchronises input |
| Developer | Is implementation correct, typed and testable? | Invalid APIs, hidden coupling, leaks |
| Maintainer | Can future changes be safe and consistent? | Duplicated tokens/one-off overrides |
| Accessibility | Do intended input modes/preferences work? | Focus/text/target/contrast/motion blocks task |
| QA | Is there baseline, evidence, regression and rollback? | Promise or one screenshot only |

## Conflict precedence
1. Platform rules, security, data integrity and truthful state.
2. Player task completion, accessibility and input clarity.
3. Preserve working behaviour and game identity.
4. Reliability, maintainability, performance and rights.
5. Novelty and decoration.

## Evidence and detail
Record objective, observed behaviour, evidence conditions, options, chosen option/rationale, trade-offs, preservation constraints, falsifying evidence and retest. Separate observation from hypothesis and preference. Inspect bounds, text, icon semantics, contrast, all states, focus/back, motion owner/cancellation, reduced motion, asset provenance, data authority, remote trust, async, cleanup, memory and adjacent screens. Merge symptoms with the same confirmed cause.

## Stop rule
Use the smallest change that fixes the verified issue. Stop when applicable gates pass and judges support the evidence. Do not add decoration to inflate a score. If PASS requires assumptions, return NOT VERIFIED.

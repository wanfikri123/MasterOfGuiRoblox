# UX Motion Recipe Library

Recipes are starting points, not universal timings. Tune against game pace, accessibility and actual frame rate.

| Pattern | Purpose | Typical starting range | Notes |
|---|---|---:|---|
| Press feedback | Confirm input | 70–120 ms | Small scale/colour response; no hover-only meaning |
| Hover/focus | Affordance | 90–160 ms | Desktop/controller only where appropriate |
| Tooltip | Explain control | 250–450 ms delay | Avoid covering pointer/focus target |
| Panel enter | Establish context | 180–280 ms | Fade + short positional transition |
| Panel exit | Clear context | 120–200 ms | Faster than enter; restore focus |
| Tab switch | Preserve continuity | 120–200 ms | Avoid excessive page travel |
| Toast | Confirm event | 160–220 ms in; hold by importance | Must not cover critical controls |
| Progress | Show real change | 120–300 ms | Retarget safely; don't animate every tiny network tick |
| Reward reveal | Build anticipation | 300–900 ms | Skip/fast-forward; never fake reward outcome |
| Critical warning | Attract attention | 100–180 ms | Avoid repeated flashing; include text/icon |

## Easing vocabulary
- Quad/Cubic Out: responsive arrivals and press release.
- Sine InOut: calm state transitions.
- Linear: determinate continuous progress only.
- Back: rare emphasis; avoid for routine controls.
- Bounce/Elastic: use sparingly; avoid accessibility and performance problems.

## Sequence contract
Every animation defines: initial state, target state, duration, easing, delay/stagger, cancellation rule, reduced-motion fallback, completion action and cleanup owner.

## Failure cases to test
Rapid re-trigger; close during animation; respawn; network response after close; reduced motion toggled mid-sequence; low FPS; device rotation; overlapping property tweens; skipped cinematic; missing sound/asset.

## Rule
Use motion only when it improves orientation, feedback, hierarchy, continuity or emotional meaning. Static state must remain understandable.

---
name: motion-feedback
description: "Professional Roblox 2D UI animation and motion design: TweenService, choreography, easing, input feedback, transition systems, cancellation, reduced motion, sound and haptics."
metadata:
  internal: true
---

# Motion & Feedback Designer

Motion must improve input acknowledgement, orientation, continuity, hierarchy, state comprehension, pacing or meaningful delight. If it has no semantic job, keep the UI static. Never delay an action for animation.

## 1. Motion specification
Every transition defines trigger, semantic purpose, origin/destination, initial/final state, duration, easing, delay/stagger, animated properties, single property owner, input availability, interruption/retarget/cancel policy, completion meaning, cleanup owner and reduced-motion fallback.

## 2. Motion language
Starting ranges only; tune to game pace, frequency, input latency and frame rate.
| Role | Duration | Direction/easing | Rule |
|---|---:|---|---|
| Press/release | 70–140 ms | subtle scale/colour, quick out | action starts immediately |
| Focus/hover | 90–160 ms | small emphasis | focus never depends on hover |
| State/toggle | 100–200 ms | direct morph | state is already truthful |
| Toast | 160–220 ms in | brief entrance | protect critical controls |
| Panel | 160–280 ms | origin linked | exit restores focus |
| Page/tab | 120–280 ms | minimal travel | preserve context |
| Progress | value driven | linear/retarget | never invent progress |
| Reward | 350–900 ms | expressive/skippable | only after server confirmation |

Quad/Cubic Out for responsive arrivals; Sine InOut for calm continuity; Linear for determinate progress/constant rotation/direct mapping. Back/Bounce/Elastic are rare emphasis, not default button language.

## 3. Choreography
Panel enters from a location related to its trigger; close reverses the route unless the task model says otherwise. Sequence only when it improves comprehension. Keep exits quick. Animate only meaningful changes; do not stack travel, scale, rotation, blur and overshoot without a reason. Focus, hitbox and input lock must match the visible state. Toasts queue/coalesce; critical notices remain actionable.

## 4. Ownership and cancellation
One owner per property. Key active transitions by Instance/property. Cancel only conflicting work. Use generation tokens for stale callbacks. Distinguish Enum.PlaybackState.Completed from cancellation. Handle destroyed targets, close-mid-animation, respawn, rebind, reduced-motion changes and superseding requests. Never let cancellation trigger success semantics. Do not tween layout-owned Position/Size; use wrapper or UIScale.

## 5. Roblox-specific rendering
TweenService cancels competing tweens on the same property. UIGradient can be expensive if Color/Transparency sequences rebuild frequently; prefer Offset/Rotation when suitable. CanvasGroup flattens descendants, clips to bounds and consumes texture memory; use sparingly. Verify current Creator Hub docs before unfamiliar API use.

## 6. Accessibility
Respect GuiService.ReducedMotionEnabled. Remove nonessential travel/stagger while retaining state feedback. Avoid flashing and repeated pulses. Sound/haptics are optional reinforcement; never sole state communication. Respect mute and unavailable-device conditions.

## 7. Motion QA
Inspect 0/25/50/75/100% frames and actual playback. Stress rapid retrigger, close-mid-transition, cancel, low frame rate, reduced-motion toggle, destroyed target, respawn, overlapping tweens and missing audio/assets. Verify final properties, hitboxes, focus, cleanup and no hidden loops.

Use `../../library/PRO-DESIGN-PLAYBOOK.md`, `../../library/MOTION-RECIPES.md` and relevant IDs from `../../assets/DESIGN-KNOWLEDGE-BASE.json`. Return a concise motion spec and test matrix.

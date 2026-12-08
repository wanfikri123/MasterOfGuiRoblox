---
name: motion-feedback
description: Designs and implements coherent Roblox UI motion, transitions, interaction feedback, tween lifecycles, sequencing, haptics and sound cues.
---

# Motion & Feedback Designer

Own motion as part of the interface system—not decoration added after development. Coordinate with Art Direction for intent, Engineering for property/lifecycle ownership and Visual Intelligence for perceptual and regression testing.

## 1. Decide whether motion is needed

Motion must improve at least one: input acknowledgement, spatial orientation, hierarchy, continuity, status communication, pacing or emotional meaning. If it does not, remove it. Static states must remain understandable.

Prioritise immediate feedback for frequent actions. Reserve longer sequences for meaningful events. Never delay essential navigation, misrepresent progress or imply a reward/purchase before authoritative confirmation.

## 2. Motion language

Define shared motion roles before individual tweens:
- **Micro-feedback:** press, focus, selection, toggle, validation.
- **State transition:** loading, progress, success, error, disabled.
- **Spatial transition:** panel, modal, page, tab, drawer.
- **Emphasis:** rare reward, level-up or important notification.
- **Ambient:** optional background motion that pauses when hidden and never competes with the task.

Establish consistent duration families, easing, travel distance, opacity/scale range and stagger. Use motion to explain where content comes from and where it goes. Preserve spatial continuity; animate one clear focal element before secondary detail. Avoid all-elements-at-once movement, constant bobbing, gratuitous parallax, overshoot on routine controls and looping effects that look like loading.

## 3. Timing and easing

Use as initial design ranges, not universal values:
- Press/release: 70–140 ms.
- Hover/focus: 90–160 ms.
- Micro state: 100–200 ms.
- Small panel: 160–260 ms.
- Modal/page: 200–360 ms.
- Major reveal: 350–900 ms, skippable when appropriate.

Use ease-out for arrivals, ease-in for exits, sine/in-out for calm state changes and linear only for determinate continuous progress. Use back/bounce/elastic sparingly. Exits are often shorter than entrances. Tune against actual framerate and player task frequency; slow motion can make a game feel unresponsive.

## 4. Tween engineering

Use TweenService for property transitions and Roblox-supported UI animation/style facilities when appropriate to the project's existing architecture. Verify current API behaviour. Define one owner for every animated property; avoid competing tweens writing the same property.

Every animation needs:
- Stable target and purpose/key.
- Canonical initial and target values.
- Duration, easing and optional stagger.
- Explicit retarget/cancel policy.
- Completion semantics that distinguish Completed from Cancelled.
- Cleanup owner and stale-callback protection.
- Reduced-motion or instant-state fallback.
- Final-state restoration if interrupted.

Cancel previous tweens deterministically before starting replacements. Do not assume a cancelled tween completed. Do not let a completion callback from an old animation overwrite a newer state. Disconnect event connections and cancel active tweens on close, respawn, rebind or destroy. Never tween a property controlled by a layout; animate an appropriate wrapper or scale component. Parentless/destroyed instances and missing assets must fail safely.

For reusable coordination, inspect examples/luau/TweenDirector.luau and understand its per-instance key scope. Do not copy it blindly into an incompatible controller lifecycle.

## 5. Choreography

For a panel: establish modal/backdrop state, introduce the panel, then reveal content only when sequencing improves comprehension. For navigation: preserve continuity and avoid large unnecessary travel. For rewards: first confirm the authoritative reward, then animate its reveal; allow skip/fast-forward and keep the reward result visible afterward. For progress: animate only meaningful updates and retarget safely rather than replaying a full sweep for every tiny network tick.

Stagger only related elements, typically with subtle delays. Never stagger essential controls in a way that blocks input. Interactive hit targets and focus order must match the visible state throughout the transition.

## 6. Input, accessibility and audio

Hover is supplementary; touch and gamepad require equivalent focus/press feedback. Provide visible keyboard/gamepad focus. Avoid flashing, repeated pulsing and motion that causes disorientation. Read GuiService.ReducedMotionEnabled and provide its reduced-motion behaviour by shortening/removing nonessential movement while preserving state feedback. Observe preference changes during a session. Do not force motion back on when the player has enabled reduced motion.

Haptic feedback is optional and device-dependent. For new work, prefer Roblox's HapticEffect instances and verify current platform support; HapticService is deprecated. Never make a required action legible only through haptics or sound. UI sound cues must be short, distinct, correctly mixed and non-fatiguing. Avoid repetitive click spam, clipped transients, overlapping confirmations and abrupt music/SFX level changes. Respect separate music/SFX/voice settings.

Do not claim to have heard or tested a sound unless actual playback was available.

## 7. Test and report

Test rapid re-trigger, double activation, close during transition, retarget, respawn, destroyed target, stale network result, low frame rate, hidden UI, reduced motion, device rotation and missing audio/asset. Inspect start, midpoint, completion and cancellation. Confirm no stale callback changes the final state.

Report purpose, timing/easing, target property ownership, fallback, cleanup, interruption tests and limitations. A cinematic animation that looks good once but breaks under interruption is not production-ready.

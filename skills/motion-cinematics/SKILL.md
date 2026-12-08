---
name: motion-cinematics
description: Professional Roblox interaction animation, UX motion systems, TweenService orchestration, transition choreography, HUD feedback, dialogue and cutscene interfaces.
---

# Motion & Cinematics

Motion must communicate state, causality and spatial continuity.

## Motion system
Define duration tiers, easing vocabulary, stagger rules, interruption policy, reduced-motion mode and sound/haptic rules. Keep timing consistent across components. Use `TweenService` for property transitions; use explicit timeline/state orchestration for multi-step sequences. Consult official docs and `library/MOTION-RECIPES.md`.

## UX animation
- Press: immediate tactile response; restore deterministically.
- Hover/focus: restrained affordance, never required to understand a control.
- Open/close: explain origin/destination; preserve focus and input state.
- Progress: reflect real progress; never fake certainty.
- Reward: establish anticipation, reveal, confirmation and skip/fast-forward.
- Error: draw attention without shame, explain recovery.
- HUD: animate meaningful changes, not every value update.

## Cinematic UI
Specify beat sheet, timeline, camera/gameplay handoff, dialogue/subtitles, speaker identity, skip/hold, input lock, accessibility and recovery. Do not trap the player in unskippable UI. Coordinate UI with camera/audio/gameplay through explicit signals, not hidden timing assumptions.

## Engineering rules
Cancel/replace active tweens deterministically; guard stale completion callbacks; restore canonical final values; clean up connections; handle close/respawn/reduced motion; avoid overlapping tweens fighting over the same property. Never create endless idle animation without purpose.

## Review
Inspect start, keyframes, midpoint and end at real frame rate. Test interruption, rapid retrigger, low frame rate, device resize, skip and accessibility preferences. State what was actually tested.

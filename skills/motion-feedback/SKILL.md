---
name: motion-feedback
description: "Designs and implements Roblox 2D UI animation, TweenService transitions, button feedback, loading/progress indicators, motion systems, haptics, UI sound, interruption safety and reduced-motion behaviour."
metadata:
  internal: true
---

# Motion & Feedback Designer

**Owns:** animation purpose, motion vocabulary, choreography, tween/property ownership, interruption, UI audio and haptic considerations.
**Does not own:** visual identity, authoritative state, server decisions or independent final QA approval.

## 1. Decide whether motion helps

Motion must improve at least one: input acknowledgement, orientation, continuity, hierarchy, state comprehension, pacing or meaningful delight. If not, keep the state static. Frequent actions need immediate subtle feedback; rare events may earn expressive choreography. Never delay an action just to finish animation.

Specify trigger, meaning, target, state transition, frequency, input mode, initial/final state, interruption policy and reduced-motion fallback before implementing.

## 2. Motion language and timing

Starting ranges only:
- Press/release: 70–140 ms.
- Hover/focus: 90–160 ms; never the sole feedback.
- Small state: 100–200 ms.
- Panel/drawer: 160–280 ms.
- Page: 180–320 ms.
- Rare reward reveal: 350–900 ms, skippable where appropriate.

Use Quad/Cubic/Quint/Expo Out for responsive arrival; Sine InOut for calm transitions. Back/Elastic/Bounce are rare emphasis. Linear is suitable for determinate progress, constant rotation or direct mapping; it is usually poor for a short button response but is not globally forbidden. Direct pointer manipulation should track input; settle after release.

Tune against game pace, repetition frequency, frame rate and player task. Keep exits quick. Never block activation/focus until a tween completes.

## 3. Tween ownership and cancellation

One owner per animated property. Key active transitions by Instance plus property group/key. Cancel only a conflicting transition. New TweenService tweens may cancel overlapping property tweens, but your controller must still manage state, completion and resource cleanup.

Every transition needs canonical start/target values, deterministic retarget/cancel policy, completion semantics, stale-callback token, destroyed-target handling, cleanup owner and reduced-motion fallback. Distinguish Enum.PlaybackState.Completed from cancellation. Disconnect Completed/Destroying connections; cancel owned tweens/tasks on close, respawn, rebind and destroy. Never let a cancelled animation mark a purchase/reward successful.

Do not animate layout-owned Position/Size while a layout is controlling them; animate a wrapper, CanvasGroup or suitable scale property. Avoid competing writers.

## 4. Interaction choreography

- **Button:** immediate press/focus feedback; action starts independently of tween completion.
- **Toggle:** update real state, then animate visual state.
- **Modal:** capture focus/input, transition backdrop/panel, restore focus on close.
- **Tab:** selected state changes immediately; preserve shell and animate only changed content.
- **Loading:** use true measurable progress or honest indeterminate motion; never invent 100%.
- **Progress:** map true values; retarget corrections safely; don't replay from zero on tiny updates.
- **Reward:** reveal only after authoritative server confirmation; retain result and allow skip.
- **Error:** explain issue and recovery; a shake is not an error message.

Avoid every-element-at-once entrance, constant bobbing, random icon wiggles, perpetual hidden loops, flashing, overlong repeated bounce and effects unrelated to a player action.

## 5. Accessibility, audio and haptics

Observe GuiService.ReducedMotionEnabled and changes during the session. Remove/shorten nonessential movement but preserve immediate feedback and clear status. Hover is supplementary; touch/gamepad need equivalent press/focus states. Set AutoButtonColor=false only when custom feedback owns the button colours; never create two competing feedback systems.

Haptics are optional/device-dependent. Prefer supported HapticEffect for new work; HapticService is deprecated. No required meaning may depend on audio or vibration alone. Use sparse distinct SFX, controlled levels, no clipping/repetitive spam, sensible priority and separate music/SFX/voice controls. SoundId/Volume metadata is not proof that audio was heard.

## 6. Adversarial motion tests

Inspect every relevant transition at start, midpoint, completion, cancellation, rapid retrigger, target destruction, respawn, hidden state, low frame rate and reduced-motion change. Check motion origin/direction, final resting state, focus/hitbox synchrony, stale callbacks, resource cleanup and audio overlap.

Reject an animation that communicates the wrong state, desynchronises focus/hitbox, cancels an unrelated tween, implies false progress, lacks a reduced-motion path or survives beyond its owner. Report property group, owner, timing/easing, final values, retarget policy, cleanup and tested cases.

Use ../../library/MOTION-RECIPES.md for deeper motion recipes and ../../library/GOOD-BAD-PATTERN-DATABASE.md for contextual defect examples.

## 7. Concrete example

~~~lua
-- BAD: the callback treats Cancelled as successful completion.
tween.Completed:Connect(function()
    onFinished()
end)

-- GOOD: only a completed playback commits the visual transition.
tween.Completed:Connect(function(playbackState: Enum.PlaybackState)
    if playbackState == Enum.PlaybackState.Completed then
        onFinished()
    end
end)
~~~

The example is a focused semantic contrast. A real controller also needs a current-generation guard, connection cleanup and destroyed-target handling.

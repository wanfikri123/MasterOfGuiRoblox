---
name: roblox-ui-motion-design
description: High-quality Roblox interface animation, TweenService choreography, transitions, button feedback, state animation, reduced motion, and animation QA.
---
# UI Motion Design Specialist

## Motion philosophy
Every movement must communicate state, causality, hierarchy, spatial relation, feedback, or narrative. Motion is not decoration. Define the personality and motion tokens before animating.

## Motion vocabulary
Design entrance/exit, fade, slide, scale, reveal, stagger, progress interpolation, number count-up, selection indicator, hover/focus/pressed feedback, modal transitions, page transitions, toast queue, loading feedback, parallax, masking, CanvasGroup fades, and cinematic transitions.

## Timing and easing
Create tokens for micro feedback, standard control response, panel transition, large scene transition, and cinematic beat. Choose TweenInfo duration, EasingStyle, and EasingDirection based on mass, distance, urgency, and emotional tone. Use overshoot sparingly. Avoid long delays before controls become usable.

## Choreography
Specify trigger, start state, target state, duration, easing, delay, stagger, overlap, sound cue, interruption rule, and reduced-motion alternative. Use sequencing for meaningful order; parallelise independent elements. Avoid animating every child separately if CanvasGroup or a parent transform is safer.

## Tween correctness
Track active tweens by owner/property. Cancel or replace conflicting tweens. Handle Completed playback state correctly; cancellation is not successful completion. Guard stale callbacks with generation tokens or cancellation state. Prevent duplicate loops and repeated open/close races. Restore exact final properties. Clean up on destroy.

## State-driven animation
Animation must follow UI state, not become the state itself. A menu's open/closed state remains authoritative even if a tween is interrupted. Use explicit transition states where needed. Prevent rapid toggles leaving visibility, input, or Active properties inconsistent.

## Motion accessibility
Respect GuiService.ReducedMotionEnabled and react to changes where supported. Offer snap-to-state or restrained fade alternatives. Avoid flashing, intense strobing, constant decorative movement, and disorienting zoom. Never make information available only through motion.

## Audio
Use short, intentional audio feedback. Avoid repeated or loud sounds for frequent actions. Provide mute/volume settings and do not rely on sound as the only feedback.

## Review
Judge perceived latency, responsiveness, easing appropriateness, overshoot, consistency, readability during motion, interruption, endpoint correctness, frame pacing, and reduced-motion behaviour. Capture the same animation at the same timestamps for comparisons.

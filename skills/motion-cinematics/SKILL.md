---
name: motion-cinematics
description: Create polished Roblox UI motion, button feedback, transitions, animated HUDs and cinematic/cutscene interfaces using purposeful timing and robust tween lifecycle management.
---

# Motion & Cinematics

## Motion language
- Define intent before easing: orient, confirm, attract, transition, explain or reward.
- Establish consistent duration tiers, easing families, stagger rules and interruption behavior.
- Use TweenService for property animation; use animation timelines/sequence logic for coordinated multi-element scenes.
- Button feedback: immediate press response, clear release/selection state, restrained hover feedback where supported.
- Transitions preserve spatial continuity and never obscure critical information longer than necessary.
- Cutscene UI coordinates dialogue, subtitles, speaker identity, skip/continue controls, scene transitions and gameplay handoff.

## Quality rules
- Motion reinforces hierarchy; it must not compensate for weak layout.
- Avoid random bounce, perpetual idle movement, excessive overshoot, noisy particles and long blocking transitions.
- Keep text stable/readable. Provide skip, pause or reduced-motion behavior when appropriate.
- Handle overlapping requests: cancel/replace old tweens deterministically, restore final state and avoid stale callbacks.
- Respect input latency and allow players to regain control promptly.
- Use sound/haptics only when supported and purposeful; never assume asset IDs exist.

## Validation
Review start, middle and end frames; test interruption, rapid re-trigger, screen close, respawn and low frame-rate behavior. Report actual timing/easing and what was inspected. Load `references/GUI-VISION-LAB.md` for frame-by-frame critique or comparison.

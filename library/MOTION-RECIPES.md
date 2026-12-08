# Motion and Feedback Recipe Library

Timing values are starting points, not universal rules. Tune to game pace, player task, frame rate and accessibility. Motion must clarify or acknowledge something.

## Motion roles

| Role | Purpose | Starting duration | Rule |
|---|---|---:|---|
| Press/release | Confirm activation | 70–140 ms | Small response; never delay action |
| Focus/hover | Affordance | 90–160 ms | Focus works without hover |
| Toggle/state | Show new state | 100–200 ms | Avoid unnecessary travel |
| Toast | Confirm event | 160–220 ms in | Do not cover critical controls |
| Panel enter | Establish context | 160–280 ms | Preserve spatial origin |
| Panel exit | Clear context | 120–200 ms | Restore focus and input |
| Tab/page | Preserve continuity | 120–220 ms | Avoid excessive travel |
| Progress | Show real change | 120–300 ms | Retarget; do not replay from zero |
| Reward reveal | Celebrate result | 350–900 ms | Only after authoritative success |
| Warning | Draw attention | 100–180 ms | No repetitive flashing |

## Easing

- Quad/Cubic Out: responsive arrivals and release.
- Sine InOut: calm transitions.
- Linear: determinate continuous progress only.
- Back: rare controlled emphasis.
- Bounce/Elastic: very rare; avoid routine controls and sensitive contexts.

## Transition recipes

**Panel open:** establish modal/focus state; enter backdrop and panel; reveal content only when sequencing improves comprehension. Keep input ownership consistent.

**Panel close:** animate out promptly; prevent new activation; restore underlying input and focus after the panel is gone.

**Tab change:** preserve the shared shell; update selected state immediately; animate only changed content.

**Toast:** queue by priority; coalesce repeated low-priority events; never cover essential controls; make critical messages persistent/actionable.

**Progress:** use authoritative current/target values; handle corrections; cancel stale tweens; avoid replaying the entire bar on tiny updates.

**Reward:** verify the reward first; reveal the actual result; support skip/fast-forward; leave the final value visible.

## Interruption and lifecycle

Every animation declares target, property owner, initial/target values, duration/easing, retarget/cancel policy, completion semantics, cleanup owner and reduced-motion fallback.

Test rapid re-trigger, close mid-animation, respawn, destruction, stale async response, reduced-motion changes, low frame rate, rotation, overlapping property writers, skipped sequence and missing sound/assets. A cancelled tween is not a successful completion. Prevent stale callbacks from overriding newer state.

Do not animate a property simultaneously controlled by a layout. Use a wrapper or suitable scale object. Pause/destroy decorative loops when hidden.

## Audio and haptics

Use short, distinct cues with controlled levels and consistent semantic meaning. Avoid repetitive clicks, clipped transients and overlapping confirmations. Respect separate music/SFX/voice settings. Haptics are optional and device-dependent; never communicate required information through vibration alone. Claim listening only after actual playback.

# Perception QA Reference

For detailed visual/audio audits, use `skills/visual-intelligence/SKILL.md`. This page is the compact capture checklist.

## Visual capture record

Record: place/build revision, screen and hierarchy path, viewport size, orientation, device class, input mode, UI state, text/UI scale and capture condition. Capture matching before/after states at native target size.

Inspect:
- Focal hierarchy, spacing, alignment, typography and optical balance.
- Contrast on real gameplay, icon meaning, content density and consistency.
- Clipping, truncation, long/localised text, safe areas, topbar and touch-control overlap.
- Focus/selection, hit targets, modal capture, close/back and restored context.
- Conditional states: loading, empty, error, disabled, success, locked, offline and reward/purchase.
- Animation at normal speed, then interruption, retrigger, final values and cleanup.

## Test matrix

At minimum test every target input mode (touch, mouse/keyboard, gamepad) and intended device class. Include narrow and wide aspect ratios, portrait/landscape where supported, text expansion, rapid activation, cancellation, respawn, stale async results and network/server rejection. A simulator screenshot is not proof on physical hardware; label it accurately.

## Audio capture/listening

Inspect Sound, SoundGroup, SoundService and current audio object settings. When actual playback/preview is available, listen in context for balance, clipping, cuts, loop seams, overlaps, repeated-cue fatigue, spatial attenuation and availability. Track audio separately:
- **A0:** source/metadata only; not heard.
- **A1:** actual playback heard in context.

A SoundId, Volume property or waveform is not A1. Never invent audio observations.

## Evidence labels

- **E0:** not inspected.
- **E1:** source/hierarchy inspected.
- **E2:** actual render visually inspected.
- **E3:** interaction path executed and result checked.
- **E4:** target device/emulator and input mode tested.
- **A0/A1:** audio metadata only / actual playback heard.

Levels E0–E4 are cumulative only when each underlying test was performed. Report missing states/tools as unverified. Never say "fully audited" from one screenshot or "works on all devices" from a desktop test.

# Perception QA Reference

Use with `skills/visual-intelligence/SKILL.md`. Evidence must reflect what was actually captured or tested.

## Baseline and capture record

Before edits, record place/build revision, screen and hierarchy path, viewport, orientation, device/input, text/UI scale, UI state, test data, relevant source and existing Output/Script Analysis messages. Capture current working journeys and matched screenshots when tools allow. Mark pre-existing failures separately.

After edits, repeat the same state, viewport, input and data. Compare rather than judging the new screenshot in isolation. Check that preserved screens and shared components did not regress.

Inspect focal hierarchy, alignment, typography, contrast over real gameplay, icon meaning, content density, clipping, long/localised text, safe areas, topbar/touch-control overlap, focus, hit targets, modal capture, navigation and return context. Review loading, empty, error, disabled, success, locked, offline and purchase states.

## Test matrix

Test each intended input mode (touch, mouse/keyboard, gamepad) and target device class. Include narrow/wide aspect ratios, supported orientations, text expansion, rapid activation, cancellation, respawn, stale async result and network/server rejection. Use Studio Test/Test Here/Run and client/server or multi-client modes when relevant and available. Label Studio, emulator and physical hardware accurately.

## Code and runtime review

Inspect changed source and actual diffs. Check syntax, type/Script Analysis, API/property validity, nil safety, event/tween cleanup, async races, duplicate requests, error paths and server authority. Run affected flows in Studio when possible. A regex scan is not a compiler or runtime test. Record new and pre-existing Output messages separately.

## Audio

Inspect Sound, SoundGroup, SoundService and UI triggers. When playback is available, listen in context for balance, clipping, cuts, loop seams, overlap, repetition fatigue, spatial attenuation and availability.

- **A0:** source/configuration/metadata only; not heard.
- **A1:** actual playback heard in context.

SoundId, Volume and waveform metadata are not listening.

## Evidence labels

- **E0:** not inspected.
- **E1:** source/hierarchy inspected.
- **E2:** actual render visually inspected.
- **E3:** interaction path executed and result checked.
- **E4:** intended device/emulator and input mode tested.
- **A0/A1:** metadata only / actual playback heard.

E0–E4 are cumulative only when every underlying check was performed. Missing tools/states are unverified. Never claim fully audited, error-free or universal device support from partial evidence.

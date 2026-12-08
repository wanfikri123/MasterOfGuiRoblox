# Perception and Regression QA

Use with Visual Intelligence. Evidence must describe what was actually captured, heard or tested.

## Baseline record

Before changes record place/build revision, exact screen path, purpose, input, viewport/orientation, UI/text scale, state, test data, relevant source, existing Output/Script Analysis messages and available performance metrics. Capture working journeys and matched renders. Mark pre-existing defects separately.

After changes reproduce the same state, data, viewport and input. Compare rather than judging the new render in isolation. List features, contracts and neighbouring screens that must remain unchanged.

## Visual inspection

Inspect hierarchy/focal point, spacing/alignment, typography, contrast over real gameplay, icon meaning, clipping, overlap, safe areas, topbar, touch-control obstruction, hit targets, focus, modal capture, navigation/return context and content extremes. Test loading, empty, disabled, locked, error, success, offline and purchase states when relevant.

Capture source and runtime context; record whether evidence is Studio, Device Emulator or physical hardware. A mock-up is not a live render.

## Functional matrix

Test primary journey; back/close/return; pending/success/rejection/cancel/retry; empty/loading/error; invalid input; rapid/double activation; stale response after close; respawn/re-entry; network/server rejection; target input modes; text expansion; and shared-component regressions.

Use Test/Test Here/Run for interaction/lifecycle, Client and Server views for trust boundaries, Server & Clients for multiplayer state, and Device Emulator for target profiles when available. Studio tooling may expose scripted device simulation or virtual input; use only capabilities actually available.

## Code/runtime review

Inspect changed diffs, Luau types/Script Analysis, API/property validity, nil/destroyed targets, state ownership, async races, duplicate requests, event/tween cleanup and meaningful error paths. Separate new and pre-existing Output messages. Static patterns are not a compiler, security proof or Studio run.

## Audio

Inspect Sound/SoundGroup/SoundService and triggers. If playback is available, listen in context for balance, clipping, cuts, loop seams, overlap, repetition fatigue, spatial attenuation, asset availability and music/SFX/voice controls.

- **A0:** configuration/metadata inspected; not heard.
- **A1:** actual playback heard in context.

SoundId, Volume or waveform metadata is not listening.

## Evidence levels

- **E0:** not inspected.
- **E1:** source/hierarchy inspected.
- **E2:** actual render visually inspected.
- **E3:** interaction path executed and result checked.
- **E4:** target device/emulator and input mode tested.
- **A0/A1:** audio metadata only / actual playback heard.

E0–E4 are cumulative only when every underlying check was performed. Missing states/tools are unverified. Never claim universal device support, fully audited or error-free from partial evidence.

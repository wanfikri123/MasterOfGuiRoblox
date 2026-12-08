# Perception QA: Visual Inspection, Audio Listening and Runtime Evidence

Use this library whenever a task asks the agent to see, hear, critique or polish a Roblox experience.

## 1. Tool capability discovery

Inspect the current integration's actual tool inventory and schemas for:
- Explorer/DataModel and script/property reads.
- Studio viewport or screenshot capture.
- Play Solo and server/client testing.
- Device emulator or viewport controls.
- Runtime Output, logs and error capture.
- Sound preview/playback, audio capture or listening.

Use only tools that exist and the exact input schema they expose. Full access authorises using available tools; it does not create missing camera, microphone or audio playback capabilities. Do not claim to see/hear a result from metadata alone.

## 2. Visual perception workflow

1. Capture a baseline from the live Studio/runtime, not a generated mockup.
2. Record screen, hierarchy path, build/revision, viewport resolution, orientation, device class, input mode, UI state and relevant test data.
3. Capture each major screen and important states: idle, hover/focus, pressed, selected, disabled, loading, empty, error, success, modal open/close and relevant gameplay overlays.
4. Inspect the screenshot at native target size. Check hierarchy, alignment, typography, contrast, clipping, safe areas, topbar insets, icon meaning, hit-target size and clutter.
5. Exercise the control paths. A static screenshot cannot prove that buttons, navigation, purchase flows or animations work.
6. Repeat matched captures after changes using the same viewport/state/content. Compare player impact, not novelty.
7. Inspect target devices and aspect ratios that the game actually supports; record which ones were not available.

Do not claim full-game visual review from a single screenshot. If the UI is conditional, use supported controls/test fixtures to reach it; otherwise mark it unverified.

## 3. Animation perception

Inspect entrance, midpoint, exit, interruption, rapid retrigger, cancellation, close/reopen, respawn and reduced-motion states. Watch at real speed first, then slow playback or inspect frames when available. Check that motion communicates state, maintains spatial continuity, preserves focus and does not delay repeated input. Verify final property values and cleanup after the tween completes or is cancelled.

Look for jitter, competing tweens, stale callbacks, layout fights, delayed hit areas, flicker, unintended opacity changes and animation loops that continue while hidden.

## 4. Audio listening workflow

Inspect Sound, SoundGroup and SoundService structure and settings. When Studio exposes audio preview/playback or the integration exposes a legitimate listening/capture route, play the actual in-context sound and listen. Check:
- UI hover, press, open/close, select, confirm and cancel cues.
- Rewards, warnings, errors, notifications and tutorial/dialogue voice.
- Music starts/stops, transitions, ducking and ambience.
- Loudness balance, clipping/distortion, abrupt cuts, loop seams, repeated-cue fatigue and simultaneous sound masking.
- Spatial position, rolloff/attenuation and listener behaviour for 3D sounds.
- Missing, private, moderated or unavailable assets and incorrect SoundId references.
- Reduced/muted settings and independent Music/SFX/Voice controls where the design requires them.

A SoundId, Volume property, waveform, asset name or SoundService tree is not evidence that the agent heard the sound. If playback/listening is not available, report metadata/source inspection and the exact missing capability. Do not invent audio quality findings.

## 5. Evidence language

Use accurate labels:
- **Source inspected:** hierarchy, source or properties were read.
- **Render inspected:** actual screenshot/frame was visually reviewed.
- **Interaction tested:** a live path was executed and outcome checked.
- **Device verified:** tested under the recorded device/emulator configuration.
- **Audio listened:** actual playback was heard in context.
- **Not verified:** the relevant tool, state or test was unavailable.

Attach evidence to each important claim. Never use "looks good", "sounds good", "fully tested" or "works on all devices" without sufficient corresponding evidence.

## 6. Minimum handoff

Report: targets inspected, evidence level, screenshots/test states, viewport/device/input configuration, audio-listening status, findings by P0–P3, fixes, regression results and remaining unverified cases. Pair each defect with its exact hierarchy path or capture reference and retest conditions.

---
name: roblox-cinematic-ui
description: Cinematic Roblox UI, cutscene overlays, dialogue, subtitles, typewriter text, choices, chapter cards, skip flows, and recovery.
---
# Cinematic UI Specialist

## Scope
Design the complete narrative presentation layer: letterbox, scene titles, speaker names, portraits, dialogue, subtitles, choice menus, voice cues, transitions, skip prompts, loading interstitials, and accessibility options.

## Separation of responsibilities
Separate camera/world direction, cutscene timeline, UI rendering, dialogue data, audio, input, and server-authoritative consequences. UI must not become the source of truth for progression or rewards.

## State machine
Use explicit states: Inactive, Preparing, Playing, AwaitingChoice, Skipping, Completing, Aborted. Define legal transitions and make each operation idempotent. Handle respawn, player leaving, remote failure, and unexpected destruction.

## Dialogue model
Use structured dialogue entries with stable IDs, speaker key, localisation key/text, portrait reference, voice cue, timing, typewriter speed, optional camera cue, optional choices, subtitle priority, and accessibility metadata. Never identify dialogue by display text alone.

## Typewriter
Support instant reveal, skip-current-line, punctuation rhythm, localisation, RichText-safe rendering, cancellation, and stale task prevention. Never expose broken partial RichText markup. Let players adjust or disable typewriter delay.

## Choices
Show clear selected/focused states and input hints. Validate choice IDs and permissions on the server when choices affect rewards, progression, or shared world state. Do not trust client-supplied outcome values.

## Skip and recovery
Define whether skip reveals current line, skips scene, or exits. Prevent the input that starts a cutscene from instantly skipping it. On all completion/abort/error paths restore camera mode, controls, input bindings, blur, audio, HUD visibility, and temporary UI. Use a single cleanup path.

## Subtitle design
High contrast, safe-area placement, adequate duration, speaker distinction, text scaling, line wrapping, and non-colour cues. Never place subtitles under letterbox masks or behind gameplay controls.

## QA
Test rapid skip, repeated skip, choice timeout, player respawn, remote failure, destroyed UI, reduced motion, long dialogue, localisation expansion, touch/gamepad, and interrupted audio.

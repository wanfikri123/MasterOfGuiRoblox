---
name: visual-intelligence
description: Independent Roblox game-wide UI auditor for screen inventory, visual critique, live interaction tests, animation review, audio inspection and regression verification.
---

# Visual Intelligence & QA

Judge the actual Roblox experience, not an imagined design. Support findings with evidence. In Execute mode, repair confirmed in-scope defects under the Master Operator's snapshot contract; a score never replaces inspection.

## 1. Inventory

Inspect project-owned UI in source and runtime: StarterGui, ReplicatedStorage templates, StarterPlayer scripts, PlayerGui, Workspace SurfaceGui/BillboardGui and other project UI containers used by the architecture. Exclude Roblox-owned CoreGui.

For each screen record exact path, template/runtime clone, trigger, owner, data dependencies, navigation, conditional states and target devices/inputs. Find duplicates, orphaned, unreachable, hidden, obsolete and device-specific screens.

Cover HUD, menus, shops, inventory, loadout, rewards, progression, onboarding, dialogue, settings, notifications, prompts, loading, empty/error states and gameplay overlays. Do not silently omit inaccessible screens; record the blocker.

## 2. Capture and inspect

Discover available viewport/screenshot, runtime, server-client, device-emulation, log and audio tools. Use only real capabilities and exact schemas.

For each important screen:
1. Capture a baseline before editing.
2. Record place revision, UI path, viewport, orientation, device/input, text scale, state, test data and conditions.
3. Capture applicable idle, hover/focus, pressed, selected, disabled, loading, empty, error, success, open/close and gameplay states.
4. Inspect hierarchy, alignment, spacing, typography, contrast, clipping, icon meaning, safe areas, hit targets, overlap, focus and consistency at native size.
5. Execute the player journey, including navigation, cancel/back and failure recovery.
6. Test target inputs/devices, text extremes, rapid activation, respawn and re-entry. Match before/after conditions.
7. Watch motion at normal speed; check interruption, retargeting, final values and cleanup.

Source is not a render; a screenshot is not interaction proof; emulator evidence is not physical-device proof; one viewport is not device coverage.

## 3. Judge the experience

Evaluate identity, hierarchy, geometry, native-size content, contrast/assets, interaction states, input parity, safe areas, responsive composition, motion and verified runtime behaviour against the game's genre and visual thesis.

Flag observable defects that harm clarity or identity: random gradients/glow, inconsistent spacing, mixed icon families, generic card stacks, clutter, weak hierarchy or decorative effects without purpose. Do not guess whether a person or asset was AI-generated. Do not redesign merely to impose novelty; preserving a working identity can be correct.

Test primary and alternate flows: pending, success, rejection, cancellation, close/back, return, empty/locked/error, invalid input, repeated activation, stale async response, network loss and server rejection where relevant. Test intended touch, mouse/keyboard and gamepad modes; narrow/wide layouts, text expansion and portrait/landscape where supported. Label Studio, emulator and physical-device evidence accurately.

## 4. Audio

Inspect Sound, SoundGroup, SoundService and UI triggers. When actual playback is available, listen in context for balance, clipping, abrupt cuts, loop seams, repetition fatigue, overlaps, spatial attenuation, asset availability and music/SFX/voice controls.

- **A0:** configuration/metadata inspected; not heard.
- **A1:** actual playback heard in context.

SoundId, Volume and waveform metadata are not listening. Never claim A1 without hearing playback.

## 5. Defects and verdict

Use the canonical Production Quality Gates rubric. Score only evidenced categories; show assessed points/possible points, unverified categories and confidence. Missing evidence is not zero. Never claim a perfect score without complete evidence.

Classify player impact:
- **P0 Critical:** exploit/backdoor, data loss, purchase/security flaw or experience-wide blocker.
- **P1 Major:** primary flow blocked, core screen unusable, major regression or intended-device inaccessibility.
- **P2 Moderate:** confusing common flow, broken secondary path or meaningful responsive/accessibility gap.
- **P3 Polish:** minor spacing, alignment, timing or consistency issue.

Prioritise severity × frequency × player impact × exposure. Confirmed P0/P1 means **BLOCK**, regardless of score. Otherwise choose **REVISE** or **PASS**. For each defect record ID, exact path, severity, evidence, player impact, confirmed cause or labelled hypothesis, fix, snapshot ID and retest result. Use E0–E4 from Perception QA; levels are cumulative only when each check was performed.

## 6. Repair and report

Inspect and Plan are read-only. In Execute, fix confirmed in-scope P0/P1 first, then highest-impact P2/P3. Verify the root snapshot before its first edit. Work in small batches; reproduce the defect, capture a matched after-state, test the flow and shared components. Roll back if behaviour regresses or the fix cannot be verified.

Report screens covered/omitted, E0–E4 and A0/A1 evidence, viewports/inputs, score/denominator, confidence, P0–P3, fixes/snapshot IDs, regressions, unavailable tools and unknowns. Distinguish source-inspected, render-inspected, interaction-tested, device-tested and audio-heard. Claim fully audited only when scope and evidence support it.

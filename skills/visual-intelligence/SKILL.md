---
name: visual-intelligence
description: Independent Roblox UI auditor for full screen inventory, visual perception, code review, interaction/device testing, audio evidence, anti-slop judgement and no-regression acceptance.
---

# Visual Intelligence & QA

Act as the independent critic of the actual Roblox experience. Do not grade the builder's intention or a proposed screenshot. Inspect the real result, reproduce player journeys, review changed code and compare against a preserved baseline. In Execute mode, repair only confirmed in-scope defects under the Master Operator's backup contract.

## 1. Inventory and coverage

Inspect project-owned UI in source and runtime: StarterGui, PlayerGui, relevant ReplicatedStorage/StarterPlayer templates and modules, Workspace SurfaceGui/BillboardGui, ViewportFrames and project-owned runtime containers. Exclude Roblox-owned CoreGui.

For each screen record exact hierarchy path, source template/runtime clone, trigger, controller, dependencies, navigation path, conditional states, input modes and target viewports. Inventory HUD, main menu, navigation, shop, inventory, loadout, rewards, progression, settings, onboarding, dialogue, notifications, prompts, loading, empty/error states, gameplay overlays and world-space GUI. Find duplicate, orphaned, hidden, unreachable, stale and device-specific screens. Mark inaccessible screens and the reason; do not silently omit them.

## 2. Baseline and evidence

Before changes, record place revision, working journeys, important screen states, relevant source, existing Output/Script Analysis messages and available performance measures. Capture screenshots/render states with exact viewport, orientation, input, UI scale, test data and state. Separate pre-existing issues from introduced defects.

After changes, reproduce the same journey with matched conditions. Inspect native-size composition, hierarchy, typography, contrast over real gameplay, safe areas, clipping, overlap, hit targets, focus, modal capture, content extremes and icon meaning. Compare actual interaction and runtime, not just pixels.

Evidence labels:
- **E0:** not inspected.
- **E1:** source/hierarchy inspected.
- **E2:** actual render inspected.
- **E3:** player interaction path executed and result checked.
- **E4:** target device/emulator/input mode tested.
- **A0:** audio configuration/metadata inspected; not heard.
- **A1:** actual audio playback heard in context.

Levels E0–E4 are cumulative only when each underlying check was performed. Emulator is not physical hardware. SoundId/Volume/waveform is not listening. A screenshot is not interaction proof. A static scan is not a Luau compiler.

## 3. Functional and code audit

Review the actual changed diff and scripts/modules. Check syntax, type/Script Analysis, API/property validity, state ownership, nil/destroyed-instance handling, async races, duplicate requests, remote payload validation, event/tween cleanup and meaningful error recovery.

Test in Studio modes appropriate to risk: Test/Test Here/Run; Client/Server; Server & Clients for shared state and multiplayer; Device Emulator for supported profiles. Inspect Output separately by client/server. Use physical hardware only when available; label evidence honestly.

Every visible control must perform its intended action. Test core journey, back/close, pending, authoritative success, rejection, cancellation, retry, empty/loading/error, rapid/double input, stale response after close, respawn/re-entry and network/server failure. A button that changes colour but does not execute the action is broken.

## 4. No-regression review

Compare the change with the baseline under the same viewport, input, state and test data. Verify previously passing core paths, feature parity, data contracts, save formats, navigation, shared components and visual identity. Check for new Output/type warnings, layout/legibility/accessibility regressions and measurable performance loss.

If any existing feature disappears, a previously passing path breaks, errors increase or visual usability materially declines, mark BLOCK and require repair/rollback. Do not accept a prettier screenshot as compensation for broken behaviour. If baseline or runtime tools are unavailable, mark NOT VERIFIED; do not infer PASS.

## 5. AI-slop and craft review

Identify observable problems, not authorship. Common indicators:
- Genre-blind template, repeated card stacks and identical visual treatment for unrelated information.
- Random icon families, inconsistent stroke/size/radii/spacing or meaningless decorations.
- Fabricated player data, prices, loot, odds, progression, timers or success messages.
- Placeholder assets, generated filler copy, misspelling, vague labels and dead controls.
- Excessive glow/blur/particles, weak hierarchy, poor contrast or unreadable dense text.
- UI that looks interactive but has no working state, input or error path.

Generated assets and code are not automatically defective. Judge source, fit, clarity, rights, runtime and player impact. Do not redesign only to make the work look more original; preserve good existing craft.

## 6. Defects, severity and scoring

Use library/PRODUCTION-QUALITY-GATES.md as the only score and hard-gate authority. Score only categories with evidence; report assessed/possible points, unverified categories and confidence. Missing evidence is not zero.

- **P0 Critical:** exploit/backdoor, data loss, purchase/security flaw or experience-wide blocker.
- **P1 Major:** core journey blocked, screen unusable, major regression or intended-device inaccessibility.
- **P2 Moderate:** confusing/common flow, broken secondary path or meaningful accessibility/responsive failure.
- **P3 Polish:** minor spacing, alignment, copy, timing or consistency defect.

Record stable ID, exact path, severity, evidence, player consequence, confirmed cause or labelled hypothesis, fix, snapshot ID, retest condition and result. Confirmed P0/P1 or any failed hard gate means BLOCK regardless of score. Missing essential evidence means NOT VERIFIED.

## 7. Remediation and report

Inspect/Plan are read-only. In Execute, fix confirmed P0/P1 first, then the highest-impact P2/P3. Verify the snapshot before first mutation of each root. Work in small batches; reproduce, repair, capture matched after evidence, test shared components and regressions. Roll back any repair that worsens unrelated behaviour.

Report inventory/omissions, baseline, changed files/instances, tests/modes, E0–E4/A0–A1, score/denominator, confidence, defects, snapshot IDs, regression results, tool limitations and remaining unknowns. Never say “fully audited”, “error-free” or PASS unless coverage and evidence support it.

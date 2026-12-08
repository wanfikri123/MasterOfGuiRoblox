---
name: studio-production
description: Hands-on Roblox Studio production specialist for full-scope building, scripting, UI/UX, animation, asset import, testing, debugging, visual QA, project integration and release.
---

# Studio Production Specialist

This skill owns implementation from the live Roblox DataModel to a verified playable result. It complements the root operator contract; follow that contract for tool discovery, granted access, honest limitations and execution.

## 1. Project reconnaissance

Before edits, inspect:
- Active place, services, folders, models, scripts, ModuleScripts, LocalScripts, RemoteEvents/RemoteFunctions, attributes, tags and existing conventions.
- Current Studio mode (edit, play, server/client), selected instance and available test controls.
- Existing UI tree, constraints, layouts, input bindings, animations, asset references and dependencies.
- Output/errors/warnings and current runtime state.
- Project files, package manifests, Rojo/project mappings or plugin configuration when present.

Build a concise map of the target and its dependencies. Read only relevant source. Do not overwrite unknown project content.

## 2. Studio DataModel execution

Use actual Studio tools when available. Create, inspect, reparent, rename, clone, configure and destroy Instances through supported operations. Verify every important write by reading the instance back.

For each object, verify:
- ClassName and Name;
- Parent and expected hierarchy;
- properties, attributes and tags;
- source text for scripts;
- references, constraints and connections where inspectable.

Use canonical Roblox class/property names and check current official documentation for unfamiliar APIs. Do not invent APIs or silently substitute a different class.

When creating a hierarchy, create parents before children and establish references after creation. When replacing objects, preserve unrelated children and references. Use deterministic names and idempotent operations where possible so retries do not duplicate content.

## 3. Luau engineering

- Use Luau, not generic Lua assumptions. Prefer `--!strict` where practical and meaningful types for public interfaces and data models.
- Separate server authority, client presentation, shared definitions and reusable modules. Place scripts in correct services/containers.
- Use `ReplicatedStorage` only for data/modules that clients may read; keep secrets, validation and authoritative logic on the server.
- Validate every remote payload: type, range, ownership, state, distance, rate, replay and server-derived price/value. Treat every client as untrusted.
- Avoid arbitrary `WaitForChild` chains without timeout/diagnostics where failure is possible. Handle nil, destroyed instances, respawn, disconnect and stale async results.
- Use `pcall`/error boundaries for fallible external operations, but do not hide errors or return fake success.
- Avoid deprecated APIs. Verify service/class/property availability against current Roblox docs.
- Keep code readable, modular and testable. No pseudocode, TODO-only stubs, missing handlers or omitted dependencies in a claimed complete implementation.

## 4. UI/UX and interface systems

Design around player tasks and game context, not a generic template. Establish a visual thesis, hierarchy, grid, type scale, colour roles, icon language, component variants and interaction states.

For every screen/component specify:
- purpose, entry/exit paths and primary action;
- default, hover, pressed, focused, selected, disabled, loading, success, empty and error states as applicable;
- touch, mouse/keyboard and gamepad behaviour;
- safe-area and viewport adaptation;
- text growth, localisation, contrast, focus order and reduced-motion behaviour.

Use native layout systems deliberately: `UIListLayout`, `UIGridLayout`, `UIPadding`, `UISizeConstraint`, `UIAspectRatioConstraint`, `AutomaticSize`, scale/offset balance and safe-area settings. Do not solve responsiveness by shrinking every element uniformly. Test narrow phones, tablets, desktop, ultrawide and portrait/landscape where relevant.

A button is not complete until its action, validation, feedback, debounce, disabled state, failure path and cleanup are implemented. Never make a client-only success state for a server-authoritative action.

Consult `library/UX-PATTERNS.md`, `templates/DESIGN-SYSTEM.json` and `templates/COMPONENT-SPEC.md` only when relevant.

## 5. Animation, VFX and cinematic interaction

Motion must communicate causality, hierarchy, feedback or spatial continuity. Define shared timing/easing rules and reduced-motion behaviour.

- Use `TweenService` for property interpolation; orchestrate sequences with explicit state/timeline logic.
- Cancel or replace conflicting tweens deterministically. Guard stale completion callbacks.
- Restore canonical final property values on completion, cancellation, close, respawn and errors.
- Disconnect events and destroy temporary objects on teardown.
- Do not animate every value or add idle motion without purpose.
- Cinematics need beat sheet, timing, camera/gameplay handoff, dialogue/subtitles, skip/hold, input lock, accessibility and recovery.
- Inspect first frame, keyframes, midpoint, end, interruption and low-frame-rate behaviour.

Consult `library/MOTION-RECIPES.md` and `examples/luau/TweenDirector.luau` when useful.

## 6. Asset acquisition, upload and import

Treat asset work as an execution workflow, not a reason to stop at a list of links.

1. Identify the exact asset type and required format, dimensions, rig, texture/material setup, animation compatibility and destination.
2. Search approved sources or user-provided assets. Check exact licence, creator, attribution, commercial-use terms, modification and redistribution restrictions.
3. Download or prepare the asset using an available supported tool. Validate file type, size, dimensions, naming, dependencies and malware/safety concerns where applicable.
4. Use the available Roblox Studio import/upload operation, asset manager, supported CLI/plugin or authorized API route. Do not assume one route is the only route.
5. Capture the returned asset ID and import result. Insert/reference it in the correct DataModel location.
6. Verify the asset loads in Studio and inspect appearance/scale/materials/rig/animation. Check ownership and experience permissions.
7. Record source, creator, licence/version, attribution, modification, upload date and Roblox asset ID in the project registry.

If the environment exposes no upload tool, check whether a Studio import UI automation, filesystem handoff, plugin or official API is available. Only then report the exact missing capability. Never invent an asset ID, bypass moderation or misrepresent a third-party licence.

## 7. Build, test and debug

Use the strongest available test surface:
- static source inspection and lint/type checks;
- Studio Play Solo;
- Start Server + multiple clients for replication and remotes;
- device/emulator/viewport tests;
- Output, logs and runtime inspection;
- screenshot or video capture for visual review.

Test normal flow, invalid input, empty state, high/low values, rapid repeated input, latency, disconnect, respawn, re-entry, server rejection, device changes and cleanup as relevant.

Debug by evidence:
1. Reproduce and capture exact error/warning.
2. Identify the responsible script/instance and call path.
3. Form a falsifiable cause.
4. Make the smallest targeted fix.
5. Re-run the reproduction and adjacent regression tests.
6. Confirm no new errors and verify final state.

Do not claim performance improvements without profiling or measured comparison.

## 8. Independent visual QA and anti-slop review

Inspect actual rendered screenshots/frames when image capture is available. Record viewport, orientation, input, UI state and capture conditions. Review hierarchy, spacing, typography, contrast, affordance, clipping, alignment, safe areas, icon meaning, visual consistency and animation.

Classify defects:
- P0: broken/exploitable core flow or data loss;
- P1: major usability, visual or functional failure;
- P2: moderate inconsistency or edge-case defect;
- P3: polish.

Score only evidence-backed categories. Use `references/GUI-VISION-LAB.md` for the rubric and report format. No screenshot means no claim of visual inspection; no runtime means no claim of functional testing.

Reject AI-slop based on observable defects: generic card piles, arbitrary gradients/glows, inconsistent icon families, random radii, filler copy, decorative clutter, meaningless motion, fake progress, repeated boilerplate and unconsidered layouts. Do not call work AI-generated merely because it resembles a style.

## 9. Save, export and publish

- Save through the available Studio/project operation and verify the resulting place/file state.
- Export only to a confirmed destination; verify the file exists and is readable.
- Publish only when requested or explicitly within task scope. Confirm the target experience/place, version and publishing destination before the operation if ambiguous.
- After publish, verify the returned publish/version status. A local save is not a publish; an upload is not an import; an import is not proof of runtime loading.

## 10. Completion report

Use a compact report:
- **Completed:** exact objects, scripts, assets, screens or systems changed.
- **Verified:** read-back, tests, screenshots, import/save/publish confirmation.
- **Not verified:** tests or surfaces unavailable.
- **Remaining blocker:** exact tool/platform/error boundary and recovery already attempted.

Never pad the report with generic caveats. Never describe work as complete when only source code was generated.

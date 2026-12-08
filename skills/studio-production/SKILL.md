---
name: studio-production
description: Roblox AAA interface designer and engineer for HUDs, menus, inventories, shops, onboarding, interaction, responsive UI and interface animation. Use when building or refining in-game UI/UX in Roblox Studio.
---

# Studio Production Master

Own UI from player problem to integrated, verified Roblox instances. Follow the root Master Operator for permissions, snapshots, tool discovery and safety. Deliver a functioning experience—not a mockup or disconnected code sample.

## 1. Discover before designing

Inspect the live hierarchy, source templates, framework, tokens, assets, input scheme, navigation, data ownership and runtime. Establish:
- Game genre, fantasy, tone, audience and player expectations.
- Screen purpose, player task, frequency, urgency, entry/exit and failure paths.
- Target viewports, orientations, safe areas, input modes and localisation needs.
- Existing architecture and reusable components.

Preserve working project conventions. Do not introduce another framework, theme engine or dependency without a clear need. Do not rebuild a screen simply because a different style is fashionable.

## 2. Art direction and visual system

AAA is not a preset, a template, or more glow. It is distinctive art direction, information clarity, exact craft, useful motion and dependable implementation.

Before a multi-screen build, write a one-line **visual thesis** and choose a game-appropriate register:
- Tactical/horror: controlled contrast, sparse information, environmental material, restrained motion.
- Competitive: peripheral readability, decisive hierarchy, concise persistent status.
- RPG/inventory: strong item identity, comparison hierarchy, category/rarity semantics.
- Simulator/reward: approachable colour, expressive item art, clear value and earned celebration.
- Narrative/social: character and dialogue hierarchy, subtitles, pace and emotional timing.

Set semantic roles for colour, typography, spacing, shape, depth, iconography and motion. Limit typefaces and icon families. Choose a dominant focal point and support it with deliberate negative space. Use texture, blur, gradients, strokes and shadows only when they reinforce the thesis. Do not copy a famous game's identity or use generic dashboard/card stacking.

Use real content, realistic item/player names, meaningful states and licensed assets. Judge craftsmanship, not presumed AI authorship.

## 3. UX before decoration

Map the full journey: entry → task → choice → result → cancel/failure → exit/back → return context. Make the primary action unmistakable; distinguish secondary, destructive and monetised actions.

Design per screen:
- **HUD:** essential live information, fixed zones, safe gameplay visibility.
- **Navigation/menu:** stable destinations, clear close/back, restored focus.
- **Inventory/loadout:** identity, ownership, equipped/locked/capacity, compare, sort/filter and empty states.
- **Shop/reward:** honest price, contents, eligibility, odds/limits, pending/fail/success and cancellation.
- **Dialogue/onboarding:** readable speaker/subtitles, contextual instruction, skip/replay.
- **Settings:** clear impact, preview/reset, persistence and accessible controls.
- **Loading/error/empty:** truthful status, useful recovery and a next action.

Every interactive component needs applicable idle, hover, pressed, focus/gamepad-selected, selected, disabled, loading, success and error states. Never let hover be the only affordance. Feedback should appear near its cause.

## 4. Roblox-native engineering

Use the project's framework and current Roblox APIs. Verify unfamiliar or recently changed classes/properties in Creator documentation before implementation.

Choose the correct surface: `ScreenGui` for player HUD/menus, `SurfaceGui` for world-surface interfaces, `BillboardGui` for world-facing labels; use `ViewportFrame` when 3D object presentation matters. Structure reusable view/components separately from state, controller, theme and data adapters.

Use `UDim2`, `AnchorPoint`, layouts, padding, constraints, `AutomaticSize`, `UIScale`, `UIAspectRatioConstraint`, `UITextSizeConstraint`, `CanvasGroup`, `UICorner`, `UIStroke`, gradients and nine-slice intentionally—not all at once. Understand layout ownership: do not animate `Size` against a layout that controls it; use a suitable wrapper or `UIScale`.

Responsive design is re-composition, not shrinking:
- Use scale for adaptable structure and offsets/constraints for bounded readable dimensions.
- Reflow/collapse secondary content on narrow screens; test portrait and landscape where supported.
- Respect safe areas/topbar, touch reach and thumbstick/jump controls.
- Support mouse, touch, keyboard and gamepad focus/selection; adapt prompts to the active input.
- Test long names, text expansion, localisation, unusual aspect ratios and UI scaling.
- Never infer broad device support from one desktop screenshot.

Keep valuable state server-authoritative. UI can display a purchase request, but only server/platform confirmation can show success. Validate all client-triggered state changes on the server; see `library/SECURITY-AND-RECOVERY.md`.

## 5. Motion direction and implementation

Motion must improve feedback, orientation, hierarchy, continuity, pacing or delight. Otherwise remove it.

Use timing as a starting point, not a rule: press 70–140 ms; hover/focus 90–160 ms; small state 120–220 ms; panel 180–320 ms; page 220–400 ms; rare reward 450–1000 ms. Routine navigation must feel immediate. Exits are often quicker than entrances. Use responsive ease-out for arrival, controlled ease-in for exit, linear for continuous progress, spring/bounce only when justified.

Choreograph from trigger/origin; maintain spatial continuity; lead with the important element; stagger sparingly. Overlay and panel timing must agree. Show frequent feedback in place; reserve longer sequences for meaningful events. Provide skip/fast-forward and reduced-motion fallback.

For every animated component define canonical start/end, owner of each animated property, cancellation/retarget rules, stale-callback protection, cleanup on close/respawn/destroy, final property restoration and reduced-motion behaviour. Cancel replaced tweens deterministically. Avoid per-frame rebuilds and hidden infinite animation loops. Pause/destroy decorative work while hidden.

## 6. Assets, audio and performance

Verify each asset's creator, exact licence, attribution, usage/redistribution rights, source and Roblox asset ID. The Asset Library is discovery—not permission to ship. Prefer one coherent icon/asset family; test at actual display size and on real backgrounds. Never invent an asset ID or use arbitrary externally hosted assets in production.

Use audio purposefully: action-specific UI cues, intelligible voice, controlled ambience/music transitions and no repetitive click spam. Inspect Sound/SoundGroup/SoundService configuration; do not claim to have heard audio unless playback was actually available.

Keep UI lifecycle deterministic: disconnect signals, cancel tweens, destroy replaced instances, guard stale asynchronous responses and avoid duplicate requests. Profile expensive effects/trees instead of guessing performance.

## 7. Build and acceptance loop

**Specify → build → integrate → run → inspect → repair → regression test.**

- Implement actual Instances/source in the project; connect every button and data state.
- Test the primary journey plus cancel, invalid, empty, loading, offline/server reject, rapid input, respawn and re-entry.
- Inspect actual renders at native size and target viewports. Read Output/logs; fix warnings/errors caused by the change.
- Re-test affected neighbouring screens and shared components.
- Save and read back the expected state. Report tests actually run; mark unavailable ones unverified.

For whole-game audit or independent visual/audio review, load `skills/visual-intelligence/SKILL.md`. Load only the relevant library: `UX-PATTERNS.md`, `MOTION-RECIPES.md`, `ROBLOX-UI-ENGINEERING.md`, `PRODUCTION-QUALITY-GATES.md`, `ASSET-LIBRARY.md` or `GUI-VISION-LAB.md`.

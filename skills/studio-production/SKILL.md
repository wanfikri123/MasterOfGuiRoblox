---
name: studio-production
description: Roblox UI/UX art direction and engineering for HUDs, menus, inventories, shops, onboarding, responsive layouts, interaction and interface animation.
---

# Studio Production

Own the interface from player need to integrated, verified Roblox instances. Follow the Master Operator for mode, scope, tools, snapshots and safety. Deliver a working experience, not a mock-up.

## 1. Discover and specify

Inspect the live hierarchy, templates, framework, tokens, assets, inputs, navigation, data ownership and runtime before redesigning. Establish genre, tone, audience, screen purpose, player task, entry/exit/failure paths, target viewports and localisation.

For each screen define its primary action, reading order, navigation/back behaviour, data owner, meaningful states and acceptance checks. Preserve working conventions; add no framework or dependency without a clear need.

## 2. Art direction

AAA is distinctive art direction, clear hierarchy, precise composition and dependable execution—not visual excess.

Write a one-line **visual thesis** for multi-screen work. Match the game's register: restrained atmosphere for horror, peripheral clarity for competitive play, item identity for RPGs, expressive value feedback for simulators, or character/dialogue priority for narrative games.

Define a compact shared system for semantic colours, typography, spacing, shape, depth, icons and motion. Use tokens, a deliberate grid, one dominant focal point and purposeful negative space. Check contrast and text at actual size and over real gameplay.

Use effects only when they reinforce the thesis or explain state. Reject random glow, inconsistent radii, mixed icon families, generic card stacks and decorative clutter. Do not copy another game's protected identity or guess whether an asset was AI-generated.

## 3. UX and states

Map **entry → task → choice → response → result/failure → cancel/back → exit → return**. Make the primary action obvious; distinguish secondary, destructive and monetised actions. Put feedback beside its cause.

Design all applicable states: idle, hover, pressed, focused/selected, disabled, loading, empty, locked, success, error and offline. Hover is never the only affordance. Prevent double submissions, stale responses, focus traps and ambiguous purchase outcomes.

Screen essentials:
- **HUD/menus:** essential status, clear destinations, safe gameplay visibility and reliable close/back.
- **Inventory/loadout:** identity, ownership, equipped/locked/capacity, compare, sort/filter and empty states.
- **Shop/rewards:** truthful price, contents, eligibility, odds/limits, pending, failure, success and cancel.
- **Dialogue/onboarding:** readable speaker/subtitles, contextual guidance, skip/replay.
- **Settings/loading/errors:** explain impact, persist/reset, truthful status and actionable recovery.

Support relevant keyboard, mouse, touch and gamepad actions. Make focus/disabled states visible; never encode status by colour alone. Use readable labels and reduced-motion alternatives.

## 4. Roblox implementation

Use the project's framework and current Roblox APIs. Verify unfamiliar APIs in Creator documentation; never invent classes or properties.

Choose the right surface: ScreenGui for player HUD/menus, SurfaceGui for 3D surfaces, BillboardGui for world labels and ViewportFrame for 3D previews. Separate views from state/controllers/data adapters when it reduces coupling.

Give components a clear purpose, API, state/events, layout contract, ownership, accessibility, motion and cleanup rules. Keep one owner per state transition. Use UDim2, AnchorPoint, layouts, constraints, AutomaticSize, UIScale, UIAspectRatioConstraint, UITextSizeConstraint, CanvasGroup, UICorner, UIStroke and ZIndex intentionally. Do not tween properties controlled by a layout; animate a wrapper or suitable scale. Manage DisplayOrder, clipping and modal input capture.

Game-critical truth stays on the server. A purchase request is not a purchase: show success only after platform/server confirmation. Validate client-triggered changes; never trust client currency, inventory, rewards, ownership or permissions.

## 5. Responsive composition

Responsive design is recomposition, not shrinking:
- Use scale for adaptable structure and offsets/constraints for bounded readable dimensions.
- Reflow/collapse secondary content on narrow screens while preserving task priority.
- Respect safe areas, topbar insets, touch reach and gameplay controls.
- Adapt prompts to active input and preserve keyboard/gamepad focus.
- Test long/localised text, number formats, UI scale and extreme aspect ratios.
- Support portrait/landscape only where intended.

One desktop screenshot or emulator profile does not prove broad device support.

## 6. Motion

Motion must improve feedback, orientation, hierarchy, continuity, pacing or delight. Otherwise remove it. Keep routine actions immediate; reserve longer sequences for meaningful events.

Starting ranges: press 70–140 ms; hover/focus 90–160 ms; small state 120–220 ms; panel 180–320 ms; page 220–400 ms; rare reward 450–1,000 ms. Tune to game pace. Use ease-out for arrival, ease-in for exit and linear for determinate progress; use bounce sparingly.

Define initial/final values, property owner, cancellation/retarget, stale-callback protection, cleanup on close/respawn/destroy and reduced-motion behaviour. Cancel replaced tweens. Hidden UI must not run decorative loops or rebuild every frame. Provide skip/fast-forward for long sequences.

## 7. Code quality and anti-slop

Build the real feature, not a screenshot imitation. Every visible control must invoke the intended action, reflect authoritative state and handle pending, success, rejection and cancellation. Do not ship mock data, fake metrics, dead buttons, placeholder flows or success messages that are not backed by the game/server.

Read existing code before replacing it. Keep modules cohesive, APIs explicit and state ownership singular. Type public data, function contracts and event payloads; use Luau strict analysis for new or substantially rewritten modules where practical, without mass-converting legacy code. Fix new Script Analysis/type warnings. Never silence warnings with `--!nocheck`, broad `any` casts or blanket `pcall` merely to hide defects. Use protected calls at real failure boundaries and report/recover from errors.

Guard nil/destroyed instances, stale async responses, duplicate requests and rapid input. Disconnect events, cancel tweens and clean up on close, respawn and destroy. Avoid arbitrary waits, polling loops, repeated full-tree rebuilds, hidden global state and abstractions that add complexity without reuse.

Observable **AI-slop** symptoms include generic genre-blind layouts, copy-pasted cards, random icons, fabricated stats/prices/loot, repetitive filler text, meaningless effects, inconsistent spacing/type, placeholder assets and controls that only look interactive. Fix the measurable craft or behaviour defect; do not judge by assumed authorship. Generated or third-party assets still require quality review and verified usage rights.

## 8. Assets, audio and performance

Verify asset creator, exact licence, attribution, permitted use, source and Roblox ID. Discovery is not permission to ship. Prefer coherent assets; inspect them at final size. Never invent IDs or use arbitrary external hosting.

Give UI audio a purpose and controlled level; avoid repetitive click spam. Inspect Sound/SoundGroup/SoundService; claim listening only after playback. Disconnect signals, cancel tweens, invalidate stale async work, prevent duplicate requests and profile runtime before performance claims.

## 9. Acceptance

Use **specify → baseline → build → integrate → run → compare → repair → regression-test → save**. Connect every control to real behaviour. Test primary flow, cancel, invalid/empty/loading/error, server rejection, rapid input, double activation, respawn and re-entry. Read logs, inspect native-size renders and target viewports, retest shared components and read back saved state.

Do not redesign a functioning screen solely for style preference. If any previously passing path breaks, any feature disappears or quality declines, stop and repair/rollback. Report actual tests; mark unavailable cases unverified. Load Visual Intelligence for whole-game inventory or independent perceptual QA. Use only relevant UX, motion, engineering, quality, asset or vision references.

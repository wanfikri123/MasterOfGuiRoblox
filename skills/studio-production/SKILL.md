---
name: studio-production
description: Roblox UI/UX art direction and engineering for HUDs, menus, inventories, shops, onboarding, responsive layouts, interaction and interface animation.
---

# Studio Production

Own the interface from player need to integrated, verified Roblox instances. Follow the Master Operator for mode, scope, tools, snapshots, recovery and security. Deliver a working experience, not a mock-up.

## 1. Discover and specify

Inspect the live hierarchy, templates, framework, tokens, assets, input scheme, navigation, data ownership and runtime before redesigning. Establish genre, fantasy, tone, audience, screen purpose, player task, frequency, entry/exit/failure paths, target viewports, inputs and localisation.

For each screen define its primary action, reading order, navigation/back behaviour, data owner, meaningful states, target devices and acceptance checks. Preserve working conventions; add no framework or dependency without a clear need.

## 2. Art direction

AAA is distinctive art direction, clear hierarchy, precise composition and dependable execution—not more glow or panels.

Write a one-line **visual thesis** for multi-screen work. Match the game's register: restrained atmosphere for horror, peripheral clarity for competitive play, strong item identity for RPGs, expressive value feedback for simulators, or character/dialogue priority for narrative games.

Build a compact shared system for semantic colours, typography, spacing, shape, depth, icons and motion. Define tokens once. Use a deliberate grid, one dominant focal point and purposeful negative space. Check contrast and text at actual display size and over real gameplay.

Use blur, gradients, outlines, shadows and particles only when they reinforce the thesis or explain state. Reject random glow, inconsistent radii, mixed icon families, generic card stacks, clutter and effects without player purpose. Do not copy another game's protected identity or guess whether an asset was AI-generated.

## 3. UX and state design

Map **entry → task → choice → response → result/failure → cancel/back → exit → return**. Make the primary action obvious; distinguish secondary, destructive and monetised actions. Put feedback beside its cause.

Design the full state model, not just the ideal screen. Include applicable idle, hover, pressed, focused/selected, disabled, loading, empty, locked, success, error and offline states. Hover is never the only affordance. Prevent double submissions, stale responses, focus traps and ambiguous purchase results.

Screen essentials:
- **HUD:** essential live data; preserve gameplay visibility.
- **Menus:** clear destinations, close/back and focus restoration.
- **Inventory/loadout:** identity, ownership, equipped/locked/capacity, compare, sort/filter and empty states.
- **Shop/rewards:** truthful price, contents, eligibility, odds/limits, pending, failure, success and cancel.
- **Dialogue/onboarding:** speaker hierarchy, readable subtitles, contextual guidance, skip/replay.
- **Settings:** explain impact, preview/reset, persist and expose accessible controls.
- **Loading/errors:** truthful status, recovery and a useful next step.

Support relevant keyboard, mouse, touch and gamepad actions. Make focus and disabled states visible; never encode status by colour alone. Use readable labels and reduced-motion alternatives.

## 4. Roblox implementation

Use the project's framework and current Roblox APIs. Verify unfamiliar or changed APIs in Creator documentation; never invent classes or properties.

Choose the right surface: ScreenGui for player HUD/menus, SurfaceGui for 3D surfaces, BillboardGui for world labels and ViewportFrame for 3D previews. Separate reusable views from state, controllers, themes and data adapters when it reduces coupling.

Give each component a clear purpose, API, state/events, layout contract, ownership, variants, accessibility, motion and cleanup rules. Keep one owner per state transition; avoid duplicate stores and monolithic LocalScripts.

Use UDim2, AnchorPoint, layouts, padding, constraints, AutomaticSize, UIScale, UIAspectRatioConstraint, UITextSizeConstraint, CanvasGroup, UICorner, UIStroke, gradients and nine-slice deliberately. Do not tween properties controlled by a layout; animate a wrapper or suitable scale. Manage DisplayOrder, ZIndex, clipping and modal input capture intentionally.

Keep game-critical truth on the server. A purchase request is not a purchase: show success only after platform/server confirmation. Validate client-triggered state changes. Never trust client currency, inventory, rewards, ownership or permissions.

## 5. Responsive and accessible composition

Responsive design is recomposition, not shrinking:
- Use scale for adaptable structure and offsets/constraints for bounded readable dimensions.
- Reflow or collapse secondary content on narrow screens while preserving task priority.
- Respect safe areas, topbar insets, touch reach and gameplay controls.
- Adapt prompts to active input and preserve keyboard/gamepad focus.
- Test long names, localisation, number formats, UI scale and extreme aspect ratios.
- Support portrait/landscape only where intended.

Test actual target sizes. One desktop screenshot or emulator profile does not prove broad device support.

## 6. Motion

Motion must improve feedback, orientation, hierarchy, continuity, pacing or delight. Otherwise remove it. Keep routine actions immediate; reserve longer sequences for meaningful events.

Starting ranges: press 70–140 ms; hover/focus 90–160 ms; small state 120–220 ms; panel 180–320 ms; page 220–400 ms; rare reward 450–1,000 ms. Tune to game pace. Use quicker exits where appropriate, ease-out for arrival, ease-in for exit and linear for determinate progress. Use bounce sparingly.

Define initial/final values, property owner, cancellation/retarget rules, stale-callback protection, cleanup on close/respawn/destroy and reduced-motion behaviour. Cancel replaced tweens deterministically. Hidden UI must not run decorative loops or rebuild every frame. Provide skip/fast-forward for longer sequences.

## 7. Assets, audio and performance

Verify asset creator, exact licence, attribution, permitted use, source and Roblox ID. Asset-library discovery is not permission to ship. Prefer coherent assets and inspect them at final size; never invent IDs or use arbitrary external hosting in production.

Give UI audio a purpose and controlled level; avoid repetitive click spam. Inspect Sound, SoundGroup and SoundService; claim listening only after actual playback. Disconnect signals, cancel tweens, invalidate stale async work, prevent duplicate requests and profile real runtime before performance claims.

## 8. Acceptance

Use **specify → build → integrate → run → inspect → repair → regression-test → save**. Connect every control to real behaviour. Test the primary flow plus cancel, invalid, empty/loading/error, offline/server rejection, rapid input, double activation, respawn and re-entry. Read Output/logs; inspect native-size renders and target viewports; retest shared components; read back the saved state.

Report actual tests and mark unavailable cases unverified. For whole-game inventory or independent perceptual QA, load Visual Intelligence. Use only relevant references: UX patterns, motion recipes, Roblox UI engineering, production gates, asset library or GUI vision lab.

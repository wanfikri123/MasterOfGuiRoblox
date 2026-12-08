# Roblox UI Engineering Field Guide

Use this for implementation decisions, not as a framework mandate. Preserve project conventions. Verify unfamiliar or changed APIs in current Creator documentation before use.

## Surfaces and layout

| Surface | Use |
|---|---|
| ScreenGui | Player HUD, menus, overlays and prompts |
| SurfaceGui | UI attached to a 3D surface |
| BillboardGui | World-facing label/prompt |
| ViewportFrame | 3D item, avatar or object preview |

Keep screen-space UI separate from world-space interaction. Manage DisplayOrder, ZIndex, ZIndexBehavior, clipping and modal input capture intentionally.

Layout decisions:
1. Let parent layouts own position/order; do not fight them with manual writes.
2. Use scale for adaptable structure and offsets/constraints for readable bounds.
3. Use AutomaticSize for content-driven dimensions; verify wrapping.
4. Use UIAspectRatioConstraint only when the content requires a fixed ratio.
5. Use UISizeConstraint/UITextSizeConstraint for bounded readability.
6. Recompose on narrow screens; do not shrink every desktop control.

Use AnchorPoint for intended pivots. Avoid deeply nested layouts that duplicate spacing. Define shared spacing, radius and type tokens.

## Component and code contracts

Each reusable component defines purpose, API, state inputs, events, variants, ownership, layout, accessibility, motion, cleanup and tests. Separate presentation from authoritative data; assign one owner per state transition.

Use Luau type annotations for public module APIs, state payloads, callbacks and nontrivial data. Prefer strict type analysis for new/substantially rewritten modules where practical; do not mass-convert a legacy project just for the label. Fix newly introduced type/Script Analysis warnings. Do not suppress problems with `--!nocheck`, broad `any` or empty `pcall` handlers.

Handle nil/destroyed instances, stale asynchronous results, repeated activation and failure paths. Use protected calls only at real boundaries (platform/network/plugin/user data), with an explicit error and recovery path. Do not hide errors. Avoid arbitrary waits, polling, unbounded loops, duplicate requests and abstractions without reuse value.

## Responsive input and accessibility

Support intended touch, mouse, keyboard and gamepad paths. Make focus/selection visible; configure selection order deliberately. Adapt hints to active input. Respect topbar/safe-area insets, touch-control zones and reachable target areas. Test long text, localisation, UI scaling, narrow/wide aspect ratios and intended orientation. Use non-colour status cues and reduced-motion alternatives.

## Lifecycle, layering and performance

Establish layers for gameplay, HUD, transient feedback, menus, modals and system alerts. Verify modal input capture and focus restoration; avoid transparent overlays that block controls.

Disconnect events, cancel tweens, invalidate async callbacks and destroy replaced instances on close/respawn/destroy. Do not tween properties owned by layouts. Pause decorative work when hidden. Avoid per-frame tree rebuilds, layout thrashing, huge transparent CanvasGroups and unnecessary high-resolution assets.

Measure before optimizing. Use Studio runtime and performance tools to identify CPU, memory, frame pacing or join-time regressions; do not claim improvements from intuition alone.

## Regression test matrix

Test relevant Test/Test Here/Run paths, client and server views, and multi-client behaviour when shared state/remotes require it. Verify:
- Core path, cancel/back, return and re-entry.
- Invalid, empty, loading, error, retry and server rejection.
- Rapid/double input and stale response after close/respawn.
- Target input modes, aspect ratios, safe areas and text expansion.
- Event/tween cleanup, logs and measured performance where relevant.

## Official references

- UI: https://create.roblox.com/docs/ui
- Adaptive design: https://create.roblox.com/docs/production/publishing/adaptive-design
- UI animation: https://create.roblox.com/docs/ui/animation
- Studio testing modes: https://create.roblox.com/docs/studio/testing-modes
- Luau type checking: https://create.roblox.com/docs/luau/type-checking
- Performance optimization: https://create.roblox.com/docs/performance-optimization

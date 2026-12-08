# Roblox UI Engineering Field Guide

Implementation reference, not a framework mandate. Preserve project conventions. Verify current Creator documentation when API behaviour or properties matter.

## Surfaces

| Surface | Use | Concern |
|---|---|---|
| ScreenGui | HUD, menus, overlays | PlayerGui lifecycle, insets, DisplayOrder |
| SurfaceGui | UI on 3D geometry | Face, sizing, world input, replication |
| BillboardGui | World-facing indicators | Distance, occlusion, density |
| ViewportFrame | Item/avatar preview | Camera, WorldModel, bounds, cleanup |

Use the simplest correct surface. Keep world-space and screen-space interaction distinct.

## ScreenGui and layering

Choose ScreenInsets/safe-area behaviour deliberately. Respect Core UI and device cutouts. Full-screen backgrounds may extend behind safe areas; interactive controls generally may not. Avoid blindly setting IgnoreGuiInset or ScreenInsets=None.

Define layers for gameplay, persistent HUD, transient feedback, menus, modals and critical alerts. Manage DisplayOrder, ZIndex/ZIndexBehavior and clipping intentionally. Transparent overlays can block input; test modal capture and release.

## Layout ownership

- Parent layouts own child order/position. Do not fight them with manual writes.
- Use scale for parent-relative structure and offsets/constraints for bounded readable dimensions.
- Use AnchorPoint for the intended pivot.
- Use UIListLayout/UIGridLayout for regular collections; UIPageLayout only for true page navigation.
- Use UIPadding for component spacing, not repeated nested margins.
- Use AutomaticSize for content-driven dimensions with bounded constraints and verified wrapping.
- Use UIAspectRatioConstraint only when content needs a fixed ratio.
- Use UISizeConstraint/UITextSizeConstraint when bounds protect readability.
- Use UIScale for intentional group scaling, not as a substitute for responsive composition.

Avoid combining auto-size, aspect constraints and scale rules without testing their interaction.

## Component architecture

Each reusable component defines purpose, API, typed state, events, visual states, owner, layout contract, accessibility, motion, cleanup and tests. Separate presentation from authoritative data. Give each state transition one owner.

Prefer cohesive modules and explicit dependencies. Avoid a monolithic LocalScript and avoid needless frameworks. Name roots/instances predictably. Use shared semantic components (button, modal, toast, item tile) with explicit variants and regression coverage.

## Input and navigation

Use TextButton/ImageButton Activated for cross-input activation where suitable. Mouse-specific events are not complete touch/gamepad support. Use UserInputService.PreferredInput or the project's input abstraction to adapt prompts. Use the Input Action System if adopted by the project.

Configure gamepad navigation, selection order, initial focus, visible focus state, modal capture and focus restoration. Do not globally sink input or interfere with Roblox controls. Test keyboard, touch and gamepad separately.

## Luau, state and async work

Use typed public APIs, data shapes, callbacks and remote payloads. Prefer --!strict for new/substantially rewritten modules where practical; resolve new Script Analysis warnings. Do not hide defects with --!nocheck, broad any or empty pcall handlers.

Model complex flows explicitly (Closed → Opening → Open → Pending → Success/Failed → Closing). Define legal transitions and invalidation. Avoid contradictory booleans and duplicated stores.

Every async operation needs an owner, failure path, stale-response guard and cancellation/invalidation strategy. Check the target still exists and the view is current before applying results. Avoid arbitrary wait() ordering hacks and unbounded polling. Disconnect RBXScriptConnections and cancel owned tweens on close, respawn, rebind or destroy.

Use pcall at expected external/yielding failure boundaries and handle/report errors. Do not swallow programmer errors.

## Client/server contract

A click requests an action; it does not authorise it. Define each remote's operation, typed payload, max size, rate, idempotency, server preconditions and response/error contract. Server validates structure, bounds, finite numbers, permission, ownership, distance, player/game state, cooldown, replay and rate. Never accept arbitrary DataModel paths or unrestricted mutation commands.

Only platform/server confirmation reports purchase success. Server owns currency, inventory, rewards, progression and permissions. Keep secrets/private endpoints out of replicated code.

## Performance and asset hygiene

Avoid per-frame full-tree rebuilds, layout thrashing, unbounded connections, duplicate remotes, unnecessary high-resolution textures and permanently active off-screen loops. Reuse when it reduces cost and complexity; destroy when ownership ends. Measure with Studio performance tools/MicroProfiler.

Review imported descendants. Check asset privacy, permissions, creator, exact licence, attribution, moderation/availability and owner. Keep source/fallback records. Creator Store listing does not imply external redistribution rights.

## Test matrix

Use Test/Test Here/Run for player/lifecycle; Client and Server views for trust boundaries; Server & Clients for shared state/remotes; Device Emulator for target profiles. Physical hardware is separate evidence.

Test core task, cancel/back/return, invalid/empty/loading/error, retry, pending/success/rejection, double/rapid input, stale response, respawn/re-entry and server rejection. Check Output, Script Analysis, saved hierarchy/source and neighbouring screens. Regex scans are not Luau analysis or Studio runtime tests.

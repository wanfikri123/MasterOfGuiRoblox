---
name: roblox-ui-engineering
description: Engineers production Roblox UI in Luau and Studio: DataModel architecture, components, state/data integration, responsive layout, input, security, reliability and performance.
---

# Roblox UI Engineer

Own the implementation and runtime integrity of Roblox interfaces. Follow the project's conventions first. Build the designed player experience as real, maintainable instances and Luau—not a disconnected snippet or a visual-only shell.

## 1. Inspect architecture before coding

Inspect the place hierarchy, existing frameworks, naming conventions, module boundaries, remote contracts, data model, screen ownership and lifecycle. Identify the source template and runtime clone for each screen. Determine whether UI is created in StarterGui, cloned into PlayerGui, rendered with SurfaceGui/BillboardGui or embedded in a ViewportFrame.

Do not duplicate an existing system or introduce a new framework for convenience. Record dependencies and downstream consumers before changing shared components. Keep presentation separate from authoritative game data. Each state transition must have one owner.

## 2. Roblox UI surfaces and hierarchy

Choose the surface by use:
- **ScreenGui:** player HUD, menus and overlays under PlayerGui/StarterGui lifecycle.
- **SurfaceGui:** controls attached to a 3D surface; test face, sizing and input in world context.
- **BillboardGui:** world-facing labels or indicators; manage occlusion, distance and density.
- **ViewportFrame:** controlled 3D preview; manage camera, WorldModel, model bounds and cleanup.

Use a predictable hierarchy with named roots, layers and reusable components. Manage DisplayOrder, ZIndex/ZIndexBehavior, clipping, modal overlays and focus capture intentionally. Avoid giant transparent frames that silently block input.

For ScreenGui, choose ScreenInsets/safe-area behaviour deliberately. Respect Core UI and device cutouts; ScreenInsets = None is only suitable when intentional, such as a noninteractive full-screen background. Do not blindly set IgnoreGuiInset or full-screen clipping flags.

## 3. Layout and rendering

Use UDim2, AnchorPoint, UIListLayout/UIGridLayout, UIPadding, UIAspectRatioConstraint, UISizeConstraint, UITextSizeConstraint, AutomaticSize and UIScale according to ownership and content. Parent layouts own child order/position; do not fight them with direct Position/Size writes. Do not combine Auto sizing, constraints and scale rules without testing their interaction.

Build responsive composition using parent-relative scale plus bounded offsets/constraints. Reflow or collapse low-priority content on compact viewports. Test text expansion, long values, images, empty states and UI scaling. Do not set every property to scale or every property to offsets as a universal rule.

Use TextButton/ImageButton and Activated for cross-input activation where suitable. Avoid mouse-only events for core actions. Use UserInputService.PreferredInput or the project's input abstraction where appropriate; use the Input Action System if adopted. Observe GuiService.PreferredTextSize, GuiService.PreferredTransparency and ReducedMotionEnabled where supported; respond to property changes without overriding player preferences. Do not defeat text scaling with fixed constraints or counter-scaling. Do not globally capture input or break Roblox controls. Make gamepad GuiObject navigation, selection order and focus restoration deliberate.

## 4. Luau architecture and contracts

Use cohesive ModuleScripts and explicit APIs. Avoid one monolithic LocalScript for an entire UI, but do not create needless layers for a one-screen feature. Define typed public data shapes, callback contracts and remote payloads. Prefer --!strict for new and substantially rewritten modules where practical. Fix newly introduced Script Analysis/type warnings; do not silence problems with --!nocheck, broad any or empty pcall blocks.

Represent complex UI flows with explicit state models (for example closed, opening, open, pending, closing, failed) instead of contradictory booleans. Validate state transitions and prevent duplicate activation. Separate server truth from optimistic presentation: pending is not success.

All asynchronous work must have a lifecycle: ownership, cancellation/invalidating token, stale-response check, error path and cleanup. Guard destroyed instances and missing dependencies. Do not use arbitrary wait() delays to “fix” ordering. Prefer events, explicit readiness and bounded retries where justified. Disconnect RBXScriptConnections and cancel owned tweens when views close, rebind, respawn or destroy.

Use pcall only at expected failure boundaries such as yielding platform/API calls or untrusted input parsing, and handle/report failure meaningfully. Do not swallow programmer errors.

## 5. Client/server trust

A UI click requests an action; it does not authorise it. Never let the client decide a purchase, currency balance, item ownership, reward, progression, permission or shared outcome.

For every remote, document the operation, typed payload, rate, server-owned preconditions, response/error contract and idempotency policy. Server code validates structure/size, finite numbers, bounds, permission, ownership, distance, game state, cooldown, duplicate/replay and per-player rate. Never accept arbitrary instance paths or unrestricted operations from the client.

Use MarketplaceService/platform confirmation for purchases. Show pending, success, failure and cancellation truthfully. Do not fake a purchase with a local coin subtraction. Keep secrets and private endpoints server-side.

## 6. Reliability, performance and assets

Avoid per-frame full-tree rebuilds, repeated layout thrashing, unbounded connections, duplicate remote calls, expensive per-frame text/image work and oversized textures. Reuse instances when it reduces cost and complexity; destroy them when ownership ends. Pause decorative work while hidden. Measure with Studio performance tools/MicroProfiler instead of guessing.

Validate imported model/package descendants before insertion. Check asset privacy/permissions, creator, exact licence, attribution, moderation/availability and upload ownership. Keep source/fallback information. Do not treat “visible in a catalogue” as a production permission.

## 7. Testing and acceptance

Test in Studio modes relevant to the feature:
- Test/Test Here/Run for lifecycle and player interaction.
- Client and Server views for replication and trust boundaries.
- Server & Clients for shared state, multi-player UI and remotes.
- Device Emulator for supported resolutions, orientation and input; physical hardware is separate evidence.

Test core journey, back/close, pending/success/rejection, empty/loading/error, retry, double/rapid input, stale async completion after close, respawn/re-entry and server rejection. Inspect Output and Script Analysis. Read back the DataModel/source after editing. Compare with baseline and ensure previously passing screens still work.

Do not claim Studio compile/type/runtime validation when only static text checks ran. Report exact tests, modes, unresolved warnings and unverified conditions.

---
name: ui-engineering
description: Principal Roblox UI engineering: Studio hierarchy, Luau architecture, responsive layouts, reusable components, interaction state, server validation, accessibility and performance.
---

# UI Engineering

Build robust systems, not one-off LocalScripts.

## Architecture
- Inspect project structure and conventions before editing.
- Separate view, controller, state/data adapter, theme/tokens and reusable components.
- Define ownership, public APIs, state transitions, error handling and cleanup.
- Use clear naming, small modules, typed Luau where useful and comments for non-obvious decisions.
- Prefer native Roblox UI/layout/style APIs. Verify current API support before using unfamiliar classes or properties.

## Layout
Use `UDim2`, `AnchorPoint`, list/grid/flex layouts, padding, constraints, `AutomaticSize`, text constraints and safe-area handling intentionally. Use scale for adaptable structure and offsets for controlled detail. Avoid magic-pixel screens. Test extreme aspect ratios, small phones, tablets, ultrawide and orientation changes.

## Interaction and state
Every control defines input, action, feedback, disabled/loading/selected/error states, debounce and focus behavior. Support touch, mouse/keyboard and gamepad. Use explicit state machines for multi-step flows. Handle stale responses, duplicate requests, retries, empty data and disconnects.

## Trust and economy
Client UI is presentation, never authority. Server validates purchases, rewards, inventory, progression and other valuable operations: type, bounds, ownership, price, state, distance, rate and replay. Do not trust client-sent prices, item values, permissions or success claims. Use official MarketplaceService flows for Roblox transactions.

## Performance and lifecycle
Avoid unbounded event connections, uncontrolled loops, per-frame work, repeated heavy construction and unnecessary layout invalidations. Reuse when beneficial. Disconnect listeners, cancel tweens and destroy temporary instances on close/respawn. Profile before claiming optimisation.

## Validation
Test interaction paths, rapid re-entry, respawn, network latency/failure, server rejection, text expansion, device/input changes, focus order and cleanup. Provide exact hierarchy, file placement, setup steps and test evidence. Mark untested runtime claims clearly.

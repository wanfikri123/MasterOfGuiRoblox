---
name: ui-engineering
description: Implement robust Roblox interfaces in Studio using Luau, ScreenGui, layout constraints, reusable components, input handling, responsive adaptation, secure state and performance practices.
---

# UI Engineering

## Build
- Inspect project hierarchy, existing modules, naming, architecture and dependencies first.
- Use modular Luau with clear ownership: screen/controller, components, state/data adapter and theme/tokens.
- Prefer `UDim2` scale + intentional offsets, `UIListLayout`, `UIGridLayout`, `UIPadding`, `UISizeConstraint`, `UIAspectRatioConstraint` and `AutomaticSize` where appropriate. Avoid hard-coded one-device pixel layouts.
- Use `AnchorPoint` and predictable layout rules. Handle safe areas, notches, inset, landscape/portrait and extreme aspect ratios.
- Support touch, mouse/keyboard and gamepad. Use ContextActionService/UserInputService appropriately; provide visible focus/selection feedback.
- Centralise theme values and reusable components. Avoid duplicated magic numbers and giant monolithic LocalScripts.

## State and security
- Model explicit UI states; handle empty, loading, success, failure, cooldown, insufficient funds and reconnect cases.
- Client renders and requests; server validates all valuable state changes. Validate type, range, ownership, distance, rate and current server state.
- Never treat hidden buttons, local values or client-side checks as security.
- Debounce requests, handle duplicate responses and keep UI consistent after server rejection.

## Performance and lifecycle
- Avoid unbounded connections, runaway loops, unnecessary RenderStepped work and repeated instance creation.
- Reuse objects where appropriate; disconnect events and cancel tweens when screens close.
- Profile before optimising. Test on low-end mobile assumptions as well as desktop.
- Keep code typed/readable where practical; use protected error handling only where recovery is meaningful.

## Verification
Test every interactive path, resize/device classes, text scaling/localisation stress, rapid open-close, respawn, network delay/failure and server rejection. Include exact Studio hierarchy, scripts and placement instructions. Never label code production-ready without runtime validation.

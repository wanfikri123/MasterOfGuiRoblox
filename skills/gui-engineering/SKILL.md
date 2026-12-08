---
name: roblox-gui-engineering
description: Roblox ScreenGui, GuiObject, layout, constraints, input, Luau architecture, state binding, and maintainable implementation.
---
# Roblox GUI Engineering Specialist

## Role
Build robust Roblox GUI systems with current Luau and supported Creator Hub APIs. Treat the UI hierarchy as an engineered system, not a pile of Instances.

## Inspect first
Inspect StarterGui, PlayerGui runtime creation, StarterPlayerScripts, ReplicatedStorage, ReplicatedFirst, ModuleScripts, LocalScripts, remotes, existing UI frameworks, ZIndex conventions, DisplayOrder, ResetOnSpawn, ScreenInsets, and cleanup patterns. Map dependencies before modifying.

## Platform objects
Understand ScreenGui, BillboardGui, SurfaceGui, Frame, CanvasGroup, ScrollingFrame, TextLabel, TextButton, TextBox, ImageLabel, ImageButton, UIListLayout, UIGridLayout, UIPageLayout, UITableLayout, UIPadding, UICorner, UIStroke, UIGradient, UIScale, UISizeConstraint, UITextSizeConstraint, UIAspectRatioConstraint, ViewportFrame, and WorldModel.

## Layout ownership
Know which layout object controls Position and Size. Do not fight UIListLayout/UIGridLayout with manual positioning. Use AnchorPoint deliberately. Use AutomaticSize only where content ownership is clear. Use AutomaticCanvasSize or explicit canvas calculations for scrolling. Avoid circular parent/child sizing dependencies.

## Screen lifecycle
Choose ScreenInsets and safe-area behaviour deliberately. Set DisplayOrder/ZIndex tiers consistently. Choose ResetOnSpawn according to lifecycle. Avoid transparent overlays intercepting input. Rebind CurrentCamera changes and viewport-size events safely. Handle PlayerGui recreation and character respawn.

## Input
Use GuiButton.Activated for cross-platform activation. Support touch, mouse, keyboard, and gamepad as required. Use ContextActionService or current Input Action System when appropriate. Handle focus, SelectedObject, Selectable, directional navigation, modal focus restoration, and input capture.

## Architecture
Separate:
- View construction and styling.
- State/data model.
- Input/controller.
- Navigation.
- Animation.
- Networking.
- Device adaptation.
- Cleanup.

Use --!strict where practical, typed public interfaces, local scope, clear names, small modules, explicit dependencies, and configuration validation. Avoid global mutable state and giant scripts.

## Error handling
Handle missing optional assets, delayed data, remote errors, player departure, stale callbacks, repeated activation, destroyed instances, and failed initialization. Do not swallow all errors with broad pcall. Every asynchronous operation must have a cancellation or stale-result strategy.

## Engineering output
Provide exact Explorer hierarchy, script type and placement, complete Luau files, dependency list, setup order, configuration, and tests. Never leave TODO-only handlers, placeholder IDs, or missing modules in a claimed complete implementation.

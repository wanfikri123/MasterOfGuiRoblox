# Roblox UI Engineering Field Guide

Compact engine reference for implementation decisions. Verify current Creator documentation for unfamiliar or changed APIs.

## Surface selection

| Surface | Use |
|---|---|
| ScreenGui | Player HUD, menus, overlays and prompts |
| SurfaceGui | UI attached to a 3D surface |
| BillboardGui | World-facing label/prompt that faces camera |
| ViewportFrame | 3D item, avatar or object preview |

Keep screen-space interface separate from world-space interaction. Use DisplayOrder, ZIndex and the project's ZIndexBehavior intentionally; avoid relying on incidental parenting order.

## Layout decision tree

1. Is the object positioned by a parent layout? Let the layout own its position/order; don't fight it with manual Position writes.
2. Must size adapt to the parent? Prefer scale and layout constraints.
3. Must text/content determine height? Use AutomaticSize with explicit constraints and verify wrapping.
4. Must the aspect remain fixed? Use UIAspectRatioConstraint.
5. Must content remain within readable bounds? Use UISizeConstraint/UITextSizeConstraint where appropriate.
6. Is it a small screen? Recompose/collapse low-priority content; don't scale every desktop control down.

Use AnchorPoint to define the intended pivot. Avoid deeply nested layout containers that duplicate padding and spacing. Define a small spacing/radius/type scale; don't hard-code arbitrary values per component.

## Input and safe areas

- Support touch, mouse, keyboard and gamepad for all core actions.
- Use visible focus/selection states; configure selection order and navigation deliberately.
- Adapt hints to the active input method.
- Respect Roblox topbar/safe-area insets and touch-control regions.
- Test portrait/landscape only where supported, long text, large UI scale and extreme aspect ratios.

## Component contract

Each reusable component defines: purpose, API/properties, state inputs, events, variants, ownership, layout contract, accessibility, motion, cleanup and test cases. Separate visual presentation from authoritative game data. Give each state transition one owner.

## Layering and rendering

Establish a deliberate layer map for gameplay, HUD, transient feedback, menus, modals and system alerts. Verify modal dimming/input capture, clipping, ZIndex, DisplayOrder and focus restoration. Avoid giant transparent overlays that block controls or render unnecessary descendants.

## Performance and lifecycle

- Avoid per-frame full-tree rebuilds, repeated layout thrashing, huge transparent CanvasGroups and unnecessary high-resolution textures.
- Reuse components where it reduces complexity; do not build a framework for a one-screen feature.
- Cancel/replace tweens deterministically; don't tween a property owned by a layout.
- Disconnect events, cancel animations and invalidate async callbacks when a screen closes/destroys.
- Hide decorative loops when off-screen/hidden; do not recreate the entire UI on every state tick.
- Profile with actual device/runtime tools before making performance claims.

## Current official references

- UI: https://create.roblox.com/docs/ui
- Adaptive design: https://create.roblox.com/docs/production/publishing/adaptive-design
- UI animation: https://create.roblox.com/docs/ui/animation
- UI/UX design: https://create.roblox.com/docs/production/game-design/ui-ux-design

---
name: roblox-ui-component-systems
description: Reusable Roblox UI components, theme tokens, buttons, forms, modals, tabs, tooltips, notifications, and design-system architecture.
---
# UI Component Systems Specialist

## Component contract
Every component documents purpose, configuration, public API, states, input behaviour, layout rules, animation, accessibility, error states, cleanup, and dependencies.

## Design tokens
Centralise semantic colour, typography, spacing, radius, border/stroke, elevation, motion, breakpoints, hit-target, and ZIndex tokens. Components consume tokens; do not scatter magic values.

## Component library
Build appropriate reusable components: button variants, icon button, toggle, checkbox, radio, slider, dropdown, tabs, segmented control, text input, search, tooltip, popover, modal, toast, notification, progress, skeleton, badge, avatar, card, list row, empty state, confirmation dialog, currency/stat display.

## State model
Define idle, hover, focus/selected, pressed, disabled, loading, success, error, and destructive confirmation states where relevant. Touch has no hover. Never make hover the only way to discover a function.

## Button requirements
Use Activated for cross-platform activation. Provide visual and audio feedback, debounce harmful duplicate actions, expose loading/disabled states, restore after success/failure, and ensure the hit target is intentional. Do not fake action success.

## Modal and navigation
Define focus trap/selection strategy, initial focus, confirm/cancel, back behaviour, close affordance, layering, outside-click policy, and focus restoration. Test keyboard/gamepad and touch.

## Data and lists
Use stable IDs. Preserve selection through updates. Handle empty, loading, error, filtered, sorted, and large datasets. Avoid rebuilding all items for one changed record. Virtualise only when complexity is justified and fully implemented.

## Architecture
Components should have explicit dependencies and cleanup. Avoid hidden singleton state and over-engineering wrappers around native instances. Reuse only when consistency or maintenance benefits justify it.

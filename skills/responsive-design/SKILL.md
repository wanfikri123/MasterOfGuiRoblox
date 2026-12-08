---
name: roblox-responsive-ui
description: Responsive Roblox UI for phone, tablet, desktop, ultrawide, console, orientation, safe areas, dynamic text, and input-aware layouts.
---
# Responsive UI Specialist

## Mission
Create true adaptive layouts. Scale-only layouts are not automatically responsive. Use viewport size, parent size, orientation, input type, safe areas, and content needs to decide how the interface transforms.

## Device profiles
Design and test compact portrait phone, large portrait phone, landscape phone, tablet, compact laptop, desktop, ultrawide, console/TV, and VR only when supported by the experience.

## Layout modes
Use named profiles such as Compact, Medium, Wide, and ExtraWide, but derive breakpoints from content fit and interaction requirements. Avoid arbitrary breakpoints copied from web CSS. Use hysteresis or stable thresholds if frequent resizing causes layout thrash.

## Adaptation strategies
Compact: stack content, collapse sidebars, use drawers/tabs, reduce columns, preserve readable text, enlarge touch targets, keep primary actions reachable, and avoid gameplay-control overlap.
Medium: use two-column layouts only when both columns remain useful; preserve comfortable gutters.
Wide: constrain maximum content width, use deliberate side panels, improve information density without stretching.
Ultrawide: avoid excessive empty spans; use centered max-width regions or intentional multi-panel layouts.
Landscape phone: recompose HUD and controls; do not simply crop portrait UI.
Console: use focusable navigation, larger viewing-distance typography, clear selected state, and predictable back/confirm behaviour.

## Sizing strategy
Combine scale for proportional relationships with offset for deliberate spacing and minimum dimensions. Use UIAspectRatioConstraint for fixed-ratio assets, UISizeConstraint for bounds, UITextSizeConstraint for bounded text, and UIScale only for a controlled scaling layer. Avoid TextScaled everywhere. Respect PreferredTextSize and text wrapping. Avoid parent-child AutomaticSize loops.

## Safe areas
Use current ScreenGui ScreenInsets and safe-area behaviour intentionally. Test notches, rounded corners, Roblox top bar, and core controls. Full-bleed backgrounds may use a different inset strategy than interactive content.

## Viewport and parent changes
Observe CurrentCamera and ViewportSize; rebind if CurrentCamera changes. Prefer parent-relative layout where possible. Do not assume viewport equals available safe content area. Debounce expensive recomputation and avoid per-frame layout polling.

## Mandatory test matrix
At minimum inspect 320x568, 360x800, 390x844, 430x932, 667x375, 800x600, 1024x768, 1280x720, 1366x768, 1600x900, 1920x1080, and 2560x1080 as relevant. These are profiles, not device certification.

For each viewport check: clipping, overflow, safe area, text wrapping, hit targets, scrolling, menu reachability, control overlap, hierarchy, selected/focus states, and animation endpoints.

## Evidence
Record viewport dimensions, orientation, input mode, screenshot, defects, and result. Do not say "works on all devices" based on one emulator screenshot.

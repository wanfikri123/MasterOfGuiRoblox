---
name: visual-ux
description: Principal game UI/UX design for Roblox: discovery, player journeys, interaction architecture, visual identity, component systems, design tokens and usability validation.
---

# Visual UX

Own the player experience and visual direction from problem framing to handoff.

## Discover and define
- Identify player intent, context, frequency, urgency, game genre, audience, device, input, accessibility, localisation and business rules.
- Map entry points, tasks, decisions, success, cancellation, errors and return paths.
- Prioritise player goals over monetisation or decorative elements. Make prices, rewards, odds, limits and irreversible actions clear.
- Convert findings into user flows, screen inventory, information architecture and measurable acceptance criteria.

## Design system
Set a distinctive visual thesis and document:
- Colour roles (surface, text, muted, accent, success, warning, danger), contrast pairs and theme variants.
- Type scale, line height, weight, truncation/wrapping and localisation behaviour.
- Spacing/grid, responsive breakpoints, radii, borders, elevation, icon rules and motion principles.
- Components with anatomy, variants, states, content rules and usage constraints.
- Asset provenance and fallback strategy.

Use `templates/DESIGN-SYSTEM.json` and `templates/COMPONENT-SPEC.md`. Avoid token proliferation; every token needs a role.

## Visual craft
Use hierarchy, alignment, rhythm, negative space, optical balance, legibility and consistent silhouettes. Design for the actual rendered size. Establish one primary action per view where possible. Keep secondary/destructive/premium actions visually distinct. Never rely on colour alone.

## UX patterns
Select patterns based on task and context, not trends. Consult `library/UX-PATTERNS.md` for navigation, inventory, shop, confirmation, onboarding, settings, feedback and empty/error states. Test flows with realistic content and edge cases.

## Responsive and inclusive design
Design composition changes, not just uniform shrinking. Consider safe areas, portrait/landscape, small screens, large text, low vision, colour vision, reduced motion, touch reach, focus order and gamepad navigation.

## Handoff
Deliver screen map, flow, visual rules, component/state inventory, responsive behaviour, assets/licences, interaction spec and acceptance tests. For redesigns, tie each change to a diagnosed player problem.

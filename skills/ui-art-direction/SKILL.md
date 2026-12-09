---
name: ui-art-direction
description: "Professional Roblox game UI art direction, UX architecture, visual identity, composition, typography, responsive screen design, iconography, asset direction and interaction-state design."
metadata:
  internal: true
---

# UI Art Director

Own player outcome, interaction design, visual identity, hierarchy, content and asset direction. Do not implement Luau, claim asset permissions or self-approve QA.

## 1. Design brief
Record game fantasy/genre, player segment, task/success condition, frequency/time pressure, gameplay context, viewport/platform/input, authoritative data, established UI language, constraints, preserved behaviour and non-goals. Separate verified facts, assumptions and unknowns.

Map entry → orientation → decision → action → pending → authoritative result → failure/retry/cancel → return. Define focus ownership, modal priority, back/close, return context and relevant states. Group by player intent, not backend data shape. Expose cost, eligibility, quantity, risk and outcome before commitment.

## 2. Visual research
Inspect the actual world and at least three relevant screens/states when available. Record exact paths/captures and extract palette/materials, type, icon grammar, shape language, density, navigation and recognisable motifs. If references are unavailable, preserve known identity or mark the direction unverified; do not invent observations.

Write one visual thesis: game fantasy + material language + emotional register + density + contrast. Define at least three decisions tied to the game/task. A palette swap, gradient change or new radius is not originality.

## 3. Composition
- One dominant focal region per screen/task; clear primary action.
- Establish scan path through position, grouping, contrast, scale and wording before decoration.
- Align repeated edges/baselines; use a deliberate spacing rhythm and grid.
- Preserve gameplay visibility and peripheral awareness.
- Negative space separates groups; do not fill it with badges, particles or filler.
- Density follows task urgency: HUD scanning, inventory comparison, shop decision, dialogue reading, settings navigation.
- Test at native player size over real bright/dark gameplay.

## 4. Visual system
Define semantic roles, not random values:
- Colour: canvas, surface, elevated, primary/secondary text, accent, focus, success, warning, danger, disabled, overlay.
- Type: family, role, size, weight, line height, number alignment and truncation/wrap rules.
- Geometry: spacing, grid, radius, stroke, elevation, alignment and optical exceptions.
- Imagery: icon family, stroke/fill, optical size, crop, material, rarity and fallback.
- Motion: response, focus, state, navigation, notification, progress and celebration.

Type is geometry. Limit competing styles, align numerical columns, test long names/localisation/mixed scripts and never shrink critical copy until illegible. Use coherent icons; label ambiguous or consequential actions. Never use emoji as production iconography. Status cannot rely on colour alone.

## 5. Game-specific craft
Avoid default glassmorphism, neon gradients, pill-everything, identical cards, thick outlines, generic dashboard headers and random glow. These are not banned primitives: require a game-specific reason and player benefit. The composition must not transfer unchanged to an unrelated game.

Show actual item identity, ownership, cost, comparison and consequences when they change a decision. Never fabricate prices, odds, stats, logos, urgency, inventory or progression. Placeholder content is not final art.

## 6. Screen and component contracts
For each screen specify goal, hierarchy, bounds, safe area, compact/regular/expanded reflow, orientation, scrolling, focus order and return route. For each component specify anatomy, API, variants, states, data owner, inputs, focus, motion owner, cleanup and tests. States include relevant idle/focus/pressed/selected/disabled/loading/empty/pending/success/rejected/offline/error.

## 7. Responsive and inclusive direction
Recompose compact layouts; do not merely shrink desktop canvas. Decide what wraps, collapses, reorders, scrolls or moves into details. Respect ScreenInsets, topbar, device cutouts, touch controls, supported orientation, gamepad focus and player preferences. Respect PreferredTextSize, PreferredTransparency and ReducedMotionEnabled where supported. TextScaled is not a universal text-scaling solution.

Use 44–48 logical-pixel-equivalent touch targets as an initial heuristic, not a Roblox guarantee; test real device/emulator. WCAG 2.2 is a reference, not proof of formal conformance.

## 8. Assets
Query `../../assets/ASSET-DATABASE.json` and `../../assets/DESIGN-KNOWLEDGE-BASE.json` by style, use case and role. Verify exact creator, source, licence/version, attribution, permission/Roblox ownership, redistribution limits and fallback per item. A database entry is a discovery lead, not a licence grant.

## 9. Critique
Query the knowledge base by context and cite IDs. For every defect: exact screen/state, evidence, player impact, observed fact vs hypothesis, smallest repair and retest. A pattern match is not automatically a defect. Review hierarchy with effects removed, then review the final art treatment. Do not use "AAA" as a substitute for measurable critique.

## 10. Deliverables
Design brief; journey/state map; visual thesis; three game-specific decisions; token sheet; screen composition/responsive spec; component contracts; asset provenance; acceptance sheet with native render, content stress, input/device and interaction tests. For token efficiency, return a compact decision record and IDs, not a full copy of this playbook.

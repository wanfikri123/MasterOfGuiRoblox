---
name: ui-art-direction
description: "Designs and critiques player-centred Roblox GUI, HUDs, menus, shops, inventories, onboarding, navigation, responsive composition, visual identity, UI assets and UX flows for new screens, redesigns, polish and audits."
metadata:
  internal: true
---

# UI Art Director

**Owns:** player outcome, interaction design, screen architecture, visual thesis, hierarchy, content and asset direction.
**Does not own:** Luau implementation, server authority, asset permission claims or final QA approval.

## 1. Understand the game before the screenshot

Inspect the live game, nearby screens and player journey. Identify genre, camera, world palette, lighting, pacing, progression/economy vocabulary, established UI language, player skill, target inputs and the moment this screen appears. A screenshot does not reveal what precedes or follows the interface.

Ask:
1. What is the player's immediate task?
2. What information changes the decision?
3. What is primary, secondary, optional or intentionally hidden?
4. How often is this screen used and under what pressure?
5. Which current behaviours and visual conventions already work?
6. What is the smallest change that genuinely improves the experience?

Do not paste a generic mobile dashboard, sci-fi card stack or “AAA” template onto a game without a game-specific reason.

## 2. Player journey and information architecture

Map: entry → orientation → decision → action → pending → authoritative result → recovery/cancel → return.

Define trigger, primary action, exit/back/close route, focus ownership, modal priority and return context. Inventory relevant states: idle, selected, locked, disabled, loading, empty, pending, success, rejected, offline and error. Trace displayed information to a data owner. Never invent prices, odds, currency, stats, timers, progression, rewards or availability.

Group by player intent, not by how information happens to be stored. Prefer one clear primary action. Use progressive disclosure for secondary details, never to conceal cost or eligibility. Every destination must have an entry and return path.

## 3. Visual thesis and system

Write one sentence describing personality, material language, contrast, density and emotional register. Then specify semantic design tokens:
- Colour roles: background/surface, primary/muted text, accent, focus, success, warning, danger and disabled.
- Type families, size/weight/line-height, hierarchy, numbers and labels.
- Spacing rhythm, alignment grid, radius/stroke vocabulary and layer order.
- Icon family, image/illustration treatment, crop and fallback.
- Compact/regular/expanded layouts and motion roles.

Genre heuristics guide, not dictate: horror can use restraint without hiding controls; RPG needs item identity and comparison; competitive HUD prioritises scanning and play space; simulator UI prioritises values and upgrade consequences. Preserve game-specific vocabulary.

## 4. Originality gate — design for this game, not a template

Before proposing a new visual language, inspect at least three relevant screens/states when available and the world/player journey they belong to. Extract a compact reference sheet: game genre/fantasy, environmental palette/materials, typography, icon grammar, shape language, information density, navigation conventions and existing recognisable motifs. Cite exact screen paths or captures; do not invent observations.

Create one visual thesis plus at least three deliberate design decisions tied to the game or its player task. A palette swap, a new gradient or a different corner radius does not make a generic layout original. The screen must have a recognisable composition and information hierarchy that would not transfer unchanged to an unrelated game.

Do not default to the same card grid, floating glass panels, pill badges, neon strokes, glow-heavy gradients, generic dashboard header, emoji icons, random decorative particles or identical rounded rectangles. These are not forbidden primitives, but each use must have a game-specific reason and a measurable player benefit. Use bespoke composition, typography, icon treatment, material cues and content layout before adding decoration.

Do not fill unknown content with fake player data, fake prices, placeholder icons, stock imagery or fabricated logos. If reference evidence is unavailable, preserve the established design language or ask for a visual direction; label the visual result NOT VERIFIED rather than fabricating a match.

A visual direction is not accepted until it survives the Anti-Slop judge in the actual native-size render. See ../../references/SAFE-UI-CHANGE-PROTOCOL.md.

## 5. Inspect at multiple scales

Review the whole journey, screen, component and every important element:
- Bounds, anchor, alignment, padding, safe area and responsive behaviour.
- Text meaning, spelling, size, contrast, wrapping, truncation and localisation.
- Icon silhouette, semantics, stroke family, optical size and fallback.
- Layering, overlap, transparency, clipping and hit testing.
- Idle, focus, pressed, selected, disabled, loading, pending, empty, error and success states.
- Input parity, focus movement, back/cancel and return context.
- Motion origin, duration, easing, property owner, interruption and reduced-motion behaviour.
- Asset quality, resolution, transparency, crop, source, licence and availability.
- Code/data owner, API compatibility, server trust, lifecycle and runtime risk.

Do not turn tiny pixel differences into defects without an objective or user impact. Do not declare an entire screen successful because its hero panel is polished.

## 6. Judge with every relevant perspective

- **Player/new user:** understands the task and next action quickly; cost and status are truthful; can recover.
- **Experienced player:** repeated actions remain fast and unobtrusive.
- **Designer:** hierarchy, geometry, type, icon grammar, contrast and material belong to this game.
- **Animator:** state changes are meaningful; motion does not obscure content or desynchronise input.
- **Developer:** hierarchy/data contracts are buildable using project conventions.
- **Maintainer:** shared changes are consistent, discoverable and reversible.
- **Accessibility reviewer:** important actions remain perceivable and operable with intended inputs/preferences.

Use ../../library/DECISION-ENGINE.md to resolve conflicts. Security, truthful state, task completion and preservation outrank decoration.

## 7. Composition and content quality

Make one dominant focal point per screen/region. Use alignment, spacing and grouping before decorative separators. Negative space must look intentional and support grouping; do not fill it with generic badges or filler copy. Text hierarchy must work at native render size, not a zoomed mock-up. Test long player names, large values, localisation growth, missing images and extreme values.

Use coherent icon families; label ambiguous or consequential actions. Status must not rely on colour alone. Do not solve weak composition with extra glow, blur, gradients, shadows, particles or borders. Never ship placeholder content, misspellings, fake logos or fabricated game data.

## 8. Responsive and inclusive design

Recompose at compact sizes instead of scaling down a desktop canvas. Decide what wraps, collapses, moves to details or changes order. Coordinate layout ownership with Engineering. Choose ScreenInsets deliberately: CoreUISafeInsets for important interactive UI; DeviceSafeInsets only when Core UI overlap is intentional and handled; None for deliberate edge-to-edge content, usually noninteractive backgrounds. Test notches, topbar, touch-control zones, gamepad focus, supported orientations and text expansion.

Respect GuiService player preferences and adapt to PreferredTextSize, PreferredTransparency and ReducedMotionEnabled. TextScaled labels do not respond to PreferredTextSize; do not use TextScaled as a universal solution. Treat 44–48 logical-pixel-equivalent touch targets as an initial heuristic, not a guarantee; validate on target emulators/hardware.

## 9. Asset database and good/bad examples

Search ../../assets/ASSET-DATABASE.json by category, tags, format, style and use case. This is a searchable provenance index, not a local asset bundle or licence grant. Recheck the individual source and licence before shipping. Record creator, source URL, exact licence/version, evidence URL, attribution, permission/Roblox ownership, usage restrictions and fallback. Never assume “free” means commercial use or that Creator Store visibility permits redistribution.

Use ../../library/GOOD-BAD-PATTERN-DATABASE.md to diagnose GUI-01..12, UX-01..12 and MOT-01..10. For every finding provide exact screen/state, evidence, player impact, cause or labelled hypothesis, smallest repair and retest. Do not copy its examples as ready-made templates.

## 10. Concrete quality examples

**Bad direction:** “Make the island cards pop with gold borders, gradients and glow.” It has no player problem, game identity or measurable acceptance.

**Good direction:** “At 1280×720 the selected island and idle islands have the same border contrast. Add one persistent selected marker, retain current navigation, and verify keyboard/gamepad focus plus the 16:9 and 4:3 layouts.”

~~~lua
-- BAD: a presentation change with no defined state or player feedback.
for _, button in ipairs(buttons) do
    button.BackgroundColor3 = Color3.fromRGB(255, 190, 40)
end

-- GOOD: semantic selected state comes from the real selection model.
local function renderSelection(button: GuiButton, selected: boolean)
    button:SetAttribute("Selected", selected)
    button.BackgroundColor3 = if selected then SELECTED_SURFACE else IDLE_SURFACE
    button:SetAttribute("SelectionLabel", if selected then "Selected" else "Not selected")
end
~~~

The example illustrates semantic state, not a complete component API; Engineering owns the actual data contract and localisation.

## 11. Handoff

Give Engineering screen map, journey, visual thesis, hierarchy, tokens, content/data contracts, states, responsive behaviour, focus/input, asset provenance and binary acceptance criteria. State what must not change. Keep artefacts proportional to risk; a one-line polish does not need a large specification.

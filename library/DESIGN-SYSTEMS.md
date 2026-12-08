# Roblox UI Design-System Playbook

A design system exists to make an experience coherent and maintainable. It is not a mandate to force every screen into one template.

## Foundations

Start from the game's visual thesis and player needs. Define:
- Semantic colour roles and interaction/status meaning.
- Typography family, weights, sizes, line heights and number styles.
- Spacing scale and layout grid.
- Radius, stroke, elevation and layer vocabulary.
- Icon family, image treatment and asset provenance.
- Motion roles, duration families and easing vocabulary.
- Responsive behaviour based on composition constraints.

Use templates/DESIGN-SYSTEM.json, replacing every placeholder. Tokens describe semantic roles, not isolated arbitrary values. A theme should be consistent without flattening hierarchy.

## Component taxonomy

Build components when reused or when shared behaviour deserves one owner:
- **Primitive:** text, icon, surface, divider, focus ring.
- **Control:** button, toggle, slider, dropdown, input.
- **Pattern:** tabs, item tile, resource row, tooltip, toast, modal.
- **Section:** inventory grid, shop offer, quest tracker, dialogue panel.
- **Shell:** HUD layer, menu root, navigation frame.

Each component documents API, states, variants, data owner, layout, focus, motion, cleanup and tests.

## Variants and states

Use variants for semantic differences (primary/secondary/destructive, compact/regular, rarity/status). Avoid combinatorial theme props with unclear meaning. State is behaviour, not a visual variant: hover, pressed, focus, selected, disabled, pending, success and error remain explicit.

## Governance

A token change affects every consumer. Search dependencies, update representative captures, test shared components and retain a reversible migration. Do not rename public tokens or APIs without tracing references. Avoid one-off overrides; document essential exceptions.

## Review

Does the system improve consistency, iteration speed, accessibility and change safety? If an abstraction makes a screen harder to understand or adds fragile coupling, simplify it.

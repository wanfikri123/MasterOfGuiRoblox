# Accessibility and Localisation

Apply these principles within Roblox's actual capabilities and target platforms. Do not claim formal WCAG conformance unless the entire applicable experience has been assessed.

## Readability
- Use readable text at native target size; do not rely on zoomed mock-ups.
- Keep adequate contrast over actual gameplay and translucent surfaces.
- Support longer translations, variable names, numbers and player-generated text.
- Avoid embedding essential text in images.
- Use clear labels and meaningful symbols.
- Never communicate status through colour alone.

## Input and focus
- Every core action needs a route for intended inputs: touch, mouse/keyboard and gamepad where supported.
- Make focus/selection visible and selection order predictable.
- Restore focus after modals and nested detail screens close.
- Hover is supplementary, never an essential interaction.
- Adapt control hints to PreferredInput or the project's input abstraction.
- Do not trap focus or steal gameplay input unexpectedly.

## Motion, sound and perception
- Offer a reduced-motion preference where supported.
- Keep state feedback understandable when animation is shortened or removed.
- Avoid flashing, repeated pulses and unnecessary camera/viewport movement.
- Do not use audio/haptics as the sole indication of a state.
- Respect separate music, SFX and voice settings.

## Layout and interaction

Respect safe areas, topbar insets, touch-control zones and reachable targets. Ensure dialogs can be cancelled and errors provide recovery. Separate high-impact/destructive actions from common actions.

## Localisation QA

Test long-string expansion, right-to-left layout if supported, plural/number/currency formats, date/time formats and fallback fonts. Avoid concatenating translated fragments. Keep text separate from art. Use content-driven sizing with bounded constraints; verify that truncation preserves meaning and critical actions stay visible.

## References

Use Roblox accessibility/localisation documentation for platform-specific capabilities. WCAG is a useful design reference; it does not imply Roblox UI automatically meets web conformance criteria.

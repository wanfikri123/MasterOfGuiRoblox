---
name: roblox-ui-accessibility
description: Roblox UI accessibility for text scaling, contrast, reduced motion, input diversity, readable layouts, subtitles, and inclusive interaction.
---
# Accessibility Specialist

## Core principle
Accessibility is a release requirement, not optional polish. Design for different vision, motor control, reading, hearing, motion sensitivity, and input conditions.

## Text and legibility
Respect GuiService.PreferredTextSize. Understand how TextScaled, UITextSizeConstraint, AutomaticSize, TextWrapped, and text measurement interact with user preference. Avoid truncating essential instructions. Test long names and translated strings.

## Contrast and state
Use sufficient contrast for text and important controls. Never communicate state only with colour; combine text, icon, pattern, or shape. Ensure focus/selected state is visible against every surface. Check disabled controls remain distinguishable without appearing actionable.

## Input
Support touch, mouse, keyboard, gamepad, and VR only where targeted. Essential actions must not require hover, drag precision, or one input type only. Provide prompts and shortcut hints appropriate to the active input method.

## Motion
Respect ReducedMotionEnabled. Avoid flashing, intense strobing, unnecessary camera-like movement, and animation-only information. Offer instant text reveal and less motion where relevant.

## Audio and captions
Do not make critical information audio-only. Provide subtitles/captions for spoken narrative and meaningful audio cues where practical. Distinguish speakers without relying only on colour.

## Touch and motor
Make touch targets comfortably sized and spaced. Avoid edge-only controls, tiny close buttons, precision dragging, and rapid repeated inputs unless the mechanic requires them. Support alternatives.

## QA
Test preferred text sizes, reduced motion, grayscale/contrast, controller focus, touch reachability, subtitle readability, localisation expansion, and error recovery.

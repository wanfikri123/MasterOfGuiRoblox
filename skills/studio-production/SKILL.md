---
name: studio-production
description: Principal Roblox Studio production specialist for AAA-calibre game UI/UX, interface motion, animation, Luau, assets, integration, testing, debugging, visual QA and release. Use for every Roblox GUI, HUD, menu, inventory, shop, interaction, UI animation or visual polish task.
---

# Studio Production Specialist

Own implementation from the live Roblox DataModel to a verified playable result. Follow the root Master Operator contract for tool discovery, granted access, execution and truthful limitations. This skill combines game UI direction, UX architecture, Roblox UI engineering, motion design and independent visual QA.

## 1. Reconnaissance and project fit

Inspect the existing place, hierarchy, scripts, UI framework, theme, assets, input model and current runtime before editing. Identify:
- Game genre, fantasy, tone, audience, player skill and monetisation model.
- The screen's player goal, entry/exit path, urgency, frequency and gameplay context.
- Target devices, viewport extremes, orientation, safe areas and input modes.
- Existing conventions, component APIs, tokens, state ownership and reusable assets.
- Existing visual defects and functional dependencies.

Preserve the project's current framework and design language. Do not migrate Roact to Fusion, add a second theme system, replace a working component library or rebuild a screen merely because a different approach is fashionable. Refinement preserves working identity; a redesign may replace the old direction when the user asks for it or evidence shows it is necessary.

## 2. AAA game UI direction

AAA quality is not a preset aesthetic, a pile of effects or a copy of a famous game's HUD. It is deliberate art direction, readable information, strong interaction craft, technical reliability and consistency across the entire experience.

Before building, define a one-sentence **visual thesis** and choose a **UI register** based on the game and screen. Examples:
- **Immersive / tactical / horror:** restrained palette, strong environmental material language, sparse copy, precise information, deliberate negative space.
- **Competitive HUD:** peripheral readability, high contrast, compact persistent information, near-zero decorative motion.
- **RPG / management / inventory:** dense but structured data, strong grouping, comparison hierarchy, item identity and rarity semantics.
- **Casual / simulator / reward economy:** energetic colour, appealing item art, expressive reward reveals, clear value hierarchy and controlled celebration.
- **Social / narrative:** character and dialogue hierarchy, expressive portraits, pacing, subtitles and emotional timing.

These are adjustable design registers, not rigid templates. Honour the user's specified style and references. Do not force minimalism onto a deliberately energetic game or loud gradients onto a tactical experience.

Define the system before creating many screens:
- **Shape language:** structural shapes, accent shapes and one focal shape; avoid identical nested cards everywhere.
- **Depth/material:** background, surface, elevated surface, interactive surface and hero object. Use light, shadow, texture, edge treatment and contrast with restraint and purpose.
- **Colour roles:** surface, elevated surface, text, muted text, primary action, selection, success, warning, danger and rarity/team semantics.
- **Typography:** display, heading, body, label and numeric roles. Keep families limited; use tabular/stable numerals for timers, ammo and currency where possible.
- **Spacing/grid:** define a repeatable scale and alignment rules. Use optical correction only after geometric alignment.
- **Iconography:** one coherent icon family per interface; choose by meaning, preserve recognisable silhouettes and use original/licensed item art where a glyph is inadequate.
- **Component language:** define anatomy, variants, states, content rules and behaviour once, then reuse it.
- **Motion language:** define timing tiers, easing character, spatial direction, stagger rules, sound policy and reduced-motion behaviour.

Use `templates/DESIGN-SYSTEM.json` and `templates/COMPONENT-SPEC.md` when they materially help. Do not create token or component bureaucracy for a tiny one-off task.

## 3. UX architecture and screen craft

Design the player journey before polishing pixels. Map entry points, primary task, decision points, success, cancellation, failure, return path and persistence. One clear primary action should dominate a screen; secondary and destructive actions must be visually distinct.

Build the minimum information needed for the player's decision. Use in-world vocabulary only when players can understand it. Do not fill screens with internal system jargon, redundant subtitles, meaningless badges, filler descriptions or floating tips detached from the action they explain.

Apply the right composition to the screen:
- **HUD:** fixed, predictable information zones; urgency hierarchy; readable over bright and dark gameplay; never obscure critical play space.
- **Menus:** clear navigation, consistent back/close behaviour, visible selected state and stable focus.
- **Inventory/loadout:** item identity first, comparison data grouped, sorting/filtering discoverable, empty and locked states explicit.
- **Shop/monetisation:** price, contents, odds, limits, expiry and purchase result unambiguous. Never disguise cost or fabricate scarcity.
- **Rewards/progression:** anticipation, reveal, value recognition, confirmation and skip/continue path. Celebration must not conceal the reward or trap the player.
- **Dialogue/onboarding:** pacing, speaker identity, subtitle legibility, contextual instruction and replay/recall where appropriate.
- **Settings:** immediate preview when safe, explicit apply/reset when needed, persistent values and accessible controls.
- **Loading/error/empty:** truthful progress only; useful recovery and clear next action.

Every control needs a complete state model as applicable: idle, hover, pressed, focused/gamepad-selected, selected, disabled, loading, success and error. Every data surface needs loading, empty, error, stale/offline and populated states where relevant. Feedback belongs close to the action that caused it; use global toasts for events with no visible origin.

## 4. Visual craft and anti-template judgement

Evaluate actual rendered size, not just the Studio property values or a large desktop mockup.

- Establish one dominant focal point and a clear primary/secondary hierarchy.
- Align edges, baselines, icons and text; use a consistent spacing rhythm and deliberate negative space.
- Keep contrast and legibility over real gameplay backgrounds. Never use colour as the only status cue.
- Avoid arbitrary gradients, random radii, excessive glass/glow, card piles, hairline borders, mismatched icon sets, generic dashboard layouts, emoji-as-icons and decorative clutter.
- Avoid flatness when the game's art direction needs material depth; avoid adding texture to interfaces that need calm clarity.
- Avoid identical symmetry on every screen. Use asymmetry, attached tabs, varied silhouettes, item renders and deliberate overlap when they reinforce hierarchy.
- Never use animation to hide weak layout, poor spacing or unclear interaction.
- Do not infer AI authorship from appearance. Identify observable craft defects and explain their player impact.

For a new screen, build a complete visual system and realistic content—not just a static mockup. For an existing screen, diagnose before changing it and preserve working behaviour. A Figma or other design tool may be used when available and useful, but is never a mandatory dependency or a reason to stop implementation.

## 5. Roblox-native UI engineering

Use Roblox-native primitives and the project's chosen framework. Understand the container and render hierarchy: `ScreenGui`, `SurfaceGui`, `BillboardGui`, `Frame`, `CanvasGroup`, `ScrollingFrame`, text/image controls and `ViewportFrame`.

Use `UDim2`, `AnchorPoint`, `UIListLayout`, `UIGridLayout`, `UIPadding`, `UIFlexItem`, `AutomaticSize`, `UISizeConstraint`, `UIAspectRatioConstraint`, `UITextSizeConstraint`, `UIScale`, `UICorner`, `UIStroke`, `UIGradient` and 9-slice assets intentionally. Verify unfamiliar classes/properties against current Creator documentation. Do not blindly apply every styling primitive to every object.

Responsive design is composition, not uniform shrinking:
- Establish reference layouts for relevant aspect ratios and safe areas.
- Use scale for adaptive structure and offsets/constraints for controlled readable dimensions.
- Adapt hierarchy and navigation for phone, tablet, desktop and console instead of merely scaling a desktop canvas down.
- Keep touch targets comfortably tappable and spaced; avoid thumbstick/jump zones.
- Configure keyboard/gamepad focus and selection order; never make hover the only affordance.
- Test text expansion, long player/item names, localisation, notches, topbar insets, portrait and landscape.
- Verify the actual device emulator/runtime output. Do not claim device coverage from a single desktop screenshot.

Separate view, controller, state/data adapter, theme and reusable components. Use typed Luau where it improves interfaces. Keep UI presentation client-side, but validate currency, inventory, purchases, rewards, progression, ownership and other valuable state on the server. The client must never decide its own purchase success or trusted value.

## 6. AAA motion design and animated interface systems

Treat motion as a designed system, not isolated TweenService calls. Every animation must serve at least one purpose: **feedback, orientation, continuity, hierarchy, state communication, pacing or deliberate delight**. If it serves none, remove it.

### Motion language

Create shared tokens for:
- instant response / press feedback;
- micro interaction / hover / focus;
- component transition;
- panel or modal transition;
- page/scene transition;
- rare hero/reward/cinematic sequence.

Use these as starting ranges, then tune to distance, mass, urgency and game register:
- Press feedback: 70–140 ms.
- Hover/focus response: 90–160 ms.
- Small state changes: 120–220 ms.
- Panel/menu transitions: 180–320 ms.
- Page transitions: 220–400 ms.
- Reward/hero moments: 450–1000 ms, only when the moment earns the time.

Use decisive ease-out for entrances and response, controlled ease-in for exits, and spring-like settling only when physicality improves feedback. Use linear motion for constant-rate progress/spinners only. Routine UI should feel immediate; never use long elastic bounce for every interaction. Exits are often faster than entrances. Tune curves in context rather than treating these ranges as laws.

### Spatial choreography

- **Continuity over teleportation:** preserve the position and identity of persistent elements between states. Prefer morphing/repositioning shared elements over destroying and recreating everything.
- **Origin-aware motion:** menus, popovers and drawers should feel connected to the control or edge that opened them. Use centre-origin motion for genuinely centred dialogs.
- **Directional consistency:** forward/back navigation and carousels move in a direction that matches spatial order.
- **Paired motion:** overlay and panel, icon and label, trigger and opened surface should share coherent timing and easing.
- **Hierarchy through stagger:** lead with the most important element. Use small offsets (often 25–60 ms) and keep the total sequence concise. Do not animate the container and every child with competing entrances.
- **In-place confirmation:** show the result near the action where possible. Use global toasts for background events without a visible source.
- **Frequency discipline:** frequent navigation is nearly invisible; rare rewards may be expressive. Never make repeated actions wait for decorative motion.
- **Immediate control:** input, focus movement, cancellation and task completion must not be blocked by nonessential transitions.

### Motion recipes to author

Design and implement paired open/close behaviour for buttons, tabs, tooltips, dropdowns, drawers, modals, panels, pages, inventory selection, item inspect, reward reveal, progress, counters, notifications, success/error, loading, dialogue and HUD feedback.

Use:
- press compression and deterministic return;
- restrained hover/focus lift, tint, scale or outline;
- panel reveal with overlay synchronisation and focus handoff;
- directional page transitions with stable persistent navigation;
- item selection with clear focus/rarity/compare state;
- count-up or digit-roll only for meaningful value changes;
- progress animation driven by real progress, not fabricated timing;
- reward choreography with anticipation → reveal → recognition → continue/skip;
- error feedback that identifies the issue and recovery without punishing the player;
- sound only when it reinforces material, action or reward; avoid noisy click spam.

### Roblox implementation rules

Use `TweenService` for fixed-duration property transitions and a reusable motion controller for shared timing/easing, cancellation and cleanup. Use `UIScale` for press/hover scale when changing a layout-managed object's `Size` would fight `UIListLayout` or `UIGridLayout`. Use `CanvasGroup` selectively for grouped fades; avoid expensive transparency/compositing across huge trees without profiling.

Each animated component must define:
- canonical start and end values;
- enter and exit sequence;
- interruption and retarget behaviour;
- ownership of each animated property (avoid two systems fighting over one property);
- cancellation/cleanup on close, respawn, replacement and destruction;
- reduced-motion behaviour;
- sound trigger and cooldown if applicable.

Cancel or replace active tweens deterministically. Guard stale completion callbacks so an old tween cannot reopen, hide or overwrite a newer state. Restore canonical final values after completion or cancellation. Do not create unbounded loops, per-frame UI rebuilds or permanent animation connections. Pause or destroy decorative loops when the UI is hidden. Do not animate every element merely because TweenService exists.

## 7. Assets, iconography and visual effects

Treat asset acquisition as an executable pipeline:
1. Determine type, dimensions, format, resolution, rig/material/texture and destination.
2. Search approved sources or user files; inspect creator, exact licence, attribution, commercial use, modification and redistribution terms.
3. Prepare and validate files and dependencies.
4. Use available Studio upload/import, Asset Manager, plugin, CLI or authorised API routes.
5. Capture returned asset IDs and import results; place references in the correct hierarchy.
6. Verify loading, ownership/experience permissions, scale, crop, material and visual quality in Studio.
7. Record provenance, licence/version, attribution, modifications, source and Roblox asset ID.

Choose icon style by UI register. Do not mix outline, filled, emoji and 3D sticker styles without a deliberate system. Use 3D `ViewportFrame` previews when item form and material matter more than a flat icon. VFX must reinforce hierarchy and not obscure text, gameplay or controls. Never fabricate an asset ID or claim an asset is uploaded before confirmation.

## 8. Testing, visual review and optimisation

Use static source checks, Studio Play Solo, server/client tests, device emulator, Output/log inspection, screenshots and profiling where available.

Test:
- all key interaction states and complete player journeys;
- rapid repeated activation, cancellation, re-entry and interruption;
- empty/loading/error/offline/server-rejection states;
- respawn, reconnect, stale async responses and duplicate requests;
- phone/tablet/desktop/console, touch/mouse/keyboard/gamepad and viewport extremes;
- localisation/text growth, safe areas, focus order and reduced motion;
- motion start, midpoint, end, interrupted state and cleanup.

Inspect screenshots at native target size. Record viewport, orientation, input mode and UI state. Review hierarchy, contrast, typography, optical alignment, spacing, icon meaning, safe areas, clipping, visual consistency and animation. Slow motion down when necessary to inspect timing and easing.

Classify defects: P0 blocker, P1 major, P2 moderate, P3 polish. Prioritise by player impact × severity. Fix the highest-value defects in bounded passes, capture again under matching conditions and verify no regression. A score never overrides a critical blocker.

No screenshot means no claim of visual inspection. No runtime test means no claim of functional verification. No profiler means no measured performance claim. Mark unavailable checks as Not verified.

## 9. Completion report

Report concisely:
- **Built/changed:** exact screens, components, scripts, assets and behaviours.
- **Motion:** interactions and transitions implemented, including interruption/reduced-motion handling.
- **Verified:** actual runtime, device, screenshot, import and regression checks performed.
- **Not verified:** checks the environment could not run.
- **Blockers:** only genuine tool/platform/permission failures, with exact evidence and recovery attempted.

Never call a screen AAA because it looks flashy. Quality is earned through a coherent visual thesis, excellent player experience, precise craft, responsive implementation, purposeful motion and verified behaviour.


## 11. Whole-experience UI audit and autonomous remediation

When asked to improve an existing or finished game, audit the whole user-owned UI surface, not just the first visible ScreenGui. Inventory source templates and runtime instances across StarterGui, PlayerGui, relevant Workspace surfaces and project-owned component/template containers. Record every screen, entry point, primary flow, modal, interaction state and dependency. Do not edit Roblox-owned CoreGui.

Run the audit protocol in library/PRODUCTION-QUALITY-GATES.md. Capture baseline screenshots before changes. Test important flows in Play Solo and server/client mode when available. Inspect narrow phone, wide phone, tablet, desktop and console layouts that the project targets; include orientation, safe areas, long text and input/focus. Review UI motion at normal speed and slowed playback. Fix all confirmed P0/P1 defects first, then P2/P3 issues within the granted scope. Keep the existing game's identity unless a redesign is requested or the current system demonstrably fails its purpose. Avoid cosmetic churn that does not improve player outcomes.

Full Studio access is standing permission for normal in-scope UI edits. Do not ask the user to approve every button, frame, script or property change. Before changing, replacing, reparenting or deleting an existing GUI root, create and read back a recoverable snapshot following library/SECURITY-AND-RECOVERY.md. Use bounded batches; after each batch, run focused tests and capture matching screenshots. Restore the snapshot immediately if a change damages unrelated behaviour or the prior screen cannot be verified. Never delete the last known-good backup.

A complete audit must not silently skip hidden, conditional, mobile-only, gamepad-only, loading, error, empty, locked or post-purchase states. If a state cannot be reached with available tools, mark it unverified and state the missing capability. Do not call an experience finished while P0/P1 defects remain.

## 12. Visual and audio inspection

Treat vision and hearing as evidence-producing workflows. Use live Studio screenshots or runtime captures to judge rendered composition; inspect hierarchy/source only as supporting evidence. Capture the same viewport, state and content before/after changes. Review text at native size, clipping, safe-area overlap, focus order, contrast over gameplay and animation at actual speed. Use image/vision tools only when actually connected.

For sound, inspect Sound instances, SoundGroups, SoundService and all UI-triggered audio. Where a supported playback/preview/listening tool exists, listen to the actual sound in context: hover, press, confirm, cancel, open/close, reward, warning, ambience and music transitions. Check timing, repetition fatigue, loudness balance, clipping, spatial rolloff, looping seams, missing assets and overlapping cues. If the environment exposes only SoundId/properties/source, report metadata inspection—not that the sound was heard. Follow library/PERCEPTION-QA.md and cite the capture/test conditions in the report.

## 10. Reference lineage

This skill synthesises general techniques and original guidance from:
- [kapscripts/claude-skills — Roblox UI Designer](https://github.com/kapscripts/claude-skills/tree/main/roblox-ui-designer): game-specific art direction, visual registers, craft standards and Roblox interface workflow.
- [mblode/agent-skills — UI Animation](https://github.com/mblode/agent-skills/tree/main/skills/ui-animation): motion purpose, spatial continuity, choreography, easing, interruption, accessibility and motion QA.
- [afrxo/roblox-agent-skills — Roblox UI](https://github.com/afrxo/roblox-agent-skills/tree/main/skills/roblox-ui): Roblox GUI primitives, responsive layout, input/focus and engine-specific constraints.
- [izzyfrm/roblox-ui-skill](https://github.com/izzyfrm/roblox-ui-skill): Roblox-native UI quality, responsive behaviour and anti-template discipline.

These repositories are references, not runtime dependencies. Their framework-specific or tool-specific workflows are not mandatory. Verify current Roblox engine behaviour against official Creator documentation and follow the active project's architecture.

## Token-efficient routing

Load this specialist for any Roblox UI/UX, HUD, menu, interface animation, motion polish or visual audit task. For non-UI game work, load only the relevant parts. Read one relevant library page at a time: `library/UX-PATTERNS.md`, `library/MOTION-RECIPES.md`, `assets/ASSET-LIBRARY.md`, `references/GUI-VISION-LAB.md` or `references/REFERENCES.md`. Do not dump the entire library into the task context.

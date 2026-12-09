# Safe UI Change Protocol

This protocol is mandatory before modifying an existing Roblox interface. It is a safety and quality gate, not optional advice.

## 1. Classify the request before touching the DataModel

Choose exactly one mode and record it:

- **AUDIT:** inspect and report only. No writes.
- **PATCH:** repair named, evidenced defects while preserving the current design and behaviour.
- **REDESIGN:** change visual direction or information architecture only when the user explicitly requests a redesign or approves a concrete proposal.
- **NEW:** create a new screen/component without replacing unrelated existing UI.

"Make it better", "polish this", or "fix the UI" is not blanket permission to rebuild the interface. Start with AUDIT, then PATCH only confirmed defects. Do not silently escalate PATCH into REDESIGN.

Create a scope allowlist containing the verified place, exact ScreenGui/root paths, affected descendants, source modules, shared components and properties permitted to change. Everything outside that allowlist is protected.

## 2. Baseline and recoverability gate

Before any write:

1. Verify the correct Studio process/window, place name, PlaceId, UniverseId, local project path and Edit/Play state. Recheck before each high-risk operation.
2. Read the live hierarchy, source templates, runtime clones, relevant callsites, attributes, constraints, layout objects, remotes and state owners.
3. Record the player journey and all working states that must survive.
4. Capture a baseline render at a recorded viewport, orientation, UI scale, input mode and state. Record existing Output/Script Analysis findings separately.
5. Snapshot the exact affected root and source files. Verify that the snapshot is readable and that a concrete restore operation exists.
6. Save a named checkpoint or source-control commit before structural work.

If the baseline cannot be inspected, do not guess at a replacement. If the affected root cannot be restored, remain read-only for structural/destructive changes. Missing render evidence means visual acceptance is NOT VERIFIED.

## 3. Destructive-operation stop list

The default mutation strategy is **PATCH IN PLACE**.

Never perform these operations on an existing production UI root without explicit redesign/destructive scope, a verified snapshot and a tested restore route:

- Destroy or replace the ScreenGui/root or rebuild its entire descendant tree.
- Call ClearAllChildren, bulk Destroy, mass reparent or recursive deletion over a live GUI tree.
- Delete and recreate working buttons, controllers, remotes, BindableEvents, attributes or shared components merely to simplify generated code.
- Rewrite every Position/Size/ZIndex/DisplayOrder/ScreenInsets/ResetOnSpawn value through a broad loop.
- Replace the project's UI framework, naming convention, state model or navigation stack for convenience.
- Remove unknown descendants or scripts because their purpose is unclear.

When the user explicitly requests a full rebuild, stage the replacement beside the live root under a clearly named temporary/staging container. Do not swap it into production until hierarchy, state, input, render and regression checks pass. Keep the original root intact until acceptance.

Use an explicit instance/property allowlist for writes. Broad descendant loops are allowed only for a bounded, verified set of newly created or specifically approved instances. Never infer permission from tool availability.

## 4. Small-batch implementation contract

- Make one coherent, reviewable change batch at a time.
- Preserve root identity, public module APIs, event names, attributes, remote contracts, data ownership, navigation and established visual language unless a defect requires a documented change.
- Read back every modified instance, property and source file.
- Keep layout ownership singular: do not write Position/Size against active layout-owned objects; do not introduce competing tween/layout writers.
- Do not insert unreviewed models, plugins, scripts, remote loaders or asset bundles. Inspect descendants and source before use.
- Never fabricate live data, item prices, rewards, player counts, timers, status or asset provenance.
- If a write affects an unexpected instance or changes more descendants than the allowlist, stop immediately and restore the snapshot before continuing.

## 5. Game-specific visual originality gate

Before building or restyling, inspect at least three relevant existing screens/states when available, plus the game world and player journey. Record:

- Genre and player fantasy.
- The game's existing palette and environmental materials.
- Typography and number treatment.
- Icon/illustration grammar.
- Shape language, spacing density, borders, layering and motion character.
- One recognisable visual signature tied to this game, not merely a fashionable UI trend.

Write a visual thesis and identify at least three deliberate, non-decorative design decisions that express the game's identity or improve the player's task. Examples include a distinctive navigation model, item presentation, map treatment, bespoke iconography, information hierarchy or a world-derived material system.

Reject a design that could be pasted unchanged into an unrelated simulator, anime RPG, obby or shooter. A palette swap is not originality.

Do not default to generic card grids, floating glass panels, random neon outlines, thick gradients, glow on every element, badge spam, identical rounded rectangles, stock dashboard layouts, emoji icons, filler labels or meaningless motion. Use any of these only when the inspected game's identity and player task justify them. Prefer precise composition, meaningful negative space, strong typography, intentional asymmetry and custom asset treatment over decoration.

Use real project assets or verified sources. Never present placeholder art, fake logos, invented statistics or generic stock imagery as finished work. If the game has no usable reference evidence, preserve its current language or ask for a direction; do not invent a new identity and claim it matches.

## 6. Matched verification and rollback

After each batch:

1. Read back the changed hierarchy, properties and source.
2. Capture the same viewport/state as the baseline.
3. Compare clipping, alignment, text, safe area, focus, hit targets, input, navigation, animation, performance and working behaviour.
4. Re-run the exact player journeys that passed before the change, plus relevant edge cases and shared consumers.
5. Inspect Output and Script Analysis; separate pre-existing findings from new ones.
6. Save and read back the saved state.

Rollback immediately if a previously working path breaks, unrelated UI changes, root identity changes unexpectedly, controls become dead, layout ownership conflicts, clipping worsens, data/status becomes false, or a new P0/P1 appears. Do not patch over an unexplained regression. Restore first, diagnose second.

## 7. Evidence-based visual acceptance

- **E1:** source/hierarchy inspected. Not visual proof.
- **E2:** actual rendered screen inspected at native target size. Required for visual approval.
- **E3:** player interaction journey executed. Required for functional approval.
- **E4:** target emulator/device matrix inspected. Required for claims about those devices.

A code diff, generated mock-up, design description or screenshot of a different state is not proof. If the agent cannot capture the actual render or execute the journey, it must say NOT VERIFIED and must not award a visual/function PASS.

## 8. Required change report

Report mode, exact allowlist, protected paths, baseline evidence, snapshot/restore location, changed paths/instances, read-back result, matched render comparison, regression journeys, new Output findings, rollback status and all unverified capabilities. No "complete", "fixed" or "AAA" claim without evidence for the exact claim.

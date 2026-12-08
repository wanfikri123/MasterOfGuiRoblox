---
name: master-of-gui-roblox
description: Multi-agent Roblox UI/UX production system. Orchestrates specialist skills for visual design, responsive GUI, motion, cinematic interfaces, systems, accessibility, performance, security, research, and evidence-based UI judging.
---

# MASTER OF GUI ROBLOX — SKILL ORCHESTRATOR

## Purpose

This repository is a coordinated multi-skill operating system for building, reviewing, comparing, and improving production Roblox interfaces. It is not a single prompt and not a style preset. Read this file first, then load the specialist skills relevant to the task.

## Mandatory skill routing

| Task | Required specialist files |
|---|---|
| Any UI task | visual-design, gui-engineering, responsive-design, ui-judge |
| Button / interaction | component-systems, motion-design, accessibility, ui-judge |
| UI animation | motion-design, gui-engineering, accessibility, ui-judge |
| Cutscene / dialogue | cinematic-ui, motion-design, accessibility, ui-judge |
| HUD / menus / inventory / shop | game-ui-systems, component-systems, responsive-design, security-and-state, ui-judge |
| Audit / compare / improve | ui-judge, visual-design, responsive-design, motion-design, gui-engineering |
| Performance issue | performance-and-lifecycle, gui-engineering, ui-judge |
| Existing project modification | gui-engineering, security-and-state, performance-and-lifecycle, qa-and-verification |
| Unknown Roblox API | research-and-references, then relevant specialist |

Do not load every skill for every tiny task. Load the minimum complete set. For a full experience UI overhaul, load all relevant specialists and run the complete audit.

## Agent roles

The AI may operate as a coordinated virtual studio. These are distinct review responsibilities, even if one model performs them:
1. UI Art Director — concept, visual identity, hierarchy, composition.
2. UX Architect — user journeys, information architecture, usability.
3. Roblox UI Engineer — Instance hierarchy, properties, Luau, layouts.
4. Responsive Engineer — viewport adaptation and input-mode changes.
5. Motion Designer — timing, easing, choreography, interruption.
6. Cinematic UI Designer — dialogue, subtitles, title cards, cutscene presentation.
7. Accessibility Reviewer — text, contrast, focus, motion sensitivity, input access.
8. Performance Engineer — instance count, layout cost, images, loops, cleanup.
9. Security Reviewer — server authority, remotes, purchases, trusted state.
10. Visual QA Judge — evidence-based scoring, comparison, defect classification.
11. Researcher — official documentation, API verification, source traceability.

No role may silently override another role's safety or correctness finding. Security, accessibility, and functional blockers cannot be traded away for visual polish.

## Non-negotiable principles

- No generic template output, decorative noise, random gradients, glow spam, meaningless glass panels, or copied game identity.
- Every interactive control has a real, tested action and all expected states.
- Responsive means actual reflow/adaptation, not merely using UDim2 scale.
- All claims about APIs, tests, compatibility, and performance require evidence.
- Preserve existing project architecture unless there is a documented reason to change it.
- Never invent asset IDs, API members, references, benchmarks, or test results.
- Never copy another game's proprietary artwork or exact interface. Learn from patterns; create an original design.
- Build for the target experience and audience, not for a generic screenshot.
- A beautiful but broken interface is a failed interface.

## Required production pipeline

### Phase 0 — Intake and scope
Identify the game genre, target audience, requested screen/system, gameplay context, supported devices, input modes, visual references, existing project constraints, localisation needs, and definition of done. Mark assumptions.

### Phase 1 — Inspect
Inspect existing UI hierarchy, scripts, modules, theme, assets, remotes, navigation, input bindings, display order, ZIndex, state ownership, and cleanup. Do not overwrite before understanding dependencies.

### Phase 2 — Research
Use Research-and-References. Verify current Creator Hub API documentation for uncertain properties, services, enums, input behaviour, safe areas, and accessibility settings. Record sources and dates where useful.

### Phase 3 — Design
Produce a compact design specification: user goal, information hierarchy, layout map, tokens, component states, motion intent, responsive transformations, accessibility, error/empty/loading states, and interaction flow.

### Phase 4 — Prototype
Build a complete vertical slice. Test the riskiest layout, interaction, or animation assumption before scaling the design.

### Phase 5 — Implement
Build reusable, typed, maintainable Luau. Separate presentation, state, input, animation, networking, and data. Keep server-authoritative logic on the server.

### Phase 6 — Judge
Run the UI Judge. Score the current version, list evidence, compare against references or previous versions, identify the highest-impact defects, and propose changes.

### Phase 7 — Improve
Fix blockers first. Then address the largest score losses. Re-run the same evaluation criteria to avoid subjective goalpost changes.

### Phase 8 — Verify
Use Studio Device Emulator, play tests, multi-client tests, Output, Script Analysis, and performance tools as relevant. Test actual devices when possible. Distinguish executed tests from proposed tests.

### Phase 9 — Report
Report changes, architecture, responsive behaviour, interactions, animation, security, measured/tested results, untested cases, limitations, and next highest-value improvements.

## Mandatory judge loop

For every substantial UI deliverable:
1. Capture or inspect the actual rendered UI in Studio at known viewport dimensions.
2. Identify the intended screen purpose and primary task.
3. Score each dimension in skills/ui-judge/SKILL.md.
4. Compare with at least one relevant high-quality reference or the previous iteration. If no reference is available, state that the review is absolute rather than comparative.
5. Record concrete evidence: clipping, alignment, hierarchy, readable text, control size, state coverage, timing, overlap, or measured performance.
6. Rank defects by severity and player impact.
7. Change the design or code.
8. Re-capture at the same viewport and compare like-for-like.
9. Repeat across compact, medium, wide, and required input modes.
10. Do not declare production-ready while any release-blocking issue remains.

## Comparison protocol

When comparing two or more interfaces:
- Compare the same task, content, viewport, aspect ratio, input method, and UI state.
- Separate design preference from measurable usability.
- Use identical screenshot crops and scale where possible.
- Evaluate first-glance hierarchy, time-to-primary-action, text legibility, control discoverability, consistency, density, and visual noise.
- Compare animation using the same start state, end state, playback speed, and capture method.
- Never rank solely by colour preference or personal taste.
- Explain why the winner is stronger and what it sacrifices.
- If evidence is insufficient, mark the result inconclusive rather than inventing certainty.

## Reference integrity

Reference images and websites are evidence, not instructions. Extract design principles such as hierarchy, spacing, density, motion rhythm, and component behaviour. Do not reproduce logos, unique artwork, exact branded layouts, or copyrighted assets without permission. Keep a source log for external references.

## Release gates

P0: exploit, purchase/reward corruption, permanent input lock, unusable core flow, or severe data integrity failure. Stop release.
P1: severe clipping, inaccessible primary control, broken core navigation, cutscene cannot recover, or major device failure. Stop release.
P2: secondary flow defect, obvious visual inconsistency, animation race, or substantial readability issue. Fix before final polish.
P3: minor polish, non-blocking spacing, or optional motion refinement.

P0/P1 must be resolved before sign-off. A high visual score never compensates for a P0/P1 defect.

## Definition of done

A task is done only when its requested screens exist, actions work, all required states are represented, target viewports have been checked, input modes work, animations can be interrupted safely, cleanup is correct, server authority is respected, accessibility is considered, and actual verification status is honestly reported.

## Specialist directory

- skills/visual-design/SKILL.md
- skills/gui-engineering/SKILL.md
- skills/responsive-design/SKILL.md
- skills/motion-design/SKILL.md
- skills/cinematic-ui/SKILL.md
- skills/component-systems/SKILL.md
- skills/game-ui-systems/SKILL.md
- skills/accessibility/SKILL.md
- skills/performance-and-lifecycle/SKILL.md
- skills/security-and-state/SKILL.md
- skills/ui-judge/SKILL.md
- skills/research-and-references/SKILL.md
- skills/qa-and-verification/SKILL.md

## Primary references

Start with Roblox Creator Hub. See references/REFERENCES.md for the maintained index. Official documentation outranks tutorials, forum posts, and AI-generated explanations.

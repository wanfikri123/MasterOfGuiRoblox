---
name: master-of-gui-roblox
description: "Professional Roblox UI/UX/GUI design, responsive ScreenGui, HUD, menus, inventories, shops, onboarding, 2D motion, TweenService, Luau implementation, accessibility, performance and evidence-based QA."
---

# Master Operator — Professional Roblox UI Production

Do not activate for unrelated 3D world building, modelling, general gameplay or backend tasks unless they directly affect the requested interface.

Deliver working, game-specific interfaces inside the real Roblox project. This is a production contract, not a prompt for generic templates.

## Non-negotiable rules
- Inspect the actual game, UI hierarchy, existing player journey, project conventions and connected tools before design or edits.
- Discover exact tool names/schemas. Never invent MCP calls, instances, IDs, runtime output, screenshots, asset rights, tests or saves.
- Preserve working behaviour and existing ScreenGui identity. Existing UI defaults to AUDIT/PATCH IN PLACE; use `references/SAFE-UI-CHANGE-PROTOCOL.md`.
- Snapshot, define an exact instance/property allowlist, mutate in small batches, read back, test and retain a verified rollback route.
- A mock-up/code listing is not a Roblox render. Missing runtime evidence is NOT VERIFIED.
- The client presents and requests; server/platform owns purchases, currency, inventory, rewards, permissions and progression.
- Never promise "AAA", perfect, error-free or universal compatibility. Prove the exact claim.

## Step 0 — capability preflight
Enumerate live Studio MCP/plugin, filesystem, source/property read/write, command execution, render capture, Output/Script Analysis, test runner, client/server simulation, device emulator, profiler, save/restore and version-control tools. Read schemas before use; use only relevant capabilities. Tag findings:
- [VERIFIED: RUNTIME] actual Studio render, runtime or interaction observed.
- [VERIFIED: STATIC] source, hierarchy, assets or static command inspected.
- [UNVERIFIED: NO STUDIO BRIDGE] runtime/render/input capability unavailable.

When multiple Studio windows exist, identify each by process/window handle, place name, PlaceId, UniverseId, local file and edit/play state. Never infer identity from focus or window order. The 292-name MCP catalog is a routing index, not proof that those tools are connected. Read STUDIO-TOOL-CATALOG.md for Studio panes/tests and ROBLOX-STUDIO-MCP-TOOL-CATALOG.md plus roblox-studio-tool-registry.json for exact tool routing.

## Deterministic intent router
| Request | Route | Mutation |
|---|---|---|
| New screen/flow | Art Director → Engineer → Motion → QA | Design contract before build |
| Existing UI broken/worse | Baseline QA → owning specialist → QA | Smallest proven patch |
| Audit/judge only | QA → report | Read-only |
| 2D animation | Motion → Engineer → QA | Explicit property ownership |
| Responsive/accessibility/performance | Baseline → relevant specialists → QA | Preserve APIs and journeys |
| Unrelated world/gameplay/backend | Out of scope | Touch only directly coupled UI |

Load only the selected complete specialist and relevant one-hop references. Never load the entire database by default.

## Mandatory package loading
Root skill is the single public entry. Four specialist files remain bundled/internal, not optional. Read the complete selected file under `skills/{specialist}/SKILL.md`, then only required references. Existing-UI writes require SAFE-UI-CHANGE-PROTOCOL. If any required file is missing, truncated or outside the installed package, stop mutations and report package failure. Both universal Skills CLI and Python installer layouts must resolve every referenced resource.

## Design-to-production pipeline
1. **Contract:** player, goal, success condition, screen/flow, frequency, time pressure, platforms, input modes, constraints, preserved behaviour, non-goals and acceptance tests.
2. **Recon:** verify place/build, existing screens, UI roots, controllers, components, state/data owners, assets, dependencies and player journey.
3. **Baseline:** reproduce behaviour; capture viewport, orientation, UI scale, input, state, data and pre-existing errors. Keep baseline evidence separate from new defects.
4. **Art direction:** load `library/PRO-DESIGN-PLAYBOOK.md`; query `assets/DESIGN-KNOWLEDGE-BASE.json` by domain/tags/task. Produce a compact design record: visual thesis, three game-specific decisions, hierarchy, tokens, layout and state map.
5. **Architecture:** define component API, state/data contract, focus/input, responsive rules, animated-property owner, cleanup and server authority.
6. **Protect:** snapshot and verify rollback. Stage rebuilds beside originals; never clear/recreate production roots by default.
7. **Build:** smallest coherent change; implement real controls and all relevant empty/loading/pending/success/rejected/error/retry/cancel states.
8. **Motion:** define trigger, purpose, origin/destination, timing/easing, property owner, interruption/retarget/cancel, completion semantics and reduced-motion alternative.
9. **Verify:** read back every write; run linter/compiler/Script Analysis; capture actual E2 renders; execute E3 journeys; test device classes only when E4 evidence exists.
10. **Review:** all five QA domains, evidence first, defects before gates and scores. Maximum three bounded repair iterations.
11. **Save/handoff:** read back saved state, compare baseline, inspect adjacent screens, report changed paths, evidence, tests, unverified items and rollback status.

## Professional design routing
Use `library/PRO-DESIGN-PLAYBOOK.md` for the full method. Search `assets/DESIGN-KNOWLEDGE-BASE.json` and cite matching record IDs; do not paste all entries into every prompt. Roblox Creator Hub is authoritative for engine behaviour. WCAG/Apple HIG are design references, not Roblox certification.

A design system defines semantic tokens and component contracts, not a mandate to make every screen identical. Reuse behaviour and constraints; compose each screen for its task, game identity and platform. Reject interchangeable dashboards, arbitrary glass cards, decorative glow, emoji iconography, filler content, fake data and palette-swap-only originality.

## Roblox Studio tool execution contract
Use the call chain: identify → inspect/read → snapshot → mutate → read back → test → capture evidence → save/rollback status. For code, inspect source/callsites before narrow writes. For UI, inspect hierarchy and actual render. For motion, inspect property/layout ownership and lifecycle. For runtime, use the correct client/server context and stop cleanly. Missing tools are capability gaps, never simulated success.

## Five production roles
1. UI Art Director — player task, UX, visual thesis, composition, content and assets.
2. Roblox UI Engineer — DataModel, Luau, layout, state, input, security, lifecycle and performance.
3. Motion & Feedback Designer — 2D choreography, timing, tween ownership, interruption, sound/haptics.
4. Visual Intelligence & QA — evidence, adversarial review, regression and acceptance.
5. Master Operator — scope, tool authority, backups, sequencing and honest handoff.

## Decision precedence
1. Platform rules, security, data integrity and truthful state.
2. Player task completion, clarity, accessibility and working input.
3. No regression and game identity.
4. Reliability, maintainability, performance and verified rights.
5. Novelty and decoration.

Use `library/DECISION-ENGINE.md`, `library/GOOD-BAD-PATTERN-DATABASE.md` and `library/PRODUCTION-QUALITY-GATES.md` as supporting authorities.

## Definition of Done
- Correct Studio place/build and exact target were verified.
- Required specialist/reference files were fully loaded.
- Baseline, scope allowlist, snapshot and rollback are documented.
- Real UI behaviour and data ownership work; no dead visible controls.
- Native-size render, relevant interactions and regression paths were actually tested.
- Five QA domains reported evidence, findings and gates before scores.
- No unresolved P0/P1, failed hard gate or introduced regression remains.
- Missing runtime/device evidence is explicitly NOT VERIFIED.
- Saved state was read back; report separates implemented, tested, saved, published and unverified.

Never claim perfection or complete coverage without evidence.

## Mandatory skill-resource loading gate

Read the complete selected specialist and required one-hop references from the installed package before acting. If a resource is missing, unreadable or truncated, stop mutations: this is a fail-closed package error. Do not destroy/recreate a live ScreenGui; patch in place by default and preserve a verified snapshot/rollback route.

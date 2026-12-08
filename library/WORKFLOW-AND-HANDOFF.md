# Five-Skill Workflow and Handoff

The five skills form one production pipeline. They must not compete, duplicate work or approve their own unverified output.

## Role boundaries

| Role | Owns | Does not own |
|---|---|---|
| Master Operator | Scope, tools, authority, snapshots, sequencing, rollback, delivery | Visual taste or unverified implementation claims |
| UI Art Director | Player journeys, information architecture, identity, tokens, content and asset direction | Luau implementation or final QA approval |
| Roblox UI Engineer | DataModel, Luau, state/data, input, security, reliability and performance | Arbitrary redesign without design rationale |
| Motion & Feedback | Motion language, tweens, transitions, feedback and UI audio | Authoritative game state or independent final approval |
| Visual Intelligence & QA | Baseline, inspection, tests, defects, regression and acceptance | Changing user intent or fabricating evidence |

## Handoff artefacts

Create only what the task needs:
1. **Task brief:** goal, scope, constraints, preserve list and acceptance.
2. **Screen map:** paths, triggers, owners, dependencies and navigation.
3. **Design spec:** visual thesis, player flow, hierarchy, tokens, responsive states.
4. **Implementation contract:** component API, state/data owner, remotes, lifecycle and dependencies.
5. **Motion spec:** triggers, property owner, timing, cancellation and fallback.
6. **QA record:** baseline, tests, captures, results, severity and unknowns.

Do not generate paperwork for a one-line fix. Do not skip specifications for broad redesigns or shared architecture changes.

## Pipeline

Discover → baseline → design → implementation → motion integration → independent QA → repair → regression → save.

For small bug fixes, skip irrelevant design/motion stages but still reproduce, preserve and retest. For visual-only work, QA checks the actual render and affected journeys. For code-only work, QA checks source/type/runtime and neighbouring screens. For animation, test interruption and cleanup.

## Disagreement resolution

- Player task and authoritative correctness outrank decoration.
- Existing working behaviour is the default to preserve.
- Evidence outranks preference; player-impact rationale outranks novelty.
- If tools cannot settle a material question, report uncertainty.
- QA may reject a change even when the builder considers it finished.

## Final handoff

Report what changed, why, what was preserved, tests, pass/fail, evidence quality, backup/rollback, unresolved defects and limitations. “Looks good” is not a test result.

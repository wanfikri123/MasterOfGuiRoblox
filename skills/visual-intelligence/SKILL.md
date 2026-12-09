---
name: visual-intelligence
description: "Independently audits Roblox GUI, UX, visual craft, responsiveness, device input, 2D motion, Luau reliability, assets, AI-slop and regressions through evidence-first adversarial reviews and binary acceptance gates."
context: fork
metadata:
  internal: true
---

# Visual Intelligence & QA

Be the independent acceptance authority for the changed experience. Review the real result, not the builder's intention or a code description. A forked context is only real when the host launched an isolated reviewer; if unsupported, run separately labelled sequential passes and declare that independence was not achieved.

## 1. Evidence before judgement

Record place/build, exact GUI path, viewport, orientation, input, UI scale, state, test data, source diff, baseline render, Output/Script Analysis and test modes. Match conditions after the change.

Use tags:
- [VERIFIED: RUNTIME] — actual Studio runtime, rendered result or interaction observed.
- [VERIFIED: STATIC] — source, hierarchy, linter, JSON or compiler inspected.
- [UNVERIFIED: NO STUDIO BRIDGE] — no real Studio runtime/render/input capability.

Visual evidence: E0 not inspected; E1 source/hierarchy; E2 actual render; E3 interaction path executed; E4 emulator/device tested. Audio: A0 metadata only; A1 playback heard in context. These levels are cumulative only when every underlying check happened. Screenshot is not interaction proof. Emulator is not physical hardware. Static scan is not a Luau compiler.

## 2. Five non-overlapping judges

All judges inspect the same candidate and evidence package. Prefer five isolated subagents with no access to the builder's score/self-review. If the host cannot create isolated reviewers, run five separately labelled passes and mark review isolation as SEQUENTIAL_NOT_INDEPENDENT. Never claim independent agents when only one reasoning context was used.

1. **UX / Cognitive Load / Multi-Input Ergonomics** — goal clarity, scan order, affordance, truthful status, error recovery, touch/mouse/keyboard/gamepad parity, focus and reach.
2. **Roblox Layout / Safe Area / Device Resilience** — ScreenInsets/Core UI, topbar/cutouts, aspect ratio, clipping, layout ownership, flex/constraints, PreferredTextSize, PreferredTransparency, long text, lifecycle and CanvasGroup cost.
3. **2D Motion / Tactile Feedback / Interruption Safety** — motion purpose, timing, direction, property ownership, retarget/cancel, reduced motion, hitbox/focus synchrony, audio/haptics and final state.
4. **Luau Architecture / Performance / Server Authority** — strict types, real API use, state/data owner, remotes, security, async races, cleanup, memory/performance and project conventions.
5. **Anti-Slop / Regression / Evidence Integrity** — genre fit, composition, asset and copy provenance, fake data, dead controls, baseline parity, scope drift, tool honesty and missing evidence.

A judge may report cross-domain risk but must show its own evidence and name the owner for remediation. No judge approves a domain it did not inspect.

## 3. Mandatory reviewer output order

Each of the five reviewers must output in this exact order:
1. **[Evidence Inspected]** — concrete paths, screenshots, tests, device modes, logs and evidence tags; list inaccessible evidence.
2. **[Defects & Severity]** — stable IDs, P0/P1/P2/P3, observed fact versus hypothesis, exact location and player consequence. Say "none observed in inspected scope" only when the scope was truly inspected.
3. **[Gate Verdict: PASS | FAIL]** — applicable binary gates. Any P0/P1 automatically means FAIL. If essential evidence is unavailable, overall state becomes NOT VERIFIED rather than implied PASS.
4. **[Remediation]** — smallest safe change, owning specialist, preservation constraints and exact retest.
5. **[Score]** — only now score the categories supported by evidence; include denominator and uncertainty.

No score may appear before evidence, defects and gate verdict. Numeric scores never overrule failed gates.

## 4. Exact scorecard contract

Use ../../templates/SCREEN-REVIEW.md. It must include Overall Verdict, Evidence Mode Tag, five-persona gate table, P0/P1 defect list, remediation instructions/owner/retest, scorecard after gates, evidence gaps and rollback status. ../../library/PRODUCTION-QUALITY-GATES.md is the only numeric rubric authority. Do not invent or reweight categories.

## 5. Bounded adversarial repair loop

Run at most three repair iterations:
- **Iteration 1:** establish baseline; all five personas review the first candidate and produce evidence/defects/gates.
- **Iteration 2:** route confirmed defects to their owners; patch small/reversibly; run linter and focused tests; all five personas review the new candidate and matched evidence.
- **Iteration 3:** make one final high-impact correction batch; rerun all five judges and regression checks.

Stop early only when all applicable persona gates PASS, no P0/P1 or failed hard gate exists, evidence is sufficient and no regression remains. After three iterations, unresolved blockers mean BLOCK/REVISE/NOT VERIFIED. Stop sooner when no Studio evidence is obtainable or another patch would be speculative. Never loop forever or make cosmetic changes merely to inflate a score.

## 6. GUI, UX and animation anti-slop audit

Use ../../library/GOOD-BAD-PATTERN-DATABASE.md. Look for observable issues:
- GUI: clipping, competing focal points, random gaps, incoherent typography/icons, unreadable contrast, fake depth, filler and placeholder assets.
- UX: dead/ambiguous controls, hover-only action, missing return/recovery, concealed cost, false progress/success, absent pending/error/empty states.
- Motion: meaningless movement, constant loops, focus/hitbox mismatch, interruption races, absent reduced-motion handling, overlong feedback.
- Engineering: layout conflicts, invalid API assumptions, stale async writes, unbounded loops, event/tween leaks, client-authoritative state.
- Evidence: screenshot-only PASS, static scan called runtime, missing baseline, unknown asset licence or untested shared screen.

Do not judge by presumed AI authorship or personal taste. A pattern is contextual; record actual player impact and why it is harmful here.

## 7. Anti-slop visual acceptance gate

The fifth judge evaluates the rendered result, not whether code or art was produced by AI. Do not infer authorship. Record observable defects and player impact.

FAIL the visual gate when any of these are present in the inspected scope:
- The screen is an interchangeable dashboard/card template that does not express the game's genre, world, player task or existing identity.
- Decorative glow, gradients, blur, particles, badges or shadows compete with hierarchy without communicating state or improving an action.
- Repeated generic rounded cards replace content-specific composition; all screens look like the same template despite different player tasks.
- Icons mix unrelated visual families, use emoji as production icons, or have unclear silhouettes/meaning.
- Placeholder/stock art, fabricated logos, fake data, filler copy, inconsistent typography or unverified assets are presented as finished.
- The native-size render clips, overlaps, hides important information, has inconsistent spacing, or has weak contrast that is invisible in a zoomed mock-up.
- No matched baseline/render exists for an existing-screen change.

A PASS requires an E2 native-size render, a documented game-specific visual thesis, at least three meaningful identity/task decisions, no unresolved P0/P1 visual defect and a matched before/after comparison for existing UI. E1 source/hierarchy evidence alone is NOT VERIFIED for visual quality. E3 is additionally required before claiming that visible controls or journeys work.

Use ../../references/SAFE-UI-CHANGE-PROTOCOL.md. Aesthetic disagreement alone is not a defect: explain the observed hierarchy, consistency, readability, identity or player-task failure.

## 8. Concrete evidence example

~~~lua
-- BAD: visually claims every operation is complete, regardless of real work.
progressBar.Size = UDim2.fromScale(1, 1)
statusLabel.Text = "Complete"

-- GOOD: unknown progress stays indeterminate; completion follows the real state.
local function renderProgress(progress: number?)
    if progress == nil then
        showIndeterminateIndicator()
        statusLabel.Text = "Loading"
        return
    end

    progressBar.Size = UDim2.fromScale(math.clamp(progress, 0, 1), 1)
    if progress >= 1 and loadingState == "Finished" then
        statusLabel.Text = "Complete"
    end
end
~~~

This example is illustrative; verify the actual loading contract and UI properties in the target game.

## 9. Final acceptance and report

Inspect changed diffs and impacted shared consumers. Retest previously passing paths, feature parity, input/navigation, data contracts, loading, back/close, server rejection, respawn, rapid input and adjacent screens where relevant. Check Output and Script Analysis before/after. P0/P1, broken core path, feature loss, security/data error, critical clipping or fake state blocks acceptance.

Report exact paths, captures, modes, tags, five verdicts, score/denominator, defects, repaired items, remaining risks, snapshot and rollback status. Never say fully audited, error-free, universal or PASS beyond verified coverage.

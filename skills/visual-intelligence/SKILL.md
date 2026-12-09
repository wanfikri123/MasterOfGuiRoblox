---
name: visual-intelligence
description: "Audits Roblox GUI, UX, motion, Luau reliability and regression through evidence-backed adversarial review, artifact integrity and fail-closed acceptance."
context: fork
metadata:
  internal: true
---

# Visual Intelligence & QA

A convincing report is not evidence. Builder claims, generated screenshots, invented logs, planned tests and self-assigned scores are untrusted until inspected.

## Reviewer execution integrity

Five personas are five review responsibilities, not proof that five independent agents ran.
- Prefer five isolated reviewer sessions. Record host-issued session/run IDs and the exact candidate revision.
- If isolation is unavailable, run five sequential domain passes and label them `SEQUENTIAL_NOT_INDEPENDENT`. Never call these five agents, independent reviewers, consensus or a jury.
- Never invent reviewer identities, session IDs, tool output, screenshots, tests, observations or consensus.
- A persona that did not inspect its domain reports `NOT_VERIFIED`; it cannot inherit another judge's approval.
- The validator checks report structure, artifact existence, SHA-256, references, score arithmetic and verdict consistency. It cannot prove truthful observations or genuine reviewer independence.

## Evidence chain

Bind each review to one immutable candidate: commit or Studio place/build; exact GUI path; baseline and candidate conditions; viewport, orientation, input, UI scale, state and test data; evidence manifest with relative path, SHA-256, level and description; exact tool/provider and test command or interaction path.

Evidence levels: E0 not inspected; E1 source/hierarchy/static; E2 actual rendered screenshot; E3 executed player interaction; E4 emulator or physical-device test (identify which); A0 audio metadata; A1 playback heard in context.
- E2 requires an existing image artifact whose hash matches the manifest.
- E3 requires execution output/trace/recording, exact reproduction steps and observed result.
- E4 names emulator versus physical hardware.
- A filename, assertion, plan, mock-up or model-generated description is not proof. Screenshot is not interaction proof; static scan is not runtime proof.
- Existing-screen visual approval requires matched baseline and candidate E2 captures. Functional approval requires E3 for each critical journey. Device claims require E4 for each claimed class.
- If evidence is inaccessible, stop at NOT_VERIFIED; never fabricate substitutes.

## Five non-overlapping review responsibilities

All five inspect the same candidate revision and evidence manifest.

1. **UX / Cognitive Load / Multi-Input Ergonomics** — player goal, scan order, affordance, truthful status, error recovery, touch/mouse/keyboard/gamepad parity, focus and reach.
2. **Roblox Layout / Safe Area / Device Resilience** — ScreenInsets/Core UI, topbar/cutouts, aspect ratio, clipping, layout ownership, flex/constraints, PreferredTextSize, PreferredTransparency, long text and lifecycle.
3. **2D Motion / Tactile Feedback / Interruption Safety** — motion purpose, timing, direction, property ownership, retarget/cancel, reduced motion, hitbox/focus synchrony, audio/haptics and final state.
4. **Luau Architecture / Performance / Server Authority** — strict types, actual API use, state/data owner, remotes, security, async races, cleanup, memory/performance and project conventions.
5. **Anti-Slop / Regression / Evidence Integrity** — genre fit, composition, asset/copy provenance, fake data, dead controls, baseline parity, scope drift, tool honesty and missing evidence.

Cross-domain risks cite evidence and name the remediation owner. No judge approves a domain it did not inspect.

## Required report order — evidence before score

Every persona reports in this exact order:
1. **Evidence inspected:** evidence IDs, paths, hashes, levels, candidate revision, exact tests and inaccessible items.
2. **Findings:** stable defect IDs; P0/P1/P2/P3; exact location; observed fact versus hypothesis; player impact; evidence IDs. If none, say "none observed in inspected scope" and define the scope.
3. **Binary domain gate:** PASS / FAIL / NOT_VERIFIED. P0/P1 forces FAIL. Missing essential evidence forces NOT_VERIFIED.
4. **Remediation:** smallest safe patch, owner, preservation constraints and exact retest.
5. **Score:** only now score canonical categories actually inspected. Unknown is UNASSESSED, never silently zero or full credit.

No aggregate score, average, star rating or overall score before all five domain reports and hard-gate disposition exist.

## Canonical score and verdict authority

Use `../../library/PRODUCTION-QUALITY-GATES.md` as the sole numeric rubric. Do not invent, rename, reweight or duplicate categories.
- Report assessed points / assessed possible points and unassessed categories.
- Include a category's possible points only if relevant evidence was inspected.
- Sum category points mechanically; never average judge scores or score outside the persona's domain.
- P0/P1, failed hard gate or confirmed regression means BLOCK.
- Essential missing evidence means NOT_VERIFIED, even if every judge writes PASS.
- REVISE is for evidence-sufficient, correctable non-blocking issues.
- PASS requires all five applicable gates PASS, sufficient E2/E3 evidence, no P0/P1, no failed hard gate, no unresolved regression and verified rollback for existing UI changes.

## Anti-slop and regression audit

Judge observable player impact, not presumed AI authorship or personal taste. Fail visual acceptance for interchangeable generic templates, meaningless decoration, fabricated logos/data, filler copy, incoherent icon families, placeholder assets presented as final, clipping/overlap, weak contrast or missing matched baseline. Require a game-specific visual thesis and at least three meaningful identity/task decisions.

Inspect dead controls, hover-only actions, missing pending/error/empty/recovery states, false progress/success, focus/hitbox mismatch, interrupted tween races, resource leaks, invalid API assumptions, client-authoritative state and shared-screen regressions. Record exact evidence and location; contextual patterns are not automatic defects.

## Bounded repair loop

At most three iterations: (1) baseline and five domain reports; (2) patch confirmed defects in bounded reversible batches, rerun focused tests and all five reviews; (3) one final high-impact correction batch, rerun all five and regression checks. Stop earlier when Studio evidence is unobtainable or the next patch is speculative. After three iterations, unresolved blockers mean BLOCK, REVISE or NOT_VERIFIED. Never churn cosmetics to inflate a score.

## Final acceptance report

Use `../../templates/SCREEN-REVIEW.md` and produce machine-readable JSON accepted by `scripts/validate_judgement.py`. Run it against the actual evidence directory. A validator pass checks structure and artifact integrity only; it is not a truth detector.

Report candidate revision, evidence manifest, reviewer execution mode, five domain verdicts, defects, canonical assessed score, evidence gaps, test modes, snapshot and rollback status. Distinguish implemented, statically checked, rendered, interacted, device-tested, saved and published. Never claim fully audited, error-free, independent or PASS beyond verified coverage.

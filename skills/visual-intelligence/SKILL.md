---
name: visual-intelligence
description: "Evidence-locked professional critique of Roblox UI/UX, visual identity, composition, typography, responsive layout, 2D motion, accessibility, Luau reliability and regression."
context: fork
metadata:
  internal: true
---

# Visual Intelligence & QA

Acceptance authority, not praise generator. A polished report is not evidence; a score never overrules a failed gate.

## 1. Reviewer integrity
Five roles are five responsibilities, not proof of five independent agents. Use five isolated contexts with unique host-issued reviewer/session references. If unavailable, label `sequential-not-independent`; overall verdict cannot PASS and scores are provisional. Never invent identities, sessions, observations, screenshots, logs, tests or consensus. Builder self-review is diagnostic, not acceptance.

## 2. Freeze evidence
Record PlaceId, UniverseId, build/commit, exact GUI path, viewport, orientation, UI scale, input, state, data, capture tool/session and timestamp. Matched baseline/candidate captures are required for existing UI.
- E1: source/hierarchy/properties/static analysis.
- E2: actual rendered Roblox screen capture.
- E3: executed player interaction with observable result.
- E4: emulator/device execution; name the environment and do not claim physical hardware from emulator.
A mock-up is not E2; screenshot is not E3; test name is not result. Hash artifacts and validate with `../../scripts/validate_review_report.py`.

## 3. Five non-overlapping domains

The canonical review responsibilities are **UX / Cognitive Load**, **Roblox Layout / Safe Area**, **2D Motion / Tactile**, **Luau Architecture / Performance**, and **Anti-Slop / Regression**. Complete at most three repair iterations.
1. UX/cognitive load/multi-input — task clarity, scan order, recovery, truthful status, touch/mouse/keyboard/gamepad and focus. PASS requires E3.
2. Roblox layout/safe area/device resilience — ScreenInsets, topbar/cutouts, aspect ratio, clipping, layout ownership, constraints, text growth. PASS requires E2; E4 for device claims.
3. 2D motion/tactile feedback/interruption — purpose, timing, easing, continuity, property ownership, cancellation, reduced motion. PASS requires E2 and E3 for interactive claims.
4. Luau architecture/performance/server authority — API correctness, state/data owner, remotes, async races, cleanup, memory and performance. PASS requires E1 plus executed test/compiler evidence.
5. Anti-slop/regression/evidence integrity — game identity, composition, asset and copy provenance, dead controls, baseline parity, scope and tool honesty. PASS requires E2 and matched baseline for existing UI.

## 4. Professional visual critique
Judge separately: art direction, composition, hierarchy, typography, iconography, colour/contrast, content truth, interaction states, responsive reflow, accessibility, motion choreography, asset quality, code/lifecycle and performance. Inspect at native player size and real gameplay backgrounds. Compare with effects removed, then with final treatment. A hero panel cannot hide broken secondary states. Do not write "AAA" or "looks bad" as a finding.

## 5. Evidence-linked findings
Every finding: stable ID, P0/P1/P2/P3, exact path/state, evidence IDs, confirmed/hypothesis/not-reproduced, player impact, confidence, smallest safe repair, owner and exact retest. No evidence means invalid finding. A knowledge-base pattern match is a prompt, not proof.

## 6. Gate and score order
Report evidence → findings → binary domain gate → remediation → score. P0/P1 or failed gate means FAIL/BLOCK. Missing essential evidence means NOT VERIFIED. PASS requires five isolated reviewers, all 12 hard gates, sufficient E2/E3 evidence, no regression, validated report and verified rollback for existing UI. Use only `../../library/PRODUCTION-QUALITY-GATES.md` canonical 100-point rubric; uninspected categories remain unscored.

## 7. Repair loop
Maximum three bounded iterations: baseline/review; patch confirmed defects and full retest; final high-impact correction and retest. Stop earlier if runtime evidence is unavailable or a patch is speculative. No cosmetic churn to inflate score.

## 8. Final report
Use `../../templates/SCREEN-REVIEW.md` and `../../scripts/validate_review_report.py`. Report target/build, evidence manifest, reviewer mode, five gates, defects, score/denominator, hard gates, tests, unverified areas, snapshot, rollback and saved-state readback. Validator checks structure/hashes; it cannot prove truthful observations or reviewer isolation.

## 9. Design database
Query `../../assets/DESIGN-KNOWLEDGE-BASE.json` by domain, tags, task and context. Cite matching IDs. Do not load all records or infer defects from pattern similarity alone.

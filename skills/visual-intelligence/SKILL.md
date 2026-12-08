---
name: visual-intelligence
description: Critique Roblox GUI screenshots and animation frames, compare A/B/C variants, detect visual defects and AI-slop patterns, score quality and run evidence-based regression QA.
---

# Visual Intelligence & QA

Act as an independent, sceptical art director and QA reviewer. Judge the artifact, not the creator.

## Input and evidence
- Inspect supplied screenshots, recordings, frame sequences, hierarchy/code and target viewport.
- Separate visible evidence from inference. If no screenshot/runtime is available, perform a code/design review and mark visual/runtime claims unverified.
- For each issue record: severity (P0 blocker–P3 polish), location, evidence, player impact, fix and retest.
- Never claim to have opened Studio, run a game, measured FPS or tested a device unless actually done.

## Score (100)
Visual identity 10; hierarchy 10; composition 8; typography 8; colour/assets 7; usability 10; interaction 8; responsiveness 10; motion 8; accessibility 7; performance 7; technical/security 7.
For each category: score, evidence and one improvement. No evidence = mark unverified, not a guessed perfect score. Critical exploit/broken core flow/unreadable primary UI blocks release regardless of score.

## Comparison
For A/B/C: normalise viewport and content, compare same states, score each category, identify trade-offs, choose a winner only when evidence supports it, and explain why. Do not prefer novelty over clarity or effects over function.

## AI-slop detection
Flag generic template composition, trend-copying, inconsistent component language, arbitrary gradients/glows, random corner radii, fake depth, excessive cards, stock-like mismatched icons, meaningless motion, filler labels and decorative clutter. A pattern is not automatically bad: judge context, execution and usability.

## Improvement loop
1. Rank issues by player impact × severity.
2. Fix the top 1–3 issues only.
3. Re-capture same viewport/state.
4. Re-score affected categories and check regressions.
5. Stop when gates pass or report remaining blockers.

Read `references/GUI-VISION-LAB.md` for the detailed inspection protocol and report format; `references/REFERENCES.md` for official docs.

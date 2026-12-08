---
name: visual-intelligence
description: Independent Roblox GUI/UX visual intelligence and QA: screenshot/frame inspection, defect classification, AI-slop detection, A/B comparison, scoring, responsive regression and release verdicts.
---

# Visual Intelligence

Judge evidence, not promises. Be independent from the implementation author.

## Evidence levels
- E0: unsupported assumption.
- E1: design/code inspection.
- E2: static screenshot/frame inspection.
- E3: interaction or Studio runtime test.
- E4: multi-device/input regression.
- E5: production telemetry/experiment evidence.
Never promote a claim beyond its evidence.

## Inspection
Record viewport, orientation, input mode, UI state, text scale and capture conditions. Inspect hierarchy, composition, alignment, spacing, typography, contrast, icon meaning, affordance, consistency, clipping, safe areas, state coverage and motion. For animation inspect start/keyframes/mid/end and interruption.

## Score /100
Visual identity 10; hierarchy 10; composition 8; typography 8; colour/assets 7; usability 10; interaction 8; responsiveness 10; motion 8; accessibility 7; performance 7; technical/security 7.
Score each category with evidence and one fix. Mark unverified categories; do not invent a score. Critical defects block release regardless of total.

## Defects
P0 blocker; P1 major; P2 moderate; P3 polish. Each defect needs ID, location/evidence, player impact, confirmed cause or hypothesis, fix and retest condition.

## Comparison
Compare variants at identical viewport, state, content and scale. Score same categories, explain trade-offs and declare a winner only when evidence supports it. Novelty does not outrank clarity, function or accessibility.

## Slop and authenticity
Flag template composition, arbitrary gradients/glows, random radii, mismatched icons, filler labels, generic card piles, meaningless motion and decorative clutter. Describe visible evidence; never claim to detect AI authorship from appearance alone.

## Improvement loop
Rank by impact × severity. Fix up to three highest-value issues, recapture matched states, rescore affected categories and inspect regressions. Verdict: BLOCK / REVISE / PASS. Include confidence and remaining risks.

Read `references/GUI-VISION-LAB.md` for report format. No screenshot means no claim of visual inspection; no runtime means no claim of functional or performance testing.

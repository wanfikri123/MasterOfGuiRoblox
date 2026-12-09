# Production Quality Gates

This is the sole acceptance authority. A score never overrules a failed gate, P0/P1 defect or regression. A report must pass `scripts/validate_review_report.py`.

## Hard gates
1. Player outcome fits request and game identity.
2. Every visible control works; pending/success/rejection/cancel/progress is truthful.
3. Existing journeys, contracts, shared consumers and input paths do not regress.
4. No new syntax/type/API failures; async and resources have deterministic lifecycle.
5. Server validates client requests; server owns purchase, currency, inventory, reward and progression authority.
6. No critical clipping, unreadable content, blocked target or unsafe inset.
7. Intended device classes and input modes remain usable.
8. Focus, labels, non-colour status and player preferences are respected.
9. Shipped assets have verified creator, licence/permission, attribution and Roblox ownership.
10. No new errors, leaks, runaway loops or material performance regression.
11. Existing UI changes are non-destructive by default, have a verified rollback route and introduce no out-of-scope mutations.
12. Visual output is game-specific and task-led; interchangeable templates, fabricated content and meaningless decoration fail anti-slop.

A gate is PASS only with evidence IDs. No evidence means NOT VERIFIED, never PASS. P0/P1, failed gate or regression means BLOCK. Repository CI is not Studio runtime evidence.

## Five-persona review requirement

Five reviewer perspectives are mandatory, but five headings written by one model are not five independent judges. Independent review requires five separate contexts, distinct reviewer IDs and session references, same frozen evidence and no access to builder score/other reviews. If isolation is unavailable, label `sequential-not-independent`; overall verdict is capped at NOT VERIFIED and scores are provisional. Builder self-review is not acceptance evidence.

The report validator checks structure, file containment/existence, SHA-256, evidence references, reviewer slots, score bounds and verdict arithmetic. It cannot authenticate capture provenance or prove separate model contexts; verify those from actual connected tools.

## Canonical score /100
| Category | Points |
|---|---:|
| Visual identity and consistency | 8 |
| Composition and hierarchy | 10 |
| Typography and content | 7 |
| Colour, contrast and iconography | 7 |
| Responsive/device behaviour | 9 |
| Functional interaction and states | 12 |
| Navigation, focus and input | 8 |
| Accessibility and localisation | 8 |
| Motion and feedback | 6 |
| Asset quality and provenance | 5 |
| Code integrity and reliability | 8 |
| Runtime performance | 5 |
| Security and data integrity | 7 |
| **Total** | **100** |

Each awarded category needs rationale and evidence IDs; category maxima cannot be exceeded. Omit uninspected categories and report assessed/possible, not a guessed zero or automatic 100. Sequential scores are provisional. Bands never overrule gates.

## Defects and verdict
- P0 Critical: exploit/backdoor, data loss, security or experience-wide blocker.
- P1 Major: primary flow blocked, core screen unusable or major regression.
- P2 Moderate: common confusion, secondary failure or meaningful accessibility defect.
- P3 Polish: minor spacing, copy, timing or consistency defect.

Each finding needs stable ID, exact path, evidence IDs, impact, fact/hypothesis status, fix, snapshot, retest and result. BLOCK for P0/P1 or failed hard gate; REVISE for issues preventing acceptance; PASS only with sufficient evidence and five isolated reviewers; NOT VERIFIED when evidence/tools/reviewer isolation are insufficient.

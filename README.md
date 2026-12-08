# MasterOfGuiRoblox

A modular, multi-specialist Roblox UI/UX engineering and evaluation system for AI agents.

## Start here
- [Master orchestrator](./SKILL.md) — task routing, production workflow, role coordination, quality gates.
- [Reference library](./references/REFERENCES.md) — official Roblox documentation and accessibility references.

## Specialist skills
| Specialist | Responsibility |
|---|---|
| [Visual Design](./skills/visual-design/SKILL.md) | Art direction, composition, hierarchy, typography, originality |
| [GUI Engineering](./skills/gui-engineering/SKILL.md) | ScreenGui architecture, Luau, layouts, input, lifecycle |
| [Responsive Design](./skills/responsive-design/SKILL.md) | Mobile, tablet, desktop, ultrawide, console, safe areas |
| [Motion Design](./skills/motion-design/SKILL.md) | Tween choreography, transitions, interaction feedback |
| [Cinematic UI](./skills/cinematic-ui/SKILL.md) | Cutscenes, dialogue, subtitles, choices, recovery |
| [Component Systems](./skills/component-systems/SKILL.md) | Design tokens, reusable controls, modals, forms |
| [Game UI Systems](./skills/game-ui-systems/SKILL.md) | HUD, inventory, shop, menus, settings, live operations |
| [Accessibility](./skills/accessibility/SKILL.md) | Text scaling, contrast, reduced motion, input diversity |
| [Performance](./skills/performance-and-lifecycle/SKILL.md) | Profiling, instance cost, cleanup, lifecycle |
| [Security and State](./skills/security-and-state/SKILL.md) | Server authority, remotes, purchases, state integrity |
| [UI Judge](./skills/ui-judge/SKILL.md) | Score, compare, rank, diagnose, iterate |
| [Research](./skills/research-and-references/SKILL.md) | API verification, research method, source quality |
| [QA](./skills/qa-and-verification/SKILL.md) | Functional, visual, responsive, regression testing |

## Special feature: UI Judge
The judge uses a weighted 100-point scorecard, evidence levels E0–E5, P0–P3 defect severity, hard caps, reference benchmarking, A/B comparison, animation review, responsive review, and iterative re-scoring. It must explain scores with observable evidence and cannot claim a screenshot proves functionality or performance.

## Usage
Give the agent this repository. Instruct it to read SKILL.md first, route to specialist skills for each task, inspect the existing Roblox project before editing, and run the UI Judge before sign-off.

## Standards
No generic AI-slop, fake interactions, invented APIs/assets, fixed-resolution assumptions, unverified claims, or client-authoritative rewards. Production-ready means visual quality, working behaviour, responsive adaptation, accessibility, performance, security, cleanup, and evidence-based QA together.

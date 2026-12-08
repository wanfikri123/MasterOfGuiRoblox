# MasterOfGuiRoblox

A compact, production-oriented Roblox GUI skill system for design, implementation, animation and evidence-based visual QA.

## Exactly five skills
1. **Master** — `/SKILL.md`: routes work and enforces release gates.
2. **Visual UX** — `skills/visual-ux/SKILL.md`: art direction, layout and usability.
3. **UI Engineering** — `skills/ui-engineering/SKILL.md`: Luau, responsive UI, state, security and performance.
4. **Motion & Cinematics** — `skills/motion-cinematics/SKILL.md`: tweens, button feedback and cutscene UI.
5. **Visual Intelligence** — `skills/visual-intelligence/SKILL.md`: screenshot/frame audits, A/B comparison, scoring and QA.

## Token-efficient design
Load the master router first, then only the specialist(s) required. Detailed visual-inspection protocol and official documentation remain in `references/` and are read only when needed. Avoid loading every file for every task.

## Visual Intelligence Lab
See [GUI-VISION-LAB](references/GUI-VISION-LAB.md) for screenshot/frame inspection, defect reporting and comparison protocol.

## Documentation
See [official references](references/REFERENCES.md). Prefer Roblox Creator Hub for current APIs. Open-source tools/assets are preferred when suitable; closed-source tools are permitted when justified by quality, licence and cost.

## Important
This repository contains agent instructions and reference links, not a Roblox Studio plugin or autonomous visual-recognition runtime. Actual screenshot inspection and runtime testing require the agent's image/tool access and Roblox Studio test environment.

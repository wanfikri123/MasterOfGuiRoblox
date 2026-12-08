# MasterOfGuiRoblox

**A compact, full-access Roblox Studio production skill system.**

The agent's default behaviour is to inspect the connected Studio toolset and execute the user's requested work directly. Granted Studio access must not be mistaken for a missing capability, and missing capabilities must not be hidden or fabricated.

## Two skills only

| Skill | Responsibility |
|---|---|
| [Master Operator](SKILL.md) | Tool discovery, access semantics, execution routing, project integrity, release authority and truthful limitation handling |
| [Studio Production](skills/studio-production/SKILL.md) | Complete Roblox Studio building, Luau, UI/UX, animation, assets, integration, testing, debugging and publishing |

The previous visual design, engineering, motion and visual QA disciplines are consolidated into the Studio Production specialist. Its AAA UI/UX and motion system combines game-specific art direction, Roblox-native engineering, animation choreography, responsive design and independent visual QA. Root instructions remain the single execution contract.

## Production libraries

- `assets/` — curated asset discovery, provenance and licence tracking.
- `library/UX-PATTERNS.md` — HUD, inventory, shop, onboarding, settings, feedback and other UX patterns.
- `library/MOTION-RECIPES.md` — animation timing, easing, transitions and failure cases.
- `templates/` — design tokens, component specifications and screen reviews.
- `examples/luau/` — reusable lifecycle-aware Luau examples.
- `references/` — official Roblox documentation and visual QA protocols.
- `.github/workflows/` — repository validation.

## Important capability boundary

A skill cannot grant Roblox permissions, install missing connectors, create unavailable Studio tools or bypass Roblox restrictions. It can and must teach the agent to inspect its actual tools, use every relevant supported operation, try alternate supported routes and report only verified limitations. This repository does not itself connect to Studio; the runtime agent must have a Studio integration, plugin, CLI or other supported execution surface.

## Asset licensing

The asset library is an index, not a bundle of third-party artwork or a blanket reuse licence. Verify each asset's current licence and record attribution, modifications, source and Roblox asset ID before shipping.

## Validation

Run:

```bash
python scripts/validate_repo.py
```

CI validates skill count, frontmatter, JSON and registry integrity. It does not run Roblox Studio, compile all Luau or prove runtime behaviour.

# Production Asset Library

Curated discovery index for Roblox UI, UX, iconography, typography, sound and motion. This is a directory, not a redistribution mirror. Download from the original creator and retain their licence file.

## Ready-to-review sources

| Resource | Best use | Licence / caveat | Source |
|---|---|---|---|
| Kenney UI Pack | Buttons, panels, sliders and flat UI pieces | CC0 stated on official asset page; no attribution required | https://kenney.nl/assets/ui-pack |
| Kenney asset catalogue | Broad game art; select coherent packs, not random mixtures | Kenney states assets on its asset pages are CC0; verify each page and included licence | https://kenney.nl/assets |
| Tabler Icons | Consistent outline/filled icon system | MIT; preserve copyright and licence notice when redistributing | https://github.com/tabler/tabler-icons |
| Lucide | Lightweight consistent outline icons | ISC; preserve notice in redistributed copies | https://lucide.dev/license |
| Phosphor Icons | Multiple weights for interface iconography | MIT; preserve notice in redistributed copies | https://phosphoricons.com/ |
| Google Fonts | UI typography and font pairing | Licence varies by family; inspect each font's licence, commonly OFL | https://fonts.google.com/ |
| OpenGameArt | Supplemental UI, SFX and illustration discovery | Per-asset licence varies; inspect exact asset page and author terms | https://opengameart.org/ |

## Open-source production tools
- Blender — asset editing, icon/illustration rendering and motion previsualisation: https://www.blender.org/
- Inkscape — SVG authoring and cleanup: https://inkscape.org/
- Krita — raster painting and texture cleanup: https://krita.org/
- Figma — collaborative interface design; service is proprietary, free tier/terms can change: https://www.figma.com/
- Roblox Studio — native UI implementation and device emulation: https://create.roblox.com/

## Asset selection rules
1. Search by function, visual language, silhouette, scale and format—not just keyword.
2. Prefer one coherent family. Do not mix outline, filled, pixel and 3D-rendered icons in one system without a deliberate rule.
3. Prefer original vector/source files. Export crisp raster sizes appropriate to Roblox UI.
4. Check visual readability at actual on-screen size and dark/light backgrounds.
5. Avoid assets with baked-in text unless localisation is not required.
6. For animation, prefer editable source/timeline plus export; keep a static fallback.
7. Never assume an asset being downloadable, free or visible in Creator Store means it can be redistributed or used commercially.

## Roblox ingestion checklist
- Inspect dimensions, alpha, colour profile, file format and visual quality.
- Check asset licence, creator attribution, redistribution, derivative and commercial-use terms.
- Optimise file size without visible degradation; avoid needless huge textures for small UI.
- Upload through permitted Roblox workflows and record resulting asset ID, owner/group, source and date.
- Verify moderation/availability and in-game permissions. Keep local source and fallback.
- Test image readability, transparency, scaling, nine-slice behaviour and all relevant backgrounds.
- Do not hotlink third-party files in production; use approved uploaded assets.

## Required provenance record
For every shipped external asset record: asset name, creator, original URL, exact licence/version, access date, required attribution, modifications, local source path, Roblox asset ID, owner and usage scope. Use `assets/ASSET-REGISTRY.json`.

## Important
This repository does not bundle third-party artwork or grant rights to external assets. Licences and service terms can change; re-check the primary source before shipping.

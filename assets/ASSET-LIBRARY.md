# Production Asset Discovery Library

A curated discovery index—not a mirror, licence grant or guarantee that an asset is production-ready. Obtain assets from the original source, retain licence evidence and upload through permitted Roblox workflows.

## Sources to evaluate

| Source | Useful for | Licence/permission caution | Official source |
|---|---|---|---|
| Kenney UI Pack | Panels, buttons, sliders and UI pieces | Official pack page states CC0; verify the current download and included terms | https://kenney.nl/assets/ui-pack |
| Kenney asset catalogue | Coherent game-art packs | Verify the individual page and archive | https://kenney.nl/assets |
| Tabler Icons | Consistent outline/filled SVG icons | MIT; retain notices when redistributing | https://github.com/tabler/tabler-icons |
| Lucide | Consistent outline icons | ISC; retain notices when redistributing | https://lucide.dev/license |
| Phosphor Icons | Multiple icon weights | MIT; retain notices when redistributing | https://github.com/phosphor-icons/core |
| Google Fonts | UI typography | Licence is family-specific; inspect each font, often OFL | https://fonts.google.com/ |
| OpenGameArt | Supplemental art, SFX and UI | Licence and attribution vary per asset | https://opengameart.org/ |

## Design and production tools

- Roblox Studio: native UI implementation, testing and upload workflows — https://create.roblox.com/
- Blender: 3D asset editing and previsualisation — https://www.blender.org/
- Inkscape: SVG authoring and cleanup — https://inkscape.org/
- Krita: raster painting and texture cleanup — https://krita.org/
- Figma: interface collaboration; proprietary service with changeable terms — https://www.figma.com/

## Selection method

1. Define function, visual thesis, silhouette, scale, format and target background.
2. Prefer one coherent family; do not combine outline, filled, pixel and 3D-rendered icon systems without a design rule.
3. Prefer editable source/vector files and retain the original.
4. Inspect at final on-screen size, including dark/light and gameplay backgrounds.
5. Avoid baked-in text when localisation or dynamic content is required.
6. Use a static fallback for animated media and a fallback for unavailable/missing/moderated assets.
7. Reject fake logos, ripped game UI, unclear fan art and scraped artwork.
8. Never infer licence from “free”, download availability, Creator Store visibility or search result wording.

## Roblox ingestion and release checklist

- Check dimensions, alpha, colour profile, format, compression and visual defects.
- Verify creator, exact licence/version, attribution, modification, redistribution, derivative and commercial permissions.
- Check Roblox asset privacy, owner/group permissions, moderation state and experience access.
- Upload through approved Roblox workflows; record the resulting asset ID, owner, source, date and usage.
- Test image/text scaling, transparency, nine-slice, contrast and all supported backgrounds.
- Keep local source and a working fallback. Never ship a third-party hotlink as a production dependency.

## Provenance record

Record name, creator, original URL, exact licence/version, licence evidence URL, access/verification date, attribution, modification, redistribution scope, local source path, Roblox ID, owner/group and experience usage. Use ASSET-REGISTRY.json. Set status to verify-per-asset when permission is not fully established.

This repository does not redistribute third-party files or grant rights to them. Re-check primary sources before shipping.

# Professional Roblox UI / UX / GUI / 2D Motion Design Playbook

Decision method, not a universal template. Query `../assets/DESIGN-KNOWLEDGE-BASE.json` for relevant records and load only those entries.

## 1. Brief and player journey
Record game fantasy/genre, player segment, task/success condition, frequency/time pressure, gameplay context, platform/viewport/input, authoritative data, existing identity, constraints, preserved behaviour and non-goals. Separate facts, assumptions and unknowns. Map entry → orientation → decision → action → pending → authoritative result → failure/retry/cancel → return. Define focus, modal priority, back/close, selection/scroll restoration and network interruption.

## 2. Information architecture
Group by player intent, not backend structure. Give each screen one dominant task and clear primary action unless genuine parallel actions exist. Prioritise by consequence, frequency and decision value. Expose costs, eligibility, quantity, ownership, risk and outcomes before commitment. Progressive disclosure is for optional detail, never critical terms.

## 3. Visual identity
Inspect the world and existing screens. Write a visual thesis: game fantasy + material language + emotional register + density + contrast. Define at least three decisions tied to actual references/task. Tokens describe semantic roles:
- Colour: canvas, surface, elevated, text, accent, focus, success, warning, danger, disabled, overlay.
- Typography: family, role, size, weight, line height, number alignment, wrap/truncation.
- Geometry: spacing rhythm, grid, radius, stroke, elevation, optical exceptions.
- Imagery: icon family, weight, crop, illustration, material, fallback and provenance.
- Motion: response, focus, state, navigation, notification, progress, celebration.

A design system is not a mandate to make every screen identical. Reuse behaviour and constraints; compose for each task. Avoid default glass cards, neon, pills, heavy glow, random gradients and particles. Decoration cannot repair weak hierarchy.

## 4. Composition and hierarchy
One focal point per screen/region. Use position, grouping, contrast, scale and wording before effects. Align repeated edges/baselines. Negative space supports grouping. Protect play space and peripheral awareness. Competitive HUDs prioritise scan speed; inventories need comparison; shops need decision facts; dialogue needs reading time; settings need predictable grouping. Review at native player size over bright/dark gameplay.

## 5. Roblox layout map
- ScreenGui: choose ScreenInsets, SafeAreaCompatibility and ResetOnSpawn per use/lifecycle.
- UIListLayout/UIGridLayout/UIPageLayout/flex: own controlled geometry; do not fight with per-frame writes.
- UIPadding: component spacing.
- UIAspectRatioConstraint: genuine fixed-ratio content only.
- UISizeConstraint/UITextSizeConstraint: bound extremes.
- AutomaticSize/TextService: content-aware sizing; test long strings.
- UIScale: deliberate group scaling, not entire responsive strategy.
- UIStroke/UICorner/UIGradient: appearance, not hierarchy.
- CanvasGroup: flattening/clipping/texture memory must be understood.
- ViewportFrame: bound preview model, camera and cleanup.

Use parent-relative UDim2 with min/max bounds. Recompose compact layouts instead of shrinking desktop screens. Specify what wraps, collapses, scrolls, reorders or moves into details. One owner per geometry and animated property.

## 6. Typography, icons and content
Treat type as geometry. Limit competing styles; align numeric columns; test long names, large values, localisation, mixed scripts and fallback fonts. TextScaled is not universal support for PreferredTextSize. Use one icon family with coherent silhouette/weight; label ambiguous or consequential actions. Never use emoji as production iconography. Status must not rely on colour alone. Copy is concise, specific and truthful.

## 7. Components and UX states
Create reusable components when anatomy/behaviour/lifecycle is genuinely shared. Define API, variants, state machine, data owner, focus/input, motion owner, cleanup and tests. Include relevant idle/focus/pressed/selected/disabled/pending/loading/empty/success/rejected/offline/error states. Visible controls work or explain why disabled. Click acknowledgement is not server success.

## 8. Multi-input and accessibility
Test touch, mouse/keyboard and gamepad where supported; visible focus, predictable selection order, back/cancel, modal focus restoration and reachable targets. Respect GuiService.PreferredTextSize, PreferredTransparency and ReducedMotionEnabled where supported. Keep state understandable without motion/audio/haptics. Avoid flashing. Test safe areas, orientation, text growth and localisation. WCAG is a reference, not a claim of Roblox conformance.

## 9. 2D motion system
Motion must acknowledge input, orient, preserve continuity, explain state, show progress or celebrate verified results. If no semantic job, remove it.
| Role | Starting range | Rule |
|---|---:|---|
| Press/release | 70–140 ms | subtle; never delay action |
| Focus/hover | 90–160 ms | focus works without hover |
| State/toggle | 100–200 ms | direct, truthful morph |
| Toast | 160–220 ms in | never cover critical controls |
| Panel | 160–280 ms | origin-linked; exit restores focus |
| Page/tab | 120–280 ms | preserve shell/context |
| Progress | value-driven | retarget current value |
| Reward | 350–900 ms | skippable; server-confirmed only |

Values are starting points. Specify trigger, origin/destination, duration/easing, property owner, interruption/retarget/cancel, completion semantics, cleanup and reduced-motion fallback. TweenService cancels conflicting property tweens; cancelled is not completed. UIGradient sequence rebuilds can be costly; CanvasGroup clips and consumes texture memory. Verify current docs.

## 10. Performance and security
Profile realistic/worst-case lists on target devices. Avoid full-tree rebuilds, per-frame layout writes, excessive CanvasGroups, large textures, animated gradient rebuilds and hidden loops. Clean up all connections/tweens/tasks/instances. Server validates purchases, currency, rewards, inventory and progression.

## 11. Asset provenance
Verify exact creator, source, licence/version/evidence, attribution, Roblox permission/ownership, redistribution restrictions and fallback. Database entries are discovery leads, not blanket licence grants. Inspect downloaded archives and every included asset.

## 12. Evidence and critique
E1 source/hierarchy; E2 actual Roblox render; E3 executed player interaction; E4 named emulator/device. Mock-up is not E2; screenshot is not E3. Match baseline/candidate viewport, orientation, input, UI scale and state. Inspect text extremes, gameplay backgrounds, intermediate/final motion, rapid input, failure and recovery. Each finding has ID, path/state, evidence, fact/hypothesis, severity, impact, smallest repair, owner and retest.

## 13. Compact design decision record
Goal/task; verified context; visual thesis; three identity decisions; knowledge IDs; layout/reflow; component/state/input contract; motion spec; asset rights; preserved behaviour/risks; acceptance tests/evidence. This keeps prompts short without omitting engineering decisions.

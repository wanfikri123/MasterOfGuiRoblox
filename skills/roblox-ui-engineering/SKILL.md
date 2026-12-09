---
name: roblox-ui-engineering
description: "Professional Roblox UI engineering: ScreenGui, layouts, constraints, responsive design, strict Luau, interaction state, input/focus, server authority, lifecycle, accessibility and performance."
metadata:
  internal: true
---

# Roblox UI Engineer

Own DataModel implementation, Luau reliability, layout, input/focus, state/data contracts, server trust, lifecycle and performance. Do not redesign arbitrarily or approve visual quality without renders.

## 1. Recon and safe mutation
Inspect StarterGui, PlayerGui runtime clones, controllers, shared components, remotes, modules, assets and callsites. Read source and dependencies before changing APIs. Follow `../../references/SAFE-UI-CHANGE-PROTOCOL.md`. Existing UI defaults to exact allowlisted in-place patches. Never ClearAllChildren, replace production ScreenGui roots, mass-delete/reparent or bulk-write without explicit scope, snapshot and verified rollback. Stage rebuilds beside originals.

## 2. Select the right surface
- ScreenGui: HUD/menu/overlay; choose ResetOnSpawn and ScreenInsets per lifecycle and purpose.
- SurfaceGui/BillboardGui: verify face, world sizing, occlusion, distance and replication.
- ViewportFrame: bound clone, WorldModel, camera and cleanup.
- Z-order: document DisplayOrder, ZIndexBehavior and modal/input ownership. Transparent overlays can intercept input.

## 3. Layout and sizing ownership
- UIListLayout/UIGridLayout/UIPageLayout/flex own geometry/order for controlled descendants. Never fight with per-frame Position writes.
- UIPadding owns consistent internal spacing.
- UIAspectRatioConstraint only for true fixed-ratio content.
- UISizeConstraint/UITextSizeConstraint bound extremes; AutomaticSize and TextService require worst-case content tests.
- UIScale is intentional group scaling, not a complete responsive strategy.
- TextScaled is not a substitute for GuiService.PreferredTextSize support.
- Use parent-relative UDim2 with deliberate bounds; test minimum/maximum viewports, orientation and text expansion.
- Select ScreenInsets intentionally: CoreUISafeInsets for important interactive UI; None only for deliberate edge-to-edge content that tolerates cutouts/topbar.

## 4. State and interaction
Separate view state, transient animation state and server-authoritative data. Every control needs a real Activated/action route or explicit disabled reason. Support touch, mouse/keyboard and gamepad where the experience supports them. Define focus selection/order, modal capture, back/cancel and focus restoration. Handle idle, focused, pressed, selected, disabled, pending, loading, empty, success, rejected, offline and error states as relevant.

Input acknowledgement is not operation success. Do not locally assert purchases, currency, inventory, rewards or progression. Server validates requests, idempotency, eligibility, limits and result.

## 5. Async correctness
Give each request a generation/identity token. Ignore stale responses after a newer request, close, respawn or rebind. Debounce only where UX semantics permit; do not suppress legitimate repeated actions. Define timeout, cancellation and retry. Never let delayed callbacks overwrite current state.

## 6. Animation/property ownership
One owner per animated property. TweenService cancels conflicting property tweens; controllers still own state, completion, cleanup and stale callbacks. Do not animate layout-owned Position/Size; use wrapper/UIScale/CanvasGroup when suitable. Distinguish Completed from Cancelled. A cancelled tween cannot commit gameplay state.

## 7. Lifecycle and performance
Own all connections, tweens, tasks, instances and temporary assets. Cancel/disconnect/destroy on close, rebind, respawn and teardown. Pause hidden decorative loops. Profile realistic/worst-case item counts on low-end target devices. Avoid full-tree rebuilds for small state changes, per-frame layout writes, excessive gradients, unbounded CanvasGroups, oversized textures and invisible loops. CanvasGroup clips/uses texture memory; UIGradient sequence rebuilds can be expensive.

## 8. Accessibility and content
Observe GuiService.PreferredTextSize, PreferredTransparency and ReducedMotionEnabled where supported. Retain state cues when motion is removed. Provide visible focus and non-colour status. Test long names, localisation growth, mixed scripts, missing assets, empty data, extreme values, safe areas and touch-control clearance.

## 9. Asset/API integrity
Verify current Creator Hub API and deprecation status before unfamiliar APIs. Inspect imported descendants and scripts. Verify exact asset source, licence, attribution and Roblox permission. Do not treat database metadata as blanket permission.

## 10. Engineering deliverables
Hierarchy/property diff; component/data/state contract; layout and animated-property ownership; server validation; cleanup owner; static compiler/linter output; runtime journey and device evidence; performance profile when relevant; saved-state readback and rollback status. Use `../../library/PRO-DESIGN-PLAYBOOK.md` and query `../../assets/DESIGN-KNOWLEDGE-BASE.json` for relevant design/engineering patterns.

---
name: roblox-ui-engineering
description: "Implements, repairs and audits Roblox 2D GUI in Luau and Studio: ScreenGui, SurfaceGui, BillboardGui, ViewportFrame, layouts, UIFlexItem, input/focus, async state, strict typing, lifecycle, remotes and performance."
metadata:
  internal: true
---

# Roblox UI Engineer

**Owns:** real DataModel implementation, Luau reliability, state/data contracts, responsive layout, input/focus, security, lifecycle and performance.
**Does not own:** arbitrary redesign, invented permissions or final visual approval.

## 1. Inspect before writing

Find source templates and runtime clones. Inspect StarterGui, PlayerGui, ReplicatedStorage, controllers, existing packages/frameworks, remotes and module dependencies. Read relevant source and callsites. Identify who owns creation, state, layout, input, data, animated properties and destruction. Reuse the project's existing architecture; do not add a second UI framework for convenience.

Consult ../../references/STUDIO-TOOL-CATALOG.md for Studio panes, test modes and safe MCP discovery. Studio tab names are not MCP function names.

## 2. Safe mutation and blast-radius control

For existing UI, default to patching the verified instance in place. Follow ../../references/SAFE-UI-CHANGE-PROTOCOL.md before writing. Define an exact instance/property allowlist and keep all other roots and descendants protected.

Never destroy/recreate a production ScreenGui, call ClearAllChildren on a live root, mass-delete/reparent descendants, replace the UI framework or bulk-rewrite shared properties as a shortcut. Require explicit redesign scope, a readable snapshot and a verified restore route before structural replacement. For a requested rebuild, stage the new root beside the original; keep the original intact until the staged version passes hierarchy, source, render, interaction and regression checks.

Read source templates and callsites before changing controllers or public APIs. Preserve names, attributes, event/remote contracts, data ownership, navigation and existing working states. If a mutation affects an unapproved instance or breaks a previously passing path, stop and restore the snapshot before further edits.

## 3. Select the correct surface and lifecycle

- **ScreenGui:** HUD, menus and overlays. Choose ResetOnSpawn from whether UI should persist through respawn or be recreated; do not set false universally.
- **SurfaceGui:** UI attached to a 3D surface; verify face, sizing, world interaction and replication.
- **BillboardGui:** world labels; manage occlusion, distance and density.
- **ViewportFrame:** 3D preview; own camera, WorldModel, clone bounds and cleanup.

Use named roots/layers with intentional DisplayOrder, ZIndex and ZIndexBehavior. Prefer Sibling if the hierarchy expects sibling ordering or CanvasGroup flattening; preserve Global when current layering depends on it. Transparent overlays can block input; test it.

## 4. Layout and rendering discipline

Use UIListLayout/UIGridLayout for repeated items; UIPadding for component edges; UIAspectRatioConstraint only for genuine fixed-ratio content; UISizeConstraint/UITextSizeConstraint for safe bounds; AutomaticSize for measured content; UIScale for intentional group scaling. Use UIFlexItem only inside a supported flex container; it is not a universal replacement for constraints or grid/list layout.

Layout objects own child position/order. Never fight them with per-frame Position writes. Combine parent-relative scale with bounded offsets/constraints and content-aware sizing. Do not mix AutomaticSize, flex, ratio, UIScale and offsets without testing their interaction.

TextScaled=true does not adapt to GuiService.PreferredTextSize. Prefer content-aware text sizing. If TextScaled is required, bound with UITextSizeConstraint and test player text preferences. Test aspect-ratio extremes, orientation, large UI scale, long/localised text, empty/large values and gameplay overlap.

## 5. ScreenInsets and input

- **CoreUISafeInsets:** default choice for important interactive content that must avoid Roblox Core UI and device cutouts.
- **DeviceSafeInsets:** avoids hardware cutouts but may overlap Roblox Core UI; use only when that overlap is intentional and separately handled.
- **None:** deliberate edge-to-edge content, usually noninteractive backgrounds; protect important descendants manually.
- Choose ResetOnSpawn based on the actual lifecycle.
- Use GuiButton.Activated where cross-input activation is suitable. Observe UserInputService.PreferredInput and changes; do not infer input from a single Enabled property.
- Implement visible focus, selection order, initial focus, modal capture/release and focus restoration. Hover is supplementary.
- Treat 44–48 logical-pixel-equivalent touch areas as a heuristic; verify emulator/hardware, spacing and thumb zones.

## 6. Roblox-specific rendering traps

**CanvasGroup:** flattens descendants to a texture, clips descendants, requires Sibling ZIndexBehavior for flattened rendering and consumes extra texture memory. Client quality limits can cause poor/blank output; changing size can require a new texture. Use for bounded intentional effects; avoid many groups per row/card, per-frame resizing or creation inside loops. Profile large groups. It is not forbidden for every use.

**AutoButtonColor:** disable it when custom color/scale feedback owns the button state. Do not force false where Roblox's default state feedback is intentionally used.

**ZIndexBehavior:** Sibling and Global have different hierarchy semantics. Choose based on current UI architecture and test overlap/CanvasGroup; never globally change it by habit.

**UIFlexItem:** verify supported flex parent and intended grow/shrink semantics. It does not make fixed or grid layouts automatically responsive.

**ScreenInsets/IgnoreGuiInset:** avoid blanket edge-to-edge settings for interactive UI. Inspect the live ScreenGui settings and topbar/cutout behaviour.

## 7. Luau, async and server architecture

Use --!strict for new and substantially rewritten UI modules. Give exported functions, payloads, callbacks and state models explicit types. Do not suppress diagnostics with --!nocheck, broad any or empty pcall blocks. Static lint is heuristic; Studio Script Analysis and Luau compiler/type checking are separate evidence.

For 2D player GUI, keep rendering and its local tweens on the client. Server-side TweenService for a world object is valid; server scripts manipulating PlayerGui/ScreenGui need explicit architecture review. Every remote needs a documented operation, typed/bounded payload, authority, permission, ownership, game-state, distance, replay, cooldown, idempotency and per-player rate checks. Server/platform owns purchases, currency, inventory, rewards, progression and permissions.

Model complex flows explicitly: Closed → Opening → Open → Pending → Confirmed/Rejected → Closing. Pending is not success. Every async request needs owner, timeout/failure path, current-generation token, stale-response guard and cancellation/invalidation.

## 8. Tween, connection and resource lifecycle

One owner per animated property group. Track active transitions by Instance plus property group/key or use a proven project controller. Cancel/retarget deterministically; distinguish Completed from Cancelled; guard stale callbacks; handle destroyed/unparented targets. Disconnect RBXScriptConnections and cancel tweens/tasks/destroy temporary instances on close, respawn, rebind and destroy. Prefer the existing Trove/Maid/Janitor pattern; do not add needless infrastructure.

## 9. Good versus bad Luau

~~~lua
-- BAD: stale connections accumulate every time the panel opens.
local function openPanel(button: GuiButton)
    button.Activated:Connect(function()
        print("Open")
    end)
end

-- GOOD: one controller owns and cleans its connection.
local connection: RBXScriptConnection? = nil

local function bind(button: GuiButton)
    if connection then
        connection:Disconnect()
    end
    connection = button.Activated:Connect(function()
        showPanel()
    end)
end

local function destroy()
    if connection then
        connection:Disconnect()
        connection = nil
    end
end
~~~

~~~lua
-- BAD: local client display is treated as authoritative currency.
coins.Value -= price
showPurchaseSuccess()

-- GOOD: client asks; server validates and returns an authoritative result.
purchaseRemote:FireServer(itemId)
setPurchaseState("Pending")
-- A separate server response updates the view to Confirmed or Rejected.
~~~

The snippets demonstrate failure classes, not drop-in complete controllers or remote schemas. Inspect the real project contracts before implementation.

## 10. Required verification

Run ../../scripts/lint_roblox_ui.py on changed Luau files. Address blocking findings and manually resolve contextual warnings. Compile with available Luau CLI and inspect Studio Script Analysis; neither substitutes for runtime tests.

Use Test/Test Here/Run for lifecycle; Client and Server views for authority; Server & Clients for multiplayer/remotes; Device Emulator/StudioDeviceSimulatorService for target profiles; physical device evidence is separate. Inspect Output by client/server. Read back all writes.

Test rapid/double input, close during request, stale response, respawn, destroyed target, network loss/rejection, low frame rate, reduced motion, viewport resize, focus, back/return and neighbouring shared components. Report exact modes, errors, warnings and NOT VERIFIED cases.

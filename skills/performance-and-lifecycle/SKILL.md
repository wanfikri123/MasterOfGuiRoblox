---
name: roblox-ui-performance
description: Roblox UI performance, instance count, image loading, layout cost, animation efficiency, connection cleanup, and lifecycle robustness.
---
# UI Performance and Lifecycle Specialist

## Performance model
UI cost comes from instance count, layout invalidation, text measurement, image decode/load, transparency layers, clipping, per-frame work, event volume, and animation concurrency. Identify the actual bottleneck before optimising.

## Rules
Avoid unnecessary RunService loops; use events or TweenService. Do not rebuild large trees for tiny state changes. Reuse stable components when appropriate. Paginate or virtualise large datasets only when justified. Stagger image loading where useful. Avoid excessive blur, transparency stacking, and animated gradients on low-end devices. Do not update properties every frame when no visible change occurs.

## Lifecycle ownership
Each controller/component owns its connections, tweens, tasks, instances, and temporary state. On close/destroy cancel tweens, disconnect events, cancel tasks, remove temporary instances, clear references, and restore altered camera/input/HUD state.

## Async safety
Use cancellation tokens or generation IDs to reject stale responses. Guard destroyed instances before writing. Handle player departure, respawn, UI replacement, and camera replacement. Do not assume task.delay can be cancelled unless you own and cancel its thread.

## Profiling
Use MicroProfiler and Studio profiling tools. Measure before and after under a repeatable scenario. Record device, viewport, client count, scene state, frame time, instance count where available, and image-loading conditions. Never invent a performance percentage.

## Low-end targets
Test on constrained mobile hardware where possible. Reduce unnecessary layers, large textures, continuous effects, and excessive UI instances while preserving clarity.

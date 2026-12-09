# Roblox Studio Tool and Call Catalog

This describes Studio panes and capabilities, not MCP method names. For the complete 292-name MCP inventory and task routing, use ROBLOX-STUDIO-MCP-TOOL-CATALOG.md and roblox-studio-tool-registry.json. Discover exact live tools and schemas before calling.

## Ribbon
| Tab | Tools | UI use |
|---|---|---|
| Home | Select, Move, Scale, Rotate, Insert, Colour, Material, Group, Lock, Anchor | World anchors/backdrops only |
| Model | Parts, models, pivots, constraints, welds | World-space UI mounts and props |
| Avatar | Rig Generator, Animation Editor | Avatar preview, not ScreenGui tweening |
| UI | ScreenGui objects, frames, labels, buttons, layouts, constraints | Main GUI construction |
| Script | Script Editor, debugger, Command Bar, Output | Luau and diagnostics |
| Plugins | Installed plugin toolbars | Reviewed plugins only |

## Panels
| Panel | Purpose |
|---|---|
| Viewport | Actual rendered scene and gameplay context |
| Explorer | DataModel hierarchy, source roots and runtime clones |
| Properties | Read old values; write deliberately; read back |
| Script Editor | Read relevant modules/callsites and Luau diagnostics |
| Output | Runtime messages; capture client/server separately |
| Command Bar | Narrow reviewed non-destructive Studio Luau commands |
| Toolbox | Models/images/meshes/audio/plugins/videos/fonts; inspect creator, source, descendants and rights |
| Asset Manager | Asset import, owner and ID verification |
| Script Analysis | Static diagnostics, not runtime proof |
| Debugger | Breakpoints, stepping, watches, call stack |
| Developer Console | Client/server output, memory, diagnostics |
| MicroProfiler | Frame task timings and capture |
| Device Emulator | Form-factor/orientation profiles |
| Animation Editor | Rig animation only |
| Rig Generator | Avatar test/preview |
| Version History | Restore an identified revision only |

## Test modes/services
| Mode | Use |
|---|---|
| Test (F5) | Full player spawn/lifecycle |
| Test Here | Spawn near camera |
| Run (F8) | Simulate without normal player spawn; not full UX |
| Pause/Resume/Stop | Inspect intermediate state/end session |
| Client/Server views | Trust boundary and replication |
| Server & Clients | Multiplayer UI/remotes/concurrency |
| Network simulation | Latency, retry, timeout and stale response |
| Device Emulator / StudioDeviceSimulatorService | Device profiles when exposed |
| VirtualInput | Scripted input when exposed |
| StudioTestService | Programmatic tests when exposed |

A documented service is not guaranteed to be exposed by MCP.

## MCP discovery
Discover exact schemas for Studio window enumeration; PlaceId/UniverseId/local path; Explorer search; property/source read/write; create/clone/reparent/delete; command execution; screenshots; playtest/client/server selection; Output/Script Analysis/console/debugger; device simulation/VirtualInput; multiplayer tests; save/export/restore; asset search/import/ownership/moderation. Use exact discovered method names, arguments and target instance IDs. A pane label is not callable. Read back after writes.

## Multi-instance safety
For LOBBY, JAPAN DIMENSION and NETHER DIMENSION, enumerate windows and verify handle, place name, PlaceId, UniverseId, local path, edit/play mode and expected hierarchy. Map handle to verified place. Never infer from window order or focus. Verify before destructive writes; save/test/read back each place independently. If the bridge cannot target one, do not guess.

## GUI call sequence
1. Verify instance/place identity.
2. Locate source GUI and runtime clone.
3. Read scripts, callsites, dependencies and properties.
4. Inspect asset source, descendants and rights.
5. Capture baseline and reproduce a working journey.
6. Verify snapshot/restore.
7. Patch smallest scope and read back.
8. Run linter, compiler/Script Analysis and playtest.
9. Capture matching viewport/orientation/state/input/data.
10. Regression test, save and read back.

## Official docs
- https://create.roblox.com/docs/studio/overview
- https://create.roblox.com/docs/art/overview-studio
- https://create.roblox.com/docs/studio/testing-modes
- https://create.roblox.com/docs/studio/script-analysis
- https://create.roblox.com/docs/animation/editor
- https://create.roblox.com/docs/performance-optimization/microprofiler
- https://create.roblox.com/store

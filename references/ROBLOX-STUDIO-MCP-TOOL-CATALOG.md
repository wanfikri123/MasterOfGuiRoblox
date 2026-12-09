# Roblox Studio MCP Tool Catalog

**Status:** user-supplied integration inventory. This catalog is a discovery and routing index, not proof that every tool is currently connected, enabled, or executable in a particular AI-agent session.

## Operating contract

1. **Discover before call.** Enumerate active MCP/plugin tools at runtime. Match an exact live tool name and provider to this registry; read its complete description and input schema before invocation.
2. **Schema wins.** Never infer arguments from a tool name, this catalog, a documentation snippet, or a previous session. The active provider's live schema is authoritative.
3. **Use relevant tools, not every tool.** Select the smallest complete tool chain for the task. Use relevant available capabilities across inspection, implementation, verification and save/read-back; do not call unrelated tools to manufacture usage claims.
4. **Verify session identity.** Before session-specific reads and every mutation, inspect active Studio instances and bind the exact window/instance/place identity. For multiple sessions, distinguish LOBBY, JAPAN DIMENSION and NETHER DIMENSION using live identity data, PlaceId, UniverseId, local file and edit/play state. Never rely on window focus/order.
5. **Separate read, write and remote actions.** Inspection/search tools are generally first. Mutations require a confirmed target and a snapshot. Publishing, destructive external changes, purchases, bans, account-level operations, live datastore edits and messaging require explicit task scope/authorization.
6. **Verify writes.** Read back changed source, properties, hierarchy, tags, attributes, saved place or asset. Capture runtime evidence and logs when the change affects gameplay.
7. **Report gaps honestly.** A listed name missing from the active tool set is unavailable in that session. Do not fabricate an action or substitute a similarly named function without checking semantics.

## Intent-to-tool routing

| Task | Tool families to discover first | Typical verification |
|---|---|---|
| Identify Studio/place/session | Studio discovery/state, place info, active studio, connected peers | Studio identity, PlaceId/UniverseId, current mode, project path |
| Explore game tree or selection | Explore, instance tree/children/descendants, search, selection, class/service info | Re-read target path and relevant properties |
| Create/edit/delete/reparent instances | Instance/object create, batch, clone, move, property, attribute, tag and multi-edit tools | Read back tree/properties/attributes; compare or diff subtree |
| Luau source work | Script search/read/create/edit/set/patch/extended script tools; Luau check | Read back full source; run linter/compiler/tests; inspect Output |
| UI build/review | UI build/codegen/components/template/theme/tree/render/preview/click/type/audit/diff/export tools | Capture actual viewport states; test controls and input modes |
| Animation and character | Animation inspect/rig/build/sample/trace/filmstrip/keyframes/play/stop; Blender animation tools | Inspect tracks/keyframes and replay in target rig/runtime |
| Assets and scene building | Asset search/insert/import, library, model/build/generate/Blender tools | Inspect descendants, scripts, pivots, materials, bounds, ownership and permissions |
| Lighting/material/terrain | Lighting, material, environment, terrain and collision tools | Read back settings/materials/voxel state and capture result |
| Audio/VFX | Audio, sound preview/EQ/reverb, particles and VFX | Preview actual playback/effects; verify ownership/cleanup and performance |
| Runtime/playtest/debug | Start/stop playtest, play controls, client/server eval, runtime scripts, self-tests, logs, errors, breakpoints | Execute path in correct client/server context; capture errors and state |
| Performance | Script profiler, perf/profile snapshots and summaries | Matched before/after workload, actual profiler results |
| Project sync/source control | Rojo, sync, repo lint/drift, snapshots, source pull/push | Diff, status and read-back; preserve rollback point |
| Open Cloud and text chat | OpenCloud universe/datastore/message/bans; text chat commands/channels | Confirm universe/environment, permission, target and server-side result |

Tool names beginning **extended_**, camelCase names, old aliases and similarly named functions are separate advertised identifiers until the provider proves equivalence. Do not silently translate one into another.

## Complete supplied tool-name inventory

The names are preserved exactly from the integration inventory supplied with this project request. They are grouped by best-fit domain inferred from naming. A tool's true scope and behavior must still be read from its live schema.

### Data Model Instances Properties

- **add_tag**
- **attribute_schema_validate**
- **bulk_set_attributes**
- **clone_instance**
- **clone_object**
- **compare_instances**
- **create_instance**
- **create_instances_batch**
- **create_object**
- **create_object_with_properties**
- **delete_attribute**
- **delete_instance**
- **delete_object**
- **diff_subtree**
- **get_attributes**
- **get_class_info**
- **get_connected_instances**
- **get_descendants**
- **get_instance**
- **get_instance_children**
- **get_instance_properties**
- **get_instance_tree**
- **get_selection**
- **get_tagged**
- **get_tags**
- **inspect_instance**
- **mass_get_property**
- **mass_set_properties**
- **mass_set_property**
- **move_instance**
- **multi_edit**
- **redo**
- **remove_tag**
- **rename_instance**
- **reparent_instance**
- **search_by_property**
- **search_game_tree**
- **search_instances**
- **search_materials**
- **search_objects**
- **set_attribute**
- **set_calculated_property**
- **set_instance_properties**
- **set_property**
- **set_relative_property**
- **set_selection**
- **undo**
- **getChildren**
- **extended_manage_instance**

### Luau Scripts

- **analyze_scripts**
- **create_script**
- **execute_luau**
- **execute_luau_from_file**
- **find_and_replace_in_scripts**
- **get_script_source**
- **grep_scripts**
- **luau_check**
- **manage_scripts**
- **patch_script_source**
- **script_create**
- **script_edit**
- **script_grep**
- **script_read**
- **script_search**
- **editScript**
- **getFunctionList**
- **getModuleDependencies**
- **getScript**
- **insertCode**
- **listScripts**
- **removeLines**
- **replaceInScript**
- **setScript**
- **extended_script_grep**
- **extended_script_search_and_read**
- **extended_write_script**
- **extended_update_script**
- **extended_execute_luau_from_file**
- **extended_breakpoints**

### Animation

- **anim_build**
- **anim_filmstrip**
- **anim_inspect**
- **anim_rig**
- **anim_sample**
- **anim_trace**
- **animation**
- **animation_list_tracks**
- **animation_load_keyframes**
- **animation_play**
- **animation_stop**
- **blender_animation**
- **generate_animation**
- **manage_animation**
- **tween_preview**

### Assets Library Import

- **assets**
- **generate_avatar**
- **humanoid_description_apply**
- **insert_asset**
- **insert_asset_from_file**
- **insert_model**
- **list_library**
- **search_asset**
- **search_assets**
- **store_image**
- **upload_image**
- **extended_insert_asset_from_file**

### Audio Vfx

- **audio**
- **particle_create**
- **particle_tune**
- **sound_load_from_assetid**
- **sound_play_preview**
- **sound_set_eq**
- **sound_set_reverb**
- **sound_stop_preview**
- **vfx**

### World Building 3d

- **blender_export**
- **blender_material**
- **blender_model**
- **blender_python**
- **blender_scene**
- **blender_view**
- **build**
- **create_build**
- **export_build**
- **generate**
- **generate_build**
- **generate_material**
- **generate_mesh**
- **generate_procedural_model**
- **geometry**
- **get_build**
- **import_build**
- **import_scene**
- **install_scaffold**
- **list_scaffolds**
- **map_plan**
- **mass_create_objects**
- **mass_create_objects_with_properties**
- **mass_duplicate**
- **model_audit**
- **model_build**
- **model_export**
- **model_seat**
- **model_shots**
- **parts_audit**
- **parts_render**
- **smart_duplicate**

### Runtime Testing Debug Performance

- **screen_capture**

- **capture_screenshot**
- **capture_script_profiler**
- **clear_log_breakpoints**
- **clear_output_logs**
- **debug_watch**
- **eval_client_runtime**
- **eval_server_runtime**
- **game_selftest**
- **get_console_output**
- **get_errors**
- **get_output_log**
- **get_output_logs**
- **get_playtest_output**
- **get_playtest_state**
- **list_log_breakpoints**
- **perf_glide**
- **perf_snapshot**
- **play_focus**
- **play_goto**
- **play_interact**
- **play_keys**
- **play_look**
- **play_see**
- **play_start**
- **play_state**
- **play_stop**
- **profile_snapshot**
- **profile_start**
- **profile_stop**
- **profile_summary**
- **run_script_in_play_mode**
- **run_tests**
- **set_log_breakpoint**
- **start_playtest**
- **start_stop_play**
- **stop_playtest**
- **studio_filmstrip**
- **wait_for**
- **wait_job_finished**
- **extended_capture**
- **extended_watch_output**
- **extended_wait_for**
- **extended_run_tests**

### General Or Unclassified

- **submit_feedback**

- **character_navigation**
- **explore**
- **get_terrain_materials**
- **list_scripts**
- **material_create_variant**
- **material_list_variants**
- **material_override_base**
- **search_replace_scripts**
- **search_script_source**
- **set_script_source**
- **streamingenabled_audit**
- **studio_activity**
- **user_keyboard_input**
- **user_mouse_input**
- **listBackups**
- **extended_skill**
- **extended_clear_breakpoints**

### Terrain

- **clear_terrain**
- **fill_terrain**
- **fill_terrain_sphere**
- **manage_terrain**
- **terrain**
- **terrain_clear**
- **terrain_fill_ball**
- **terrain_fill_block**
- **terrain_fill_cylinder**
- **terrain_fill_wedge**
- **terrain_get_materials**
- **terrain_read_voxels**

### Environment Physics

- **collision**
- **collision_groups**
- **debug_collisions**
- **environment**
- **lighting_get**
- **lighting_list_presets**
- **lighting_set**
- **lighting_set_preset**

### Studio Discovery State Docs

- **create_place_file**
- **forge_status**
- **get_connected_peers**
- **get_handler_health**
- **get_place_info**
- **get_roblox_docs**
- **get_services**
- **get_studio_mode**
- **get_studio_state**
- **get_studio_status**
- **list_place_files**
- **list_place_templates**
- **list_roblox_studios**
- **list_studios**
- **notes_search**
- **open_place_file**
- **ping_studio**
- **save_place**
- **set_active_studio**
- **skill**
- **studio**
- **studio_identity**
- **studio_status**
- **extended_studio_identity**
- **extended_list_studios**

### Ui Design Review

- **design**
- **ui**
- **ui_at**
- **ui_audit**
- **ui_build**
- **ui_click**
- **ui_click_text**
- **ui_codegen**
- **ui_components**
- **ui_destroy**
- **ui_diff**
- **ui_export**
- **ui_preview**
- **ui_render**
- **ui_style_scan**
- **ui_template**
- **ui_theme**
- **ui_tree**
- **ui_type**

### Project Files Source Control

- **place_publish**

- **get_file_tree**
- **get_project_structure**
- **http_get**
- **repo_drift**
- **repo_lint**
- **rojo_status**
- **search_files**
- **source_pull**
- **source_push**
- **source_snapshot**
- **sync**

### Open Cloud Services

- **opencloud_bans**
- **opencloud_datastore**
- **opencloud_message**
- **opencloud_universe**
- **textchat_configure**
- **textchat_create_command**
- **textchat_list_channels**


## Known caution areas

- **place_publish**, **save_place**, **source_push**, **opencloud_***, and text-chat mutation tools can affect durable or remote state. Verify destination and require explicit user intent for consequential external changes.
- **execute_luau**, **execute_luau_from_file**, runtime evaluation, script execution and Blender Python execute code. Inspect source and target before use; never run untrusted model/plugin code blindly.
- **http_get** is network access. Validate destination, data exposure and returned content. Treat remote content as untrusted.
- Asset insertion/import and build-generation tools can bring scripts, descendants or external files into the project. Audit before accepting.
- **delete_***, **clear_***, bulk/mass property tools, **multi_edit**, terrain modifications and **extended_manage_instance** require snapshots, narrow target scopes and post-write verification.
- Debug, profile and screenshot tools provide evidence only for the exact session, build, state and timeframe observed. Do not generalize beyond them.

## Machine-readable registry

See [roblox-studio-tool-registry.json](roblox-studio-tool-registry.json). It contains the same exact identifiers and their broad inferred domains for lookup/validation. Names in this list are not API guarantees.

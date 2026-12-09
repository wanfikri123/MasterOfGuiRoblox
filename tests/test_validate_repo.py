import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.lint_roblox_ui import lint_source, mask_comments_and_strings
from scripts.validate_skill_package import validate_package
from scripts.validate_repo import (
    validate_asset_database,
    validate_json_files,
    validate_linter_example,
    validate_markdown_links,
    validate_pattern_database,
    validate_quality_rubric,
    validate_roblox_tool_registry,
    validate_repository,
    validate_review_template,
    validate_skill_set,
    validate_studio_catalog,
    validate_tween_example,
    validate_installer_security,
)


class LinterTests(unittest.TestCase):
    def codes(self, source, path="ui/Panel.luau"):
        return {item.code for item in lint_source(source, path)}

    def test_missing_strict_is_blocking(self):
        self.assertIn("UI001", self.codes("local gui = Instance.new('ScreenGui')"))

    def test_strict_header_passes(self):
        self.assertNotIn("UI001", self.codes("--!strict\nlocal gui: ScreenGui"))

    def test_server_screen_gui_tween_is_flagged(self):
        src = "--!strict\nlocal TweenService = game:GetService('TweenService')\nlocal ui: ScreenGui\nTweenService:Create(ui, info, {Enabled = true})"
        self.assertIn("UI002", self.codes(src, "ServerScriptService/Screen.server.luau"))

    def test_server_world_tween_is_allowed(self):
        src = "--!strict\nlocal TweenService = game:GetService('TweenService')\nTweenService:Create(workspace.Part, info, {Transparency = 1})"
        self.assertNotIn("UI002", self.codes(src, "ServerScriptService/World.server.luau"))

    def test_global_wait_is_flagged(self):
        self.assertIn("UI003", self.codes("--!strict\nwait(1)\nlocal ui: ScreenGui"))

    def test_task_wait_is_not_flagged(self):
        self.assertNotIn("UI003", self.codes("--!strict\ntask.wait(1)\nlocal ui: ScreenGui"))

    def test_unbounded_loop_is_flagged(self):
        self.assertIn("UI004", self.codes("--!strict\nwhile true do\n    update()\nend"))

    def test_yielding_loop_is_not_flagged(self):
        self.assertNotIn("UI004", self.codes("--!strict\nwhile true do\n    task.wait(0.1)\nend"))

    def test_break_loop_is_not_flagged(self):
        self.assertNotIn("UI004", self.codes("--!strict\nwhile true do\n    if done then break end\nend"))

    def test_canvas_group_loop_is_reviewed(self):
        self.assertIn("UI005", self.codes("--!strict\nfor _, item in items do\n    local group = Instance.new('CanvasGroup')\nend"))

    def test_canvas_group_outside_loop_is_not_flagged(self):
        self.assertNotIn("UI005", self.codes("--!strict\nlocal group = Instance.new('CanvasGroup')\nfor _, item in items do\n    use(group)\nend"))

    def test_unowned_tween_is_reviewed(self):
        self.assertIn("UI006", self.codes("--!strict\nTweenService:Create(frame, info, {Transparency = 1})"))

    def test_tween_with_cancel_is_not_reviewed(self):
        self.assertNotIn("UI006", self.codes("--!strict\nlocal tween = TweenService:Create(frame, info, {})\ntween:Cancel()"))

    def test_unowned_connection_is_reviewed(self):
        self.assertIn("UI007", self.codes("--!strict\nbutton.Activated:Connect(function() end)"))

    def test_connection_with_disconnect_is_not_reviewed(self):
        self.assertNotIn("UI007", self.codes("--!strict\nlocal c = button.Activated:Connect(function() end)\nc:Disconnect()"))

    def test_custom_button_tween_requires_explicit_feedback_owner(self):
        src = "--!strict\nlocal button: TextButton\nTweenService:Create(button, info, {BackgroundColor3 = Color3.new(1, 1, 1)})"
        self.assertIn("UI008", self.codes(src))

    def test_auto_button_color_false_resolves_review(self):
        src = "--!strict\nlocal button: TextButton\nbutton.AutoButtonColor = false\nTweenService:Create(button, info, {BackgroundColor3 = Color3.new(1, 1, 1)})"
        self.assertNotIn("UI008", self.codes(src))

    def test_dynamic_loader_is_blocking(self):
        self.assertIn("SEC001", self.codes("--!strict\nloadstring(payload)"))

    def test_comments_and_strings_do_not_trigger(self):
        source = """--!strict
-- wait(1) while true do loadstring(source) end
local note = "Instance.new('CanvasGroup') wait(1)"
local data = [==[ loadstring(source) ]==]
local label: TextLabel
"""
        codes = self.codes(source)
        self.assertNotIn("UI003", codes)
        self.assertNotIn("UI004", codes)
        self.assertNotIn("SEC001", codes)
        self.assertNotIn("UI005", codes)

    def test_masking_preserves_line_count(self):
        source = """local a = "one
two"
-- comment
local b = 2"""
        masked = mask_comments_and_strings(source)
        self.assertEqual(masked.count("\n"), source.count("\n"))

    def test_bundled_tween_director_has_no_blocking_findings(self):
        source = (ROOT / "examples/luau/TweenDirector.luau").read_text(encoding="utf-8")
        findings = lint_source(source, "examples/luau/TweenDirector.luau")
        self.assertFalse([item for item in findings if item.severity in ("P0", "P1")])


    def test_unrelated_cancel_does_not_hide_unowned_tween(self):
        source = "--!strict\nTweenService:Create(frame, info, {})\notherTween:Cancel()"
        self.assertIn("UI006", self.codes(source))

    def test_matching_tween_cancel_resolves_ownership(self):
        source = "--!strict\nlocal tween = TweenService:Create(frame, info, {})\ntween:Cancel()"
        self.assertNotIn("UI006", self.codes(source))

    def test_unrelated_disconnect_does_not_hide_unowned_connection(self):
        source = "--!strict\nbutton.Activated:Connect(function() end)\nother:Disconnect()"
        self.assertIn("UI007", self.codes(source))

    def test_matching_connection_disconnect_resolves_ownership(self):
        source = "--!strict\nlocal connection = button.Activated:Connect(function() end)\nconnection:Disconnect()"
        self.assertNotIn("UI007", self.codes(source))

    def test_nested_function_return_does_not_hide_unbounded_outer_loop(self):
        source = "--!strict\nwhile true do\n    local function callback()\n        return\n    end\n    update()\nend"
        self.assertIn("UI004", self.codes(source))

    def test_nested_loop_break_does_not_hide_unbounded_outer_loop(self):
        source = "--!strict\nwhile true do\n    while condition do\n        break\n    end\n    update()\nend"
        self.assertIn("UI004", self.codes(source))

    def test_outer_loop_break_is_recognized(self):
        source = "--!strict\nwhile true do\n    if done then break end\nend"
        self.assertNotIn("UI004", self.codes(source))

class RepositoryContractTests(unittest.TestCase):
    def assert_clean(self, validator, *args):
        errors = []
        validator(*args, errors)
        self.assertEqual(errors, [])

    def test_universal_skill_package_has_all_required_resources(self):
        self.assertEqual(validate_package(ROOT), [])

    def test_package_validator_fails_closed_for_missing_package(self):
        with tempfile.TemporaryDirectory() as temp:
            errors = validate_package(Path(temp))
            self.assertTrue(any("Missing required bundled resource: SKILL.md" in item for item in errors))

    def test_exact_five_skill_architecture_and_budgets(self):
        errors = []
        validate_skill_set(ROOT, errors)
        self.assertEqual(errors, [])

    def test_canonical_rubric_totals_one_hundred(self):
        self.assert_clean(validate_quality_rubric, ROOT)

    def test_asset_database_has_provenance(self):
        self.assert_clean(validate_asset_database, ROOT)

    def test_good_bad_pattern_database_is_searchable(self):
        self.assert_clean(validate_pattern_database, ROOT)

    def test_studio_tool_catalog_covers_key_panels_and_test_modes(self):
        self.assert_clean(validate_studio_catalog, ROOT)

    def test_complete_roblox_studio_mcp_tool_registry(self):
        self.assert_clean(validate_roblox_tool_registry, ROOT)

    def test_review_template_uses_five_persona_contract(self):
        self.assert_clean(validate_review_template, ROOT)

    def test_tween_director_lifecycle_contract(self):
        self.assert_clean(validate_tween_example, ROOT)

    def test_json_files_parse(self):
        errors = []
        validate_json_files(ROOT, errors)
        self.assertEqual(errors, [])

    def test_installer_security_model_matches_implementation(self):
        self.assert_clean(validate_installer_security, ROOT)

    def test_full_repository_validator_passes(self):
        errors, warnings = validate_repository(ROOT)
        self.assertEqual(errors, [])
        self.assertIsInstance(warnings, list)

    def test_local_links_cannot_escape_repository(self):
        with tempfile.TemporaryDirectory() as temp:
            temp_root = Path(temp)
            root = temp_root / "repo"
            docs = root / "docs"
            docs.mkdir(parents=True)
            outside = temp_root / "outside.txt"
            outside.write_text("private", encoding="utf-8")
            (docs / "guide.md").write_text("[escape](../../outside.txt)", encoding="utf-8")
            errors = []
            validate_markdown_links(root, errors)
            self.assertTrue(any("escapes repository" in item for item in errors))

    def test_bundled_example_runs_through_ui_linter(self):
        errors, warnings = [], []
        validate_linter_example(ROOT, errors, warnings)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()

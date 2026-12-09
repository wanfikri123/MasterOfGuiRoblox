import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.lint_roblox_ui import lint_source, mask_comments_and_strings


class RobloxUiLintTests(unittest.TestCase):
    def codes(self, source, path="ui/Panel.luau"):
        return {item.code for item in lint_source(source, path)}

    def test_missing_strict_on_ui_source(self):
        self.assertIn("UI001", self.codes("local gui: ScreenGui"))

    def test_strict_header_passes(self):
        self.assertNotIn("UI001", self.codes("--!strict\nlocal gui: ScreenGui"))

    def test_server_screen_gui_tween_is_flagged(self):
        source = "--!strict\nlocal TweenService = game:GetService('TweenService')\nlocal ui: ScreenGui\nTweenService:Create(ui, info, {Enabled = true})"
        self.assertIn("UI002", self.codes(source, "ServerScriptService/Screen.server.luau"))

    def test_server_world_tween_is_allowed(self):
        source = "--!strict\nlocal TweenService = game:GetService('TweenService')\nTweenService:Create(workspace.Part, info, {Transparency = 1})"
        self.assertNotIn("UI002", self.codes(source, "ServerScriptService/World.server.luau"))

    def test_deprecated_wait_is_flagged(self):
        self.assertIn("UI003", self.codes("--!strict\nwait(1)\nlocal ui: ScreenGui"))

    def test_task_wait_is_allowed(self):
        self.assertNotIn("UI003", self.codes("--!strict\ntask.wait(1)\nlocal ui: ScreenGui"))

    def test_unbounded_while_loop_is_flagged(self):
        self.assertIn("UI004", self.codes("--!strict\nwhile true do\n    update()\nend"))

    def test_yielding_while_loop_is_allowed(self):
        self.assertNotIn("UI004", self.codes("--!strict\nwhile true do\n    task.wait(0.1)\nend"))

    def test_loop_break_is_allowed(self):
        self.assertNotIn("UI004", self.codes("--!strict\nwhile true do\n    if done then break end\nend"))

    def test_canvas_group_inside_loop_is_reviewed(self):
        self.assertIn("UI005", self.codes("--!strict\nfor _, item in items do\n    local group = Instance.new('CanvasGroup')\nend"))

    def test_tween_without_cleanup_is_reviewed(self):
        self.assertIn("UI006", self.codes("--!strict\nTweenService:Create(frame, info, {Transparency = 1})"))

    def test_tween_with_cancel_is_not_reviewed(self):
        self.assertNotIn("UI006", self.codes("--!strict\nlocal tween = TweenService:Create(frame, info, {})\ntween:Cancel()"))

    def test_connection_without_cleanup_is_reviewed(self):
        self.assertIn("UI007", self.codes("--!strict\nbutton.Activated:Connect(function() end)"))

    def test_connection_with_disconnect_is_not_reviewed(self):
        self.assertNotIn("UI007", self.codes("--!strict\nlocal c = button.Activated:Connect(function() end)\nc:Disconnect()"))

    def test_custom_button_tween_reviewed_without_auto_button_color(self):
        source = "--!strict\nlocal button: TextButton\nTweenService:Create(button, info, {BackgroundColor3 = Color3.new(1, 1, 1)})"
        self.assertIn("UI008", self.codes(source))

    def test_auto_button_color_false_resolves_review(self):
        source = "--!strict\nlocal button: TextButton\nbutton.AutoButtonColor = false\nTweenService:Create(button, info, {BackgroundColor3 = Color3.new(1, 1, 1)})"
        self.assertNotIn("UI008", self.codes(source))

    def test_dynamic_loader_is_blocking(self):
        self.assertIn("SEC001", self.codes("--!strict\nloadstring(payload)"))

    def test_comments_and_strings_do_not_trigger(self):
        source = """--!strict
-- wait(1) while true do loadstring(source) end
local note = "Instance.new('CanvasGroup') wait(1)"
local long = [==[ loadstring(source) ]==]
local label: TextLabel
"""
        codes = self.codes(source)
        self.assertNotIn("UI003", codes)
        self.assertNotIn("UI004", codes)
        self.assertNotIn("SEC001", codes)
        self.assertNotIn("UI005", codes)

    def test_masking_preserves_newlines(self):
        source = """local a = "one
two"
-- comment
local b = 2"""
        self.assertEqual(mask_comments_and_strings(source).count("\n"), source.count("\n"))

    def test_tween_director_has_no_blocking_findings(self):
        source = (ROOT / "examples/luau/TweenDirector.luau").read_text(encoding="utf-8")
        findings = lint_source(source, "examples/luau/TweenDirector.luau")
        self.assertFalse([f for f in findings if f.severity in ("P0", "P1")])


    def test_nested_callback_yield_does_not_hide_unbounded_loop(self):
        source = """--!strict
while true do
    button.Activated:Connect(function()
        task.wait()
    end)
    update()
end"""
        self.assertIn("UI004", self.codes(source))

    def test_nested_helper_yield_does_not_hide_unbounded_loop(self):
        source = """--!strict
while true do
    local function waitForSignal()
        RunService.Heartbeat:Wait()
    end
    update()
end"""
        self.assertIn("UI004", self.codes(source))

    def test_yield_inside_outer_loop_conditional_is_accepted(self):
        source = """--!strict
while true do
    if pending then
        task.wait(0.1)
    end
    update()
end"""
        self.assertNotIn("UI004", self.codes(source))

    def test_unrelated_function_tween_cancel_does_not_satisfy_cleanup(self):
        source = """--!strict
local function create()
    local tween = TweenService:Create(frame, info, {})
end
local function cleanup()
    tween:Cancel()
end"""
        self.assertIn("UI006", self.codes(source))

    def test_nested_cleanup_closure_can_own_tween(self):
        source = """--!strict
local function mount()
    local tween = TweenService:Create(frame, info, {})
    local function cleanup()
        tween:Cancel()
    end
end"""
        self.assertNotIn("UI006", self.codes(source))

    def test_unrelated_function_disconnect_does_not_satisfy_connection_cleanup(self):
        source = """--!strict
local function connect()
    local connection = button.Activated:Connect(function() end)
end
local function cleanup()
    connection:Disconnect()
end"""
        self.assertIn("UI007", self.codes(source))

    def test_nested_cleanup_closure_can_own_connection(self):
        source = """--!strict
local function mount()
    local connection = button.Activated:Connect(function() end)
    local function cleanup()
        connection:Disconnect()
    end
end"""
        self.assertNotIn("UI007", self.codes(source))


    def test_nested_repeat_break_does_not_hide_unbounded_outer_loop(self):
        source = """--!strict
while true do
    repeat
        break
    until finished
    update()
end"""
        self.assertIn("UI004", self.codes(source))


if __name__ == "__main__":
    unittest.main()

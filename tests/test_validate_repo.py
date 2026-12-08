import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.validate_repo import (
    scan_luau_source,
    validate_accessibility_api_guidance,
    validate_asset_registry,
    validate_design_system,
    validate_quality_rubric,
    validate_repository,
    validate_skill_set,
    validate_tween_example,
)


class LuauScannerTests(unittest.TestCase):
    def test_dynamic_loader_is_blocked(self):
        errors, _ = scan_luau_source("local run = loadstring(source)")
        self.assertIn("dynamic code execution (loadstring)", errors)

    def test_comments_and_strings_do_not_trigger(self):
        source = '''
-- loadstring(source)
local note = "require(123456) and HttpService:GetAsync(url)"
--[=[ InsertService:LoadAsset(123456) ]=]
'''
        errors, warnings = scan_luau_source(source)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_long_string_does_not_trigger(self):
        source = 'local note = [==[ loadstring(source) ]==]'
        errors, warnings = scan_luau_source(source)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_numeric_require_requires_manual_review(self):
        errors, warnings = scan_luau_source("local module = require(123456)")
        self.assertEqual(errors, [])
        self.assertIn("numeric asset/module require", warnings)

    def test_http_request_requires_manual_review(self):
        errors, warnings = scan_luau_source("HttpService:RequestAsync(requestOptions)")
        self.assertEqual(errors, [])
        self.assertIn("outbound HTTP request", warnings)

    def test_normal_module_path_is_not_flagged(self):
        errors, warnings = scan_luau_source(
            "local TweenDirector = require(script.Parent.TweenDirector)"
        )
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])


class ProductionContractTests(unittest.TestCase):
    def test_exact_five_skill_architecture(self):
        errors = []
        validate_skill_set(ROOT, errors)
        self.assertEqual(errors, [])

    def test_quality_score_is_valid_and_total_is_one_hundred(self):
        errors = []
        validate_quality_rubric(ROOT, errors)
        self.assertEqual(errors, [])

    def test_design_system_json_and_semantic_tokens(self):
        errors = []
        validate_design_system(ROOT, errors)
        self.assertEqual(errors, [])

    def test_asset_registry_has_provenance_fields(self):
        errors = []
        validate_asset_registry(ROOT, errors)
        self.assertEqual(errors, [])

    def test_current_accessibility_preferences_and_haptics_are_documented(self):
        errors = []
        validate_accessibility_api_guidance(ROOT, errors)
        self.assertEqual(errors, [])

    def test_tween_example_exposes_lifecycle_contract(self):
        errors = []
        validate_tween_example(ROOT, errors)
        self.assertEqual(errors, [])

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
            outside = temp_root / "outside.tmp"
            outside.write_text("x", encoding="utf-8")
            (docs / "guide.md").write_text(
                "[escape](../../outside.tmp)", encoding="utf-8"
            )
            from scripts.validate_repo import validate_markdown_links
            errors = []
            validate_markdown_links(root, errors)
            self.assertTrue(any("escapes repository" in e for e in errors))


if __name__ == "__main__":
    unittest.main()

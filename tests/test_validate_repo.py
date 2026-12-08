import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.validate_repo import (
    scan_luau_source,
    validate_quality_rubric,
    validate_repository,
    validate_skill_contracts,
    validate_tween_director_contract,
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
    def test_repository_has_exactly_three_defined_skills(self):
        errors = []
        validate_skill_contracts(errors)
        self.assertEqual(errors, [])

    def test_quality_rubric_has_one_valid_hundred_point_total(self):
        errors = []
        validate_quality_rubric(errors)
        self.assertEqual(errors, [])

    def test_tween_example_declares_target_and_lifecycle_cleanup(self):
        errors = []
        validate_tween_director_contract(errors)
        self.assertEqual(errors, [])

    def test_full_repository_validator_passes(self):
        errors, warnings = validate_repository()
        self.assertEqual(errors, [])
        self.assertIsInstance(warnings, list)


if __name__ == "__main__":
    unittest.main()

import json
import tempfile
import unittest
from pathlib import Path
from scripts.validate_repo import validate_design_knowledge_base

class DesignKnowledgeBaseTests(unittest.TestCase):
    def test_current_database_passes(self):
        errors = []
        validate_design_knowledge_base(Path(__file__).resolve().parents[1], errors)
        self.assertEqual(errors, [])

    def test_duplicate_ids_and_missing_domains_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "assets").mkdir()
            row = {"id":"same","domain":"visual","context":"x","decision":"x","avoid":"x","test":"x","tags":["x"]}
            data = {"schemaVersion":1,"recordCount":48,"records":[dict(row) for _ in range(48)]}
            (root / "assets/DESIGN-KNOWLEDGE-BASE.json").write_text(json.dumps(data), encoding="utf-8")
            errors = []
            validate_design_knowledge_base(root, errors)
            self.assertTrue(any("Duplicate" in error for error in errors))
            self.assertTrue(any("missing domains" in error for error in errors))

if __name__ == "__main__":
    unittest.main()

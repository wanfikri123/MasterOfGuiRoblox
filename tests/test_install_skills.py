import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.install_skills import install, portable_skill_text, target_base


class SkillInstallerTests(unittest.TestCase):
    def test_open_code_global_path(self):
        expected = Path.home() / ".config" / "opencode"
        self.assertEqual(target_base("opencode", "global", Path.cwd()), expected)

    def test_open_code_project_path(self):
        project = Path("/tmp/example-project")
        self.assertEqual(target_base("opencode", "project", project), project / ".opencode")

    def test_platform_paths_are_distinct(self):
        project = Path("/tmp/project")
        self.assertEqual(target_base("claude", "project", project), project / ".claude")
        self.assertEqual(target_base("cursor", "project", project), project / ".cursor")
        self.assertEqual(target_base("windsurf", "project", project), project / ".windsurf")
        self.assertEqual(target_base("cline", "project", project), project / ".cline")

    def test_repository_paths_are_rewritten_for_installed_skill(self):
        text = "Read library/DECISION-ENGINE.md and references/STUDIO-TOOL-CATALOG.md."
        converted = portable_skill_text(text)
        self.assertIn("../../library/DECISION-ENGINE.md", converted)
        self.assertIn("../../references/STUDIO-TOOL-CATALOG.md", converted)

    def test_existing_relative_paths_are_not_double_rewritten(self):
        text = "Read ../../library/DECISION-ENGINE.md."
        self.assertEqual(portable_skill_text(text), text)

    def test_project_install_contains_all_five_skill_folders_and_resources(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            planned = install(ROOT, "opencode", "project", project)
            base = project / ".opencode"
            skill_root = base / "skills"
            ids = sorted(path.name for path in skill_root.iterdir() if path.is_dir())
            self.assertEqual(
                ids,
                [
                    "master-of-gui-roblox",
                    "motion-feedback",
                    "roblox-ui-engineering",
                    "ui-art-direction",
                    "visual-intelligence",
                ],
            )
            installed_root = (skill_root / "master-of-gui-roblox" / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("../../references/STUDIO-TOOL-CATALOG.md", installed_root)
            self.assertTrue((base / "library/DECISION-ENGINE.md").is_file())
            self.assertTrue((base / "assets/ASSET-DATABASE.json").is_file())
            self.assertGreater(len(planned), 5)

    def test_install_refuses_overwrite_without_force(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            install(ROOT, "opencode", "project", project)
            with self.assertRaises(FileExistsError):
                install(ROOT, "opencode", "project", project)

    def test_dry_run_does_not_write(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            planned = install(ROOT, "opencode", "project", project, dry_run=True)
            self.assertTrue(planned)
            self.assertFalse((project / ".opencode").exists())


if __name__ == "__main__":
    unittest.main()

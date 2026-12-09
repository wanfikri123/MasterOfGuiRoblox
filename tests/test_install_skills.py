import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.install_skills import (
    SKILLS,
    TARGETS,
    install,
    portable_skill_text,
    target_base,
    target_bases,
)


class SkillInstallerTests(unittest.TestCase):
    def test_opencode_global_path(self):
        expected = Path.home() / ".config" / "opencode"
        self.assertEqual(target_base("opencode", "global", Path.cwd()), expected)

    def test_opencode_project_path(self):
        project = Path("/tmp/example-project")
        self.assertEqual(target_base("opencode", "project", project), project / ".opencode")

    def test_major_agent_native_paths(self):
        project = Path("/tmp/example-project")
        self.assertEqual(target_base("claude-code", "project", project), project / ".claude")
        self.assertEqual(target_base("cursor", "project", project), project / ".cursor")
        self.assertEqual(target_base("windsurf", "global", project), Path.home() / ".codeium" / "windsurf")
        self.assertEqual(target_base("codex", "global", project), Path.home() / ".agents")
        self.assertEqual(target_base("gemini-cli", "global", project), Path.home() / ".gemini")
        self.assertEqual(target_base("antigravity", "global", project), Path.home() / ".gemini" / "config")
        self.assertEqual(target_base("github-copilot", "project", project), project / ".agents")

    def test_registry_covers_many_agent_ids(self):
        self.assertGreaterEqual(len(TARGETS), 60)
        for required in (
            "claude-code", "codex", "cursor", "windsurf", "opencode",
            "gemini-cli", "github-copilot", "cline", "roo", "kiro-cli",
            "goose", "junie", "amp", "antigravity", "openhands",
        ):
            self.assertIn(required, TARGETS)

    def test_all_targets_deduplicate_shared_paths(self):
        project = Path("/tmp/example-project")
        bases, skipped = target_bases("all", "project", project)
        self.assertFalse(skipped)
        self.assertLess(len(bases), len(TARGETS))
        self.assertGreater(len(bases), 20)

    def test_repository_paths_are_rewritten_for_installed_skill(self):
        text = "Read library/DECISION-ENGINE.md and references/STUDIO-TOOL-CATALOG.md."
        converted = portable_skill_text(text)
        self.assertIn("../../library/DECISION-ENGINE.md", converted)
        self.assertIn("../../references/STUDIO-TOOL-CATALOG.md", converted)

    def test_existing_relative_paths_are_not_double_rewritten(self):
        text = "Read ../../library/DECISION-ENGINE.md."
        self.assertEqual(portable_skill_text(text), text)

    def test_master_skill_points_to_sibling_specialist_install_dirs(self):
        text = "Load skills/ui-art-direction/SKILL.md and skills/visual-intelligence/SKILL.md."
        converted = portable_skill_text(text, "master-of-gui-roblox")
        self.assertIn("../ui-art-direction/SKILL.md", converted)
        self.assertIn("../visual-intelligence/SKILL.md", converted)

    def test_project_install_contains_all_five_skill_folders_and_resources(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            planned = install(ROOT, "opencode", "project", project)
            base = project / ".opencode"
            skill_root = base / "skills"
            ids = sorted(path.name for path in skill_root.iterdir() if path.is_dir())
            self.assertEqual(ids, sorted(SKILLS))
            installed_root = (skill_root / "master-of-gui-roblox" / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("../../references/STUDIO-TOOL-CATALOG.md", installed_root)
            self.assertIn("../visual-intelligence/SKILL.md", installed_root)
            self.assertTrue((base / "library/DECISION-ENGINE.md").is_file())
            self.assertTrue((base / "assets/ASSET-DATABASE.json").is_file())
            self.assertTrue((base / "references/ROBLOX-STUDIO-MCP-TOOL-CATALOG.md").is_file())
            self.assertTrue((base / "references/roblox-studio-tool-registry.json").is_file())
            self.assertGreater(len(planned), 5)

    def test_install_all_covers_separate_agent_roots_without_alias_duplicates(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            planned = install(ROOT, "all", "project", project)
            self.assertTrue((project / ".claude/skills/master-of-gui-roblox/SKILL.md").is_file())
            self.assertTrue((project / ".cursor/skills/master-of-gui-roblox/SKILL.md").is_file())
            self.assertTrue((project / ".agents/skills/master-of-gui-roblox/SKILL.md").is_file())
            self.assertTrue((project / ".opencode/skills/master-of-gui-roblox/SKILL.md").is_file())
            self.assertGreater(len(planned), len(SKILLS) * 20)

    def test_install_refuses_overwrite_without_force(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            install(ROOT, "opencode", "project", project)
            with self.assertRaises(FileExistsError):
                install(ROOT, "opencode", "project", project)

    def test_all_install_preflights_conflicts_before_writing_other_targets(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            conflict = project / ".claude/skills/master-of-gui-roblox/SKILL.md"
            conflict.parent.mkdir(parents=True)
            conflict.write_text("user content", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                install(ROOT, "all", "project", project)
            self.assertFalse((project / ".cursor/skills").exists())
            self.assertEqual(conflict.read_text(encoding="utf-8"), "user content")

    def test_dry_run_does_not_write(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            planned = install(ROOT, "opencode", "project", project, dry_run=True)
            self.assertTrue(planned)
            self.assertFalse((project / ".opencode").exists())


if __name__ == "__main__":
    unittest.main()

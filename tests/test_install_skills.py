import os
import re
import sys
import tempfile
import unittest
from unittest.mock import patch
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
    gather_source_files,
)
import scripts.install_skills as installer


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
            # Every relative resource referenced by each installed role must resolve.
            resource_pattern = re.compile(
                r"(?<![A-Za-z0-9_./-])((?:\.\./){0,2}(?:library|references|assets|templates|examples|scripts|skills)/[A-Za-z0-9_./-]+)"
            )
            for skill_id in SKILLS:
                skill_path = skill_root / skill_id / "SKILL.md"
                content = skill_path.read_text(encoding="utf-8")
                for match in resource_pattern.finditer(content):
                    relative = match.group(1).rstrip(".,;:")
                    candidate = (skill_path.parent / relative).resolve()
                    self.assertTrue(candidate.is_relative_to(base.resolve()), f"{skill_id}: path escaped install root: {relative}")
                    self.assertTrue(candidate.is_file(), f"{skill_id}: missing installed resource: {relative}")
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


    def test_destination_symlink_cannot_escape_project_root(self):
        with tempfile.TemporaryDirectory() as temp, tempfile.TemporaryDirectory() as outside:
            project = Path(temp)
            link = project / ".opencode"
            try:
                os.symlink(outside, link, target_is_directory=True)
            except OSError as exc:
                self.skipTest(f"symlink creation unavailable: {exc}")
            with self.assertRaises(ValueError):
                install(ROOT, "opencode", "project", project)
            self.assertEqual(list(Path(outside).iterdir()), [])

    def test_nested_destination_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp, tempfile.TemporaryDirectory() as outside:
            project = Path(temp)
            base = project / ".opencode"
            base.mkdir()
            try:
                os.symlink(outside, base / "skills", target_is_directory=True)
            except OSError as exc:
                self.skipTest(f"symlink creation unavailable: {exc}")
            with self.assertRaises(ValueError):
                install(ROOT, "opencode", "project", project)
            self.assertEqual(list(Path(outside).iterdir()), [])

    def test_non_directory_install_root_is_rejected_during_preflight(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            (project / ".opencode").write_text("not a directory", encoding="utf-8")
            with self.assertRaises(NotADirectoryError):
                install(ROOT, "opencode", "project", project)

    def test_source_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp, tempfile.TemporaryDirectory() as outside:
            repo = Path(temp)
            for relative in SKILLS.values():
                path = repo / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("skill", encoding="utf-8")
            for folder in ("library", "references", "assets", "templates", "examples", "scripts"):
                (repo / folder).mkdir(exist_ok=True)
            external = Path(outside) / "secret.txt"
            external.write_text("outside", encoding="utf-8")
            try:
                os.symlink(external, repo / "references" / "external.txt")
            except OSError as exc:
                self.skipTest(f"symlink creation unavailable: {exc}")
            with self.assertRaises(ValueError):
                gather_source_files(repo)

    def test_force_install_uses_unique_backups(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            install(ROOT, "opencode", "project", project)
            destination = project / ".opencode/skills/master-of-gui-roblox/SKILL.md"
            install(ROOT, "opencode", "project", project, force=True)
            install(ROOT, "opencode", "project", project, force=True)
            backups = list(destination.parent.glob("SKILL.md.backup-*"))
            self.assertEqual(len(backups), 2)
            self.assertEqual(len({path.name for path in backups}), 2)

    def test_failed_first_install_removes_all_new_files(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            real_atomic_write = installer._atomic_write
            calls = {"count": 0}

            def fail_once(destination, data, mode=0o644):
                calls["count"] += 1
                if calls["count"] == 2:
                    raise OSError("injected first-install failure")
                return real_atomic_write(destination, data, mode)

            with patch.object(installer, "_atomic_write", side_effect=fail_once):
                with self.assertRaises(RuntimeError):
                    install(ROOT, "opencode", "project", project)

            base = project / ".opencode"
            self.assertFalse([path for path in base.rglob("*") if path.is_file()])

    def test_failed_force_install_rolls_back_all_replaced_files(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            install(ROOT, "opencode", "project", project)
            base = project / ".opencode"
            before = {
                path.relative_to(base): path.read_bytes()
                for path in base.rglob("*") if path.is_file()
            }
            real_atomic_write = installer._atomic_write
            calls = {"count": 0}

            def fail_once(destination, data, mode=0o644):
                calls["count"] += 1
                if calls["count"] == 2:
                    raise OSError("injected disk failure")
                return real_atomic_write(destination, data, mode)

            with patch.object(installer, "_atomic_write", side_effect=fail_once):
                with self.assertRaises(RuntimeError):
                    install(ROOT, "opencode", "project", project, force=True)

            after = {
                path.relative_to(base): path.read_bytes()
                for path in base.rglob("*") if path.is_file()
                and ".backup-" not in path.name
            }
            self.assertEqual(after, before)
            self.assertGreaterEqual(len(list(base.rglob("*.backup-*"))), 1)


if __name__ == "__main__":
    unittest.main()

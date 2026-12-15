"""Use disposable KBs, including staged versions different from working files."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1]
HEADER = "## Personal\n### Lab\n"
SOURCE = "personal/knowledge/systems/lab.md"
ITEM = f"- [ ] Check the export (2026-12-15) — [src]({SOURCE}#details)"
TITLE = "Проверить выгрузку"
SUMMARY = "lab: verified export task and placement"


class CloseoutTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.root = self.home / "ai"
        self.source = self.root / SOURCE
        self.source.parent.mkdir(parents=True)
        self.source.write_text("---\nsystem: lab\nstatus: verified\nchecked: 2026-12-15\n"
                               "---\n# Lab\n\n## Details\n", encoding="utf-8")
        self.todo = self.root / "TODO.md"
        self.todo.write_text(HEADER + ITEM + "\n", encoding="utf-8")
        self.notes = self.root / ".sync-notes"
        self.index = self.root / "personal/knowledge/INDEX.md"
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(HOME=str(self.home), AI_ROOT=str(self.root), PYTHONDONTWRITEBYTECODE="1")
        self.cache = self.home / "ai-data/todo/display-ru.json"
        self.cache.parent.mkdir(parents=True)
        self.cache.write_text(json.dumps({
            "tasks": {hashlib.sha256(ITEM.encode()).hexdigest(): TITLE},
            "headings": {"Personal": "Личное", "Lab": "Лаборатория"}}))

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, env=self.env, check=True, capture_output=True)

    def lint(self, *args):
        return subprocess.run([sys.executable, str(SCRIPTS / "kb_lint.py"), *args],
                              cwd=self.root, env=self.env, capture_output=True, text=True)

    def test_bad_metadata_in_both_lint_modes(self):
        for bad, tag in [
                (ITEM.replace("(2026-12-15)", ""), "todo-date"),
                (ITEM.replace("12-15", "02-30"), "todo-date"),
                (ITEM.split(" —")[0], "todo-source"),
                (ITEM.replace("lab.md", "missing.md"), "todo-source"),
                (ITEM.replace("details", "absent"), "todo-source"),
                (ITEM.replace(SOURCE, "../outside.md"), "todo-source")]:
            self.todo.write_text(HEADER + bad + "\n")
            for args in [(), ("--paths", "TODO.md")]:
                with self.subTest(tag=tag, args=args, bad=bad):
                    r = self.lint(*args)
                    self.assertEqual(r.returncode, 1, r.stderr)
                    self.assertIn(tag, r.stdout)
                    self.assertNotIn("Check the export", r.stdout)

    def test_only_changed_open_entries_and_moved_items(self):
        self.git("init", "-q")
        legacy = HEADER + "- [ ] Old legacy item\n"
        self.todo.write_text(legacy)
        self.git("add", "TODO.md")
        self.git("-c", "user.name=Test", "-c", "user.email=t@example.invalid",
                 "commit", "-qm", "test fixture")
        self.todo.write_text(legacy + ITEM + "\n- [x] Closed\n```\n- [ ] Example\n```\n")
        self.assertEqual(self.lint().returncode, 0)
        for md in [legacy + "  New detail\n", legacy.replace("Lab", "Other"),
                   legacy + "- [ ] Old legacy item\n"]:
            self.todo.write_text(md)
            self.assertIn("todo-source", self.lint().stdout)

    def test_staged_sources_and_anchors_use_index(self):
        self.git("init", "-q")
        self.git("add", "TODO.md")
        self.assertIn("todo-source", self.lint("--staged").stdout)
        self.git("add", SOURCE)
        self.source.unlink()
        self.todo.write_text(HEADER + "- [ ] Worktree only\n")
        r = self.lint("--staged")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("todo-date", self.lint().stdout)

    def test_tracked_alias_and_anchor_are_resolved_in_the_same_snapshot(self):
        self.git("init", "-q")
        alias = self.root / "current"
        alias.symlink_to("personal", target_is_directory=True)
        self.todo.write_text(HEADER + ITEM.replace("personal/", "current/"))
        self.git("add", "TODO.md", "current", SOURCE)
        self.source.write_text("# Other heading\n")
        self.assertEqual(self.lint("--staged").returncode, 0)
        self.assertIn("todo-source", self.lint("--paths", "TODO.md").stdout)
        self.git("add", SOURCE)
        self.assertIn("todo-source", self.lint("--staged").stdout)

    def test_ignore_date_and_source_examples_inside_code(self):
        self.todo.write_text(HEADER + "- [ ] Example `" + ITEM[6:] + "`\n")
        result = self.lint("--codes-only")
        self.assertIn("todo-date", result.stdout)
        self.assertIn("todo-source", result.stdout)
        self.assertNotIn("lab.md", result.stdout)

    def test_invalid_calendar_date_or_source_outside_kb(self):
        self.todo.write_text(HEADER + ITEM.replace("Check", "due 2026-02-29: Check"))
        self.assertIn("todo-date", self.lint().stdout)
        outside = self.home / "outside.md"
        outside.write_text("## Details\n")
        self.source.unlink()
        self.source.symlink_to(outside)
        self.todo.write_text(HEADER + ITEM)
        self.assertIn("todo-source", self.lint().stdout)

    def test_section_and_translation_scope(self):
        self.todo.write_text("### Lab\n" + ITEM)
        self.assertIn("todo-section", self.lint().stdout)
        self.todo.write_text(HEADER + ITEM)
        mismatch = self.lint("--finish", SUMMARY, "--expect-todo", "Personal > Wrong", TITLE)
        self.assertIn("todo-section", mismatch.stdout)
        self.assertFalse(self.notes.exists())
        self.cache.write_text("{}")
        r = self.lint("--finish", SUMMARY)
        self.assertEqual(r.returncode, 1)
        self.assertIn("todo-display", r.stdout)
        self.assertFalse(self.notes.exists())

    def test_finish_repairs_indexes_and_records_once(self):
        self.index.write_text("stale")
        self.notes.write_text("- earlier: keep\n")
        for _ in range(2):
            r = self.lint("--finish", SUMMARY, "--expect-todo", "Personal > Lab", TITLE)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("lab.md", self.index.read_text())
        self.assertEqual(self.notes.read_text(), "- earlier: keep\n- " + SUMMARY + "\n")

    def test_no_note_or_rebuild_on_failed_lint(self):
        self.todo.write_text(HEADER + "- [ ] Missing metadata\n")
        self.assertEqual(self.lint("--finish", SUMMARY).returncode, 1)
        self.assertFalse(self.index.exists())
        self.assertFalse(self.notes.exists())

    def test_summary_cannot_modify_a_linked_file(self):
        outside = self.home / "unrelated.txt"
        outside.write_text("unchanged")
        self.notes.symlink_to(outside)
        self.assertEqual(self.lint("--finish", SUMMARY).returncode, 2)
        self.assertEqual(outside.read_text(), "unchanged")

    def test_failed_recheck_preserves_failure_and_does_not_log_success(self):
        scripts = self.home / "scripts"
        scripts.mkdir()
        for name in ("kb_lint.py", "todo.py", "todo_lint.py", "kb_paths.py", "kb_find.py"):
            shutil.copyfile(SCRIPTS / name, scripts / name)
        (scripts / "build_index.py").write_text(
            "import sys\nraise SystemExit(1 if '--check' in sys.argv else 0)\n")
        r = subprocess.run([sys.executable, str(scripts / "kb_lint.py"), "--finish", SUMMARY],
                           cwd=self.root, env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("index step failed", r.stderr)
        self.assertFalse(self.notes.exists())

    def test_no_note_on_bad_summary_or_failed_index(self):
        for arg in ["", "system: \nsecond line", "test: glpat-" + "X" * 24]:
            r = self.lint("--finish", arg)
            self.assertNotEqual(r.returncode, 0)
            self.assertNotIn("X" * 24, r.stderr + r.stdout)
            self.assertFalse(self.notes.exists())
        self.index.mkdir()
        self.assertEqual(self.lint("--finish", SUMMARY).returncode, 2)
        self.assertFalse(self.notes.exists())


if __name__ == "__main__":
    unittest.main()

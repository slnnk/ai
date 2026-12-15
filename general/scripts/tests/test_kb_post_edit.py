import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1]


class PostEditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name)
        self.root = self.home / "ai"
        scripts = self.root / "general/scripts"
        scripts.mkdir(parents=True)
        for name in ("kb_post_edit.py", "kb_lint.py", "kb_paths.py", "kb_find.py",
                     "todo.py", "todo_lint.py"):
            shutil.copy(SCRIPTS / name, scripts / name)
        self.hook = scripts / "kb_post_edit.py"
        self.note = self.root / "general/knowledge/example.md"
        self.note.parent.mkdir(parents=True)
        self.env = {name: value for name, value in os.environ.items()
                    if not name.startswith("JCODE_HOOK_")}

    def run_hook(self, payload=None, **environment):
        return subprocess.run([sys.executable, str(self.hook)], input=json.dumps(payload),
                              env={**self.env, **environment}, text=True, capture_output=True)

    def edit(self, *paths):
        patch = "\n".join(f"*** Update File: {path}" for path in paths)
        return self.run_hook({"tool_name": "apply_patch", "cwd": str(self.home),
                              "tool_input": {"command": patch}})

    def test_codex_reports_only_requested_notes_and_no_source_values(self):
        credential = "gh" + "p_" + "x" * 36
        self.note.write_text(f"---\nsystem: test\nstatus: {credential}\nchecked: 2026-11-25\n---\n")
        unrelated = self.note.with_name("unrelated.md")
        unrelated.write_text("Missing metadata.")
        result = self.edit(self.note.relative_to(self.home))
        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)["hookSpecificOutput"]
        self.assertEqual(output["hookEventName"], "PostToolUse")
        self.assertIn("E frontmatter", output["additionalContext"])
        self.assertIn("E secret", output["additionalContext"])
        self.assertNotIn(credential, result.stdout)
        self.assertNotIn(unrelated.name, result.stdout)

    def test_reference_warning_reaches_hook_without_target_text(self):
        self.note.write_text("---\nsystem: test\nstatus: verified\nchecked: 2026-11-25\n---\n"
                             "[stored reference](#missing-sentinel)\n")
        r = self.edit(self.note)
        self.assertEqual(r.returncode, 0)
        self.assertIn("W reference", r.stdout)
        self.assertNotIn("missing-sentinel", r.stdout)

    def test_jcode_reports_edit_and_skips_read(self):
        self.note.write_text("Missing metadata.")
        env = dict(JCODE_HOOK_TOUCHED_PATHS=str(self.note))
        edit = self.run_hook(JCODE_HOOK_TOOL_NAME="write", **env)
        read = self.run_hook(JCODE_HOOK_TOOL_NAME="read", **env)
        self.assertIn("E frontmatter", edit.stdout)
        self.assertEqual(read.stdout, "")

    def test_codex_root_todo_metadata_only(self):
        task = self.root / "TODO.md"
        task.write_text("## Personal\n### Lab\n- [ ] Private export name\n")
        before = task.read_bytes()
        result = self.edit(task.relative_to(self.home), task)
        self.assertEqual(result.returncode, 0, result.stderr)
        feedback = json.loads(result.stdout)["hookSpecificOutput"]
        self.assertEqual(feedback["hookEventName"], "PostToolUse")
        message = feedback["additionalContext"]
        self.assertEqual(message.count("E todo-date"), 1)
        self.assertEqual(message.count("E todo-source"), 1)
        self.assertIn("TODO.md", message)
        self.assertNotIn("Private export name", message)
        self.assertEqual(task.read_bytes(), before)
        self.assertFalse((self.root / ".sync-notes").exists())
        self.assertFalse((self.note.parent / "INDEX.md").exists())

    def test_todo_source_and_heading_checked_before_cache_refresh(self):
        task = self.root / "TODO.md"
        task.write_text("## Personal\n- [ ] Export (2026-12-15) — "
                        "[src](general/knowledge/example.md#details)\n")
        self.note.write_text("# Example\n")
        self.assertIn("E todo-source", self.edit(task).stdout)
        self.note.write_text("# Example\n## Details\n")
        self.assertEqual(self.edit(task).stdout, "")

    def test_new_todo_scope_is_only_codex_root_patch(self):
        task = self.root / "TODO.md"
        outside = self.home / "TODO.md"
        for path in (task, outside):
            path.write_text("- [ ] Missing metadata\n")
        self.assertEqual(self.edit(outside).stdout, "")
        self.assertEqual(self.run_hook({"tool_name": "shell"}).stdout, "")
        self.assertEqual(self.run_hook(None, JCODE_HOOK_TOOL_NAME="edit",
                                       JCODE_HOOK_TOUCHED_PATHS=str(task)).stdout, "")
        task.unlink()
        task.symlink_to(outside)
        self.assertEqual(self.edit(task).stdout, "")

    def test_clean_notes_and_outside_paths_are_silent(self):
        self.note.write_text("---\nsystem: test\nstatus: verified\nchecked: 2026-11-25\n---\n# Example\n")
        outside = self.home / "outside.md"
        outside.write_text("Missing metadata.")
        alias = self.note.with_name("external.md")
        alias.symlink_to(outside)
        result = self.edit(self.note, outside, alias, self.note.with_name("deleted.md"))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")

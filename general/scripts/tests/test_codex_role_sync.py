"""Verify the Sol executor installation and refresh without using a real Codex home."""

import datetime
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1]


class CodexRoleSyncTests(unittest.TestCase):
    def setUp(self):
        area = tempfile.TemporaryDirectory()
        self.addCleanup(area.cleanup)
        self.root = Path(area.name) / "ai"
        self.source = self.root / "personal/codex/agents/sol_executor.toml"
        self.source.parent.mkdir(parents=True)
        self.source.write_bytes(b'model = "original"\n')
        codex_home = Path(area.name) / "codex"
        self.role = codex_home / "agents/sol_executor.toml"
        self.env = dict(os.environ, AI_ROOT=str(self.root), CODEX_HOME=str(codex_home))

    def sync(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / "codex_role_sync.py"), "--root", str(self.root), *args],
            env=self.env, capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)

    def test_migrates_original_link_and_unchanged_refresh_preserves_inode(self):
        self.role.parent.mkdir(parents=True)
        self.role.symlink_to(self.source)
        self.sync("--install")
        self.assertFalse(self.role.is_symlink())
        self.assertEqual(self.role.read_bytes(), self.source.read_bytes())
        before = self.role.stat()
        self.sync()
        after = self.role.stat()
        self.assertEqual((after.st_ino, after.st_mtime_ns), (before.st_ino, before.st_mtime_ns))

    def test_shared_daily_phase_refreshes_even_when_git_is_already_done(self):
        self.sync("--install")
        self.source.write_bytes(b'model = "updated"\n')
        (self.root / ".last-sync").write_text(datetime.date.today().isoformat() + "\n")
        result = subprocess.run(
            ["/bin/bash", str(SCRIPTS / "ai_git_sync.sh")], env=self.env,
            capture_output=True, text=True, timeout=5, check=True,
        )
        self.assertIn("Sol executor profile updated", result.stdout)
        self.assertEqual(self.role.read_bytes(), self.source.read_bytes())

    def test_unmanaged_and_locally_modified_profiles_are_preserved(self):
        self.sync()
        self.assertFalse(self.role.parent.exists())
        self.role.parent.mkdir(parents=True)
        custom = b'model = "local"\n'
        self.role.write_bytes(custom)
        self.sync()
        self.sync("--install", expected=1)
        self.assertEqual(self.role.read_bytes(), custom)
        self.role.write_bytes(self.source.read_bytes())
        self.sync("--install")
        self.role.write_bytes(custom)
        self.source.write_bytes(b'model = "changed"\n')
        self.sync(expected=1)
        self.assertEqual(self.role.read_bytes(), custom)

    def test_foreign_symlink_is_preserved(self):
        self.role.parent.mkdir(parents=True)
        other = self.role.with_name("custom.toml")
        other.write_bytes(b"custom")
        self.role.symlink_to(other)
        self.sync("--install", expected=1)
        self.assertTrue(self.role.is_symlink())
        self.assertEqual(other.read_bytes(), b"custom")

"""Observation tests. No real user config or remote probes."""
import contextlib
import datetime as dt
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import agent_metrics as metrics
import fact_watch as facts


NOTE = "personal/knowledge/log/example.md"
REF = NOTE + "#source"
CFG = """[[hooks.UserPromptSubmit]]
[[hooks.UserPromptSubmit.hooks]]
type = "command"
command = 'python3 "$HOME/ai/general/scripts/codex_maintenance.py"'
"""


class ObservationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "kb"
        self.data = self.root.parent / "data"
        self.note = self.root / NOTE
        self.note.parent.mkdir(parents=True)
        self.note.write_text("# Fixture\n## Source\nRecorded declaration.\n## Other\nX\n")
        self.config = self.root / "personal/codex/config.toml"
        self.config.parent.mkdir()
        self.config.write_text(CFG)
        self.cli("register", "submit-handler", "--source", REF, "--expected", "true")
        self.cli("enable")

    def cli(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            facts.main(["--root", str(self.root), "--data-dir", str(self.data), *args])
        return out.getvalue()

    def row(self):
        result, = json.loads(self.cli("check"))["checks"]
        return result

    def test_scope_and_nonfacts(self):
        for kind in ("explicit", "instruction", "permission", "decision"):
            self.assertEqual(facts.assess(False, True, True, kind=kind)["signal"], "excluded")
        with patch.object(facts, "scope", return_value="other-host"), \
             patch.object(facts, "probe", side_effect=AssertionError):
            self.assertEqual(self.row()["signal"], "excluded")

    def test_independent_original_and_current(self):
        self.assertEqual(facts.assess(True, False, True),
                         dict(original="conflict", current="match", signal="disputed"))
        self.assertEqual(facts.assess(False, False, True),
                         dict(original="match", current="conflict", signal="disputed"))
        self.assertEqual(facts.assess(False, None, False)["signal"], "inconclusive")
        self.assertEqual(facts.assess(True, True, None)["signal"], "inconclusive")

    def test_no_rewrite_or_automatic_rebasing(self):
        before = self.note.read_bytes()
        registry = self.data / facts.REGISTRY
        receipt = registry.read_bytes()
        self.config.write_text(CFG.replace("maintenance.py", "maintenance.py.old"))
        self.assertEqual(self.row()["signal"], "disputed")
        with self.assertRaises(ValueError):
            self.cli("register", "submit-handler", "--source", REF, "--expected", "false")
        self.assertEqual(before, self.note.read_bytes())
        self.assertEqual(receipt, registry.read_bytes())

    def test_unrelated_section_ignored_and_changed_proof_is_not_invalidation(self):
        self.note.write_text(self.note.read_text().replace("Other", "Changed"))
        self.assertEqual(self.row()["signal"], "consistent")
        self.note.write_text(self.note.read_text().replace("Recorded", "Different"))
        self.assertEqual(self.row()["signal"], "inconclusive")
        self.assertEqual(self.row()["issues"], ["evidence-section-changed"])
        self.note.write_text("# Other\n")
        self.assertEqual(self.row()["issues"], ["evidence-unavailable"])

    def test_unavailable_is_not_absent(self):
        with patch.object(facts, "probe", side_effect=TimeoutError("confidential")):
            row = self.row()
            self.assertEqual(row["signal"], "inconclusive")
            self.assertNotIn("confidential", str(row))
        self.config.write_text("invalid toml [")
        self.assertEqual(self.row()["current"], "unknown")
        self.config.unlink()
        self.assertEqual(self.row()["current"], "unknown")

    def test_reject_unsafe_source_or_invalid_value(self):
        for ref in (NOTE, "personal/knowledge/../test.md#x", "/tmp/file.md#source",
                    "personal/knowledge/log/.env#x", NOTE + "#absent"):
            with self.assertRaises((ValueError, OSError)):
                facts.evidence_section(self.root, ref)
        for key, value in (("submit-handler", "yes"), ("fallback-monitor", 1),
                           ("fake-probe", False), ("entrypoint-bytes", False)):
            self.assertFalse(facts.valid(key, value))

    def test_measurement_requires_both_text_and_live_support(self):
        (self.root / "AGENTS.md").write_text("abc")
        with self.assertRaises(ValueError):
            self.cli("register", "entrypoint-bytes", "--source", REF, "--expected", "3")
        self.note.write_text("## Source\n3 bytes.\n")
        with self.assertRaises(ValueError):
            self.cli("register", "entrypoint-bytes", "--source", REF, "--expected", "4")
        self.cli("register", "entrypoint-bytes", "--source", REF, "--expected", "3")

    def test_enabled_and_paused(self):
        self.assertEqual(facts.daily(self.root, self.data),
                         dict(mode="observation", checked=1, checks=[]))
        self.cli("pause")
        self.assertIsNone(facts.daily(self.root, self.data))
        self.assertFalse(json.loads(self.cli("check"))["enabled"])
        self.cli("enable")
        self.assertEqual(self.row()["signal"], "consistent")

    def test_reject_source_symlink_escape(self):
        outside = self.root.parent / "outside.md"
        outside.write_text("## Source\noutside\n")
        self.note.unlink()
        self.note.symlink_to(outside)
        self.assertEqual(self.row()["issues"], ["evidence-unavailable"])

    def test_registry_damage_visible(self):
        (self.data / facts.REGISTRY).write_text("{")
        report = facts.daily(self.root, self.data)
        self.assertEqual(report["error"], "JSONDecodeError")
        self.assertEqual((self.data / facts.REGISTRY).read_text(), "{")

    def test_missing_registry_keeps_existing_daily_format(self):
        self.assertIsNone(facts.daily(self.root, self.data / "unused"))

    def test_changed_evidence_and_live_conflict_are_separate(self):
        self.note.write_text("# Fixture\n## Source\nRewritten.\n")
        self.config.write_text("[hooks]\n")
        row = self.row()
        self.assertEqual((row["original"], row["current"]), ("unknown", "conflict"))
        self.assertEqual(row["issues"], ["evidence-section-changed"])

    def test_daily_once_only_and_pending_preserved(self):
        day = dt.date(2026, 12, 16)
        with patch.object(metrics, "today", return_value=day), \
             patch.object(metrics, "snapshot", return_value={"version": 1}), \
             patch.object(metrics.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "test")), \
             contextlib.redirect_stdout(io.StringIO()):
            self.config.write_text("[hooks]\n")
            metrics.prepare(self.root, self.data)
            data = (self.data / "snapshot-2026-12-16.json").read_bytes()
            self.assertEqual(json.loads(data)["fact_observations"]["checks"][0]["signal"], "disputed")
            with patch.object(facts, "probe", side_effect=AssertionError):
                metrics.prepare(self.root, self.data)
                self.assertEqual(data, (self.data / "snapshot-2026-12-16.json").read_bytes())
                (self.data / "state.json").write_text(json.dumps({"reviewed_on": str(day)}))
                metrics.prepare(self.root, self.data)

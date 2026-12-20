import datetime as dt
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import session_pilot as pilot


class Pilot(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_calendar_and_backlog(self):
        note = self.root / "note.md"
        self.assertEqual(pilot.schedule(dt.date(2026, 12, 27), note)["status"], "scheduled")
        self.assertEqual(pilot.schedule(dt.date(2026, 12, 28), note)["week"], 1)
        later = dt.date(2027, 2, 1)
        note.write_text("partial")
        for i in range(1, 5):
            self.assertEqual(pilot.schedule(later, note)["week"], i)
            with note.open("a") as f:
                f.write(f"\n<!-- session-pilot:{i}:reviewed -->\n")
        self.assertEqual(pilot.schedule(later, note)["status"], "finished")

    def test_lock(self):
        path = self.root / "lock"
        self.assertTrue(pilot.claim(1, path))
        self.assertFalse(pilot.claim(1, path))
        os.utime(path, (0, 0))
        self.assertTrue(pilot.claim(1, path))
        self.assertTrue(pilot.claim(2, path))

    def fixture(self, index, msg, stamp="2026-12-20T21:00:00Z", child=False):
        f = self.root / f"rollout-old-00000000-0000-0000-0000-{index:012d}.jsonl"
        events = [("session_meta", {"source": "subagent" if child else "cli"}),
                  ("response_item", {"type":"message", "role":"user", "content":[{"text":msg}]}),
                  ("response_item", {"type":"message", "role":"assistant", "phase":"final_answer"})]
        f.write_text("".join(json.dumps(dict(timestamp=stamp, type=k, payload=p))+"\n" for k,p in events))
        os.utime(f, (1800000000, 1800000000))

    def test_boundaries_privacy(self):
        self.fixture(1, "А если private-sentinel?")
        self.fixture(2, "wrong", child=True)
        self.fixture(3, "wrong", "2026-12-27T21:00:00Z")
        self.fixture(4, "wrong", "2026-12-20T20:59:59Z")
        self.fixture(5, "# AGENTS.md wrong")
        result = pilot.select(1, "solo", self.root)
        self.assertEqual(result["counts"]["eligible"], 1)
        self.assertEqual(result["flagged"][0]["signals"], {"alternative":2})
        self.assertNotIn("private", json.dumps(result))
        self.assertEqual(pilot.select(2, "solo", self.root)["counts"]["eligible"], 1)

    def test_caps_and_stable_controls(self):
        for i in range(16):
            self.fixture(i, "ошибка" if i < 8 else "test")
        for mode, limits in pilot.LIMITS.items():
            result = pilot.select(1, mode, self.root)
            self.assertEqual((len(result["flagged"]),len(result["controls"])), limits)
            self.assertEqual(result, pilot.select(1, mode, self.root))

    def test_reminder(self):
        with patch.object(pilot,"schedule",return_value=dict(status="due",week=2)):
            with patch.object(pilot,"busy",return_value=False):
                self.assertIn("week 2",pilot.reminder())
            with patch.object(pilot,"busy",return_value=True):
                self.assertFalse(pilot.reminder())

    def test_usage_is_cumulative(self):
        self.fixture(1, "test")
        path = next(self.root.glob("*.jsonl"))
        with path.open("a") as out:
            for n in (1, 2):
                total = dict(input_tokens=n, cached_input_tokens=0, output_tokens=n, total_tokens=2*n)
                out.write(json.dumps(dict(type="event_msg", payload=dict(
                    type="token_count", info=dict(total_token_usage=total))))+"\n")
        self.assertEqual(pilot.usage(path.stem[-36:], self.root)["total_tokens"], 4)
        with self.assertRaises(ValueError):
            pilot.usage("*", self.root)

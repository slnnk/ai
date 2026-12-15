"""Offline burst and delivery-boundary checks, with no real notification clients."""
import contextlib
import datetime as dt
import fcntl
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import notice_watch as watch
import practice_monitor as monitor
import agent_metrics as metrics

WEEK = {"weekly": "2026-12-14"}
DAILY = {"daily": "a" * 64}


class NoticeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.directory = Path(tmp.name)
        self.path = self.directory / watch.NAME
        self.t = dt.datetime(2026, 12, 15, 12).timestamp()
        self.cli("enable")

    def cli(self, action):
        with patch.object(sys, "argv", ["notice_watch.py", "--directory", str(self.directory), action]), \
             contextlib.redirect_stdout(io.StringIO()) as out:
            watch.main()
            return json.loads(out.getvalue())

    def send(self, offset, versions=WEEK, session="private-session", channel="practice", protected=False):
        with patch.object(watch.time, "time", return_value=self.t + offset):
            self.assertIsNone(watch.observe(self.directory, channel, versions,
                                            session=session, protected=protected))

    def test_fixed_window_does_not_slide(self):
        for offset in (0, 1, 299, 300, 301):
            self.send(offset)
        self.assertEqual(self.cli("status")["channels"]["practice"], {"first": 2, "repeat": 3})

    def test_new_identity_scope_and_cleared_review(self):
        self.send(0)
        self.send(1, session="other")
        self.send(2, channel="stop")
        self.send(3, versions={"weekly": "2026-12-07"})
        self.send(4, versions={"monthly": "2026-12-14"})
        self.send(5, versions=DAILY)
        self.send(6, versions={"daily": "b" * 64})
        self.send(7, versions={})
        self.send(8, versions={"daily": "b" * 64})
        self.assertEqual(self.cli("status")["candidates"], 0)

    def test_guarded_messages_reset_the_burst(self):
        for i, v in enumerate([{"approval":"2026-12-14"}, {"unknown":None},
                               {"weekly":"bad"}, {"daily":"bad"}, {"todo":"2026-12-15"}]):
            self.send(i * 3)
            self.send(i * 3 + 1, v)
            self.send(i * 3 + 2, protected=True)
        self.send(16)
        counts = self.cli("status")
        self.assertEqual(counts["candidates"], 0)
        self.assertEqual(counts["channels"]["practice"]["protected"], 10)

    def test_unscoped_fallback_never_merges(self):
        for n in range(2):
            self.send(n, session="")
        self.assertEqual(self.cli("status")["channels"]["practice"], {"unscoped": 2})

    def test_midnight_and_clock_reversal(self):
        self.t = dt.datetime(2026, 12, 15, 23, 59, 59).timestamp()
        self.send(0)
        self.send(1)
        self.send(-3)
        self.assertEqual(self.cli("status")["candidates"], 0)

    def test_no_session_or_payload_in_state(self):
        self.send(1, DAILY)
        self.send(2, versions={"new-secret":"untrusted-text"})
        saved = self.path.read_text()
        for value in ("private-session", "untrusted-text", "new-secret", "a" * 64):
            self.assertNotIn(value, saved)
        self.assertEqual(self.path.stat().st_mode & 0o777, 0o600)

    def test_pause_resume_and_retention(self):
        self.send(0)
        self.cli("pause")
        self.send(1)
        self.cli("enable")
        self.send(2)
        self.assertEqual(self.cli("status")["candidates"], 0)
        self.send(46 * 86400)
        self.assertEqual(self.cli("status")["observed"], 1)
        self.assertEqual(len(watch.read(self.path)["groups"]), 1)

    def test_observer_failure_never_changes_delivery_or_overwrites_state(self):
        before = self.path.read_bytes()
        with (self.directory / "notice-watch.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            self.send(0)
        self.assertEqual(self.path.read_bytes(), before)
        self.path.write_text("invalid")
        self.send(1)
        self.assertEqual(self.path.read_text(), "invalid")

    def test_daily_initial_evidence_is_protected(self):
        with patch.dict("os.environ", {"CODEX_THREAD_ID":"private-session"}):
            metrics.observe_daily(self.directory, DAILY["daily"], True)
            metrics.observe_daily(self.directory, DAILY["daily"])
            metrics.observe_daily(self.directory, DAILY["daily"])
            metrics.observe_daily(self.directory)
            metrics.observe_daily(self.directory, DAILY["daily"])
        self.assertEqual(self.cli("status")["channels"]["daily"],
                         {"first":2, "repeat":1, "protected":1})

    def test_monthly_report_only_with_local_observation(self):
        day = dt.date.today()
        state = dict(monitor=monitor.start(day), records={})
        for i in range(2):
            watch.observe(self.directory, "practice", WEEK, session="here")
        monthly = monitor.brief(state, "monthly", day, self.directory)
        self.assertEqual(monthly["notice_observation"]["candidates"], 1)
        self.assertNotIn("notice_observation", monitor.brief(state, "weekly", day, self.directory))
        self.path.write_text("{bad")
        self.assertIn("error", monitor.brief(state, "monthly", day, self.directory)["notice_observation"])

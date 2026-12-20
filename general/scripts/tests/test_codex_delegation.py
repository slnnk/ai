"""Offline selection and accounting checks for the Codex weekly allowance."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import codex_delegation as route


def window(used, minutes=route.WEEK, reset=1200):
    return {"usedPercent": used, "windowDurationMins": minutes, "resetsAt": reset}


def sample(remaining, at=100, reset=1200):
    return {"remaining_percent": remaining, "at": at, "reset": reset}


class DelegationTests(unittest.TestCase):
    def test_used_to_remaining_and_all_boundaries(self):
        for used, expected_remaining, expected_mode in (
            (0, 100, "solo"), (2, 98, "solo"), (39.5, 60.5, "solo"),
            (40, 60, "soft"), (69.5, 30.5, "soft"), (70, 30, "strict"),
            (99, 1, "strict"), (100, 0, "strict"),
        ):
            with self.subTest(used=used):
                result = {"rateLimits": {"limitId": "codex", "primary": window(used)}}
                value = route.weekly(result, 100)
                self.assertEqual(value["remaining_percent"], expected_remaining)
                self.assertEqual(route.mode_for(value["remaining_percent"]), expected_mode)

    def test_rejects_bad_or_other_buckets_and_uses_legacy_window(self):
        self.assertIsNone(route.weekly(None, 100))
        self.assertIsNone(route.weekly({"rateLimits": {"limitId": "other", "primary": window(5)}}, 100))
        self.assertIsNone(route.weekly({"rateLimitsByLimitId": {"other": {"primary": window(5)}}}, 100))
        self.assertIsNone(route.weekly({"rateLimits": {"primary": window(5, 300)}}, 100))
        self.assertIsNone(route.weekly({"rateLimits": {"primary": window(5, reset=100)}}, 100))
        for value in (None, True, 101, -1, "10", float("inf")):
            with self.subTest(value=value):
                self.assertIsNone(route.weekly({"rateLimits": {"primary": window(value)}}, 100))
        expected = sample(88)
        self.assertEqual(route.weekly({"rateLimits": {"primary": window(12)}}, 100), expected)
        self.assertEqual(route.weekly({
            "rateLimitsByLimitId": {
                "other": {"primary": window(10)},
                "codex": {"primary": window(10, 300), "secondary": window(12)},
            },
            "rateLimits": {"primary": window(1)},
        }, 100), expected)

    def test_cache_expires_at_weekly_reset_or_after_five_minutes(self):
        state = {"sample": sample(98, at=100, reset=150), "attempt": 100}
        self.assertEqual(route.cached_mode(state, 149), "solo")
        self.assertIsNone(route.cached_mode(state, 150))
        self.assertIsNone(route.cached_mode(state, 99))
        state["sample"] = sample(43)
        self.assertEqual(route.cached_mode(state, 399), "soft")
        self.assertIsNone(route.cached_mode(state, 400))

    def test_stats_do_not_attribute_transitions_failures_or_resets(self):
        state = {}
        route.observe(state, sample(95))
        route.observe(state, sample(92, 130))
        route.observe(state, sample(59, 150))
        route.observe(state, None)
        route.observe(state, sample(57, 180))
        route.observe(state, sample(60, 200))
        route.observe(state, sample(96, 1300, 2500))
        self.assertEqual(state["stats"], {
            "solo": {"intervals": 1, "observed_pp": 3},
            "uncertain_intervals": 4, "unavailable_samples": 1, "reset_boundaries": 1,
        })

    def test_stats_exclude_long_gaps_even_within_the_same_window(self):
        state = {}
        route.observe(state, sample(95))
        route.observe(state, sample(92, 400))
        self.assertEqual(state["stats"], {"uncertain_intervals": 1})

    def test_hot_path_keeps_same_sample_without_starting_worker(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            now = time.time()
            route.save(folder / "state.json", {"sample": sample(85, now, now + 200), "attempt": now})
            with patch.object(route.subprocess, "Popen") as start:
                self.assertIsNone(route.schedule_refresh(folder))
                self.assertEqual(route.current_mode(folder), "solo")
                start.assert_not_called()

    def test_failed_attempt_is_throttled_for_full_minute(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            with patch.object(route.time, "time", return_value=100), patch.object(route, "fetch", return_value=None):
                route.refresh(folder)
            state = json.loads((folder / "state.json").read_text())
            self.assertEqual(route.cached_mode(state, 159), None)
            self.assertFalse(route.refresh_due(state, 159.99))
            self.assertTrue(route.refresh_due(state, 160))
            self.assertEqual(state["stats"], {"unavailable_samples": 1})
            self.assertEqual(route.current_mode(folder), "soft")

    def test_rpc_deadline_stops_unresponsive_child(self):
        start = time.monotonic()
        command = (sys.executable, "-B", "-c", "import time; time.sleep(20)")
        self.assertIsNone(route.rpc_read(command, timeout=0.1))
        self.assertLess(time.monotonic() - start, 1.0)

    def test_stats_cli_is_read_only_without_a_codex_on_path(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work) / "ai/general/scripts"
            folder.mkdir(parents=True)
            helper = folder / "codex_delegation.py"
            helper.write_bytes((SCRIPTS / helper.name).read_bytes())
            result = subprocess.run([sys.executable, "-B", str(helper), "--stats"],
                                    env={"PATH": ""}, capture_output=True, text=True, check=True, timeout=2)
            self.assertEqual(json.loads(result.stdout), {"mode": "soft"})
            self.assertFalse((Path(work) / "ai-data").exists())


if __name__ == "__main__":
    unittest.main()

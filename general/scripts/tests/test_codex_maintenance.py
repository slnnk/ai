"""Offline, disposable hook event tests. No real Git remote, feed or model."""
import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest


SCRIPTS = Path(__file__).resolve().parents[1]
SESSION = "fixture-thread"
TURN = "fixture-turn"
FIXTURE_CLOCK = """
import datetime
import runpy
import sys
import time

instant = datetime.datetime.fromisoformat(sys.argv.pop(1)).astimezone()
del sys.argv[0]

class FixtureDate(datetime.date):
    @classmethod
    def today(cls):
        return instant.date()

class FixtureDateTime(datetime.datetime):
    @classmethod
    def now(cls, tz=None):
        return instant.astimezone(tz) if tz is not None else instant.replace(tzinfo=None)

datetime.date = FixtureDate
datetime.datetime = FixtureDateTime
time.time = instant.timestamp
runpy.run_path(sys.argv[0], run_name="__main__")
"""


class MaintenanceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.root = self.home / "ai"
        self.data = self.home / "ai-data"
        self.scripts = self.root / "general/scripts"
        self.scripts.mkdir(parents=True)
        for layer in ("general", "current", "personal"):
            (self.root / layer / "knowledge/log").mkdir(parents=True)
        for name in ("codex_maintenance.py", "codex_delegation.py", "session_pilot.py", "agent_metrics.py", "agent_learning.py", "agent_review.py",
                     "kb_lint.py", "build_index.py", "kb_paths.py", "kb_find.py"):
            shutil.copyfile(SCRIPTS / name, self.scripts / name)
        self.entry = self.scripts / "codex_maintenance.py"
        self.note = self.root / "personal/knowledge/log/2026-01-01-lab-test.md"
        self.note.write_text("---\nsystem: lab\nstatus: verified\nchecked: 2026-01-01\n---\n# Fixture\n")
        self.env = {"HOME": str(self.home), "PATH": os.environ["PATH"], "CODEX_THREAD_ID": SESSION}
        bin_path = self.home / "bin"
        bin_path.mkdir()
        codex = bin_path / "codex"
        codex.write_text(f"#!{sys.executable}\n" + """
import json, sys, time
from pathlib import Path

assert sys.argv[1:] == ["app-server", "--listen", "stdio://", "--disable", "hooks", "--disable", "plugins"]
for line in sys.stdin:
    request = json.loads(line)
    if request["method"] == "initialize":
        print(json.dumps({"id": request["id"], "result": {}}), flush=True)
    elif request["method"] == "initialized":
        continue
    elif request["method"] == "account/rateLimits/read":
        with (Path.home() / "rate-calls").open("a") as log:
            log.write("read\\n")
        while (Path.home() / "rate-hold").exists():
            time.sleep(0.01)
        meter = Path.home() / "weekly-used"
        result = {}
        if meter.exists():
            result = {"rateLimits": {"limitId": "codex", "primary": {
                "usedPercent": float(meter.read_text()), "windowDurationMins": 10080,
                "resetsAt": int(time.time()) + 600000,
            }}}
        print(json.dumps({"id": request["id"], "result": result}), flush=True)
    else:
        raise AssertionError("Unexpected RPC")
""")
        codex.chmod(0o700)
        self.env["PATH"] = str(bin_path) + os.pathsep + self.env["PATH"]
        self.addCleanup(self.drain_delegation)
        if "TZ" in os.environ:
            self.env["TZ"] = os.environ["TZ"]
        self.fixture_time = None
        self.day = datetime.date.today().isoformat()
        self.calls = self.home / "calls"
        self.state = self.data / "codex-maintenance" / (hashlib.sha256(SESSION.encode()).hexdigest() + ".json")
        self.agent_lint = self.scripts / "agent_lint.py"
        self.agent_lint.write_text(
            'import os,sys\nfrom pathlib import Path\n'
            'assert os.environ["AI_ROOT"] == str(Path.home()/"ai")\n'
            'assert "GIT_INDEX_FILE" not in os.environ\n'
            'with (Path.home()/"calls").open("a") as f: f.write("forced\\n" if "--force" in sys.argv else "lint\\n")\n')
        (self.scripts / "ai_git_sync.sh").write_text(
            'echo git >> "$HOME/calls"\n'
            'if [ -e "$HOME/fail" ]; then echo fixture-secret >&2; exit 1; fi\n'
            'if [ -n "${CODEX_TEST_SYNC_DAY:-}" ]; then printf "%s\\n" "$CODEX_TEST_SYNC_DAY"; '
            'else date +%F; fi > .last-sync\n')
        self.git = self.scripts / "ai_git_sync.sh"
        (self.data / "agent-metrics").mkdir(parents=True)
        self.metrics = self.data / "agent-metrics"
        (self.metrics / "state.json").write_text(json.dumps({"reviewed_on": self.day}))
        self.practice = self.data / "practice-discovery"
        self.practice.mkdir()
        for name in ("agnix_update.py", "practice_monitor.py"):
            (self.scripts / name).write_text('raise RuntimeError("no inline network")\n')

    def python_fixture(self, script, *, isolated=False):
        command = [sys.executable, "-IB" if isolated else "-B"]
        env = self.env.copy()
        if self.fixture_time is not None:
            command.extend(["-c", FIXTURE_CLOCK, self.fixture_time.isoformat()])
            env["CODEX_TEST_SYNC_DAY"] = self.fixture_time.date().isoformat()
        return command + [str(script)], env

    def fire(self, name, **more):
        event = dict(session_id=SESSION, hook_event_name=name, turn_id=TURN, cwd=str(self.root),
                     prompt="private prompt sentinel")
        event.update(more)
        command, env = self.python_fixture(self.entry, isolated=True)
        r = subprocess.run(command, input=json.dumps(event),
                           env={**env, "AI_ROOT": "/wrong", "GIT_INDEX_FILE": "/wrong"},
                           text=True, capture_output=True, check=True, timeout=10)
        self.assertNotIn("private prompt", r.stdout)
        self.assertEqual(r.stderr, "")
        return json.loads(r.stdout)

    def drain_delegation(self):
        (self.home / "rate-hold").unlink(missing_ok=True)
        path = self.data / "codex-maintenance/delegation/lock"
        if path.exists():
            with path.open("a") as lock:
                deadline = time.monotonic() + 5
                while True:
                    try:
                        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                        return
                    except BlockingIOError:
                        if time.monotonic() >= deadline:
                            self.fail("background delegation worker did not exit")
                        time.sleep(0.01)

    def cli(self, name, *args):
        command, env = self.python_fixture(self.scripts / name)
        return subprocess.run(command + list(args), env=env, cwd=self.home,
                              text=True, capture_output=True, timeout=10)

    def submit(self):
        out = self.fire("UserPromptSubmit")
        self.assertIn("KB_SYNC_HANDLED", out["hookSpecificOutput"]["additionalContext"])
        self.assertNotIn("private prompt", self.state.read_text())
        return out

    def patch(self, name):
        return self.fire("PostToolUse", tool_name="apply_patch",
                         tool_input={"command": "*** Update File: " + name})

    def test_pilot_hook(self):
        self.fixture_time = datetime.datetime(2026, 12, 28, 12, tzinfo=datetime.timezone.utc)
        self.assertIn("session pilot week 1", self.submit()["hookSpecificOutput"]["additionalContext"])
        self.assertNotIn("session pilot", self.submit()["hookSpecificOutput"]["additionalContext"])

    def test_startup_has_no_git_and_prompt_is_idempotent(self):
        self.assertEqual(self.fire("SessionStart", source="startup"), {})
        self.assertEqual(self.calls.read_text(), "lint\n")
        self.submit()
        self.submit()
        self.assertEqual(self.calls.read_text().count("git"), 1)
        self.assertEqual(self.fire("Stop"), {})
        self.assertEqual(self.fire("UserPromptSubmit", agent_id="sub"), {})
        self.assertEqual(self.calls.read_text().count("git"), 1)

    def test_delegation_mode_cache_and_transitions(self):
        used = self.home / "weekly-used"
        used.write_text("2")
        hold = self.home / "rate-hold"
        hold.touch()
        first = self.submit()
        self.assertIn("for this prompt: soft.", first["hookSpecificOutput"]["additionalContext"])
        self.assertNotIn("systemMessage", first)
        # The hook process has exited. The detached worker must still be able
        # to complete its account RPC and publish the cached result.
        self.drain_delegation()
        cached = self.fire("UserPromptSubmit", turn_id="next")
        self.assertIn("for this prompt: solo.", cached["hookSpecificOutput"]["additionalContext"])
        self.assertEqual(cached.get("systemMessage"), "Codex delegation changed from soft to solo.")
        calls = self.home / "rate-calls"
        self.assertEqual(calls.read_text().splitlines(), ["read"])

        saved = self.data / "codex-maintenance/delegation/state.json"
        expired = json.loads(saved.read_text())
        expired["attempt"] -= 61
        saved.write_text(json.dumps(expired))
        used.write_text("70")
        hold.touch()
        pending = self.fire("UserPromptSubmit", turn_id="pending")
        self.assertIn("for this prompt: solo.", pending["hookSpecificOutput"]["additionalContext"])
        self.assertNotIn("systemMessage", pending)
        concurrent = self.fire("UserPromptSubmit", turn_id="concurrent")
        self.assertIn("for this prompt: solo.", concurrent["hookSpecificOutput"]["additionalContext"])
        self.drain_delegation()
        changed = self.fire("UserPromptSubmit", turn_id="changed")
        self.assertIn("for this prompt: strict.", changed["hookSpecificOutput"]["additionalContext"])
        self.assertEqual(changed.get("systemMessage"), "Codex delegation changed from solo to strict.")
        replay = self.fire("UserPromptSubmit", turn_id="changed")
        self.assertIn("KB_SYNC_HANDLED", replay["hookSpecificOutput"]["additionalContext"])
        self.assertIn("for this prompt: strict.", replay["hookSpecificOutput"]["additionalContext"])
        self.assertNotIn("systemMessage", replay)
        self.assertEqual(calls.read_text().splitlines(), ["read", "read"])
        self.assertEqual(self.calls.read_text().count("git"), 5)
        self.assertEqual(self.fire("UserPromptSubmit", turn_id="sub", agent_type="sol_executor"), {})

    def test_unavailable_meter_shares_existing_sync_context(self):
        out = self.submit()["hookSpecificOutput"]["additionalContext"]
        self.assertIn("KB_SYNC_HANDLED", out)
        self.assertIn("for this prompt: soft.", out)

    def test_failure_is_sanitized_and_retried_on_next_prompt(self):
        (self.home / "fail").touch()
        out = json.dumps(self.submit())
        self.assertIn("ai-sync failed", out)
        self.assertNotIn("fixture-secret", out)
        (self.home / "fail").unlink()
        self.assertNotIn("ai-sync failed", json.dumps(self.fire("UserPromptSubmit", turn_id="next")))
        self.assertEqual(self.calls.read_text().count("git"), 2)

    def test_architecture_review_offers_reach_prompt(self):
        notice = ("ai-sync: offer monthly agent architecture review 2027-01 and quarterly agent architecture "
                  "review 2027-Q1; TODO.md updated. Wait for user agreement.")
        with self.git.open("a", encoding="utf-8") as script:
            script.write(f"printf '%s\\n' '{notice}'\n")
        out = json.dumps(self.submit())
        self.assertIn(notice, out)
        self.assertNotIn(notice, json.dumps(self.submit()))

    def test_monthly_only_offer_reaches_prompt(self):
        notice = ("ai-sync: offer monthly agent architecture review 2027-02; "
                  "TODO.md updated. Wait for user agreement.")
        with self.git.open("a", encoding="utf-8") as script:
            script.write(f"printf '%s\\n' '{notice}'\n")
        self.assertIn(notice, json.dumps(self.submit()))

    def test_quarterly_only_offer_reaches_prompt(self):
        notice = ("ai-sync: offer quarterly agent architecture review 2027-Q1; "
                  "TODO.md updated. Wait for user agreement.")
        with self.git.open("a", encoding="utf-8") as script:
            script.write(f"printf '%s\\n' '{notice}'\n")
        self.assertIn(notice, json.dumps(self.submit()))

    def test_due_reviews_are_ordered_and_never_acknowledged(self):
        periods = {k: {"due": self.day} for k in ("monthly", "weekly")}
        status = self.practice / "state.json"
        status.write_text(json.dumps({"monitor": {"periods": periods}}))
        (self.metrics / "pending.json").write_text("{}")
        prior = status.read_bytes()
        reply = json.dumps(self.submit())
        self.assertIn("daily metrics, weekly practice review, monthly practice review", reply)
        stop = self.fire("Stop")
        self.assertIn("weekly practice", stop["systemMessage"])
        self.assertNotIn("decision", stop)
        self.assertEqual(status.read_bytes(), prior)

    def test_notice_pilot_only_counts_repeats_and_preserves_delivery(self):
        shutil.copyfile(SCRIPTS / "notice_watch.py", self.scripts / "notice_watch.py")
        # Isolate weekly delivery from the independent daily metrics child.
        (self.scripts / "agent_metrics.py").write_text("raise SystemExit(0)\n")
        self.fixture_time = datetime.datetime(2026, 12, 15, 23, 59, 59).astimezone()
        status = self.practice / "state.json"
        status.write_text(json.dumps({"monitor": {"periods": {"weekly": {"due": "2026-12-15"}}}}))
        original = status.read_bytes()
        baseline = self.submit()
        end = self.fire("Stop")
        self.assertIn("weekly practice", end["systemMessage"])
        self.assertEqual(self.cli("notice_watch.py", "enable").returncode, 0)
        for turn in ("followup-1", "followup-2"):
            self.assertEqual(self.fire("UserPromptSubmit", turn_id=turn), baseline)
            self.assertEqual(self.fire("Stop", turn_id=turn), end)
        totals = json.loads(self.cli("notice_watch.py", "status").stdout)
        self.assertEqual((totals["observed"], totals["candidates"]), (4, 2))
        self.fixture_time += datetime.timedelta(seconds=1)
        turn = "after-midnight"
        self.assertEqual(self.fire("UserPromptSubmit", turn_id=turn), baseline)
        self.assertEqual(self.fire("Stop", turn_id=turn), end)
        totals = json.loads(self.cli("notice_watch.py", "status").stdout)
        self.assertEqual((totals["observed"], totals["candidates"]), (6, 2))
        watch = self.metrics / "notice-watch.json"
        days = json.loads(watch.read_text())["days"]
        self.assertEqual(list(days), ["2026-12-15", "2026-12-16"])
        self.assertEqual(days["2026-12-16"], {"submit": {"first": 1}, "stop": {"first": 1}})
        self.assertEqual(status.read_bytes(), original)
        self.note.write_text(self.note.read_text() + "\nupdated\n")
        self.fire("PostToolUse", tool_name="apply_patch", turn_id=turn,
                  tool_input={"command": "*** Update File: " + str(self.note)})
        result = self.fire("Stop", turn_id=turn)
        self.assertEqual(result["decision"], "block")
        self.assertEqual(json.loads(self.cli("notice_watch.py", "status").stdout), totals)
        watch.write_text("corrupt")
        self.assertEqual(self.fire("UserPromptSubmit", turn_id="followup-3"), baseline)
        self.assertEqual(self.fire("Stop", turn_id="followup-3"), end)

    def test_fact_observation_matches_in_prompt_and_fallback(self):
        for name in ("fact_watch.py", "ai-sync.sh"):
            shutil.copyfile(SCRIPTS / name, self.scripts / name)
        for name in ("agnix_update.py", "practice_monitor.py"):
            (self.scripts / name).write_text("raise SystemExit(0)\n")
        (self.scripts / "token_usage.py").write_text("print('fixture')\n")
        (self.metrics / "state.json").write_text("{}")
        entry = self.root / "AGENTS.md"
        entry.write_text("abc")
        self.note.write_text(self.note.read_text() + "\n## Observation\n3 bytes.\n")
        source = str(self.note.relative_to(self.root)) + "#observation"
        for args in (("register", "entrypoint-bytes", "--source", source, "--expected", "3"),
                     ("enable",)):
            result = self.cli("fact_watch.py", *args)
            self.assertEqual(result.returncode, 0, result.stderr)
        entry.write_text("abcd")
        (self.root / "general/knowledge/README.md").write_text("## Instructions\n")
        note_before = self.note.read_bytes()
        self.submit()
        receipt = self.metrics / "pending.json"
        snapshot = Path(json.loads(receipt.read_text())["snapshot"])
        report = json.loads(snapshot.read_text())
        expected = report["fact_observations"]
        self.assertEqual(report["instruction_review"]["instruction_bytes"], 4)
        self.assertEqual(expected["checks"][0]["signal"], "disputed")
        receipt.unlink()
        snapshot.unlink()
        result = subprocess.run(["bash", str(self.scripts / "ai-sync.sh")], env=self.env,
                                text=True, capture_output=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(snapshot.read_text())["fact_observations"], expected)
        self.assertEqual(json.loads(snapshot.read_text())["instruction_review"], report["instruction_review"])
        self.assertEqual(self.note.read_bytes(), note_before)

    def test_bad_practice_state_cannot_erase_completed_sync(self):
        (self.practice / "state.json").write_text("invalid")
        self.assertIn("practice status unreadable", json.dumps(self.submit()))
        self.assertEqual(self.calls.read_text().count("git"), 1)

    def test_dated_reminder_keeps_its_date(self):
        self.git.write_text('date +%F > .last-sync\necho "ai-sync: reminder: 2026-01-02 Fixture"\n')
        self.assertIn("2026-01-02 Fixture", json.dumps(self.submit()))

    def test_only_instruction_patch_forces_lint(self):
        self.submit()
        self.assertEqual(self.patch("personal/knowledge/note.md"), {})
        self.assertNotIn("forced", self.calls.read_text())
        self.assertIn("--force completed", json.dumps(self.patch("AGENTS.md")))
        self.assertIn("--force completed", json.dumps(self.patch("general/skills/a/references/check.md")))
        self.assertEqual(self.calls.read_text().count("forced"), 2)
        self.assertEqual(self.fire("PostToolUse", tool_name="Bash"), {})

    def test_missing_finish_retries_at_most_once(self):
        self.submit()
        self.note.write_text(self.note.read_text() + "Evidence.\n")
        self.patch(str(self.note))
        self.assertEqual(self.fire("Stop")["decision"], "block")
        self.assertNotIn("decision", self.fire("Stop"))
        self.assertNotIn("decision", self.fire("Stop", stop_hook_active=True))
        self.assertNotIn("decision", self.fire("Stop", turn_id="unrelated"))
        self.assertFalse((self.root / ".sync-notes").exists())

    def test_unattributed_change_only_warns(self):
        self.submit()
        self.note.write_text("# Another session\n")
        result = self.fire("Stop")
        self.assertIn("KB files changed", result["systemMessage"])
        self.assertNotIn("decision", result)

    def test_verified_finish_only_covers_matching_files(self):
        self.submit()
        self.note.write_text(self.note.read_text() + "Evidence.\n")
        self.patch(str(self.note))
        r = self.cli("kb_lint.py", "--finish", "fixture: result")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.fire("Stop"), {})
        self.note.write_text("# Incomplete\n")
        self.patch(str(self.note))
        self.assertNotEqual(self.cli("kb_lint.py", "--finish", "fixture: broken").returncode, 0)
        self.assertEqual(self.fire("Stop")["decision"], "block")

    def test_checkpoint_roundtrip_without_transcript(self):
        self.submit()
        def record(state):
            r = self.cli("agent_metrics.py", "record", "--task-id", "fixture", "--state", state,
                         "--source", str(self.note), "--evidence", "private evidence sentinel")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        record("open")
        self.assertEqual(self.fire("PreCompact", trigger="auto"), {})
        self.assertIn("open_tasks", self.state.read_text())
        self.assertNotIn("private evidence", self.state.read_text())
        for source in ("compact", "resume"):
            self.assertIn(self.note.name, json.dumps(self.fire("SessionStart", source=source)))
        self.assertNotIn(self.note.name, json.dumps(self.fire("SessionStart", source="resume", session_id="other")))
        self.state.unlink()
        self.submit()
        record("open")
        self.assertIn(self.note.name, json.dumps(self.fire("SessionStart", source="resume")))
        record("closed")
        self.assertNotIn(self.note.name, json.dumps(self.fire("SessionStart", source="compact")))


if __name__ == "__main__":
    unittest.main()

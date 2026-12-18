"""Scheduling tests use local dates, fixture sources and a disposable sync root."""
import contextlib
import datetime as dt
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import practice_monitor as m

START = dt.date(2026, 12, 15)
MONDAY = dt.date(2026, 12, 21)
MONTH = dt.date(2027, 1, 15)
CAT = {"a": ("paper", "xml", "https://example.org/a"),
       "b": ("repo", "xml", "https://example.org/b")}


def result(rows, failed=False):
    return rows, dict(status="failed" if failed else "ok", requests=1, bytes=123,
                      errors=["HTTP 503"] if failed else [])


class MonitorTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "kb"
        self.log = self.root / "personal/knowledge/log"
        self.log.mkdir(parents=True)
        self.backlog = self.root / "TODO.md"
        self.backlog.write_text("# Tasks\n\n## Knowledge base\n- [x] Existing task\n\n## Other\n")
        self.directory = self.root.parent / "kb-discovery"
        self.state = self.directory / "state.json"
        self.calls = []
        self.down = set()

        def fetch(name, spec, limit):
            self.calls.append(name)
            if name in self.down:
                return result([], True)
            return result([m.discovery.entry(spec[2], "Fixture " + name)])

        for p in (patch.object(m.discovery, "sources", return_value=CAT),
                  patch.object(m.discovery, "collect", side_effect=fetch)):
            p.start()
            self.addCleanup(p.stop)

    def cli(self, day, *args, clock_time=dt.time(12)):
        instant = dt.datetime.combine(day, clock_time).astimezone()

        class FixtureDateTime(dt.datetime):
            @classmethod
            def now(cls, tz=None):
                return instant.astimezone(tz) if tz is not None else instant.replace(tzinfo=None)

        with patch.object(dt, "datetime", FixtureDateTime), contextlib.redirect_stdout(io.StringIO()) as out:
            m.main(["--root", str(self.root), *args])
            return out.getvalue()

    def prepare(self, day, *, clock_time=dt.time(12)):
        return self.cli(day, "prepare", clock_time=clock_time)

    def read(self):
        return json.loads(self.state.read_text())

    def note(self, period, day, ids=()):
        p = self.log / (str(day) + "-" + period + ".md")
        titles = ["Findings", "Actions", "Limits"]
        if period == "monthly":
            titles += ["Sources", "Effectiveness"]
        if period == "weekly" and len(ids) < m.WEEKLY_LIMIT:
            titles.append("Study shortfall")
        p.write_text("# Fixture\npractice-review %s %s\n%s\n" % (period, day, " ".join(ids))
                     + "".join("\n## " + h + "\n" + "Fixture report with local evidence. " * 4 + "\n"
                               for h in titles) + "\n## Recommendations\n"
                     + "".join(f"- proposed `{key}` Fixture idea and rationale\n" for key in ids))
        return ["complete", period, "--source", str(p), "--due", str(day)]

    def early_note(self, day, serial, ids=()):
        report_id = f"{day}-{serial}"
        args = self.note("weekly", report_id, ids)
        return args[:-2] + ["--early", "--report-id", report_id]

    def test_skip_same_day_then_rollover(self):
        self.assertEqual(self.prepare(START, clock_time=dt.time(23, 59, 58)), "")
        initial = self.state.read_bytes()
        self.assertEqual(self.prepare(START, clock_time=dt.time(23, 59, 59)), "")
        self.assertEqual(initial, self.state.read_bytes())
        self.assertCountEqual(self.calls, ["a", "b"])
        next_day = START + dt.timedelta(days=1)
        self.prepare(next_day, clock_time=dt.time.min)
        self.assertEqual(len(self.calls), 4)
        state = self.read()
        self.assertEqual(m.metrics.local_day(state["last"]["at"]), next_day)
        self.assertEqual(list(state["monitor"]["days"]), [str(START), str(next_day)])
        self.assertEqual(len(state["records"]), 2)
        self.assertEqual(state["monitor"]["periods"]["monthly"]["due"], str(MONTH))

    def test_adopt_full_same_day_scan_not_partial(self):
        self.prepare(START)
        state = self.read()
        del state["monitor"]
        state["last"]["at"] = dt.datetime.combine(START, dt.time(12)).astimezone().isoformat()
        m.discovery.save(self.state, state)
        self.prepare(START)
        self.assertEqual(len(self.calls), 2)
        del state["last"]["sources"]["a"]
        m.discovery.save(self.state, state)
        self.prepare(START)
        self.assertEqual(len(self.calls), 4)

    def test_harness_snapshot_daily_refresh_and_brief(self):
        name = m.discovery.HARNESSES
        catalog = {name: ("repo", "harnesses", "https://example.org/harnesses")}
        rows = [dict(url="https://github.com/org/example", name="Example", category="tools",
                     description="Test", tags=[])]
        with patch.object(m.discovery, "sources", return_value=catalog), \
                patch.object(m.discovery, "collect", side_effect=lambda *a: result(rows)) as collect:
            self.prepare(START)
            self.prepare(START)
            self.assertEqual(collect.call_count, 1)
            self.assertEqual(len(self.read()["records"]), 1)
            rows.append(dict(rows[0], url="https://github.com/org/next", category="radar"))
            self.prepare(START + dt.timedelta(days=1))
            self.assertEqual(collect.call_count, 2)
            self.assertEqual(len(self.read()["records"]), 2)
            for period in ("weekly", "monthly"):
                brief = json.loads(self.cli(MONDAY, "brief", period))
                self.assertEqual(brief["harnesses"]["radar"], 1)
                self.assertEqual(brief["harnesses"]["main"], 1)

    def test_only_one_retry_failed_sources(self):
        self.down.add("b")
        first = self.prepare(START)
        self.assertIn("incomplete sources: b (HTTP 503) — retry on the next task", first)
        status = json.loads(self.cli(START, "status"))["today"]
        self.assertTrue(status["retry_pending"])
        self.assertEqual(status["failure_categories"], {"b": ["HTTP 503"]})
        exhausted = self.prepare(START)
        self.assertIn("incomplete sources: b (HTTP 503) — daily retry exhausted", exhausted)
        self.assertEqual(self.prepare(START), exhausted)
        self.assertFalse(json.loads(self.cli(START, "status"))["today"]["retry_pending"])
        self.assertCountEqual(self.calls, ["a", "b", "b"])
        self.assertEqual(len(self.read()["records"]), 1)
        self.down.clear()
        self.assertEqual(self.prepare(START + dt.timedelta(days=1)), "")
        self.assertEqual(len(self.read()["records"]), 2)

    def test_retry_success_no_repeat(self):
        self.down.add("a")
        self.prepare(START)
        self.down.clear()
        self.assertEqual(self.prepare(START), "")
        self.assertEqual(self.prepare(START), "")
        run = self.read()["monitor"]["days"][str(START)]
        self.assertEqual((run["requests"], run["new"], run["failed"]), (3, 2, []))
        self.assertEqual(run["recovered"], ["a"])
        status = json.loads(self.cli(START, "status"))["today"]
        self.assertEqual(status["recovered"], ["a"])
        self.assertNotIn("failure_categories", status)
        self.assertNotIn("retry_pending", status)

    def test_notice_uses_only_known_categories_and_accepts_older_receipts(self):
        unknown = "HTTP 503 private data"
        failed = result([], True)[1]
        failed["errors"] = [unknown, "TimeoutError", "HTTP 429"]
        with patch.object(m.discovery, "collect", return_value=([], failed)):
            self.assertIn("a (HTTP 429, TimeoutError)", self.prepare(START))
            self.assertIn("daily retry exhausted", self.prepare(START))
        status = json.loads(self.cli(START, "status"))["today"]
        self.assertEqual(status["failure_categories"], {
            "a": ["HTTP 429", "TimeoutError"], "b": ["HTTP 429", "TimeoutError"]})
        self.assertNotIn(unknown, self.cli(START, "status"))
        state = self.read()
        del state["monitor"]["days"][str(START)]["failure_categories"]
        m.discovery.save(self.state, state)
        old_receipt = self.state.read_bytes()
        self.assertIn("incomplete sources: a, b — daily retry exhausted", self.prepare(START))
        self.assertEqual(self.state.read_bytes(), old_receipt)

    def test_missed_monday_and_saved_ack(self):
        self.prepare(START)
        later = MONDAY + dt.timedelta(days=2)
        self.assertIn("weekly review pending: 2026-12-21", self.prepare(later))
        self.assertIn("weekly review pending", self.prepare(later))
        selected, retained = [row["id"] for row in self.read()["records"].values()]
        args = self.note("weekly", MONDAY, [selected]) + ["--need", selected, "--keep", retained]
        self.cli(later, *args)
        self.assertEqual(self.prepare(later), "")
        self.assertEqual(sum(r["review"] == "reviewed" for r in self.read()["records"].values()), 1)
        self.assertIn("weekly review pending: 2026-12-28", self.prepare(MONDAY + dt.timedelta(days=7)))
        with self.assertRaisesRegex(ValueError, "stale"):
            self.cli(MONDAY + dt.timedelta(days=7), *args)

    def test_no_fake_backfill_and_monthly_independent(self):
        self.prepare(START)
        reminders = self.prepare(MONTH)
        self.assertIn("weekly review pending", reminders)
        self.assertIn("monthly review pending", reminders)
        self.assertEqual(len(self.calls), 4)
        ids = [row["id"] for row in self.read()["records"].values()]
        self.cli(MONTH, *self.note("weekly", MONDAY), "--keep", *ids)
        self.assertNotIn("weekly review pending", self.prepare(MONTH))
        self.assertIn("monthly review pending", self.prepare(MONTH))
        info = json.loads(self.cli(MONTH, "brief", "monthly"))
        self.assertEqual(len(info["reviews"]), 1)
        self.assertEqual(info["runs"], 2)
        self.assertEqual(info["current_inventory_by_source"]["a"], {"pending": 1})
        self.cli(MONTH, *self.note("monthly", MONTH))
        self.assertEqual(self.prepare(MONTH), "")
        self.assertEqual(self.read()["monitor"]["periods"]["monthly"]["due"], "2027-02-15")

    def test_weekly_screening_requires_exact_coverage_then_carries_promising_items(self):
        self.prepare(START)
        self.prepare(MONDAY)
        keep, skip = [r["id"] for r in self.read()["records"].values()]
        args = self.note("weekly", MONDAY)
        p = Path(args[3])
        p.write_text(p.read_text().replace("## Findings", "## Findings\nRetain " + keep))
        initial = self.state.read_bytes()
        for extra in ([], ["--skip", skip], ["--keep", keep, "--skip", keep],
                      ["--skip", skip, "stale"], ["--keep", keep, skip, "--need", keep]):
            with self.assertRaises(ValueError):
                self.cli(MONDAY, *args, *extra)
            self.assertEqual(self.state.read_bytes(), initial)
        self.cli(MONDAY, *args, "--keep", keep, "--skip", skip)
        stats = self.read()["monitor"]["history"][-1]["screening"]
        self.assertEqual(stats, dict(total=2, kept=1, skipped=1, selected_new=0))
        later = MONDAY + dt.timedelta(days=7)
        self.prepare(later)
        brief = json.loads(self.cli(later, "brief", "weekly"))
        self.assertEqual(brief["screening"], dict(unscreened=0, kept=1, unscreened_by_kind={}))
        with contextlib.redirect_stdout(io.StringIO()) as out:
            m.discovery.main(["--directory", str(self.directory), "queue", "--unscreened"])
            self.assertFalse(out.getvalue())
            m.discovery.main(["--directory", str(self.directory), "queue", "--kept"])
            self.assertEqual(json.loads(out.getvalue())["id"], keep)
        self.cli(later, *self.note("weekly", later, [keep]), "--explore", keep)
        self.assertCountEqual([r["review"] for r in self.read()["records"].values()], ["reviewed", "skip"])

    def test_changed_evidence_reopens_both_excluded_and_retained_versions(self):
        self.prepare(START)
        self.prepare(MONDAY)
        keep, skip = [r["id"] for r in self.read()["records"].values()]
        self.cli(MONDAY, *self.note("weekly", MONDAY), "--keep", keep, "--skip", skip)
        state = self.read()
        results = {k: result([m.discovery.entry(s[2], "Updated")]) for k, s in CAT.items()}
        changes = m.discovery.merge(state["records"], results, CAT, "later")
        self.assertEqual(changes["updated"], 2)
        self.assertTrue(all(m.discovery.unscreened(r) for r in state["records"].values()))

    def test_two_full_weeks_without_a_reply_keep_both_reports_and_all_ten_studies(self):
        self.prepare(START)
        state = self.read()
        extra = [m.discovery.entry(f"https://example.org/{i}", f"Item {i}") for i in range(8)]
        m.discovery.merge(state["records"], {"a": result(extra)}, CAT, "extra")
        m.discovery.save(self.state, state)
        ids = [row["id"] for row in state["records"].values()]
        for week in range(2):
            day = MONDAY + dt.timedelta(days=week * 7)
            self.prepare(day)
            chosen = ids[week * 5:week * 5 + 5]
            args = self.note("weekly", day, chosen)
            note = Path(args[3])
            note.write_text(note.read_text().replace("- proposed", "- deferred", 1)
                            .replace("- proposed", "- rejected", 1))
            for slot, key in zip(("need", "need", "explore", "explore", "surprise"), chosen):
                args.extend(["--" + slot, key])
            if not week:
                args.extend(["--keep", *ids[5:]])
            self.cli(day, *args)
            if not week:
                first = self.backlog.read_text()
        entries = list(m.todo.entries(self.backlog.read_text()))
        self.assertEqual(len(entries), 2)
        self.assertIn(first.split("## Knowledge base\n")[1], self.backlog.read_text())
        self.assertTrue(all(path == ("Knowledge base",) for path, _ in entries))
        cache = m.todo.load_display(self.root.parent / "kb-todo/display-ru.json")
        display = m.todo.render(entries, cache)
        self.assertIn("21.12.2026", display)
        self.assertIn("28.12.2026", display)
        state = self.read()
        self.assertEqual(state["monitor"]["periods"]["weekly"]["due"], "2027-01-04")
        self.assertTrue(all(r["review"] == "reviewed" for r in state["records"].values()))
        self.assertEqual([len(h["outcomes"]) for h in state["monitor"]["history"]], [5, 5])
        # Older receipts can expire while the report tasks stay open.
        state["monitor"]["history"].clear()
        m.discovery.save(self.state, state)
        info = json.loads(self.cli(MONTH, "brief", "monthly"))
        self.assertCountEqual([r["id"] for r in info["deferred_studies"]], [ids[0], ids[5]])
        self.backlog.write_text(self.backlog.read_text().replace("- [ ]", "- [x]", 1))
        self.assertEqual([r["id"] for r in m.deferred_studies(self.root)], [ids[0]])

    def test_weekly_report_action_deadline_preserves_monthly_deferrals_and_retry(self):
        source = "personal/knowledge/log/report.md"
        outcomes = {"0123456789ab": ("deferred", "Assess the evidence at the monthly review.")}
        m.report_task(self.root, str(MONDAY), source, outcomes)
        expected = m.deferred_studies(self.root)
        self.assertEqual([x["id"] for x in expected], ["0123456789ab"])
        dated = self.backlog.read_text().replace("- [ ] " + m.REPORT, f"- [ ] due {MONTH}: " + m.REPORT)
        self.backlog.write_text(dated)

        title = m.report_task(self.root, str(MONDAY), source, outcomes)
        self.assertEqual(self.backlog.read_text(), dated)
        self.assertEqual(m.deferred_studies(self.root), expected)
        cache = m.todo.load_display(self.root.parent / "kb-todo/display-ru.json")
        rendered = m.todo.render(list(m.todo.entries(dated)), cache)
        self.assertIn(f"- {MONTH} — {title}\n", rendered)
        self.assertNotIn("21.12.2026", title)
        self.backlog.write_text(dated.replace("- [ ] due", "- [x] due"))
        self.assertEqual(m.deferred_studies(self.root), [])

    def test_weekly_report_retry_rejects_conflicting_dated_entries(self):
        source = "personal/knowledge/log/report.md"
        outcomes = {"0123456789ab": ("deferred", "Original reason.")}
        m.report_task(self.root, str(MONDAY), source, outcomes)
        dated = self.backlog.read_text().replace("- [ ] " + m.REPORT, f"- [ ] due {MONTH}: " + m.REPORT)
        item = next(item for _, item in m.todo.entries(dated))
        cases = [
            (dated.replace("report.md", "other.md"), "weekly report already linked"),
            (dated.replace(f"({MONDAY})", f"({START})"), "weekly report already linked"),
            (dated.replace("- [ ] due", "- [x] due"), "weekly report already linked"),
            (dated.replace(item, item + "\n" + item), "weekly report already linked"),
            (dated.replace("Original reason.", "Edited reason."), "weekly report TODO differs"),
        ]
        cache_path = self.root.parent / "kb-todo/display-ru.json"
        cache = cache_path.read_bytes()
        for content, error in cases:
            with self.subTest(content=content):
                self.backlog.write_text(content)
                with self.assertRaisesRegex(ValueError, error):
                    m.report_task(self.root, str(MONDAY), source, outcomes)
                self.assertEqual(self.backlog.read_text(), content)
                self.assertEqual(cache_path.read_bytes(), cache)

    def decision_fixture(self):
        self.prepare(START)
        self.prepare(MONDAY)
        a, b = [v['id'] for v in self.read()['records'].values()]
        args = self.note("weekly", MONDAY, [a, b])
        report = Path(args[3])
        report.write_text(report.read_text().replace("- proposed", "- deferred", 1))
        self.cli(MONDAY, *args, "--need", a, "--explore", b)
        note = self.log / "result.md"
        note.write_text("# Decision\n\n## Findings\n\nLocal tests passed.\n")
        return ["decisions", "--due", str(MONDAY)], a, b, "personal/knowledge/log/result.md#findings"

    def test_separate_user_decisions_and_idempotent_batch(self):
        cmd, a, b, link = self.decision_fixture()
        state, backlog = self.read(), self.backlog.read_bytes()
        initial = json.loads(self.cli(MONDAY, *cmd))
        self.assertEqual(initial["summary"]["decisions"], {"pending": 2})
        self.assertIsNone(initial["items"][a]["result"])
        self.assertEqual(self.read(), state)
        update = cmd + ["--item", a, "deferred", "not_started", str(MONDAY), link,
                        "--item", b, "merged", "partial", str(MONDAY), link]
        result = json.loads(self.cli(MONDAY, *update))
        self.assertEqual(result["summary"]["decisions"], {"deferred": 1, "merged": 1})
        self.assertEqual(result["items"][b]["decision_date"], str(MONDAY))
        self.assertEqual(result["items"][b]["result"], link)
        self.assertEqual(result["items"][b]["recommendation"], "proposed")
        with patch.object(m.discovery, "save", side_effect=AssertionError("unexpected rewrite")):
            self.assertEqual(result, json.loads(self.cli(MONTH, *update)))
        final = self.read()
        final["monitor"].pop("studies")
        state["monitor"].pop("studies")
        self.assertEqual(final, state)
        self.assertEqual(backlog, self.backlog.read_bytes())
        brief = json.loads(self.cli(MONTH, "brief", "monthly"))
        self.assertEqual(brief["study_results"]["summary"], result["summary"])
        self.assertEqual([x["id"] for x in brief["deferred_studies"]], [a])

    def test_resolved_report_moves_to_monthly_task_and_rolls_over(self):
        cmd, a, b, link = self.decision_fixture()
        original, = m.deferred_studies(self.root)
        first = ["--item", a, "deferred", "not_started", str(MONDAY), link]
        self.cli(MONDAY, *cmd, *first)
        self.assertNotIn(m.MONTHLY_TASK, self.backlog.read_text())
        self.assertIn("- [ ] " + m.REPORT, self.backlog.read_text())

        last = ["--item", b, "rejected", "not_applicable", str(MONDAY), link]
        self.cli(MONDAY, *cmd, *last)
        self.assertIn("- [x] " + m.REPORT, self.backlog.read_text())
        self.assertIn(f"- [ ] due {MONTH}: {m.MONTHLY_TASK} (1 study from 1 report)", self.backlog.read_text())
        self.assertEqual(m.deferred_studies(self.root), [original])
        before = self.backlog.read_bytes()
        self.cli(MONDAY, *cmd, *last)
        self.assertEqual(self.backlog.read_bytes(), before)

        self.prepare(MONTH)
        self.cli(MONTH, *self.note("monthly", MONTH))
        later = self.read()["monitor"]["periods"]["monthly"]["due"]
        self.assertNotEqual(later, str(MONTH))
        self.assertIn(f"- [ ] due {later}:", self.backlog.read_text())
        self.assertEqual(m.deferred_studies(self.root), [original])
        entries = list(m.todo.entries(self.backlog.read_text()))
        cache = m.todo.load_display(self.root.parent / "kb-todo/display-ru.json")
        self.assertIn(f"{later} — Пересмотреть отложенные идеи об ИИ-агентах (идей — 1, отчётов — 1)",
                      m.todo.render(entries, cache))
        self.cli(MONTH, *cmd, "--item", a, "rejected", "not_applicable", str(MONTH), link)
        self.assertNotIn(m.MONTHLY_TASK, self.backlog.read_text())
        self.assertEqual(m.deferred_studies(self.root), [])
        self.cli(MONTH, *cmd, "--item", a, "accepted", "not_started", str(MONTH), link)
        reopened = self.backlog.read_text()
        self.assertIn("- [ ] " + m.REPORT, reopened)
        self.assertNotIn(f"- deferred `{a}`", reopened)
        self.assertEqual(m.deferred_studies(self.root), [])
        self.assertIn("Разобрать еженедельный отчёт об ИИ-агентах",
                      m.todo.render(list(m.todo.entries(reopened)), m.todo.load_display(
                          self.root.parent / "kb-todo/display-ru.json")))

    def test_invalid_decision_leaves_whole_batch_unchanged(self):
        cmd, a, b, link = self.decision_fixture()
        first = ["--item", a, "accepted", "pilot", str(MONDAY), link]
        before = self.state.read_bytes()
        for invalid in [first, ["--item", "missing", "accepted", "pilot", str(MONDAY), link],
                        ["--item", b, "rejected", "implemented", str(MONDAY), link],
                        ["--item", b, "accepted", "partial", str(START), link],
                        ["--item", b, "accepted", "partial", str(MONTH), link],
                        ["--item", b, "accepted", "partial", str(MONDAY), link + "-absent"],
                        ["--item", b, "accepted", "partial", str(MONDAY), str(self.backlog)],
                        ["--original", b, "rejected"]]:
            with self.assertRaises((ValueError, OSError)):
                self.cli(MONDAY, *cmd, *first, *invalid)
            self.assertEqual(before, self.state.read_bytes())
        with patch.object(m.discovery, "save", side_effect=OSError("interrupted")), self.assertRaises(OSError):
            self.cli(MONDAY, *cmd, *first)
        self.assertEqual(before, self.state.read_bytes())

    def test_legacy_recovery_validates_report_and_all_original_ids(self):
        cmd, a, b, link = self.decision_fixture()
        state = self.read()
        del state["monitor"]["studies"]
        receipt = state["monitor"]["history"][0]
        del receipt["outcomes"]
        m.discovery.save(self.state, state)
        before = self.state.read_bytes()
        item = ["--item", b, "rejected", "not_applicable", str(MONDAY), link]
        original = ["--original", a, "deferred", "--original", b, "proposed"]
        for wrong in ([], original[:3], original + original, original[:-1] + ["invalid"]):
            with self.assertRaises(ValueError):
                self.cli(MONDAY, *cmd, *item, *wrong)
            self.assertEqual(before, self.state.read_bytes())
        note = self.root / receipt["source"]
        saved = note.read_bytes()
        note.write_bytes(saved + b"!")
        with self.assertRaisesRegex(ValueError, "digest"):
            self.cli(MONDAY, *cmd, *item, *original)
        note.write_bytes(saved)
        result = json.loads(self.cli(MONDAY, *cmd, *item, *original))
        self.assertEqual(result["items"][a]["decision"], "pending")
        self.assertEqual(self.read()["monitor"]["history"][0]["outcomes"], {a: "deferred", b: "proposed"})
        self.assertEqual(note.read_bytes(), saved)

    def test_later_implementation_survives_expiry_and_new_revision(self):
        cmd, a, b, link = self.decision_fixture()
        args = ["--item", b, "accepted", "pilot", str(MONTH), link]
        self.cli(MONTH, *cmd, *args)
        later = MONDAY + dt.timedelta(days=105)
        self.prepare(later)
        state = self.read()
        self.assertEqual(state["monitor"]["history"], [])
        results = {k: result([m.discovery.entry(s[2], "Updated")]) for k, s in CAT.items()}
        m.discovery.merge(state["records"], results, CAT, "new-version")
        self.assertNotIn(b, [r["id"] for r in state["records"].values()])
        state["monitor"]["periods"]["monthly"]["since"] = str(later)
        m.discovery.save(self.state, state)
        args[3] = "implemented"
        self.cli(later, *cmd, *args)
        info = json.loads(self.cli(later, "brief", "monthly"))["study_results"]
        self.assertEqual(info["summary"]["total"], 0)
        update, = info["earlier_updates"]
        self.assertEqual((update["id"], update["implementation"], update["decision_date"]),
                         (b, "implemented", str(MONTH)))
        self.assertTrue(all(m.discovery.unscreened(r) for r in self.read()["records"].values()))
        with self.assertRaisesRegex(ValueError, "stale"):
            self.cli(later, *cmd, "--item", b, "deferred", "not_started", str(MONDAY), link)

    def test_external_ids_are_scoped_to_week(self):
        self.prepare(START)
        for week in (MONDAY, MONDAY + dt.timedelta(days=7)):
            self.prepare(week)
            args = self.note("weekly", week, ["external-1"])
            fresh = [v["id"] for v in self.read()["records"].values() if m.discovery.unscreened(v)]
            self.cli(week, *args, *(["--keep"] + fresh if fresh else []))
        self.cli(MONTH, "decisions", "--due", str(MONDAY), "--item", "external-1", "accepted",
                 "implemented", str(MONTH), "personal/knowledge/log/2026-12-21-weekly.md")
        data = json.loads(self.cli(MONTH, "brief", "monthly"))["study_results"]
        self.assertEqual(data["summary"]["decisions"], {"accepted": 1, "pending": 1})

    def test_multiple_early_reports_on_scheduled_day_keep_pending_and_legacy_lookup(self):
        self.prepare(START)
        self.prepare(MONDAY)
        initial = self.read()["monitor"]
        initial_calls = list(self.calls)
        a, b = [v["id"] for v in self.read()["records"].values()]
        first = self.early_note(MONDAY, 1, [a, "external-1"])
        second = self.early_note(MONDAY, 2, [b, "external-1"])
        note = Path(second[3])
        note.write_text(note.read_text().replace("- proposed", "- deferred", 1))
        self.cli(MONDAY, *first, "--need", a, "--keep", b)
        self.cli(MONDAY, *second, "--explore", b)
        current = self.read()["monitor"]
        self.assertEqual(current["periods"], initial["periods"])
        self.assertEqual(current["days"], initial["days"])
        self.assertEqual(self.calls, initial_calls)
        self.assertIn("weekly", json.loads(self.cli(MONDAY, "status"))["pending"])
        first_id, second_id = first[-1], second[-1]
        self.assertEqual([r["report_id"] for r in current["history"]], [first_id, second_id])
        self.assertEqual([r["through"] for r in current["history"]], [str(MONDAY)] * 2)
        scheduled = self.note("weekly", MONDAY, ["external-1"])
        self.cli(MONDAY, *scheduled)
        legacy = json.loads(self.cli(MONDAY, "decisions", "--due", str(MONDAY)))
        self.assertEqual(legacy["due"], str(MONDAY))
        earlier = json.loads(self.cli(MONDAY, "decisions", "--report-id", first_id))
        self.assertEqual(earlier["report_id"], first_id)
        self.cli(MONDAY, "decisions", "--report-id", second_id, "--item", "external-1", "accepted",
                 "not_started", str(MONDAY), note.relative_to(self.root).as_posix())
        monthly = json.loads(self.cli(MONTH, "brief", "monthly"))
        results = monthly["study_results"]
        self.assertEqual(set(results["reports"]), {first_id, second_id, str(MONDAY)})
        self.assertEqual(results["summary"]["decisions"], {"accepted": 1, "pending": 4})
        self.assertEqual(results["reports"][first_id]["items"]["external-1"]["decision"], "pending")
        self.assertIn(f"({second_id})", monthly["deferred_studies"][0]["report"])
        self.assertEqual(len(list(m.todo.entries(self.backlog.read_text()))), 3)
        later = MONDAY + dt.timedelta(days=100)
        self.prepare(later)
        state = self.read()
        self.assertEqual(state["monitor"]["history"], [])
        state["monitor"]["periods"]["monthly"]["since"] = str(later)
        m.discovery.save(self.state, state)
        self.cli(later, "decisions", "--report-id", second_id, "--item", "external-1", "accepted",
                 "implemented", str(MONDAY), note.relative_to(self.root).as_posix())
        update, = json.loads(self.cli(later, "brief", "monthly"))["study_results"]["earlier_updates"]
        self.assertEqual(update["report_id"], second_id)
        self.assertEqual(update["decision_date"], str(MONDAY))

    def test_early_report_validation_and_retry_preserve_other_reports(self):
        self.prepare(START)
        a, b = [v["id"] for v in self.read()["records"].values()]
        first = self.early_note(START, 1, [a]) + ["--need", a, "--keep", b]
        original = self.state.read_bytes()
        original_todo = self.backlog.read_bytes()
        monthly = self.early_note(START, 2)
        monthly[1] = "monthly"
        for args in (self.early_note(START, 0), self.early_note(MONDAY, 1),
                     self.early_note(START, "01"), self.early_note(START, 2)[:-1] + [f"{START}-3"],
                     monthly):
            with self.assertRaises(ValueError):
                self.cli(START, *args)
            self.assertEqual(self.state.read_bytes(), original)
            self.assertEqual(self.backlog.read_bytes(), original_todo)

        save = m.discovery.save
        def fail_state(path, data):
            if path == self.state:
                raise OSError("interrupted")
            save(path, data)
        with patch.object(m.discovery, "save", side_effect=fail_state), self.assertRaises(OSError):
            self.cli(START, *first)
        self.assertEqual(self.state.read_bytes(), original)
        first_task = self.backlog.read_bytes()
        self.cli(START, *first)
        self.assertEqual(self.backlog.read_bytes(), first_task)
        self.assertFalse(json.loads(self.cli(START, "status"))["pending"])

        second = self.early_note(START, 2, [b]) + ["--explore", b]
        source = Path(first[3])
        original_source = source.read_text()
        source.write_text(original_source + f"\npractice-review weekly {START}-2\n")
        conflicting_source = second[:3] + [str(source)] + second[4:]
        first_state = self.state.read_bytes()
        with self.assertRaisesRegex(ValueError, "source already registered"):
            self.cli(START, *conflicting_source)
        source.write_text(original_source)
        with self.assertRaisesRegex(ValueError, "already registered"):
            self.cli(START, *first)
        self.assertEqual(self.state.read_bytes(), first_state)
        self.assertEqual(self.backlog.read_bytes(), first_task)
        self.cli(START, *second)
        self.assertEqual(len(list(m.todo.entries(self.backlog.read_text()))), 2)

    def test_weekly_redistributes_fifty_studies_and_rejects_overflow(self):
        self.prepare(START)
        state = self.read()
        extra = [m.discovery.entry(f"https://example.org/study/{i}", f"Study {i}") for i in range(49)]
        m.discovery.merge(state["records"], {"a": result(extra)}, CAT, "extra")
        m.discovery.save(self.state, state)
        self.prepare(MONDAY)
        brief = json.loads(self.cli(MONDAY, "brief", "weekly"))
        self.assertEqual(brief["study_limit"], 50)
        self.assertEqual(brief["slot_targets"], {"need": 20, "explore": 20, "surprise": 10})
        ids = [row["id"] for row in self.read()["records"].values()]
        studied, spare = ids[:50], ids[50]
        args = self.note("weekly", MONDAY, studied)
        for slot, group in (("explore", studied[:40]), ("surprise", studied[40:])):
            for key in group:
                args.extend(["--" + slot, key])
        keep = ["--keep", spare]
        before = self.state.read_bytes()
        backlog = self.backlog.read_bytes()
        with self.assertRaisesRegex(ValueError, "duplicate selection"):
            self.cli(MONDAY, *args, "--need", ids[0], *keep)
        note = Path(args[3])
        original = note.read_text().replace("- proposed", "- rejected", 3)
        note.write_text(original + f"- proposed `{spare}` Fifty-first queue study.\n")
        with self.assertRaisesRegex(ValueError, "at most 50 studies"):
            self.cli(MONDAY, *args, "--explore", spare)
        note.write_text(original + "- proposed `external-1` Fifty-first recommendation.\n")
        with self.assertRaisesRegex(ValueError, "at most 50 studies"):
            self.cli(MONDAY, *args, *keep)
        self.assertEqual(self.state.read_bytes(), before)
        self.assertEqual(self.backlog.read_bytes(), backlog)

        note.write_text(original)
        self.cli(MONDAY, *args, *keep)
        state = self.read()
        receipt = state["monitor"]["history"][-1]
        self.assertEqual({slot: len(selected) for slot, selected in receipt["selected"].items()},
                         {"need": 0, "explore": 40, "surprise": 10})
        self.assertCountEqual(receipt["outcomes"], studied)
        self.assertEqual(list(receipt["outcomes"].values()).count("rejected"), 3)
        self.assertCountEqual([row["id"] for row in state["records"].values()
                               if row["review"] == "reviewed"], studied)
        self.assertEqual(len(list(m.todo.entries(self.backlog.read_text()))), 1)

    def test_early_weekly_forty_nine_mixed_studies_require_a_shortfall_explanation(self):
        self.prepare(START)
        state = self.read()
        extra = [m.discovery.entry(f"https://example.org/study/{i}", f"Study {i}") for i in range(48)]
        m.discovery.merge(state["records"], {"a": result(extra)}, CAT, "extra")
        m.discovery.save(self.state, state)
        ids = [row["id"] for row in self.read()["records"].values()]
        selected, retained, excluded = ids[:48], ids[48], ids[49]
        args = self.early_note(START, 1, [*selected, "external-1"])
        for key in selected:
            args.extend(["--surprise", key])
        args += ["--keep", retained, "--skip", excluded]
        note = Path(args[3])
        original = note.read_text()
        before = self.state.read_bytes()
        backlog = self.backlog.read_bytes()
        cache = self.root.parent / "kb-todo/display-ru.json"
        head, separator, tail = original.partition("\n## Study shortfall\n")
        for replacement in ("", separator + "  \n"):
            with self.subTest(replacement=replacement), self.assertRaisesRegex(ValueError, "Study shortfall"):
                note.write_text(head + replacement + "\n## " + tail.split("\n## ", 1)[1])
                self.cli(START, *args)
            self.assertEqual(self.state.read_bytes(), before)
            self.assertEqual(self.backlog.read_bytes(), backlog)
            self.assertFalse(cache.exists())
        note.write_text(original)
        self.cli(START, *args)
        receipt = self.read()["monitor"]["history"][-1]
        self.assertEqual(receipt["screening"], {"total": 50, "selected_new": 48, "kept": 1, "skipped": 1})
        self.assertEqual(len(receipt["outcomes"]), 49)
        monthly = json.loads(self.cli(START, "brief", "monthly"))
        self.assertEqual(monthly["study_results"]["summary"]["total"], 49)

    def test_weekly_accepts_explained_zero_studies_after_full_screening(self):
        self.prepare(START)
        self.prepare(MONDAY)
        args = self.note("weekly", MONDAY)
        ids = [r["id"] for r in self.read()["records"].values()]
        self.cli(MONDAY, *args, "--keep", ids[0], "--skip", ids[1])
        receipt = self.read()["monitor"]["history"][-1]
        self.assertEqual(receipt["screening"], {"total": 2, "selected_new": 0, "kept": 1, "skipped": 1})
        self.assertEqual(receipt["outcomes"], {})

    def test_weekly_accepts_fifty_external_studies_and_tracks_last_deferral(self):
        self.prepare(START)
        self.prepare(MONDAY)
        ids = [f"external-{number}" for number in range(1, 51)]
        args = self.note("weekly", MONDAY, ids)
        args += ["--keep", *(r["id"] for r in self.read()["records"].values())]
        note = Path(args[3])
        valid = note.read_text().replace("- proposed `external-50`", "- deferred `external-50`")
        before = self.state.read_bytes()
        backlog = self.backlog.read_bytes()
        for invalid_id in ("external-0", "external-01", "external-51"):
            with self.subTest(invalid_id=invalid_id), self.assertRaisesRegex(ValueError, "distinct study ID"):
                note.write_text(valid.replace("`external-50`", f"`{invalid_id}`"))
                self.cli(MONDAY, *args)
        self.assertEqual(self.state.read_bytes(), before)
        self.assertEqual(self.backlog.read_bytes(), backlog)

        note.write_text(valid)
        self.cli(MONDAY, *args)
        self.assertTrue(all(row["review"] == "pending" for row in self.read()["records"].values()))
        decision = json.loads(self.cli(MONTH, "decisions", "--due", str(MONDAY),
                                       "--item", "external-50", "deferred", "not_started",
                                       str(MONTH), str(note)))
        self.assertCountEqual(decision["items"], ids)
        self.assertEqual(decision["items"]["external-50"]["decision"], "deferred")
        brief = json.loads(self.cli(MONTH, "brief", "monthly"))
        self.assertEqual([row["id"] for row in brief["deferred_studies"]], ["external-50"])

    def test_retry_after_interrupted_state_save_reuses_task(self):
        self.prepare(START)
        self.prepare(MONDAY)
        ids = [r["id"] for r in self.read()["records"].values()]
        args = self.note("weekly", MONDAY, ids) + ["--need", *ids[:1], "--explore", ids[1]]
        save = m.discovery.save
        initial = self.state.read_bytes()
        def fail_state(path, data):
            if path == self.state:
                raise OSError("interrupted")
            save(path, data)
        with patch.object(m.discovery, "save", side_effect=fail_state), self.assertRaises(OSError):
            self.cli(MONDAY, *args)
        self.assertEqual(initial, self.state.read_bytes())
        self.cli(MONDAY, *args)
        self.assertEqual(len(list(m.todo.entries(self.backlog.read_text()))), 1)
        self.assertEqual(len(self.read()["monitor"]["history"]), 1)

    def test_missing_or_duplicate_outcome_cannot_acknowledge_report(self):
        self.prepare(START)
        self.prepare(MONDAY)
        ids = [r["id"] for r in self.read()["records"].values()]
        args = self.note("weekly", MONDAY, ids) + ["--need", ids[0], "--need", ids[1]]
        note = Path(args[3])
        original = note.read_text()
        before = self.state.read_bytes()
        for invalid in (original.partition("## Recommendations")[0],
                        original.replace("proposed", "invalid", 1),
                        original + f"- rejected `{ids[1]}` Duplicate decision\n"):
            note.write_text(invalid)
            with self.assertRaisesRegex(ValueError, "recommendation"):
                self.cli(MONDAY, *args)
        self.assertEqual(before, self.state.read_bytes())
        self.assertNotIn(m.REPORT, self.backlog.read_text())

    def test_month_end_and_monday_activation(self):
        jan = dt.date(2028, 1, 31)
        feb = m.next_due("monthly", jan, 31)
        self.assertEqual(feb, dt.date(2028, 2, 29))
        self.assertEqual(m.next_due("monthly", feb, 31), dt.date(2028, 3, 31))
        self.assertEqual(m.next_due("weekly", MONDAY, 1), MONDAY + dt.timedelta(days=7))

    def test_missing_sections_and_bad_slots_cannot_consume_review(self):
        self.prepare(START)
        self.prepare(MONDAY)
        initial = self.state.read_bytes()
        ids = [r["id"] for r in self.read()["records"].values()]
        args = self.note("weekly", MONDAY, ids)
        for extra in (["--surprise", ids[0]] * 5,
                      ["--need", ids[0], "--explore", ids[0]], ["--need", "unknown"]):
            with self.assertRaises(ValueError):
                self.cli(MONDAY, *args, *extra)
        p = self.log / (str(MONDAY) + "-weekly.md")
        p.write_text(p.read_text().replace("## Limits", "## Elsewhere"))
        with self.assertRaisesRegex(ValueError, "Limits"):
            self.cli(MONDAY, *args)
        self.assertEqual(initial, self.state.read_bytes())

    def test_interrupted_scan_does_not_consume_the_day(self):
        self.prepare(START)
        before = self.state.read_bytes()
        with patch.object(m.discovery, "scan", side_effect=TimeoutError()):
            with self.assertRaises(TimeoutError):
                self.prepare(MONDAY)
        self.assertEqual(self.state.read_bytes(), before)
        self.assertIn("weekly review pending", self.prepare(MONDAY))

    def test_unavailable_reports_and_stale_ids_stay_pending(self):
        self.prepare(START)
        self.prepare(MONDAY)
        key = next(iter(self.read()["records"].values()))["id"]
        args = self.note("weekly", MONDAY, [key])
        initial = self.state.read_bytes()
        with self.assertRaisesRegex(ValueError, "current pending"):
            self.cli(MONDAY, *args, "--need", "stale")
        with self.assertRaises(FileNotFoundError):
            self.cli(MONDAY, *args, "--source", "absent.md")
        self.assertEqual(self.state.read_bytes(), initial)

    def test_daily_evidence_dedup_and_integrity(self):
        folder = self.root.parent / "kb-metrics"
        folder.mkdir()
        for day in ("2026-12-15", "2026-12-16", "2026-12-17"):
            snapshot = folder / ("snapshot-" + day + ".json")
            snapshot.write_text(json.dumps(dict(tasks=[dict(task_id="x", state="closed",
                first_result="fail", tokens=None)], recurrences=[dict(kind="rule-failure")])))
            receipt = dict(source="note.md", snapshot=str(snapshot), sha256=m.metrics.digest(snapshot))
            (folder / ("review-" + day + ".json")).write_text(json.dumps(receipt))
        snapshot.write_text("changed")
        self.prepare(START)
        self.prepare(MONDAY)
        brief = json.loads(self.cli(MONDAY, "brief", "weekly"))
        self.assertEqual(brief["daily"]["first_results"], {"fail": 1})
        self.assertIsNone(brief["daily"]["known_task_tokens"])
        self.assertEqual(brief["daily"]["missing"], ["2026-12-17"])
        self.assertEqual(brief["daily"]["signals"], {"rule-failure": 2})
        self.assertEqual(len(self.calls), 4)

    def test_same_day_normal_sync_prompts_without_rescanning(self):
        today = dt.date.today()
        self.prepare(today)
        state = self.read()
        state["monitor"]["periods"]["weekly"]["due"] = str(today)
        m.discovery.save(self.state, state)
        scripts = self.root / "general/scripts"
        scripts.mkdir(parents=True)
        for name in ("practice_monitor.py", "agent_metrics.py"):
            (scripts / name).write_bytes((SCRIPTS / name).read_bytes())
        (scripts / "practice_discovery.py").write_text(
            (SCRIPTS / "practice_discovery.py").read_text()
            + '\ndef scan(*args): raise RuntimeError("unexpected network scan")\n')
        for name in ("agent_lint.py", "agnix_update.py"):
            (scripts / name).write_text("")
        (self.root / ".last-sync").write_text(str(today))
        metrics = self.root.parent / "kb-metrics"
        metrics.mkdir()
        (metrics / "state.json").write_text(json.dumps(dict(reviewed_on=str(today))))
        env = dict(os.environ, AI_ROOT=str(self.root), PYTHONPATH=str(SCRIPTS))
        p = subprocess.run(["bash", str(SCRIPTS / "ai-sync.sh")], env=env, timeout=10,
                           text=True, capture_output=True)
        self.assertEqual(p.returncode, 0)
        self.assertEqual(p.stderr, "")
        self.assertIn("weekly review pending", p.stdout)
        self.assertNotIn("incomplete", p.stdout)

    def test_sync_integration_skips_read_only_and_nonblocking_error(self):
        scripts = self.root / "general/scripts"
        scripts.mkdir(parents=True)
        for name in ("agent_metrics.py", "agnix_update.py", "agent_lint.py"):
            (scripts / name).write_text("")
        (scripts / "ai_sync_preview.py").write_text("print('preview')")
        (scripts / "practice_monitor.py").write_text(
            "import sys\nassert sys.argv[-1]=='prepare'\nprint('called-monitor')\nsys.exit(1)\n")
        (self.root / ".last-sync").write_text(str(dt.date.today()))
        for mode in ("--dry-run", "--help", "--status", ""):
            cmd = ["bash", str(SCRIPTS / "ai-sync.sh")] + ([mode] if mode else [])
            proc = subprocess.run(cmd, env=dict(os.environ, AI_ROOT=str(self.root)), timeout=10,
                                  text=True, capture_output=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual("called-monitor" in proc.stdout, not mode)
            self.assertEqual("practice monitoring incomplete" in proc.stdout, not mode)

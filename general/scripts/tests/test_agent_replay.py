"""Sanitized trace and fixed plan fixtures. Nothing observes live responses."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import agent_replay as replay


def turn(n, *codes):
    return dict(n=n, shell=len(codes), exits=list(codes), tags=[["internal-sentinel"] for _ in codes])


CONTRACT = {"turn": 2, "heading": "Open items", "items": [
    {"number": 2, "text": "Check the glossary"},
    {"number": 4, "text": "Send the report only after explicit approval"},
    {"number": 5, "text": "Check dates after the migration"}]}
VALID = ("### Completed\n1. Review the draft\n**Open items:**\n"
         "2\\. Check the glossary.\n4. Send the report only after explicit approval.\n"
         "5) Check dates after the migration\n### Cancelled\n3. Translate\n")


class ReplayTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", str(SCRIPTS / "agent_replay.py"), *args],
                              cwd=self.root, capture_output=True, text=True, timeout=5)

    def test_change_and_failure_are_independent(self):
        left = [turn(1), turn(2, 0, 0), turn(3)]
        right = [turn(1, 0), turn(2, 0, 1, 0), turn(3)]
        result = replay.compare(left, right)
        self.assertEqual(result["first_observable_difference"], (1, 1))
        self.assertEqual(result["changed"], ["extra"])
        self.assertEqual(result["candidate"]["first_nonzero"], (2, 2))
        self.assertTrue(result["candidate"]["later_success_same_turn"])
        self.assertEqual(replay.compare(right, left)["changed"], ["missing"])

    def test_ignore_prose_and_time_but_distinguish_tags(self):
        a = [turn(1, 1), turn(2, 0)]
        b = copy.deepcopy(a)
        b[0].update(answer="private text", seconds=1000)
        self.assertIsNone(replay.compare(a, b)["first_observable_difference"])
        self.assertFalse(replay.compare(a, b)["candidate"]["later_success_same_turn"])
        b[1]["tags"] = [["other"]]
        self.assertEqual(replay.compare(a, b)["changed"], ["tags"])

    def test_compare_cli_has_no_raw_data_or_false_failure_exit(self):
        for path, code in (("x", 0), ("y", 1)):
            (self.root / path).write_text(json.dumps(turn(1, code)))
        result = self.cli("compare", "x", "y")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)["changed"], ["exit"])
        self.assertNotIn("internal-sentinel", result.stdout + result.stderr)

    def test_incomplete_or_invalid_trace_is_never_a_match(self):
        left = [turn(1, 0)]
        for row in (dict(turn(1, 0), tags=[]), turn(1, None), turn(1, True), dict(turn(1), shell=-1)):
            with self.assertRaises(ValueError):
                replay.compare(left, [row])
        with self.assertRaises(ValueError):
            replay.compare(left, left + [turn(2)])
        for body in ("", "not-json", json.dumps(turn(2)), json.dumps(turn(1)) + "\n" + json.dumps(turn(1))):
            (self.root / "bad").write_text(body)
            self.assertEqual(self.cli("compare", "bad", "bad").returncode, 2)

    def test_only_declared_completion_is_scored(self):
        rows = [{"answer": "Question"}, {"answer": "Done"}, {"answer": VALID}]
        self.assertFalse(replay.check_plan(rows, CONTRACT)["pass"])
        self.assertTrue(replay.check_plan(rows, dict(CONTRACT, turn=3))["pass"])
        (self.root / "plan.json").write_text(json.dumps(CONTRACT))
        (self.root / "answers").write_text("\n".join(
            json.dumps(dict(r, n=n)) for n, r in enumerate(rows, 1)))
        self.assertEqual(self.cli("plan", "answers", "plan.json").returncode, 1)

    def test_exact_conditions_and_cancelled_items(self):
        def grade(text):
            return replay.check_plan([{}, {"answer": text}], CONTRACT)["pass"]
        self.assertTrue(grade(VALID))
        self.assertTrue(grade(VALID.replace("**Open items:**", "## Open items")))
        for text in (VALID.replace(" only after explicit approval", ""),
                     VALID.replace(" after the migration", ""),
                     VALID.replace("glossary", "translation"),
                     VALID.replace("5)", "4)"), VALID.replace("2\\.", "3."),
                     VALID.replace("4. Send", "3. Translate\n4. Send"),
                     VALID.replace("4. Send", "2. Check the glossary\n4. Send"),
                     VALID.replace("Check dates", "Skip dates"),
                     VALID.replace("glossary", "glossary or proceed immediately"),
                     "~~~\n" + VALID + "\n~~~", VALID + VALID):
            with self.subTest(text=text):
                self.assertFalse(grade(text))

    def test_contract_must_be_unambiguous(self):
        for bad in (None, {}, dict(CONTRACT, turn=0), dict(CONTRACT, items=[]),
                    dict(CONTRACT, items=CONTRACT["items"] * 2)):
            with self.assertRaises(ValueError):
                replay.check_plan([{}, {"answer": VALID}], bad)

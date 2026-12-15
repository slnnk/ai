import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "kb_find.py"
if not SCRIPT.exists():
    SCRIPT = Path(__file__).with_name("kb_find.py")
sys.path.insert(0, str(SCRIPT.parent))
spec = importlib.util.spec_from_file_location("kb_find", SCRIPT)
kb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kb)


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.path = self.root / "general/knowledge/service/note.md"
        self.path.parent.mkdir(parents=True)

    def write(self, body, extra=""):
        self.path.write_text("---\nsystem: service\nstatus: verified\nchecked: 2026-11-04\n" + extra + "---\n# Service\n" + body)

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT)] + list(args), env=dict(os.environ, AI_ROOT=str(self.root)), capture_output=True, text=True)

    def test_context_selects_combined_terms_within_real_section(self):
        self.write("\n## Symptom\nalpha is observed.\n\n## Cause\nBefore.\nalpha and beta fail together.\nAfter.\n\n## Recovery\nDo something else.\n")
        p = self.run_cli("--json", "-n", "3", "alpha", "beta")
        self.assertEqual(p.returncode, 0, p.stderr)
        result = json.loads(p.stdout)["results"][0]
        self.assertEqual(result["section"]["heading"], "Cause")
        self.assertEqual([s["text"] for s in result["snippets"]], ["Before.", "alpha and beta fail together.", "After."])

    def test_fenced_example_does_not_create_a_section_or_anchor(self):
        self.write("\n## Cause\n~~~markdown\n## Fake\nalpha beta\n~~~\nActual answer.\n")
        text = self.path.read_text().splitlines()
        headings = list(kb.markdown_headings(text))
        self.assertNotIn("Fake", [h[2] for h in headings])
        p = self.run_cli("--json", "alpha", "beta")
        self.assertEqual(json.loads(p.stdout)["results"][0]["section"]["heading"], "Cause")

    def test_outline_and_section_share_anchors_and_skip_fenced_headings(self):
        self.write("\n## Recovery\nRead this.\n~~~markdown\n## Fake\n~~~\n"
                   "### Check\nKeep the child.\n## Recovery\nSecond recovery.")
        outline = self.run_cli("--outline", str(self.path.relative_to(self.root)))
        self.assertEqual(outline.returncode, 0, outline.stderr)
        self.assertEqual(outline.stdout.splitlines(), [
            "6: # Service [#service]", "8: ## Recovery [#recovery]",
            "13: ### Check [#check]", "15: ## Recovery [#recovery-1]",
        ])
        parent = self.run_cli("--section", str(self.path), "#recovery")
        self.assertEqual(parent.returncode, 0, parent.stderr)
        self.assertEqual(parent.stdout, "## Recovery\nRead this.\n~~~markdown\n## Fake\n~~~\n"
                         "### Check\nKeep the child.\n")
        last = self.run_cli("--section", str(self.path), "recovery-1")
        self.assertEqual(last.returncode, 0, last.stderr)
        self.assertEqual(last.stdout, "## Recovery\nSecond recovery.")

    def test_navigation_rejects_unknown_anchor_and_escaped_path(self):
        self.write("## Recovery\nRead this.\n")
        outside = Path(__file__).resolve()
        alias = self.root / "outside.md"
        alias.symlink_to(outside)
        for args in (("--outline", str(alias)),
                     ("--section", str(self.path), "unknown"),
                     ("--outline", str(self.path), "recovery")):
            result = self.run_cli(*args)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(result.stdout, "")

    def test_cause_can_use_one_fewer_symptom_term_without_selecting_title(self):
        self.write("\n## Symptom\nalpha beta occurs.\n\n## Cause\nalpha parser is broken.\n")
        r = json.loads(self.run_cli("--json", "alpha", "beta").stdout)["results"][0]
        self.assertEqual(r["section"]["heading"], "Cause")
        self.assertIn("alpha parser is broken.", [s["text"] for s in r["snippets"]])

    def test_nested_sections_and_budget_do_not_cross_into_sibling(self):
        self.write("\n## Settings\n### Specific fix\nalpha beta\n### Different\nUnrelated content.\n")
        result = json.loads(self.run_cli("--json", "-n", "8", "alpha", "beta").stdout)["results"][0]
        self.assertEqual(result["section"]["heading"], "Settings > Specific fix")
        self.assertNotIn("Unrelated content.", [s["text"] for s in result["snippets"]])
        self.assertLessEqual(len(result["snippets"]), 8)

    def test_scoped_cancellation_is_visible_even_without_term_matches_in_decision(self):
        summary = "Stop this extension; retain the completed results. " + "Important context. " * 10
        fields = "decision_state: cancelled\ndecision_scope: Optional extension only\ndecision_summary: " + summary + "\ndecision_date: 2026-11-04\ndecision_source: #final-decision\n"
        self.write("\n## History\nalpha beta\n\n## Final decision\nThe extension was cancelled.\n", fields)
        p = self.run_cli("alpha", "beta")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn(summary.strip(), p.stdout)
        self.assertLess(p.stdout.index("Current decision"), p.stdout.index("Section:"))
        result = json.loads(self.run_cli("--json", "alpha", "beta").stdout)["results"][0]
        self.assertEqual(result["status"], "verified")
        self.assertEqual(result["decision"]["scope"], "Optional extension only")
        self.assertTrue(result["decision"]["source_line"])

    def test_incomplete_or_broken_decision_fails_rather_than_hiding_warning(self):
        self.write("alpha beta", "decision_state: cancelled\n")
        p = self.run_cli("alpha")
        self.assertEqual(p.returncode, 2)
        self.assertEqual(p.stdout, "")
        self.assertIn("decision requires", p.stderr)
        for ref in ("missing.md#answer", "#missing", "../../../../outside.md#answer"):
            self.write("\n## Answer\nalpha", "decision_state: cancelled\ndecision_scope: Extension\ndecision_summary: Stop.\ndecision_date: 2026-11-04\ndecision_source: " + ref + "\n")
            self.assertEqual(self.run_cli("alpha").returncode, 2, ref)

    def test_decision_rejects_invalid_state_and_impossible_date(self):
        fields = dict(decision_state="cancelled", decision_scope="Extension", decision_summary="Stop.", decision_date="2026-11-04", decision_source="#answer")
        for key, bad in (("decision_state", "historical-guess"), ("decision_date", "2026-02-31")):
            changed = dict(fields, **{key: bad})
            self.write("\n## Answer\nalpha", "".join(k + ": " + v + "\n" for k, v in changed.items()))
            self.assertEqual(self.run_cli("alpha").returncode, 2)

    def decision_pair(self, title="Record", scope="alpha", summary="beta gamma"):
        folder = self.root / "personal/knowledge/log"
        folder.mkdir(parents=True)
        (folder / "decision.md").write_text(
            "---\nsystem: service\ndecision_state: cancelled\n"
            f"decision_scope: {scope}\ndecision_summary: {summary}\n"
            "decision_date: 2026-11-04\ndecision_source: #outcome\n---\n"
            f"# {title}\n## Outcome\nalpha beta gamma\n" + "detail\n" * 10)
        other = folder / "history.md"
        other.write_text("# Record\nalpha beta gamma\n")
        return other

    def first_path(self, *args):
        result = self.run_cli("--json", "-m", "1", *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)["results"][0]["path"]

    def test_decision_scope_and_summary_improve_literal_rank_only(self):
        self.decision_pair()
        self.assertTrue(self.first_path("alpha", "beta").endswith("/decision.md"))
        for args in [("alpha",), ("alpha", "ALPHA"), ("--regex", "alpha", "beta")]:
            with self.subTest(args=args):
                self.assertTrue(self.first_path(*args).endswith("/history.md"))
        self.assertEqual(self.run_cli("alpha", "absent").returncode, 1)
        self.assertTrue(self.first_path("--any", "alpha", "beta", "absent").endswith("/decision.md"))

    def test_header_terms_do_not_count_again(self):
        other = self.decision_pair(title="Alpha")
        other.write_text("# Alpha\nalpha beta gamma\n")
        self.assertTrue(self.first_path("alpha", "beta").endswith("/history.md"))

    def test_decision_credit_capped_and_canonical_ties_preserved(self):
        other = self.decision_pair()
        other.write_text("# Alpha Beta\nalpha beta gamma\n")
        self.assertTrue(self.first_path("alpha", "beta", "gamma").endswith("/history.md"))
        other.unlink()
        self.write("alpha beta gamma\n" + "detail\n" * 30)
        self.assertTrue(self.first_path("alpha", "beta", "gamma").endswith("/note.md"))
        self.assertTrue(self.first_path("-l", "personal", "alpha", "beta").endswith("/decision.md"))

    def test_broken_decision_cannot_supply_ranking_credit(self):
        other = self.decision_pair()
        note = other.with_name("decision.md")
        note.write_text(note.read_text().replace("#outcome", "#missing"))
        result = self.run_cli("--files", "alpha", "beta")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("heading anchor", result.stderr)

    def test_kb_lint_checks_decision_source_and_scope_fields(self):
        lint = SCRIPT.with_name("kb_lint.py")
        fields = "decision_state: superseded\ndecision_scope: Old launch instruction\ndecision_summary: Use the later decision.\ndecision_date: 2026-11-04\ndecision_source: #decision\n"
        self.write("\n## Decision\nalpha", fields)
        def check():
            return subprocess.run([sys.executable, str(lint)], env=dict(os.environ, AI_ROOT=str(self.root)), capture_output=True, text=True)
        self.assertEqual(check().returncode, 0)
        self.write("\n## Decision\nalpha", fields.replace("#decision", "#missing"))
        self.assertEqual(check().returncode, 1)
        self.assertIn("E decision", check().stdout)

    def test_focused_answer_survives_keyword_rich_distractor_logs(self):
        self.write('\n## Cause\nalpha beta parser is broken.\n')
        for i in range(12):
            (self.path.parent / f'noise-{i}.md').write_text(
                '# Service\n' + ('alpha beta routine status\n' + 'unrelated text\n' * 20) * 10)
        result = json.loads(self.run_cli('--json', '-m', '1', 'alpha', 'beta').stdout)
        self.assertEqual(result['results'][0]['path'], '~/ai/general/knowledge/service/note.md')

    def test_result_and_excerpt_coverage_and_continuation(self):
        self.write('\n## Cause\nalpha ' + 'x' * 500 + ' beta\nsecond line\nthird line\n')
        (self.path.parent / 'other.md').write_text('# Other\nalpha beta\n' + 'unrelated\n' * 20)
        p = self.run_cli('--json', '-m', '1', '-n', '1', 'alpha', 'beta')
        data = json.loads(p.stdout)
        self.assertTrue(data['truncated'])
        self.assertEqual(data['shown_notes'], 1)
        self.assertIn('--offset', data['next_command'])
        coverage = data['results'][0]['coverage']
        self.assertTrue(coverage['excerpt_truncated'])
        self.assertEqual(coverage['matched_terms'], ['alpha', 'beta'])
        self.assertTrue(coverage['clipped_lines'])
        self.assertIn('excerpt incomplete', self.run_cli('-m', '1', '-n', '1', 'alpha', 'beta').stdout)
        next_page = json.loads(self.run_cli('--json', '-m', '1', '--offset', '1', 'alpha', 'beta').stdout)
        self.assertFalse(next_page['truncated'])
        continued = subprocess.run(data['next_command'], env=dict(os.environ, AI_ROOT=str(self.root)), capture_output=True, text=True)
        self.assertEqual(continued.returncode, 0, continued.stderr)
        self.assertEqual(json.loads(continued.stdout)['offset'], 1)
        self.assertNotEqual(data['results'][0]['path'], next_page['results'][0]['path'])
        self.assertEqual(self.run_cli('--offset', '-1', 'alpha').returncode, 2)
        files = self.run_cli('--files', '-m', '1', 'alpha')
        self.assertEqual(len(files.stdout.splitlines()), 1)
        self.assertIn('next:', files.stderr)

    def test_coverage_reports_matches_omitted_in_other_sections_and_zero_budget(self):
        self.write('\n## Cause\nalpha beta\n\n## History\nalpha happened before\n')
        data = json.loads(self.run_cli('--json', 'alpha', 'beta').stdout)
        self.assertTrue(data['results'][0]['coverage']['excerpt_truncated'])
        self.assertIn('full section/source', self.run_cli('alpha', 'beta').stdout)
        zero = json.loads(self.run_cli('--json', '-m', '0', 'alpha').stdout)
        self.assertEqual(zero['shown_notes'], 0)
        self.assertTrue(zero['truncated'])
        self.assertIsNotNone(zero['next_command'])
        self.assertNotEqual(zero['next_command'][zero['next_command'].index('-m') + 1], '0')

    def test_files_empty_modes_filters_and_literal_matching_remain_compatible(self):
        self.write("\n## Cause\nalpha [beta]\n")
        p = self.run_cli("--files", "-l", "general", "-s", "SERVICE", "[beta]")
        self.assertEqual(p.stdout, "~/ai/general/knowledge/service/note.md\n")
        (self.root / "personal/knowledge").mkdir(parents=True)
        self.assertEqual(self.run_cli("-l", "personal", "alpha").stdout, "kb-find: 0 notes\n")
        self.assertEqual(self.run_cli("alpha", "missing").returncode, 1)
        self.assertEqual(self.run_cli("--any", "alpha", "missing").returncode, 0)
        self.assertEqual(self.run_cli("--json", "--files", "alpha").returncode, 2)
        self.assertEqual(self.run_cli("-n", "-1", "alpha").returncode, 2)
        self.assertEqual(self.run_cli("--regex", "[").returncode, 2)
        r = json.loads(self.run_cli("--json", "-n", "0", "alpha").stdout)["results"][0]
        self.assertEqual(r["snippets"], [])


if __name__ == "__main__":
    unittest.main()

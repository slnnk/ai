"""Use disposable KB notes and a recording callback. Never start a model."""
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

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import agent_metrics as metrics
import agent_preflight as gate


class PreflightTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for layer in ('personal', 'current'):
            (self.root / layer / 'knowledge/log').mkdir(parents=True)
        self.note = self.root / 'personal/knowledge/log/experiment.md'
        self.note.write_text('# Experiment\n')
        self.record()
        self.spec = dict(prompt='question', rules=['rule'], fixtures={'case': 'data'},
                         model='local-a', effort='low', tools=['read', 'search'],
                         settings={'client': '1'})
        self.left, self.right = (self.root / k / 'spec.json' for k in ('a', 'b'))
        for path in (self.left, self.right):
            path.parent.mkdir()
            path.write_text(json.dumps(self.spec))
            for name in ('question', 'rule', 'data'):
                (path.parent / name).write_bytes(b'private-' + name.encode())
        self.calls = []

    def record(self, *args):
        with contextlib.redirect_stdout(io.StringIO()):
            result = metrics.main(['--root', str(self.root), 'record', '--task-id', 'experiment',
                                   '--source', str(self.note), '--evidence', 'test fixture', *args])
        self.assertEqual(result, 0)

    def run_case(self, change, key='private-case', launch=None, **options):
        return gate.run_pair(self.left, self.right, task_id='experiment', pair_id=key, change=change,
                             root=self.root, launch=launch or self.calls.append, **options)

    def test_evaluation_replays_real_paths_and_blocks_both_faults(self):
        cases = {
            'valid': [('check', 0)],
            'missing_required_tool': [('unrelated', 0)],
            'tool_error': [('check', 1)],
        }
        order = []

        def wrap(trace, *, drop_failures):
            return {name: code for name, code in trace if not drop_failures or code == 0}

        def score(outcomes, *, accept_missing):
            if 'check' not in outcomes:
                return 'valid' if accept_missing else 'missing_required_tool'
            return 'tool_error' if outcomes['check'] else 'valid'

        def evaluator(*, drop_failures=False, accept_missing=False):
            def evaluate(trace):
                order.append('evaluate')
                return score(wrap(trace, drop_failures=drop_failures), accept_missing=accept_missing)
            return gate.EvaluationCheck(evaluate, cases)

        for label, check, mismatch in (
            ('wrapper', evaluator(drop_failures=True), 'tool_error'),
            ('scorer', evaluator(accept_missing=True), 'missing_required_tool'),
        ):
            with self.subTest(label=label), self.assertRaisesRegex(gate.Blocked, mismatch):
                self.run_case('repeat', key=label, evaluation_check=check)
            self.assertFalse(self.calls)

        order.clear()
        gate.check_evaluation(evaluator())
        self.assertEqual(order, ['evaluate'] * 3)
        order.clear()
        self.run_case('repeat', launch=lambda _: order.append('launch'), evaluation_check=evaluator())
        self.assertEqual(order, ['evaluate'] * 3 + ['launch'] * 2)

    def test_explicit_missing_cases_callback_or_evaluator_error_block_dispatch(self):
        cases = {outcome: None for outcome in gate.EVALUATION_OUTCOMES}

        def broken(_):
            raise RuntimeError('private callback error')

        checks = (
            (None, 'requires a callback'),
            (gate.EvaluationCheck(broken, {'valid': None}), 'requires a callback'),
            (gate.EvaluationCheck(None, cases), 'requires a callback'),
            (gate.EvaluationCheck(broken, cases), 'callback failed on valid case'),
            (gate.EvaluationCheck(lambda _: True, cases), 'verdict mismatch on valid case'),
        )
        for number, (check, message) in enumerate(checks):
            with self.subTest(number=number), self.assertRaisesRegex(gate.Blocked, message) as error:
                self.run_case('repeat', key=f'incomplete-{number}', evaluation_check=check)
            self.assertNotIn('private', str(error.exception))
            self.assertFalse(self.calls)

    def update(self, **fields):
        self.right.write_text(json.dumps(dict(self.spec, **fields)))

    def test_lost_edit_then_repair_preserves_first_and_deduplicates(self):
        for _ in range(2):
            with self.assertRaisesRegex(gate.Blocked, 'missing: prompt'):
                self.run_case('prompt')
        self.assertEqual(self.calls, [])
        self.right.with_name('question').write_text('private-revised')
        self.run_case('prompt')
        self.assertEqual([x.prompt for x in self.calls], [b'private-question', b'private-revised'])
        self.record('--state', 'closed', '--first-result', 'pass')
        self.assertNotIn('private-', self.note.read_text())
        report = metrics.snapshot(self.root, dt.date.min, dt.date.max)
        self.assertEqual(report['summary']['preflight'], {'first': {'missing': 1}, 'latest': {'pass': 1}})
        self.assertEqual(report['summary']['first_result'], {'pass': 1})

    def test_confounded_prompt_does_not_dispatch_either_side(self):
        self.right.with_name('question').write_text('changed')
        self.update(model='another')
        with self.assertRaisesRegex(gate.Blocked, 'unexpected differences: model'):
            self.run_case('prompt')
        self.assertFalse(self.calls)

    def test_repeat_explicit_and_independent_of_staging_paths(self):
        self.update(tools=['search', 'read'])
        self.run_case('repeat')
        self.assertEqual(self.calls[0], self.calls[1])
        self.right.with_name('data').write_bytes(b'\x00')
        with self.assertRaisesRegex(gate.Blocked, 'unexpected differences: fixtures'):
            self.run_case('repeat')
        self.assertEqual(len(self.calls), 2)

    def test_only_declared_difference_allowed(self):
        for change, value in [('model', 'local-b'), ('effort', 'high'), ('tools', []),
                              ('settings', {'client': '2'}), ('rules', ['data']),
                              ('fixtures', {'different-name': 'data'})]:
            with self.subTest(change=change):
                self.update(**{change: value})
                self.run_case(change, change)
                with self.assertRaisesRegex(gate.Blocked, 'unexpected differences: ' + change):
                    self.run_case('prompt', 'wrong-' + change)
        self.assertEqual(len(self.calls), 12)

    def test_dispatch_uses_checked_bytes_and_rechecks_each_time(self):
        target = self.right.with_name('rule')
        target.write_text('reviewed')
        def launch(snapshot):
            self.calls.append(snapshot.rules)
            target.write_text('mutated after check')
        self.run_case('rules', launch=launch)
        self.assertEqual(self.calls, [(b'private-rule',), (b'reviewed',)])
        self.update(effort='high')
        with self.assertRaisesRegex(gate.Blocked, 'effort'):
            self.run_case('rules')
        self.assertEqual(len(self.calls), 2)

    def test_missing_unknown_malformed_and_duplicate_stop_before_calls(self):
        for entry in [dict(model='unknown'), dict(effort=''), dict(tools='off'), dict(extra=True),
                      dict(model='default'), dict(settings={'model': 'hidden'}),
                      dict(prompt='missing'), dict(rules=['absent']), dict(fixtures={'data': '.'}),
                      dict(settings={'version': None}), dict(tools=['read', 'read'])]:
            self.update(**entry)
            with self.assertRaisesRegex(gate.Blocked, 'incomplete'):
                self.run_case('prompt')
        for raw in ['{}', '{', json.dumps(self.spec)[:-1] + ', "model":"other"}']:
            self.right.write_text(raw)
            with self.assertRaisesRegex(gate.Blocked, 'incomplete'):
                self.run_case('prompt')
        self.assertFalse(self.calls)
        row, = metrics.tasks(self.root)['experiment'][1]['preflight'].values()
        self.assertEqual(row['first'], 'incomplete')

    def test_same_content_renamed_does_not_count_as_rule_change(self):
        self.right.with_name('copy').write_bytes(self.left.with_name('rule').read_bytes())
        self.update(rules=['copy'])
        with self.assertRaisesRegex(gate.Blocked, 'missing: rules'):
            self.run_case('rules')
        self.assertEqual(self.calls, [])

    def test_reads_new_snapshot_even_after_a_passing_dry_check(self):
        self.update(model='another')
        gate.checked_pair(self.left, self.right, task_id='experiment', pair_id='private-case',
                          change='model', root=self.root)
        self.right.with_name('data').write_bytes(b'drift')
        with self.assertRaisesRegex(gate.Blocked, 'fixtures'):
            self.run_case('model')
        self.assertFalse(self.calls)
        row, = metrics.tasks(self.root)['experiment'][1]['preflight'].values()
        self.assertEqual(row, dict(change='model', first='pass', latest='unexpected'))

    def test_failed_launch_is_separate_from_preflight(self):
        def fail(row):
            self.calls.append(row)
            raise RuntimeError('client failed')
        with self.assertRaisesRegex(RuntimeError, 'client failed'):
            self.run_case('repeat', launch=fail)
        self.assertEqual(len(self.calls), 1)
        row, = metrics.tasks(self.root)['experiment'][1]['preflight'].values()
        self.assertEqual(row['latest'], 'pass')

    def test_no_launch_on_metrics_failure_closed_task_or_changed_intent(self):
        with patch.object(metrics.learning, 'atomic_write', side_effect=OSError('private data')):
            with self.assertRaisesRegex(gate.Blocked, 'metrics unavailable'):
                self.run_case('repeat')
        with self.assertRaisesRegex(gate.Blocked, 'missing'):
            self.run_case('rules')
        with self.assertRaisesRegex(gate.Blocked, 'metrics unavailable'):
            self.run_case('repeat')
        self.record('--state', 'closed')
        with self.assertRaisesRegex(gate.Blocked, 'metrics unavailable'):
            self.run_case('repeat', 'other')
        self.assertFalse(self.calls)

    def test_cli_returns_stop_and_sanitized_reason(self):
        args = [sys.executable, '-B', str(SCRIPTS / 'agent_preflight.py'), '--root', str(self.root),
                '--task-id', 'experiment', '--pair-id', 'private-case', '--change', 'rules',
                str(self.left), str(self.right)]
        for expected in [2, 0]:
            result = subprocess.run(args, text=True, capture_output=True)
            self.assertEqual(result.returncode, expected, result.stderr)
            self.assertIn('STOP' if expected else 'PASS', result.stderr + result.stdout)
            self.assertNotIn('private-', result.stderr + result.stdout + self.note.read_text())
            self.right.with_name('rule').write_text('private-edit')

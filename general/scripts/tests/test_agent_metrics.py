import argparse
import contextlib
import io
import datetime as dt
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import agent_metrics as m
import agent_review as review


class MetricsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'kb'
        self.data = Path(self.tmp.name) / 'data'
        for layer in ('personal', 'current'):
            (self.root / layer / 'knowledge/log').mkdir(parents=True)
        self.note = self.root / 'personal/knowledge/log/task.md'
        self.note.write_text('# Task\n\nEvidence for the fixture.\n')

    def record(self, **kwargs):
        values = dict(source=str(self.note), task_id='task-one', evidence='task.md#evidence',
                      state=None, first_result=None, final_result=None, kind=None,
                      model=None, session_id=None, **{k: None for k in m.COUNTS})
        values.update(kwargs)
        m.record(self.root, argparse.Namespace(**values))

    def prepare(self):
        with patch.object(m, 'today', return_value=dt.date(2026, 11, 14)), \
             patch.object(m.subprocess, 'run', return_value=subprocess.CompletedProcess([], 0, 'usage fixture\n')):
            m.prepare(self.root, self.data)
        return json.loads((self.data / 'pending.json').read_text())

    def review_note(self, pending):
        self.note.write_text('# Review\n\n' + pending['sha256'] + '\n\n## Findings\n\n'
                             + 'No task evidence yet; the empty sample proves no quality result. ' * 4
                             + '\n## Actions\n\nCollect task outcomes.\n\n## Limits\n\nCoverage unknown.\n')

    def step(self, name='report', context='v1', verified=None, expected=2):
        args = ['--root', str(self.root), '--data-dir', str(self.data), 'step',
                '--task-id', 'task', '--step', name, '--context', context,
                '--input', str(self.note), '--rule', str(self.root/'rule.md'),
                '--output', str(self.root/name)]
        if verified:
            args.extend(['--verified', verified])
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            result = m.main(args)
        self.assertEqual(result, expected, output.getvalue())
        return output.getvalue().strip().split()[-1]

    def test_receipt_requires_verified_output_and_identical_inputs(self):
        rule = self.root / 'rule.md'
        rule.write_text('rule')
        token = self.step()
        self.assertFalse(self.data.exists())
        self.step(verified=token, expected=1)
        output = self.root / 'report'
        output.write_text('validated')
        self.step(verified=token, expected=0)
        self.step(expected=0)
        self.step(context='v2')
        rule.write_text('changed')
        self.step()
        self.step(verified=token, expected=1)
        rule.write_text('rule')
        self.step(expected=0)
        self.note.write_text('new input')
        self.step()
        self.note.write_text('# Task\n\nEvidence for the fixture.\n')
        output.write_text('changed')
        self.step()
        output.unlink()
        self.step()
        rule.unlink()
        self.step(expected=1)

    def test_retry_reuses_independent_outputs_until_shared_policy_changes(self):
        (self.root/'rule.md').write_text('rule')
        for name in ('one', 'two'):
            token = self.step(name)
            (self.root/name).write_text('result')
            self.step(name, verified=token, expected=0)
        (self.root/'two').write_text('broken')
        self.step('two')
        self.step('one', expected=0)
        (self.root/'AGENTS.md').write_text('new policy')
        self.step('one')

    def test_idempotent_update_is_one_task_and_preserves_first_failure(self):
        self.record(first_result='fail', corrections=2)
        before = self.note.read_text()
        self.record(first_result='fail', corrections=2)
        self.assertEqual(before, self.note.read_text())
        self.record(state='closed', final_result='pass')
        self.assertEqual(len(m.tasks(self.root)), 1)
        self.assertEqual(m.tasks(self.root)['task-one'][1]['first_result'], 'fail')
        with self.assertRaises(m.learning.Invalid):
            self.record(first_result='pass')

    def test_unknown_is_not_pass_and_denominator_is_explicit(self):
        self.record(state='closed')
        report = m.snapshot(self.root, dt.date(2000, 1, 1), dt.date(2100, 1, 1))
        self.assertEqual(report['summary']['first_result'], {'unknown': 1})
        self.assertEqual(report['summary']['counts']['corrections'], dict(total=None, assessed=0, eligible=1))

    def test_repeat_from_distinct_tasks_surfaces_once_and_keeps_source_pointers(self):
        command = ['--root', str(self.root), 'record', '--state', 'closed', '--source', str(self.note),
                   '--evidence', 'manual comparison', '--operation', 'build-compare', '--operation', 'build-compare']
        output = io.StringIO()
        with contextlib.redirect_stdout(output), patch.object(m, 'stamp', return_value='2026-11-11T12:00:00'):
            self.assertEqual(m.main(command + ['--task-id', 'first']), 0)
            self.assertEqual(m.main(command + ['--task-id', 'first']), 0)
        self.assertNotIn('review repeated work', output.getvalue())
        with contextlib.redirect_stdout(output), patch.object(m, 'stamp', return_value='2026-11-13T12:00:00'):
            self.assertEqual(m.main(command + ['--task-id', 'next', '--operation', 'other']), 0)
            self.assertEqual(m.main(command + ['--task-id', 'next', '--corrections', '1']), 0)
        self.assertEqual(output.getvalue().count('review repeated work'), 1)
        pending = self.prepare()
        signal, = json.loads(Path(pending['snapshot']).read_text())['recurrences']
        self.assertEqual((signal['key'], signal['count']), ('build-compare', 2))
        self.assertEqual([e['task_id'] for e in signal['examples']], ['next', 'first'])
        self.assertEqual(signal['examples'][0]['source'], 'personal/knowledge/log/task.md')
        with patch.object(m, 'stamp', return_value='2026-11-14T12:00:00'):
            self.record(task_id='next', evidence='reviewed again', operation=['build-compare'])
        for day in (12, 14):
            report = m.snapshot(self.root, dt.date(2026, 11, day), dt.date(2026, 11, day + 1))
            self.assertEqual(report['recurrences'], [])

    def test_recurrences_respect_layer_and_read_only_report(self):
        other = self.root / 'current/knowledge/log/job.md'
        other.write_text('# Job')
        self.record(state='closed', operation=['manual-check'])
        self.record(source=str(other), task_id='job', state='closed', operation=['manual-check'])
        self.assertEqual(m.recurrences(self.root, m.tasks(self.root), []), [])
        self.record(source=str(other), task_id='job-two', state='closed', operation=['manual-check'])
        before = other.read_bytes()
        for layer, expected in [('personal', 0), ('current', 1)]:
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(m.main(['--root', str(self.root), 'recurrences', '--layer', layer]), 0)
            self.assertEqual(len(json.loads(output.getvalue())), expected)
        self.assertEqual(before, other.read_bytes())
        self.assertFalse(self.data.exists())

    def test_invalid_operation_cannot_change_note(self):
        before = self.note.read_bytes()
        for state, value in [('open', 'manual'), ('closed', 'raw shell command'), ('closed', 'x'*81),
                             ('closed', 'token=not-real-secret')]:
            with self.assertRaises(m.learning.Invalid):
                self.record(state=state, operation=[value])
        self.assertEqual(before, self.note.read_bytes())

    def test_rule_signals_require_two_failures_of_one_active_revision(self):
        def event(day, outcome='fail', revision=2):
            return dict(event_id=str(day), at=f'2026-11-{day}T12:00:00', outcome=outcome, revision=revision)
        rule = dict(task_id='', layer='personal', scope='global', kind='explicit', key='verify',
                    target='policy.md', decisions=[], revision=2,
                    evaluations=[event(10, revision=1), event(11), event(12, 'pass'), event(13)])
        def signals(day, **updates):
            return m.recurrences(self.root, {}, [(self.note, dict(rule, **updates))],
                                 dt.date(2026, 11, day), dt.date(2026, 11, day + 1))
        self.assertEqual(signals(12), [])
        self.assertEqual(signals(13)[0]['event_ids'], ['13', '11'])
        self.assertEqual(signals(14), [])
        self.assertEqual(signals(13, task_id='private', kind='task'), [])
        self.assertEqual(signals(13, kind='inferred'), [])
        for decision in ('rejected', 'superseded'):
            self.assertEqual(signals(13, decisions=[dict(decision=decision)]), [])

    def test_interval_excludes_current_day_and_includes_changed_old_tasks(self):
        with patch.object(m, 'stamp', return_value='2026-11-13T15:00:00+03:00'):
            self.record(state='closed', first_result='pass')
        self.assertEqual(m.snapshot(self.root, dt.date(2026, 11, 13), dt.date(2026, 11, 14))['summary']['closed_tasks'], 1)
        self.assertEqual(m.snapshot(self.root, dt.date(2026, 11, 14), dt.date(2026, 11, 15))['summary']['closed_tasks'], 0)

    def test_duplicate_identity_and_corrupt_blocks_are_errors(self):
        self.record()
        other = self.note.with_name('duplicate.md')
        other.write_text(self.note.read_text())
        with self.assertRaises(m.learning.Invalid):
            m.tasks(self.root)
        other.write_text(m.MARKER + '{}')
        with self.assertRaises(m.learning.Invalid):
            m.tasks(self.root)
        other.write_text(m.MARKER + 'null\n```')
        with self.assertRaises(m.learning.Invalid):
            m.tasks(self.root)

    def test_missing_root_does_not_become_empty_success(self):
        (self.root / 'current/knowledge/log').rmdir()
        with self.assertRaises(m.learning.Invalid):
            self.prepare()
        self.assertFalse((self.data / 'state.json').exists())

    def test_prepare_stays_pending_and_reuses_snapshot_without_model_call(self):
        pending = self.prepare()
        path = Path(pending['snapshot'])
        before = path.read_bytes()
        with patch.object(m.subprocess, 'run', side_effect=AssertionError('must not repeat resource collection')):
            m.prepare(self.root, self.data)
        self.assertEqual(before, path.read_bytes())
        self.assertFalse((self.data / 'state.json').exists())

    def test_instruction_threshold_bands_and_recovery(self):
        path = self.root / 'AGENTS.md'
        with patch.object(review, 'AGENTS_MAX_BYTES', 100):
            previous = []
            for size, bands in [(89, []), (90, ['near']), (100, []), (101, ['over']),
                                (103, []), (80, []), (91, ['near'])]:
                path.write_bytes(b'a' * size)
                result = review.collect(self.root, previous)
                self.assertEqual([item['band'] for item in result['new']], bands)
                previous = result['active']

    def test_bad_optional_input_leaves_daily_task_evidence_available(self):
        (self.root / 'AGENTS.md').write_bytes(b'\xff')
        folder = self.root / 'personal/usage'
        folder.mkdir()
        (folder / '2026-11-13.txt').symlink_to(Path(__file__).resolve())
        pending = self.prepare()
        report = m.read_json(Path(pending['snapshot']))
        self.assertIn('AGENTS.md', report['instruction_review']['missing'])
        self.assertIsNone(report['instruction_review']['weekly'])
        self.assertIn('summary', report)

    def test_section_scope_and_duplicate_rules_skip_fences_and_keep_locations_only(self):
        rule = 'Check the source note before treating an earlier manual operation as a candidate for automation.'
        (self.root / 'AGENTS.md').write_text('Read "Registry" and "Workflow".\n- ' + rule)
        path = self.root / 'general/knowledge/README.md'
        path.parent.mkdir(parents=True)
        path.write_text('## Registry\nUse the catalog.\n\n### Workflow\n' +
                        rule.replace('manual operation', 'manual\noperation') +
                        '\n\n## End\n~~~text\n## Registry\n### Workflow\n' + rule + '\n~~~\n')
        result = review.collect(self.root, [])
        scope, duplicate = result['new']
        self.assertEqual((scope['anchor'], scope['direct_lines'], scope['lines']), ('registry', 3, 7))
        self.assertEqual(scope['nested'], ['workflow'])
        self.assertEqual([loc['line'] for loc in duplicate['locations']], [2, 5])
        self.assertNotIn('earlier manual', json.dumps(result))
        path.write_text('## Registry\n### No separate trigger\n## Workflow\n')
        self.assertEqual(review.collect(self.root, [])['new'], [])

    def test_weekly_summary_requires_repeats_and_does_not_copy_note_names(self):
        folder = self.root / 'personal/usage'
        folder.mkdir()
        self.assertIsNone(review.collect(self.root, [])['weekly'])
        (folder / '2026-11-13.txt').write_text('Knowledge-base access (heuristic):\n'
            'Codex coverage is incomplete; excluded calls are not treated as zero KB access.\n'
            'Most read in full:\n    2x private-name.md\n    1x one.md\n')
        result = review.collect(self.root, [])
        self.assertTrue(result['weekly']['incomplete'])
        signal, = result['new']
        self.assertEqual((signal['line'], signal['count']), (4, 2))
        self.assertNotIn('private-name', json.dumps(result))
        self.assertEqual(review.collect(self.root, result['active'])['new'], [])

    def test_only_reviewed_snapshot_suppresses_existing_findings(self):
        path = self.root / 'AGENTS.md'
        path.write_text('a' * review.AGENTS_MAX_BYTES)
        pending = self.prepare()
        report = json.loads(Path(pending['snapshot']).read_text())
        self.assertEqual(report['instruction_review']['new'][0]['band'], 'near')
        self.assertIn('general/knowledge/README.md', report['instruction_review']['missing'])
        self.assertIsNone(m.read_json(self.data / 'state.json'))
        self.review_note(pending)
        with patch.object(m, 'today', return_value=dt.date(2026, 11, 14)):
            m.complete(self.root, self.data, str(self.note))
        with patch.object(m, 'today', return_value=dt.date(2026, 11, 15)), \
             patch.object(m.subprocess, 'run', return_value=subprocess.CompletedProcess([], 0, '')):
            m.prepare(self.root, self.data)
        new = m.read_json(self.data / 'pending.json')
        self.assertEqual(m.read_json(Path(new['snapshot']))['instruction_review']['new'], [])

    def test_unnecessary_actions_flag_only_positive_closed_observations(self):
        with patch.object(m, 'stamp', return_value='2026-11-13T15:00:00'):
            for name, count, state in [('issue', 2, 'closed'), ('pending', 1, 'open'),
                                       ('none', 0, 'closed'), ('unknown', None, 'closed')]:
                self.record(task_id=name, state=state, unnecessary_actions=count)
        pending = self.prepare()
        flags = m.read_json(Path(pending['snapshot']))['unnecessary_actions']
        self.assertEqual([(i['task_id'], i['count']) for i in flags], [('issue', 2)])
        with patch.object(m, 'stamp', return_value='2026-11-14T15:00:00'):
            self.record(task_id='issue', evidence='new reference only')
            self.record(task_id='pending', state='closed')
        flags = m.snapshot(self.root, dt.date(2026, 11, 14), dt.date(2026, 11, 15))['unnecessary_actions']
        self.assertEqual([i['task_id'] for i in flags], ['pending'])

    def test_review_requires_evidence_and_does_not_complete_on_failure(self):
        pending = self.prepare()
        with self.assertRaises(m.learning.Invalid):
            m.complete(self.root, self.data, str(self.note))
        self.assertTrue((self.data / 'pending.json').exists())
        self.review_note(pending)
        with patch.object(m, 'today', return_value=dt.date(2026, 11, 14)):
            m.complete(self.root, self.data, str(self.note))
            with patch.object(m, 'snapshot', side_effect=AssertionError('already reviewed')):
                m.prepare(self.root, self.data)
        self.assertFalse((self.data / 'pending.json').exists())

    def test_changed_snapshot_cannot_be_acknowledged(self):
        pending = self.prepare()
        self.review_note(pending)
        Path(pending['snapshot']).write_text('{}')
        with self.assertRaises(m.learning.Invalid):
            m.complete(self.root, self.data, str(self.note))

    def test_nonconsecutive_days_use_last_review_boundary(self):
        pending = self.prepare()
        self.review_note(pending)
        with patch.object(m, 'today', return_value=dt.date(2026, 11, 14)):
            m.complete(self.root, self.data, str(self.note))
        with patch.object(m, 'today', return_value=dt.date(2026, 11, 18)), \
             patch.object(m.subprocess, 'run', return_value=subprocess.CompletedProcess([], 0, '')):
            m.prepare(self.root, self.data)
        new = json.loads((self.data / 'pending.json').read_text())
        self.assertEqual(new['start'], '2026-11-14')
        self.assertEqual(new['end_exclusive'], '2026-11-18')

    def test_invalid_values_and_external_sources_do_not_write(self):
        before = self.note.read_bytes()
        with self.assertRaises(m.learning.Invalid):
            self.record(corrections=-1)
        self.assertEqual(before, self.note.read_bytes())
        outside = Path(self.tmp.name) / 'outside.md'
        outside.write_text('# Outside')
        with self.assertRaises(m.learning.Invalid):
            self.record(source=str(outside))
        uncollected = self.root / 'README.md'
        uncollected.write_text('# Not a task log')
        with self.assertRaises(m.learning.Invalid):
            self.record(source=str(uncollected))

    def test_known_result_cannot_be_erased_and_usage_failure_stays_explicit(self):
        self.record(first_result='pass')
        with self.assertRaises(m.learning.Invalid):
            self.record(first_result='unknown')
        with patch.object(m.subprocess, 'run', side_effect=subprocess.TimeoutExpired('usage', 30)):
            m.prepare(self.root, self.data)
        pending = json.loads((self.data / 'pending.json').read_text())
        self.assertIn('unavailable', Path(pending['usage']).read_text())
        self.assertFalse((self.data / 'state.json').exists())

    def test_sync_calls_metrics_even_when_git_already_synced_today(self):
        scripts = self.root / 'general/scripts'
        scripts.mkdir(parents=True)
        for name in ('agnix_update.py', 'agent_lint.py', 'practice_monitor.py'):
            (scripts / name).write_text('')
        (scripts / 'agent_metrics.py').write_text('print("daily analysis pending fixture")\n')
        (self.root / '.last-sync').write_text(dt.date.today().isoformat())
        import os
        result = subprocess.run(['bash', str(SCRIPTS / 'ai-sync.sh')],
                                env=dict(os.environ, AI_ROOT=str(self.root)), capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('daily analysis pending fixture', result.stdout)


if __name__ == '__main__':
    unittest.main()

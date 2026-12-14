"""Behavioral checks for durable, scoped correction evidence."""
import concurrent.futures
import contextlib
import importlib.util
import io
import json
import shlex
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'agent_learning.py'
sys.path.insert(0, str(SCRIPT.parent))
spec = importlib.util.spec_from_file_location('agent_learning', SCRIPT)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
CONDITIONS = ['--when', 'Before choosing a fix', '--exception', 'A different request',
              '--counterexample', 'If asked to implement, make the approved edits']


class LearningTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.root = self.base / 'kb'
        self.target = self.base / 'policy.md'
        self.target.write_text('# Policy\n\nRespect discussion mode.\n')

    def run_cli(self, *args, ok=True):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = m.main(['--root', str(self.root), *args])
        self.assertEqual(code, 0 if ok else 1, err.getvalue())
        return out.getvalue() + err.getvalue()

    def record(self, event='event-1', scope='global', key='discussion', extra=(), kind='explicit'):
        return self.run_cli('record', '--key', key, '--event-id', event, '--scope', scope,
                            '--system', 'agents', '--kind', kind, '--summary', 'Обсуждение',
                            '--expected', 'Ждать разрешения', '--source', 'session:one',
                            *(CONDITIONS if kind in ('explicit', 'inferred') else []), *extra)

    def test_conditions_cover_new_rules_and_legacy_records(self):
        args = ['record', '--key', 'ordinary', '--event-id', 'first', '--scope', 'personal',
                '--system', 'agents', '--kind', 'explicit', '--summary', 'summary',
                '--expected', 'expected', '--source', 'evidence']
        self.assertIn('--when', self.run_cli(*args, ok=False))
        self.assertIn('--counterexample', self.run_cli(*args, *CONDITIONS[:-2], ok=False))
        self.run_cli(*args, *CONDITIONS, '--decision-point', 'proposed a downloader')
        path, rule = m.records(self.root)[0]
        self.assertEqual(rule['occurrences'][0]['decision_point'], 'proposed a downloader')
        self.assertIn('proposed a downloader', self.run_cli('report', '--key', 'ordinary'))
        self.assertIn('counterexample: If asked', self.run_cli('query', '--scope', 'personal', 'approved edits'))
        self.assertIn('history only', self.run_cli('query', '--scope', 'personal', 'downloader'))
        for field in m.CONDITIONS:
            del rule[field]
            del rule['occurrences'][0][field]
        del rule['occurrences'][0]['decision_point']
        path.write_text(m.render(rule))
        self.run_cli('check')
        self.assertIn('unchanged', self.run_cli(*args))
        self.run_cli('resolve', '--key', 'ordinary', '--scope', 'personal', '--decision', 'adopted',
                     '--target', str(self.target), '--source', 'user:approval', *CONDITIONS)
        self.assertIn('when: Before choosing', self.run_cli('query', '--scope', 'personal', 'choosing'))

    def test_effects_are_revision_scoped_and_independent_from_task_success(self):
        self.record(extra=['--target', str(self.target)])
        verify = ['verify', '--scope', 'global', '--key', 'discussion', '--event-id', 'v1',
                  '--source', 'example', '--outcome', 'pass', '--rule-loaded', 'yes']
        self.assertIn('--contrast', self.run_cli(*verify, '--effect', 'helped', ok=False))
        self.run_cli(*verify[:-1], 'unknown', '--effect', 'hurt', '--contrast', 'not isolated', ok=False)
        self.run_cli(*verify[:-1], 'no', '--effect', 'unchanged', '--contrast', 'no change', ok=False)
        evidence = ['--effect', 'confounded', '--contrast', 'The fixture also changed',
                    '--decision-point', 'Checked the candidate before saving']
        self.run_cli(*verify, *evidence)
        self.assertIn('unchanged', self.run_cli(*verify, *evidence))
        self.run_cli(*verify, '--effect', 'unchanged', '--contrast', 'same', ok=False)
        report = self.run_cli('report', '--key', 'discussion')
        self.assertIn('pass: 1', report)
        self.assertIn('confounded=1', report)
        self.assertIn('Checked the candidate', report)
        self.run_cli('resolve', '--scope', 'global', '--key', 'discussion', '--decision', 'adopted',
                     '--source', 'approval', '--expected', 'updated')
        revised = self.run_cli('report', '--key', 'discussion')
        self.assertIn('confounded=0', revised)
        self.assertIn('r1 v1: pass, effect=confounded', revised)
        self.run_cli('report', '--scope', 'personal', ok=False)

    def test_dedup_across_agents_and_cyrillic_retrieval(self):
        self.record(extra=['--agent', 'codex'])
        self.record(extra=['--agent', 'claude'])
        self.record('event-2')
        self.assertEqual(len(m.records(self.root)[0][1]['occurrences']), 2)
        self.assertIn('Обсуждение', self.run_cli('query', 'ОБСУЖДЕНИЕ'))
        self.assertIn('recorded', self.run_cli('query', 'ОБСУЖДЕНИЕ'))

    def test_link_is_reference_only_inferred_never_active(self):
        before = self.target.read_bytes()
        self.record(kind='inferred')
        self.run_cli('link-rule', '--key', 'discussion', '--scope', 'global', '--target', str(self.target))
        self.assertEqual(self.target.read_bytes(), before)
        self.assertIn('[linked;', self.run_cli('query'))
        self.assertNotIn('[active;', self.run_cli('query'))
        self.record(key='explicit', extra=['--target', str(self.target)])
        self.assertIn('[active;', self.run_cli('query'))

    def test_repo_and_task_isolation(self):
        repo = self.base / 'repo'
        repo.mkdir()
        self.record(scope='repo', extra=['--repo', str(repo), '--layer', 'current'])
        self.assertNotIn('Обсуждение', self.run_cli('query'))
        self.assertNotIn('Обсуждение', self.run_cli('query', '--repo', str(self.base / 'other')))
        self.assertIn('Обсуждение', self.run_cli('query', '--repo', str(repo)))
        self.record(key='task', kind='task', extra=['--task-id', 'task-42'])
        self.assertNotIn('task [', self.run_cli('query'))
        self.assertIn('task [', self.run_cli('query', '--task-id', 'task-42'))

    def test_dry_run_creates_nothing_and_preserves_mtime(self):
        self.record(extra=['--dry-run'])
        self.assertFalse(self.root.exists())
        self.record()
        before = {str(p): (p.stat().st_mtime_ns, p.read_bytes()) for p in self.root.rglob('*') if p.is_file()}
        self.record('event-2', extra=['--dry-run'])
        self.run_cli('link-rule', '--scope', 'global', '--key', 'discussion', '--target', str(self.target), '--dry-run')
        self.run_cli('query')
        self.run_cli('report')
        self.run_cli('check')
        after = {str(p): (p.stat().st_mtime_ns, p.read_bytes()) for p in self.root.rglob('*') if p.is_file()}
        self.assertEqual(before, after)

    def test_corruption_is_error_and_missing_is_explicit(self):
        self.assertIn('missing', self.run_cli('query'))
        self.record()
        path = m.records(self.root)[0][0]
        path.write_text('broken')
        for command in ('query', 'report', 'check'):
            self.assertIn('corrupted store', self.run_cli(command, ok=False))

    def test_evaluation_denominator_and_idempotence(self):
        self.record()
        self.assertIn('unknown', self.run_cli('report'))
        for event, outcome in [('e1', 'pass'), ('e2', 'fail'), ('e3', 'not-applicable'), ('e1', 'pass')]:
            self.run_cli('verify', '--key', 'discussion', '--scope', 'global', '--event-id', event,
                         '--source', 'test:case', '--outcome', outcome, '--rule-loaded', 'yes')
        report = self.run_cli('report')
        self.assertIn('applicable tested: 2', report)
        self.assertIn('success rate: 1/2', report)
        self.run_cli('verify', '--key', 'discussion', '--scope', 'global', '--event-id', 'e1',
                     '--source', 'test:case', '--outcome', 'fail', ok=False)

    def test_record_updates_preserve_decision_example(self):
        self.record()
        path = m.records(self.root)[0][0]
        example = '\n## Decision example\n\n[Original case](example.md#decision).\n'
        path.write_text(path.read_text() + example)
        self.run_cli('verify', '--key', 'discussion', '--scope', 'global',
                     '--event-id', 'e1', '--source', 'test:case', '--outcome', 'pass')
        self.assertTrue(path.read_text().endswith(example))
        self.record('event-2')
        self.assertTrue(path.read_text().endswith(example))
        data = m.records(self.root)[0][1]
        self.assertEqual(len(data['evaluations']), 1)
        self.assertEqual(len(data['occurrences']), 2)

    def test_examples_precede_history_and_background_across_pages(self):
        extra = ['--target', str(self.target)]
        self.record(key='startup', extra=extra)
        path = m.records(self.root)[0][0]
        with path.open('a') as out:
            out.write('\n## Decision example\n\nWhen you reopen a source, '
                      '[inspect supplied capabilities](other.md#hidden-url).\n')
        self.record(key='observed', extra=extra)
        self.run_cli('verify', '--key', 'observed', '--scope', 'global', '--event-id', 'pilot',
                     '--source', 'Harness2: reopen a source', '--outcome', 'pass')
        self.record(key='background', extra=extra)
        first = self.run_cli('query', '--limit', '1', 'REOPEN A SOURCE')
        self.assertTrue(first.startswith('startup ['), first)
        self.assertIn(f'{path}#decision-example', first)
        self.assertIn('topical: 1; history only: 1; background globals: 1', first)
        second = self.run_cli('query', '--limit', '1', '--offset', '1', 'reopen a source')
        self.assertTrue(second.startswith('observed ['), second)
        self.assertIn('history only (evaluations)', second)
        self.assertIn('topical: 0; history only: 1', self.run_cli('query', 'Harness2'))
        self.assertIn('topical: 1', self.run_cli('query', 'inspect supplied capabilities'))
        self.assertIn('topical: 0', self.run_cli('query', 'hidden-url'))
        self.assertIn('topical: 1', self.run_cli('query', 'Обсуждение', 'reopen a source'))
        self.assertTrue(self.run_cli('query', 'observed', 'reopen a source').startswith('observed ['))

    def test_example_section_boundaries_and_scope(self):
        self.record(key='case', kind='task', extra=['--task-id', 'a'])
        path = m.records(self.root)[0][0]
        with path.open('a') as out:
            out.write('\n```md\n## Decision example\nfake heading\n```\n'
                      '## Decision example\n### Conditions\nlocal cue\n'
                      '## Other notes\nunrelated cue\n')
        self.assertNotIn('case [', self.run_cli('query', '--task-id', 'b', 'local cue'))
        for term in ('fake heading', 'unrelated cue'):
            self.assertNotIn('case [', self.run_cli('query', '--task-id', 'a', term))
        self.assertIn('case [', self.run_cli('query', '--task-id', 'a', 'local cue'))
        self.run_cli('resolve', '--scope', 'global', '--key', 'case', '--task-id', 'a',
                     '--decision', 'superseded', '--source', 'user:replace')
        self.assertNotIn('case [', self.run_cli('query', '--task-id', 'a', 'local cue'))
        self.assertIn('[superseded;', self.run_cli('query', '--task-id', 'a', '--include-history', 'local cue'))

    def test_history_is_searchable_without_promoting_old_wording(self):
        self.record(scope='personal')
        self.run_cli('resolve', '--key', 'discussion', '--scope', 'personal',
                     '--decision', 'adopted', '--target', str(self.target),
                     '--source', 'revision-note', '--expected', 'Revised behavior')
        past = self.run_cli('query', '--scope', 'personal', 'Ждать разрешения')
        self.assertIn('history only (occurrences)', past)
        self.assertIn('topical: 0; history only: 1', past)
        self.assertIn('history only (decisions)', self.run_cli('query', '--scope', 'personal', 'revision-note'))
        self.assertIn('topical: 1', self.run_cli('query', '--scope', 'personal', 'Revised behavior'))
        self.assertNotIn('discussion [', self.run_cli('query', '--scope', 'current', 'revision-note'))

    def test_scoped_example_and_history_terms_need_the_same_record(self):
        repo = self.base / 'repo'
        self.record(scope='repo', extra=['--repo', str(repo), '--layer', 'personal'])
        path = m.records(self.root)[0][0]
        with path.open('a') as out:
            out.write('\n## Decision example\nCheck inherited\ncapabilities first.\n')
        query = ['query', '--scope', 'personal', '--repo', str(repo)]
        combined = self.run_cli(*query, 'inherited capabilities', 'session:one')
        self.assertIn('history only (occurrences)', combined)
        self.assertIn(f'{path}#decision-example', combined)
        self.assertNotIn('discussion [', self.run_cli(*query, 'inherited capabilities', 'unknown-term'))
        self.assertNotIn('discussion [', self.run_cli('query', '--repo', str(self.base), 'inherited'))
        self.assertNotIn('discussion [', self.run_cli(*query, '--system', 'other', 'capabilities'))

    def test_secret_and_target_rejection(self):
        # Build the synthetic header at runtime so staged-file lint accepts this test.
        private_key_header = '-----BEGIN ' + 'PRIVATE KEY-----'
        for secret in ['Bearer abcdefghijklmnop', 'password=abc123456789', private_key_header]:
            self.run_cli('record', '--key', 'bad', '--event-id', 'bad', '--scope', 'global', '--system', 'agents',
                         '--kind', 'explicit', '--summary', secret, '--expected', 'safe', '--source', 'test', '--dry-run', ok=False)
        self.assertFalse(self.root.exists())
        self.record()
        self.run_cli('link-rule', '--key', 'discussion', '--scope', 'global', '--target', str(self.base / 'missing.md'), ok=False)
        other = self.base / 'script.sh'
        other.write_text('exit 1')
        self.run_cli('link-rule', '--key', 'discussion', '--scope', 'global', '--target', str(other), ok=False)
        self.run_cli('link-rule', '--key', 'discussion', '--scope', 'global', '--target', str(self.target))
        self.target.unlink()
        self.run_cli('check', ok=False)

    def test_machine_records_ignore_human_logs(self):
        folder = self.root / 'personal' / 'knowledge' / 'log'
        folder.mkdir(parents=True)
        human = folder / '2026-10-19-agent-learning-shared-correction-workflow.md'
        human.write_text('# Human work log\n')
        self.record()
        self.assertEqual(human.read_text(), '# Human work log\n')
        self.assertEqual(len(m.records(self.root)), 1)
        self.assertIn('valid: 1', self.run_cli('check'))

    def test_same_rule_distinct_task_identity_and_selector(self):
        self.record(kind='task', extra=['--task-id', 'one'])
        self.record(kind='task', extra=['--task-id', 'two'])
        self.assertEqual(len(m.records(self.root)), 2)
        self.run_cli('link-rule', '--key', 'discussion', '--scope', 'global',
                     '--target', str(self.target), ok=False)
        self.run_cli('link-rule', '--key', 'discussion', '--scope', 'global',
                     '--task-id', 'two', '--target', str(self.target))
        two = [d for _, d in m.records(self.root) if d['task_id'] == 'two'][0]
        self.assertEqual(two['target'], str(self.target))
        self.assertNotIn('canonical: ' + str(self.target), self.run_cli('query', '--task-id', 'one'))

    def test_global_rules_survive_current_scope_system_filter(self):
        self.record()
        self.assertIn('Обсуждение', self.run_cli('query', '--scope', 'current', '--system', 'deployment', 'обсуждение'))
        self.assertNotIn('Обсуждение', self.run_cli('query', '--scope', 'current', '--system', 'deployment', 'нет-совпадения'))
        self.assertFalse((self.root / '.agent-learning.lock').exists())

    def test_resolve_adopt_revise_reject_and_revision_evidence(self):
        self.record(kind='inferred')
        self.run_cli('resolve', '--key', 'discussion', '--scope', 'global', '--decision', 'adopted',
                     '--source', 'user:approval', ok=False)
        self.run_cli('resolve', '--key', 'discussion', '--scope', 'global', '--decision', 'adopted',
                     '--source', 'user:approval', '--target', str(self.target), '--expected', 'New expected behavior')
        self.assertIn('[active; inferred;', self.run_cli('query', 'unrelated-keyword'))
        self.assertIn('New expected behavior', self.run_cli('query'))
        self.run_cli('verify', '--key', 'discussion', '--scope', 'global', '--event-id', 'v1', '--source', 'test:one', '--outcome', 'pass')
        self.run_cli('resolve', '--key', 'discussion', '--scope', 'global', '--decision', 'adopted',
                     '--source', 'user:approval2', '--expected', 'Revised behavior')
        self.assertIn('historical evaluations (excluded): 1', self.run_cli('report'))
        self.assertIn('unknown', self.run_cli('report'))
        self.run_cli('resolve', '--key', 'discussion', '--scope', 'global', '--decision', 'rejected', '--source', 'user:reject')
        self.assertNotIn('discussion [', self.run_cli('query'))
        self.assertIn('[rejected;', self.run_cli('query', '--include-history'))

    def test_missing_target_repair(self):
        self.record(extra=['--target', str(self.target)])
        self.target.unlink()
        self.run_cli('query', ok=False)
        replacement = self.base / 'replacement.md'
        replacement.write_text('# New policy')
        self.run_cli('link-rule', '--key', 'discussion', '--scope', 'global', '--target', str(replacement))
        self.assertIn(str(replacement), self.run_cli('query'))

    def test_changed_event_conflict_and_truncation(self):
        self.record()
        self.run_cli('record', '--key', 'discussion', '--event-id', 'event-1', '--scope', 'global',
                     '--system', 'agents', '--kind', 'explicit', '--summary', 'Changed',
                     '--expected', 'Changed', '--source', 'session:one', ok=False)
        self.record(key='another')
        self.assertIn('showing 1 of 2', self.run_cli('query', '--limit', '1'))

    def test_exact_key_and_task_rules_survive_global_quota(self):
        self.record(key='wanted', extra=['--target', str(self.target)])
        self.record(key='task-match', kind='task', extra=['--task-id', 'one'])
        for i in range(10):
            self.record(key=f'noise-{i}', extra=['--target', str(self.target)])
        out = self.run_cli('query', '--limit', '1', 'WANTED')
        self.assertTrue(out.startswith('wanted ['), out)
        self.assertIn('truncated', out)
        self.assertIn('--offset 1', out)
        command = shlex.split(out.split('truncated; next: ', 1)[1].strip())
        continued = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(continued.returncode, 0, continued.stderr)
        self.assertNotIn('wanted [', continued.stdout)
        self.assertIn('offset 1', continued.stdout)
        out = self.run_cli('query', '--task-id', 'one', '--limit', '1', 'Обсуждение')
        self.assertTrue(out.startswith('task-match ['), out)
        self.assertNotIn('task-match [', self.run_cli('query', '--task-id', 'two'))
        out = self.run_cli('query', '--limit', '1', '--offset', '1', 'wanted')
        self.assertNotIn('wanted [', out)
        self.assertIn('background globals:', out)
        self.run_cli('query', '--offset', '-1', ok=False)

    def test_scoped_match_precedes_background_and_retains_repo_boundaries(self):
        repo = self.base / 'repo'
        repo.mkdir()
        self.record(key='repo-match', scope='repo', extra=['--repo', str(repo), '--layer', 'personal'])
        for i in range(9):
            self.record(key=f'global-{i}', extra=['--target', str(self.target)])
        out = self.run_cli('query', '--scope', 'personal', '--repo', str(repo), '--limit', '1', 'Обсуждение')
        self.assertTrue(out.startswith('repo-match ['), out)
        self.assertNotIn('repo-match [', self.run_cli('query', '--scope', 'current', '--repo', str(repo)))
        self.assertNotIn('repo-match [', self.run_cli('query', '--repo', str(self.base / 'other')))

    def test_inactive_missing_targets_do_not_poison_store(self):
        for decision in ('rejected', 'superseded'):
            key = 'old-' + decision
            self.target.write_text('# Policy')
            self.record(key=key, extra=['--target', str(self.target)])
            self.target.unlink()
            self.run_cli('query', ok=False)
            self.run_cli('resolve', '--key', key, '--scope', 'global',
                         '--decision', decision, '--source', 'user:decision')
            self.run_cli('check')
            self.run_cli('report')
            self.assertNotIn(key + ' [', self.run_cli('query'))
            self.assertIn('[' + decision + ';', self.run_cli('query', '--include-history'))

    def test_concurrent_writers_no_lost_occurrences(self):
        def record(i):
            return subprocess.run([sys.executable, str(SCRIPT), '--root', str(self.root), 'record',
                '--key', 'parallel', '--event-id', f'event-{i}', '--scope', 'global', '--system', 'agents',
                '--kind', 'explicit', '--summary', 'Parallel correction', '--expected', 'Preserve events',
                '--source', 'session:test', *CONDITIONS], capture_output=True, text=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            results = list(pool.map(record, list(range(12)) + list(range(6))))
        self.assertTrue(all(r.returncode == 0 for r in results), '\n'.join(r.stderr for r in results))
        self.assertEqual(len(m.records(self.root)), 1)
        self.assertEqual(len(m.records(self.root)[0][1]['occurrences']), 12)


if __name__ == '__main__':
    unittest.main()

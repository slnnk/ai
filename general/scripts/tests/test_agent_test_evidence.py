"""Real local unittest runs and controlled malformed, stale and overlapping attempts."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import agent_test_evidence as evidence


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src = self.root / 'src'
        self.src.mkdir()
        self.test = self.src / 'test_example.py'
        self.test.write_text("import unittest\nclass Case(unittest.TestCase):\n"
                             "    def test_one(self): pass\n"
                             "    @unittest.skip('fixture')\n    def test_two(self): pass\n")
        self.command = [sys.executable, '-B', '-m', 'unittest', 'discover', '-s', str(self.src)]
        self.state = self.root / 'data'

    def invoke(self, action, counts=(1, 1), cmd=None, expected=0, context='',
               task='experiment', after_attempt=None):
        args = ['--data-dir', str(self.state), action, '--task-id', task]
        if action != 'attempt':
            args += ['--input', str(self.src), '--context', context]
        if action == 'check':
            args += ['--passed', str(counts[0]), '--skipped', str(counts[1])]
            if after_attempt is not None:
                args += ['--after-attempt', after_attempt]
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            code = evidence.main(args if action == 'attempt' else args + ['--'] + (cmd or self.command))
        self.assertEqual(code, expected, output.getvalue())
        return output.getvalue()

    def test_counts_scope_and_skip_are_separate(self):
        self.assertIn('1 passed, 1 skipped', self.invoke('run'))
        self.invoke('check')
        for counts in ((99, 1), (2, 0), (1, 0)):
            self.assertIn('count', self.invoke('check', counts, expected=2))
        narrower = self.command + ['-p', 'test_example.py']
        self.invoke('run', cmd=narrower)
        self.assertIn('different suite', self.invoke('check', expected=2))
        self.invoke('check', cmd=narrower, context='different', expected=2)
        self.invoke('check', cmd=narrower)

    def test_explicit_rerun_checks_the_immediate_attempt_under_the_same_task(self):
        self.invoke('attempt', expected=2)
        self.assertFalse(self.state.exists())
        self.invoke('run')
        previous = self.invoke('attempt').strip()
        self.invoke('run', task='other')
        foreign = self.invoke('attempt', task='other').strip()
        self.assertIn('invalid test attempt ID',
                      self.invoke('check', expected=2, after_attempt='not-an-id'))
        self.assertIn('directly after',
                      self.invoke('check', expected=2, after_attempt=previous))
        self.invoke('check')
        self.assertEqual(self.invoke('attempt').strip(), previous)

        self.invoke('run')
        current = self.invoke('attempt').strip()
        self.assertNotEqual(current, previous)
        self.invoke('check', after_attempt=previous)
        self.assertEqual(self.invoke('attempt').strip(), current)
        for wrong in (current, foreign, '1' * 32):
            self.assertIn('directly after', self.invoke('check', expected=2, after_attempt=wrong))
        self.invoke('run')
        self.invoke('check', expected=2, after_attempt=previous)
        self.invoke('check', after_attempt=current)

    def test_changed_sources_membership_and_unrelated_bookkeeping(self):
        self.invoke('run')
        (self.root / 'notes.md').write_text('recorded result')
        self.invoke('check')
        other = self.src / 'new.py'
        other.write_text('v1')
        self.invoke('check', expected=2)
        self.invoke('run')
        other.write_text('v2')
        self.invoke('check', expected=2)
        other.unlink()
        self.invoke('check', expected=2)

    def test_failed_attempt_supersedes_even_when_inputs_are_restored(self):
        self.invoke('run')
        original = self.test.read_text()
        self.test.write_text(original.replace('one(self): pass', 'one(self): self.fail()'))
        self.invoke('run', expected=1)
        self.test.write_text(original)
        self.assertIn('latest', self.invoke('check', expected=2))
        self.invoke('run')
        self.invoke('check')

    def test_missing_corrupt_or_interrupted_receipt(self):
        self.invoke('check', expected=2)
        self.invoke('run')
        with patch.object(evidence.subprocess, 'run', side_effect=OSError('private data')):
            self.assertNotIn('private data', self.invoke('run', expected=2))
        self.invoke('check', expected=2)
        path, = self.state.rglob('*.json')
        self.assertEqual(json.loads(path.read_text())['status'], 'unfinished')
        path.write_text('{')
        self.invoke('check', expected=2)
        self.invoke('attempt', expected=2)
        self.invoke('run')
        self.invoke('check')

    def test_legacy_receipt_checks_and_can_start_rerun_tracking(self):
        self.invoke('run')
        path, = self.state.rglob('*.json')
        receipt = json.loads(path.read_text())
        receipt.pop('previous_attempt', None)
        path.write_text(json.dumps(receipt))
        self.invoke('check')
        previous = self.invoke('attempt').strip()
        self.invoke('run')
        self.invoke('check', after_attempt=previous)

    def test_changes_during_run_invalidate_result(self):
        self.test.write_text("from pathlib import Path\nPath(__file__).write_text('')\n" + self.test.read_text())
        self.assertIn('changed during run', self.invoke('run', expected=2))
        self.invoke('check', expected=2)

    def test_superseded_writer_does_not_restore_pass(self):
        def finish_late(*args, **kw):
            path, = self.state.rglob('*.json')
            path.write_text('{"attempt":"newer","status":"failed","version":1}')
            return subprocess.CompletedProcess(args, 0, 'Ran 1 test in 0.1s\n\nOK\n')
        with patch.object(evidence.subprocess, 'run', side_effect=finish_late):
            self.assertIn('superseded', self.invoke('run', expected=2))
        self.invoke('check', expected=2)

    def test_receipt_omits_raw_inputs_and_output(self):
        self.invoke('run', context='private context')
        path, = self.state.rglob('*.json')
        for text in ('private context', 'test_example', 'unittest', 'experiment', str(self.root), 'Ran 2 tests'):
            self.assertNotIn(text, path.read_text())

    def test_summary_requires_unambiguous_counts(self):
        self.assertEqual(evidence.summary('pytest', '=== 11 passed, 2 skipped, 1 warning in 0.3s ==='), (11, 2))
        for result in ('99 passed', '1 skipped in 0.2s', '1 passed, 2 deselected in 0.1s',
                       '1 passed in 1.0s\n2 passed in 0.5s', '1 passed, 1 xfailed in 0.2s'):
            self.assertIsNone(evidence.summary('pytest', result))
        for result in ('Ran 0 tests in 0s\nOK', 'OK', 'Ran 3 tests in 1s\nOK (expected failures=1)'):
            self.assertIsNone(evidence.summary('unittest', result))

    def test_no_execution_on_check_or_unrecognized_runner(self):
        with patch.object(evidence.subprocess, 'run') as command:
            self.invoke('check', expected=2)
            self.invoke('run', cmd=['sh', '-c', 'echo fake'], expected=2)
            command.assert_not_called()

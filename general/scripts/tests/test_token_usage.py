"""End-to-end regression fixtures for Codex knowledge-base accounting."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import token_usage as usage
import agent_review


class CodexAccountingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.ai = self.root / 'ai'
        self.notes = self.ai / 'personal/knowledge'
        self.notes.mkdir(parents=True)
        self.note = self.notes / 'example.md'
        self.note.write_text('example\n')
        self.sessions = self.root / 'sessions'
        self.sessions.mkdir()
        self.since = datetime(2026, 10, 7, tzinfo=timezone.utc)
        self.patches = [patch.object(usage, 'CODEX', self.sessions),
                        patch.object(usage, 'CLAUDE', self.root / 'claude'),
                        patch.object(usage, 'AI_ROOT', self.ai)]
        for p in self.patches:
            p.start()
            self.addCleanup(p.stop)

    def write_session(self, events, archived=False):
        base = self.root / 'archived_sessions' if archived else self.sessions
        base.mkdir(exist_ok=True)
        path = base / ('archive.jsonl' if archived else 'active.jsonl')
        path.write_text('\n'.join(json.dumps(e) for e in events) + '\n')

    def event(self, payload, date='2026-10-08T12:00:00Z', typ='response_item'):
        return {'timestamp': date, 'type': typ, 'payload': payload}

    def call(self, cmd, cid='call1'):
        return self.event({'type': 'function_call', 'name': 'functions.exec_command',
                           'call_id': cid, 'arguments': json.dumps({'cmd': cmd})})

    def test_direct_calls_decode_json_resolve_cwd_and_deduplicate(self):
        meta = self.event({'cwd': str(self.notes)}, '2026-10-01T00:00:00Z', 'session_meta')
        call = self.call('cat example.md')
        self.write_session([meta, dict(self.call('cat example.md', 'old'), timestamp='2026-10-01T00:00:00Z'), call, call])
        calls = list(usage.codex_tool_calls(self.since))
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0][2], {'command': 'cat example.md', 'cwd': str(self.notes)})
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            stats = usage.kb_report(self.since)
        self.assertEqual(stats['codex']['full'], 1)
        self.assertEqual(stats['codex']['full_bytes'], self.note.stat().st_size)
        self.assertIn('1 direct calls', output.getvalue())

    def test_nested_wrapper_reports_distinct_reads_and_ignores_literal_paths(self):
        source = ('await tools.exec_command({cmd: ' + json.dumps('cat ' + str(self.note)) + '});\n'
                  'await tools.exec_command({cmd: ' + json.dumps("sed -n '1,2p' " + str(self.note)) + '});\n'
                  'await tools.exec_command({cmd: ' + json.dumps('echo cat ' + str(self.note)) + '});')
        self.write_session([self.event({'type': 'custom_tool_call', 'name': 'functions.exec', 'input': source})], archived=True)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            stats = usage.kb_report(self.since)
        self.assertEqual(stats['codex']['full'], 1)
        self.assertEqual(stats['codex']['partial'], 1)
        self.assertEqual(stats['codex']['full_bytes'], self.note.stat().st_size)
        self.assertIn('3 static calls', output.getvalue())

    def test_patch_tool_arguments_are_not_read_commands(self):
        self.write_session([self.event({'type': 'custom_tool_call', 'name': 'functions.apply_patch',
                                       'input': 'cat ' + str(self.note)})])
        self.assertEqual(list(usage.codex_tool_calls(self.since)), [])

    def test_unavailable_parser_is_visible_and_direct_calls_survive(self):
        self.write_session([self.call('cat ' + str(self.note)),
                            self.event({'type': 'custom_tool_call', 'name': 'functions.exec', 'input': 'some_js'})])
        result = {'calls': [], 'exec_nodes': 0, 'unresolved': 0, 'parse_error': 0, 'unavailable': 1}
        output = io.StringIO()
        with patch.object(usage, 'extract_shell_calls', return_value=[result]), contextlib.redirect_stdout(output):
            stats = usage.kb_report(self.since)
        self.assertEqual(stats['codex']['full'], 1)
        self.assertIn('1 wrappers unavailable', output.getvalue())
        self.assertIn('coverage is incomplete', output.getvalue())

    def test_claude_read_classification_unchanged(self):
        self.assertEqual(usage.classify('Read', {'file_path': str(self.note)})[0], 'full')
        self.assertEqual(usage.classify('Read', {'file_path': str(self.note), 'limit': 3})[0], 'partial')

    def report(self, events):
        self.write_session(events)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            stats = usage.kb_report(self.since)
        return stats, out.getvalue()

    def read(self, i, body='private text', command=None, code=0, wrapper=False):
        cid = str(i)
        command = command or 'cat ' + str(self.note)
        call = self.call(command, cid)
        if wrapper:
            call = self.event(dict(type='custom_tool_call', name='functions.exec', call_id=cid,
                                   input='await tools.exec_command({cmd:' + json.dumps(command) + '})'))
        if body is None:
            return [call]
        result = json.dumps(dict(output=body, metadata={'exit_code': code}))
        return [call, self.event(dict(type='custom_tool_call_output' if wrapper else 'function_call_output',
                                      call_id=cid, output=result))]

    def test_interleaved_reads_and_batched_wrapper_results(self):
        events = (self.read(1, wrapper=True) + self.read(2, command='pwd') + self.read(3)
                  + self.read(4, wrapper=True) + self.read(5))
        stats, output = self.report(events)
        self.assertEqual(stats['codex']['repeated'], 1)
        self.assertEqual(stats['codex']['observed_reads'], 4)
        self.assertNotIn('private text', output)
        self.assertIn('codex repeated KB read groups: 1', output)

    def test_scoped_cd_and_multi_command_wrapper(self):
        events = sum((self.read(i, command=f'cd {self.notes} && cat -- example.md')
                      for i in range(3)), [])
        call, result = self.read(4, 'x' * 41000, wrapper=True)
        call['payload']['input'] += ';await tools.exec_command({cmd:"pwd"})'
        stats, output = self.report(events + [call, result])
        self.assertEqual(stats['codex']['repeated'], 1)
        self.assertEqual(stats['codex']['large'], 0)
        self.assertIn('1 multi-command wrappers', output)

    def test_breaks_on_changed_partial_failed_or_missing_read(self):
        for middle in (self.read(3, 'changed'), self.read(3, code=1), self.read(3, body=None),
                       self.read(3, command='head -1 ' + str(self.note)),
                       [self.event({'type': 'message', 'role': 'user'})],
                       [self.event({}, typ='compacted')],
                       [self.event({'type': 'custom_tool_call', 'name': 'apply_patch', 'call_id': 'edit'})]):
            events = self.read(1) + self.read(2) + middle + self.read(4) + self.read(5)
            stats, _ = self.report(events)
            self.assertEqual(stats['codex']['repeated'], 0, middle)

    def test_truncated_or_unknown_output_is_never_an_identical_read(self):
        for body in ('Warning: truncated output', '... 162 tokens truncated ...', '<persisted-output>'):
            stats, report = self.report(sum([self.read(i, body) for i in range(3)], []))
            self.assertEqual(stats['codex']['incomplete_reads'], 3)
            self.assertEqual(stats['codex']['repeated'], 0)
            self.assertIn('coverage is incomplete', report)
        events = self.read(1) + self.read(2) + self.read(3)
        events[-1]['payload']['output'] = 'private text'
        self.assertEqual(self.report(events)[0]['codex']['repeated'], 0)

    def test_text_result_ignores_variable_timing_and_duplicate_output(self):
        events = []
        for i in range(3):
            call, result = self.read(i)
            result['payload']['output'] = f'Process exited with code 0\nWall time: {i}s\nOutput:\nhello'
            events.extend([call, result, result])
        stats, _ = self.report(events)
        self.assertEqual((stats['codex']['repeated'], stats['codex']['outputs']), (1, 3))

    def test_session_boundary_limits_repeats(self):
        self.write_session(self.read(1) + self.read(2), archived=True)
        stats, _ = self.report(self.read(1) + self.read(2))
        self.assertEqual(stats['codex']['observed_reads'], 4)
        self.assertEqual(stats['codex']['repeated'], 0)

    def test_size_boundary_privacy_and_daily_review(self):
        events = self.read(1) + self.read(2) + self.read(3)
        events += self.read(4, 'x'*40000, 'echo small') + self.read(5, 'я'*40001, 'echo big')
        stats, output = self.report(events)
        self.assertEqual(stats['codex']['large'], 1)
        self.assertIn('max chars: 40001', output)
        self.assertNotIn('яяя', output)
        folder = self.ai / 'personal/usage'
        folder.mkdir()
        (folder/'2026-10-10.txt').write_text(output)
        result = agent_review.collect(self.ai, [])
        self.assertEqual({i['kind'] for i in result['new']},
                         {'full-reads', 'repeated-reads', 'large-results'})
        self.assertNotIn('example.md', json.dumps(result))
        self.assertFalse(agent_review.collect(self.ai, result['active'])['new'])

    def test_claude_reads_and_bash_output(self):
        project = self.root/'claude'
        project.mkdir()
        events = []
        for i in range(4):
            name, inp = ('Read', {'file_path': str(self.note)}) if i < 3 else ('Bash', {'command': 'pwd'})
            request = dict(type='tool_use', name=name, id=str(i), input=inp)
            result = dict(type='tool_result', tool_use_id=str(i), content='private text' if i < 3 else 'x'*41000)
            for kind, item in [('assistant', request), ('user', result)]:
                events.append(json.dumps(dict(type=kind, timestamp='2026-10-08T12:00:00Z',
                                              cwd=str(self.ai), message=dict(content=[item]))))
        (project/'session.jsonl').write_text('\n'.join(events))
        stats, report = self.report([])
        self.assertEqual((stats['claude']['repeated'], stats['claude']['large']), (1, 1))
        self.assertNotIn('private text', report)


if __name__ == '__main__':
    unittest.main()

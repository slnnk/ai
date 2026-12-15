"""Advisory counters for matched local calls and results. Do not retain output text."""
from dataclasses import dataclass
from hashlib import sha256
import json
import re

from token_usage_kb import classify_command, pathresolve, shell_groups


LARGE_CHARS = 40000
TRUNCATED = re.compile(r'output (?:was )?truncated|truncated output|tokens truncated|'
                       r'<persisted-output>|\[\.\.\. (?:omitted|truncated)|\ufffd', re.I)


def decode(value, success):
    """Strip variable shell envelopes before comparing bytes, never guess exit 0."""
    if isinstance(value, list):
        if not all(isinstance(v, dict) and isinstance(v.get('text'), str) for v in value):
            return '', False
        value = '\n'.join(v['text'] for v in value)
    if not isinstance(value, str):
        return '', False
    truncated = TRUNCATED.search(value)
    if success is None:
        # Codex stores both legacy JSON and textual execution summaries.
        if value.startswith('Script completed') and '\nOutput:\n' in value:
            value = value.partition('\nOutput:\n')[2]
        if value.startswith('{'):
            try:
                data = json.loads(value)
            except (ValueError, RecursionError):
                data = {}
            if isinstance(data, dict) and isinstance(data.get('output'), str):
                meta = data.get('metadata')
                code = meta.get('exit_code') if isinstance(meta, dict) else data.get('exit_code')
                success = type(code) is int and code == 0
                value = data['output']
        else:
            header, sep, body = value.partition('\nOutput:\n')
            if sep:
                success = bool(re.search(r'^(?:Process exited with code |Exit code: )0\s*$', header, re.M))
                success = success and not TRUNCATED.search(header)
                value = body
    return value, bool(success and value and not truncated and not TRUNCATED.search(value))


@dataclass
class Observation:
    target: str
    shell: bool
    time: str
    digest: bytes = None
    size: int = 0


class Signals:
    def __init__(self, stats, root, home):
        self.stats = stats
        self.root, self.home = str(root), str(home)
        self.pending = {}
        self.events = []

    def boundary(self):
        self.stats['unmatched'] += len(self.pending)
        self.pending.clear()
        if self.events and self.events[-1] is not None:
            self.events.append(None)

    def target(self, command, cwd):
        """None breaks continuity, empty string is a harmless intervening call."""
        if not isinstance(command, str) or not isinstance(cwd, str):
            return None
        if 'cat' not in command and command.strip() not in ('pwd', 'date', 'true'):
            return None
        groups = shell_groups(command)
        if (len(groups) == 2 and len(groups[0][0]) == 2 and groups[0][0][0] == 'cd'
                and groups[0][1].strip() == '&&'):
            # Only a successful cd can precede this read. Let the shared parser
            # resolve the original command, including its working directory.
            if not pathresolve(groups[0][0][1], cwd, self.home):
                return None
            groups = groups[1:]
        if len(groups) != 1:
            return None
        tokens, sep = groups[0]
        if not tokens or sep.strip() not in ('', ';'):
            return None
        if tokens in (['pwd'], ['date'], ['true']):
            return ''
        operands = tokens[2:] if tokens[1:2] == ['--'] else tokens[1:]
        if tokens[0].split('/')[-1] != 'cat' or len(operands) != 1 or operands[0].startswith('-'):
            return None
        entries = classify_command(command, cwd, self.root, self.home)
        return entries[0][1] if len(entries) == 1 and entries[0][0] == 'full' else None

    def start(self, cid, target, timestamp, shell=True):
        # Replay calls in request order. The JS batch may resolve the target
        # after the matching result has been read. Missing results break runs.
        # Keep a time pointer for review, never a command, model reply or arguments.
        pointer = timestamp[:19] if re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d', timestamp[:19]) else ''
        ref = Observation(target, shell, pointer)
        if not isinstance(cid, str) or not cid:
            self.boundary()
            self.stats['unmatched'] += 1
        else:
            self.pending[cid] = ref
            self.events.append(ref)
        return ref

    def output(self, cid, value, success=None):
        if not isinstance(cid, str) or cid not in self.pending:
            return
        ref = self.pending.pop(cid)
        body, complete = decode(value, success)
        ref.size = len(body)
        if complete and ref.target != '':
            ref.digest = sha256(body.encode('utf-8', 'replace')).digest()

    def finish(self):
        self.boundary()
        runs = {}
        for event in self.events:
            if event is None:
                runs.clear()
                continue
            if event.shell and event.size:
                self.stats['outputs'] += 1
                if event.size > LARGE_CHARS:
                    self.stats['large'] += 1
                    if event.size > self.stats['largest_chars']:
                        self.stats['largest_chars'] = event.size
                        self.stats['largest_time'] = event.time
            path, digest = event.target, event.digest
            if path is None:
                runs.clear()
            elif path:
                if digest is None:
                    self.stats['incomplete_reads'] += 1
                    runs.pop(path, None)
                    continue
                self.stats['observed_reads'] += 1
                previous, count = runs.get(path, (None, 0))
                count = count + 1 if digest == previous else 1
                runs[path] = (digest, count)
                if count == 3:
                    self.stats['repeated'] += 1
                    self.stats.setdefault('repeat_time', event.time)
        self.events.clear()


def report(stats):
    print(f'Advisory results (3+ identical full KB reads, command output over {LARGE_CHARS} characters):')
    for agent in ('claude', 'codex'):
        s = stats[agent]
        print(f"  {agent} repeated KB read groups: {s['repeated']} (matched full reads: {s['observed_reads']})")
        print(f"  {agent} large command results: {s['large']} (observed: {s['outputs']}, max chars: {s['largest_chars']})")
        if s.get('repeat_time'):
            print(f"    Example third read at {s['repeat_time']} (session clock)")
        if s.get('largest_time'):
            print(f"    Largest flagged return at {s['largest_time']} (session clock)")
        if s['incomplete_reads'] or s['unmatched'] or s['ambiguous']:
            print(f"  {agent} result coverage is incomplete: {s['incomplete_reads']} uncertain reads, "
                  f"{s['unmatched']} unmatched calls, {s['ambiguous']} multi-command wrappers")
    print('Review intent before treating any signal as waste. Character counts do not measure token savings.')

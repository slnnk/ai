#!/usr/bin/env python3
"""Run a trusted local unittest/pytest command or check a claim against its latest run.

Use the same task ID across attempts, even for subsets. Run and check require
the exact command after -- and explicit inputs including tests and sources.
Use attempt before a rerun and check --after-attempt to verify the new run.
No shell, transcript inspection, stored commands, source text or test logs.
"""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import uuid

from agent_metrics import digest, fingerprint, learning, stamp


def suite(command):
    if not command:
        raise ValueError('supply the test command after --')
    name = Path(command[0]).name
    if re.fullmatch(r'py(?:\.?test)', name):
        return 'pytest'
    if re.fullmatch(r'python[0-9.]*', name):
        args = command[1:]
        while args and args[0] in ('-B', '-I', '-u', '-E', '-s'):
            args = args[1:]
        if args[:2] in (['-m', 'unittest'], ['-m', 'pytest']):
            return args[1]
    raise ValueError('expected python -m unittest, python -m pytest or pytest')


def inputs(paths):
    """Include directory membership. Never silently omit unreadable inputs."""
    entries = {}

    def add(path):
        if path.is_file():
            entries[str(path)] = (str(path.resolve(strict=True)), digest(path))
        elif path.is_dir() and not path.is_symlink():
            entries[str(path)] = 'directory'
            for child in path.iterdir():
                if child.name not in ('.git', '__pycache__', '.pytest_cache') and child.suffix != '.pyc':
                    add(child)
        else:
            raise ValueError('missing or unsupported test input')

    for path in paths:
        add(path.expanduser().absolute())
    return fingerprint(entries)


def summary(runner, output):
    """Accept a single unambiguous successful summary. Never infer passes from exit 0."""
    output = re.sub(r'\x1b\[[0-9;]*m', '', output)
    if runner == 'unittest':
        matches = re.findall(r'^Ran (\d+) tests? in [0-9.]+s\s+OK(?: \(skipped=(\d+)\))?\s*$',
                             output, re.M)
        if len(matches) != 1 or len(re.findall(r'^Ran \d+ tests? in ', output, re.M)) != 1:
            return None
        total, skipped = matches[0]
        passed, skipped = int(total) - int(skipped or 0), int(skipped or 0)
    else:
        matches = re.findall(r'^=*[ \t]*((?:\d+ [a-z]+)(?:, \d+ [a-z]+)*) in [0-9.]+s'
                             r'(?: \([\d:]+\))?[ =\t]*$', output, re.M)
        if len(matches) != 1:
            return None
        counts = {}
        for item in matches[0].split(', '):
            number, label = item.split()
            if label in counts or label not in ('passed', 'skipped', 'warning', 'warnings'):
                return None
            counts[label] = int(number)
        passed, skipped = counts.get('passed', 0), counts.get('skipped', 0)
    return (passed, skipped) if passed > 0 else None


def identity(command, context):
    executable = shutil.which(command[0])
    if not executable:
        raise ValueError('test runner unavailable')
    return fingerprint([str(Path.cwd()), command, executable, digest(Path(executable)),
                        context, os.environ.get('PYTEST_ADDOPTS'), os.environ.get('PYTHONPATH')])


def save(path, data):
    learning.atomic_write(path, json.dumps(data, sort_keys=True) + '\n')


def attempt_id(value):
    if not isinstance(value, str) or re.fullmatch(r'[0-9a-f]{32}', value) is None:
        raise ValueError('invalid test attempt ID')
    return value


def receipt_attempt(path):
    receipt = json.loads(path.read_text())
    if not isinstance(receipt, dict) or receipt.get('version') != 1:
        raise ValueError('invalid test receipt')
    return attempt_id(receipt.get('attempt'))


def run(path, args, command):
    # Invalidate first, including on launch errors and interruption. Never hold
    # a writer lock across a subprocess or let an older run replace a newer one.
    receipt = dict(version=1, attempt=uuid.uuid4().hex, started=stamp(), status='unfinished')
    with learning.locked(path):
        try:
            receipt['previous_attempt'] = receipt_attempt(path)
        except (FileNotFoundError, ValueError):
            pass
        save(path, receipt)
    runner = suite(command)
    receipt.update(command=identity(command, args.context), inputs=inputs(args.input))
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, errors='replace')
    print(result.stdout, end='')
    receipt.update(exit=result.returncode, finished=stamp())
    counts = summary(runner, result.stdout)
    if result.returncode:
        receipt['status'] = 'failed'
    elif not counts:
        receipt['status'] = 'unverified summary'
    elif receipt['inputs'] != inputs(args.input) or receipt['command'] != identity(command, args.context):
        receipt['status'] = 'changed during run'
    else:
        receipt.update(status='verified', passed=counts[0], skipped=counts[1])
    with learning.locked(path):
        if json.loads(path.read_text())['attempt'] != receipt['attempt']:
            raise ValueError('superseded by a newer test attempt')
        save(path, receipt)
    if receipt['status'] != 'verified':
        print('test-evidence: ' + receipt['status'], file=sys.stderr)
        return result.returncode if result.returncode > 0 else 2
    return report(receipt)


def report(receipt):
    print(f"test-evidence: verified {receipt['passed']} passed, {receipt['skipped']} skipped")
    return 0


def check(path, args, command):
    suite(command)
    with learning.locked(path):
        receipt = json.loads(path.read_text())
        if not isinstance(receipt, dict) or receipt.get('version') != 1:
            raise ValueError('invalid test receipt')
        if receipt.get('status') != 'verified' or receipt.get('exit') != 0:
            raise ValueError('latest test attempt is not verified')
        if args.after_attempt is not None:
            previous = attempt_id(args.after_attempt)
            if (attempt_id(receipt.get('attempt')) == previous
                    or receipt.get('previous_attempt') != previous):
                raise ValueError('no verified rerun directly after the supplied attempt')
        if receipt['command'] != identity(command, args.context):
            raise ValueError('different suite, selection or execution context')
        if receipt['inputs'] != inputs(args.input):
            raise ValueError('stale test result: inputs changed')
        if (type(receipt['passed']) is not int or type(receipt['skipped']) is not int
                or receipt['passed'] <= 0 or receipt['skipped'] < 0):
            raise ValueError('invalid test counts')
        if (args.passed, args.skipped) != (receipt['passed'], receipt['skipped']):
            raise ValueError('claimed pass or skip count differs from the latest run')
        return report(receipt)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-dir', type=Path, default=Path.home() / 'ai-data/agent-metrics')
    commands = parser.add_subparsers(dest='action', required=True)
    attempt = commands.add_parser('attempt', help='read the latest attempt ID before a rerun')
    attempt.add_argument('--task-id', required=True)
    for action in ('run', 'check'):
        p = commands.add_parser(action)
        p.add_argument('--task-id', required=True)
        p.add_argument('--input', action='append', type=Path, required=True,
                       help='file or directory affecting the test, repeat as needed')
        p.add_argument('--context', default='', help='additional non-secret test conditions')
        if action == 'check':
            p.add_argument('--passed', type=int, required=True)
            p.add_argument('--skipped', type=int, required=True)
            p.add_argument('--after-attempt', help='require a verified run immediately after this attempt')
        p.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    if not args.task_id.strip():
        parser.error('empty task ID')
    path = args.data_dir.expanduser().resolve() / 'tests' / (fingerprint(args.task_id) + '.json')
    try:
        if args.action == 'attempt':
            print(receipt_attempt(path))
            return 0
        command = args.command[1:] if args.command[:1] == ['--'] else args.command
        return (run if args.action == 'run' else check)(path, args, command)
    except (OSError, KeyError, TypeError, RuntimeError, ValueError) as error:
        reason = str(error) if type(error) is ValueError else 'unavailable or invalid test evidence'
        print('test-evidence: ' + reason, file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())

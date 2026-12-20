#!/usr/bin/env python3
"""Check two local launch specifications before a model experiment.

The CLI checks and records only. Use run_pair in a trusted experiment driver
to dispatch the exact snapshots that passed. No commands come from the files.
Use check_evaluation to check a changed evaluator on saved cases before a batch.
"""
import argparse
from collections.abc import Mapping
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import sys
from typing import Callable

import agent_metrics as metrics


class Blocked(ValueError):
    """No launch has been authorized by this check."""


EVALUATION_OUTCOMES = ('valid', 'missing_required_tool', 'tool_error')
_NO_EVALUATION_CHECK = object()


@dataclass(frozen=True, repr=False)
class EvaluationCheck:
    evaluate: Callable
    cases: Mapping


def check_evaluation(check):
    """Run the actual evaluator on replay data, failing closed before dispatch."""
    if (not isinstance(check, EvaluationCheck) or not callable(check.evaluate)
            or not isinstance(check.cases, Mapping)
            or set(check.cases) != set(EVALUATION_OUTCOMES)):
        raise Blocked('evaluation check requires a callback and valid, missing_required_tool and tool_error cases')
    for expected in EVALUATION_OUTCOMES:
        try:
            actual = check.evaluate(check.cases[expected])
        except Exception:
            raise Blocked(f'evaluation callback failed on {expected} case') from None
        if type(actual) is not str or actual != expected:
            raise Blocked(f'evaluation verdict mismatch on {expected} case')


@dataclass(frozen=True, repr=False)
class Inputs:
    prompt: bytes
    rules: tuple       # ordered, separately injected instruction bytes
    fixtures: tuple    # (logical name, bytes), independent of staging paths
    model: str
    effort: str
    tools: tuple
    settings: tuple    # additional resolved (name, value) pairs

    def hashes(self):
        def digest(data):
            return sha256(data).hexdigest()
        return dict(prompt=digest(self.prompt),
                    rules=metrics.fingerprint([digest(x) for x in self.rules]),
                    fixtures=metrics.fingerprint([(k, digest(v)) for k, v in self.fixtures]),
                    model=metrics.fingerprint(self.model), effort=metrics.fingerprint(self.effort),
                    tools=metrics.fingerprint(self.tools), settings=metrics.fingerprint(self.settings))


def unique_keys(items):
    result = dict(items)
    if len(result) != len(items):
        raise ValueError('duplicate key')
    return result


def load(path, side):
    """Resolve paths from the manifest, reading each input before either launch."""
    path = Path(path)

    def require(ok, field):
        if not ok:
            raise Blocked(f'incomplete: check {side} {field}')

    def text(value):
        return isinstance(value, str) and value and value.strip() == value and '\0' not in value

    def read(name, field):
        require(text(name), field)
        source = path.parent / name
        try:
            data = source.read_bytes() if source.is_file() else None
        except (OSError, ValueError, RuntimeError):
            raise Blocked(f'incomplete: cannot read {side} {field}') from None
        require(data is not None, field)
        if field != 'fixtures':
            require(data.strip(), field)
        return data

    try:
        if not path.is_file():
            raise ValueError('not a file')
        spec = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_keys)
    except (OSError, ValueError, RecursionError):
        raise Blocked(f'incomplete: unreadable or invalid {side} JSON') from None
    require(isinstance(spec, dict), 'manifest')
    for field in metrics.PAIR_FIELDS:
        require(field in spec, field)
    require(set(spec) == set(metrics.PAIR_FIELDS), 'unexpected fields')
    for field in ('model', 'effort'):
        require(text(spec[field]) and spec[field].lower() not in ('unknown', 'default'), field)
    for field in ('tools', 'rules'):
        values = spec[field]
        require(isinstance(values, list) and all(text(v) for v in values), field)
    require(len(set(spec['tools'])) == len(spec['tools']), 'tools')
    for field in ('fixtures', 'settings'):
        values = spec[field]
        require(isinstance(values, dict) and all(text(k) and text(v) for k, v in values.items()), field)
    require(not set(spec['settings']).intersection(metrics.PAIR_FIELDS), 'conflicting settings')
    return Inputs(read(spec['prompt'], 'prompt'),
                  tuple(read(name, 'rules') for name in spec['rules']),
                  tuple((k, read(v, 'fixtures')) for k, v in sorted(spec['fixtures'].items())),
                  spec['model'], spec['effort'], tuple(sorted(spec['tools'])),
                  tuple(sorted(spec['settings'].items())))


def checked_pair(left, right, *, task_id, pair_id, change, root=Path.home() / 'ai'):
    """Fail closed on unexpected differences, missing data or unavailable evidence."""
    if change not in (*metrics.PAIR_FIELDS, 'repeat'):
        raise Blocked('declare one supported change or repeat')

    def record(outcome, reason=''):
        try:
            metrics.record_preflight(Path(root).resolve(), task_id, pair_id, change, outcome)
        except (OSError, ValueError, KeyError, TypeError, RuntimeError):
            prefix = reason + '. ' if reason else ''
            raise Blocked(prefix + 'metrics unavailable: check open task, pair ID, fixed change and log') from None
        if reason:
            raise Blocked(reason)

    try:
        a, b = load(left, 'left'), load(right, 'right')
    except Blocked as error:
        record('incomplete', str(error))
    before, after = a.hashes(), b.hashes()
    delta = {key for key in before if before[key] != after[key]}
    unexpected = delta - {change}
    if unexpected:
        record('unexpected', 'unexpected differences: ' + ', '.join(sorted(unexpected)))
    if not delta and change != 'repeat':
        record('missing', 'declared change missing: ' + change)
    record('pass')
    return a, b


def run_pair(left, right, *, launch, evaluation_check=_NO_EVALUATION_CHECK, **options):
    """Dispatch only after both inputs and the metrics write have passed."""
    a, b = checked_pair(left, right, **options)
    if evaluation_check is not _NO_EVALUATION_CHECK:
        check_evaluation(evaluation_check)
    return launch(a), launch(b)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.home() / 'ai')
    parser.add_argument('--task-id', required=True, help='existing open task in agent_metrics')
    parser.add_argument('--pair-id', required=True, help='stable case ID, reuse on correction')
    parser.add_argument('--change', choices=(*metrics.PAIR_FIELDS, 'repeat'), required=True)
    for name in ('left', 'right'):
        parser.add_argument(name, help='local JSON with prompt, rules, fixtures, model, effort, tools, settings')
    args = parser.parse_args(argv)
    try:
        checked_pair(**vars(args))
    except Blocked as error:
        print('preflight: STOP: ' + str(error), file=sys.stderr)
        return 2
    print('preflight: PASS: ' + args.change)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

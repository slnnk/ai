#!/usr/bin/env python3
"""Task metrics in existing KB notes; daily snapshots and review receipts outside Git.

No model calls, scheduling, transcript copying or automatic policy edits.
record updates one stable task ID; prepare does not mean reviewed.
"""
import argparse
from collections import Counter, defaultdict
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import subprocess

import agent_learning as learning

MARKER = '```agent-task-metrics-json\n'
BLOCK = re.compile(re.escape(MARKER) + r'(.*?)\n```', re.S)
OUTCOMES = ('unknown', 'pass', 'fail')
COUNTS = ('corrections', 'unnecessary_actions', 'critical_events', 'tokens', 'active_seconds')
PAIR_FIELDS = ('prompt', 'rules', 'fixtures', 'model', 'effort', 'tools', 'settings')
PAIR_RESULTS = ('pass', 'missing', 'unexpected', 'incomplete')


def stamp():
    return dt.datetime.now().astimezone().isoformat()


def today():
    return dt.datetime.now().astimezone().date()


def note_path(root, value):
    path = Path(value.split('#', 1)[0]).expanduser()
    path = (path if path.is_absolute() else root / path).resolve(strict=True)
    try:
        path.relative_to(root.resolve())
    except ValueError:
        raise learning.Invalid('source must be within the KB')
    if path.suffix != '.md':
        raise learning.Invalid('source must be an existing Markdown note within the KB')
    if path.parent not in [(root / layer / 'knowledge/log').resolve() for layer in ('personal', 'current')]:
        raise learning.Invalid('source must be an existing personal/current task log')
    return path


def validate(data):
    if not isinstance(data, dict):
        raise learning.Invalid('task metrics must be an object')
    if data.get('version') != 1 or not re.fullmatch(r'[a-zA-Z0-9_.:-]{1,160}', data.get('task_id', '')):
        raise learning.Invalid('invalid task metric identity')
    if data.get('state') not in ('open', 'closed') or data.get('first_result') not in OUTCOMES:
        raise learning.Invalid('invalid task state or first result')
    if data.get('final_result') not in (*OUTCOMES, 'partial'):
        raise learning.Invalid('invalid final result')
    for key in COUNTS:
        value = data.get(key)
        if value is not None and (type(value) is not int or value < 0):
            raise learning.Invalid('invalid counter: ' + key)
    for key in ('created', 'updated'):
        dt.datetime.fromisoformat(data[key])
    operations = data.get('operations', {})
    if not isinstance(operations, dict):
        raise learning.Invalid('operations must map names to observation dates')
    for name, observed in operations.items():
        if not learning.SLUG.fullmatch(name) or len(name) > 80:
            raise learning.Invalid('use a short lowercase kebab-case operation name')
        dt.datetime.fromisoformat(observed)
    pairs = data.get('preflight', {})
    if not isinstance(pairs, dict):
        raise learning.Invalid('expected preflight results by pair')
    for key, pair in pairs.items():
        if (not re.fullmatch('[a-f0-9]{24}', key) or not isinstance(pair, dict)
                or set(pair) != {'change', 'first', 'latest'}
                or pair['change'] not in (*PAIR_FIELDS, 'repeat')
                or any(pair[k] not in PAIR_RESULTS for k in ('first', 'latest'))):
            raise learning.Invalid('invalid comparison preflight result')
    if not data.get('evidence'):
        raise learning.Invalid('evidence reference required, including for unknown outcomes')
    learning.reject_secrets(data)


def tasks(root):
    found = {}
    for layer in ('personal', 'current'):
        folder = root / layer / 'knowledge' / 'log'
        if not folder.is_dir():
            raise learning.Invalid('missing task evidence root: ' + str(folder))
        for path in sorted(folder.glob('*.md')):
            text = path.read_text()
            matches = list(BLOCK.finditer(text))
            if text.count(MARKER) != len(matches):
                raise learning.Invalid('unterminated metrics block: ' + str(path))
            for match in matches:
                data = json.loads(match[1])
                validate(data)
                key = data['task_id']
                if key in found:
                    raise learning.Invalid('duplicate task ID: ' + key)
                found[key] = (path, data)
    return found


def register_checkpoint(root, path, data):
    if Path(__file__).with_name("codex_maintenance.py").is_file():
        from codex_maintenance import session_update
        session_update(root, task=(data["task_id"], path, data["state"] == "open"))


def record(root, args):
    path = note_path(root, args.source)
    inventory = tasks(root)
    existing = inventory.get(args.task_id)
    if existing and existing[0].resolve() != path:
        raise learning.Invalid('task already belongs to another note')
    old = existing[1] if existing else None
    data = dict(old) if old else dict(version=1, task_id=args.task_id, created=stamp(),
                                     first_result='unknown', final_result='unknown', state='open',
                                     kind='unknown', model='unknown', session_id='unknown',
                                     **{key: None for key in COUNTS})
    for key in ('state', 'first_result', 'final_result', 'kind', 'model', 'session_id', 'evidence', *COUNTS):
        value = getattr(args, key)
        if value is not None:
            data[key] = value
    added = set(getattr(args, 'operation', None) or ()) - data.get('operations', {}).keys()
    for name in sorted(added):
        if data['state'] != 'closed':
            raise learning.Invalid('record manual operations at task closure')
        data['operations'] = {**data.get('operations', {}), name: stamp()}
    if old and old['first_result'] != 'unknown' and data['first_result'] == 'unknown':
        raise learning.Invalid('do not erase an evidenced first-attempt result')
    if old and old['first_result'] == 'fail' and data['first_result'] != 'fail':
        raise learning.Invalid('retain failed first attempt; record recovery in final_result')
    if old and all(old.get(k) == v for k, v in data.items()):
        register_checkpoint(root, path, old)
        print('agent-metrics: unchanged task ' + args.task_id)
        return
    data['updated'] = stamp()
    if data['state'] == 'closed' and data['unnecessary_actions']:
        if not old or old['state'] != 'closed' or old['unnecessary_actions'] != data['unnecessary_actions']:
            data['unnecessary_since'] = data['updated']
        else:
            data.setdefault('unnecessary_since', old['updated'])
    write_task(path, data, old)
    register_checkpoint(root, path, data)
    print('agent-metrics: recorded task ' + args.task_id)
    if added:
        # Reuse the validated inventory. note_path resolves the current-layer symlink.
        layer = 'personal' if path.parent == (root / 'personal/knowledge/log').resolve() else 'current'
        inventory[args.task_id] = (root / layer / 'knowledge/log' / path.name, data)
        for signal in recurrences(root, inventory, []):
            if signal['layer'] == layer and signal['key'] in added:
                print('agent-metrics: review repeated work: ' + json.dumps(signal))


def write_task(path, data, old):
    validate(data)
    text = path.read_text()
    payload = MARKER + json.dumps(data, indent=2, ensure_ascii=False) + '\n```'
    if old:
        def replace(match):
            current = json.loads(match[1])
            if current['task_id'] != data['task_id']:
                return match[0]
            if current != old:
                raise learning.Invalid('task changed during update')
            return payload
        updated = BLOCK.sub(replace, text)
        if updated == text and data != old:
            raise learning.Invalid('task record disappeared during update')
    else:
        updated = text.rstrip() + '\n\n## Task metrics: ' + data['task_id'] + '\n\n' + payload + '\n'
    learning.atomic_write(path, updated)


def record_preflight(root, task_id, pair_id, change, result):
    """Keep the original and current decision once per logical pair, before dispatch."""
    if not isinstance(pair_id, str) or not pair_id.strip():
        raise learning.Invalid('a stable pair ID is required')
    with learning.locked(root):
        entry = tasks(root).get(task_id)
        if not entry or entry[1]['state'] != 'open':
            raise learning.Invalid('comparison requires an open task')
        path, old = entry
        pairs = dict(old.get('preflight', {}))
        key = fingerprint(pair_id)[:24]
        prior = pairs.get(key)
        if prior and prior['change'] != change:
            raise learning.Invalid('declared change differs for the same pair ID')
        pairs[key] = dict(change=change, first=prior['first'] if prior else result, latest=result)
        if prior != pairs[key]:
            write_task(path, dict(old, preflight=pairs, updated=stamp()), old)


def local_time(value):
    return dt.datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone()


def local_day(value):
    return local_time(value).date()


def recurrences(root, inventory, rules, start=dt.date.min, end=dt.date.max):
    """Review pointers only. Keep the two newest examples and require fresh evidence."""
    signals = []
    manual = defaultdict(list)
    for task_id, (path, task) in inventory.items():
        if task['state'] != 'closed':
            continue
        source = path.relative_to(root)
        for key, observed in task.get('operations', {}).items():
            when = local_time(observed)
            if when.date() < end:
                manual[source.parts[0], key].append((when, task_id, str(source)))
    for (layer, key), cases in sorted(manual.items()):
        cases.sort(reverse=True)
        if len(cases) >= 2 and cases[0][0].date() >= start:
            signals.append(dict(kind='manual-operation', layer=layer, key=key, count=len(cases),
                                examples=[dict(task_id=t, source=p) for _, t, p in cases[:2]]))
    for path, rule in rules:
        if rule['task_id'] or learning.state(rule) != 'active':
            continue
        failures = [event for event in rule['evaluations']
                    if event['revision'] == rule['revision'] and event['outcome'] == 'fail'
                    and local_day(event['at']) < end]
        failures.sort(key=lambda e: local_time(e['at']), reverse=True)
        if len(failures) >= 2 and local_day(failures[0]['at']) >= start:
            signals.append(dict(kind='rule-failure', layer=rule['layer'], scope=rule['scope'],
                                key=rule['key'], revision=rule['revision'], count=len(failures),
                                record=str(path.relative_to(root)),
                                event_ids=[e['event_id'] for e in failures[:2]]))
    return signals


def snapshot(root, start, end):
    inventory = tasks(root)
    selected = [dict(d, source=str(p.relative_to(root))) for p, d in inventory.values()
                if start <= local_day(d['updated']) < end]
    closed = [d for d in selected if d['state'] == 'closed']
    events = []
    rules = learning.records(root)
    for path, rule in rules:
        for event in rule['evaluations']:
            if start <= local_day(event['at']) < end:
                events.append(dict(key=rule['key'], outcome=event['outcome'], at=event['at'],
                                   source=event['source'], rule_loaded=event['rule_loaded'],
                                   cause=event.get('cause', ''), record=str(path.relative_to(root)),
                                   decision_point=event.get('decision_point', ''),
                                   effect=event.get('effect', 'unknown'), contrast=event.get('contrast', ''),
                                   current_revision=event['revision'] == rule['revision']))
    counts = {}
    pairs = [p for d in selected for p in d.get('preflight', {}).values()]
    for key in COUNTS:
        known = [d[key] for d in closed if d[key] is not None]
        counts[key] = dict(total=sum(known) if known else None, assessed=len(known), eligible=len(closed))
    return dict(version=1, generated=stamp(), start=str(start), end_exclusive=str(end),
                tasks=selected, rule_evaluations=events,
                recurrences=recurrences(root, inventory, rules, start, end),
                unnecessary_actions=[dict(task_id=d['task_id'], source=d['source'],
                                          count=d['unnecessary_actions'])
                                     for d in closed if d['unnecessary_actions']
                                     and start <= local_day(d.get('unnecessary_since', d['updated'])) < end],
                summary=dict(recorded_tasks=len(inventory), changed_tasks=len(selected), closed_tasks=len(closed),
                             preflight={k: dict(Counter(p[k] for p in pairs)) for k in ('first', 'latest')},
                             first_result=dict(Counter(d['first_result'] for d in closed)),
                             final_result=dict(Counter(d['final_result'] for d in closed)), counts=counts),
                limits=['Task coverage outside recorded notes is unknown; absence is not success.',
                        'Changed task snapshots are not new independent trials; do not sum daily task counts.',
                        'Rule evaluation events are not unique tasks or independently graded outcomes.',
                        'Counts are evidence-backed agent observations, not automatic semantic judgments.',
                        'Token/time fields are unknown unless attributable evidence was supplied.'])


def digest(path):
    value = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            value.update(chunk)
    return value.hexdigest()


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def file_identity(path):
    path = path.expanduser().absolute()
    if not path.is_file():
        raise learning.Invalid(f'expected a readable regular file: {path}')
    return (str(path), str(path.resolve(strict=True)), digest(path))


def step(root, data_dir, args):
    """Keep one verified receipt per independent, reproducible local step."""
    if not all(value.strip() for value in (args.task_id, args.step, args.context)):
        raise learning.Invalid('task ID, step and context must be nonempty')
    job = fingerprint([str(root.resolve()), args.task_id, args.step])
    receipt = data_dir / 'steps' / (job + '.json')
    shared = [root / name for name in ('AGENTS.md', 'general/knowledge/README.md',
                                      'general/skills/agent-learning/SKILL.md',
                                      'general/skills/agent-learning/references/operations.md')]
    rules = [file_identity(path) if path.exists() else None for path in shared]
    rules.extend(file_identity(path) for path in args.rule)
    inputs = [file_identity(path) for path in args.input]
    outputs = [path.expanduser().absolute() for path in args.output]
    key = fingerprint([job, args.context, inputs, rules, list(map(str, outputs))])
    if args.verified is not None and args.verified != key:
        raise learning.Invalid('step inputs changed since the check; verify again')
    result = None
    if all(path.is_file() for path in outputs):
        result = fingerprint([file_identity(path) for path in outputs])
    if args.verified is not None:
        if not result:
            raise learning.Invalid('cannot save incomplete outputs')
        receipt.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
        learning.atomic_write(receipt, json.dumps(dict(inputs=key, result=result)) + '\n')
        print('step verified')
        return 0
    previous = read_json(receipt, {})
    if result and previous == dict(inputs=key, result=result):
        print('step reusable')
        return 0
    print(f'step needs work; input hash: {key}')
    return 2


def read_json(path, default=None):
    return json.loads(path.read_text()) if path.exists() else default


def observe_daily(data_dir, version=None, fresh=False):
    try:
        if (data_dir / "notice-watch.json").is_file():
            from notice_watch import observe
            observe(data_dir, "daily", {"daily": version} if version else {}, protected=fresh)
    except (OSError, ImportError, SyntaxError):
        pass  # The pilot must not interfere with review delivery.


def prepare(root, data_dir):
    state_path = data_dir / 'state.json'
    state = read_json(state_path, {})
    date = today()
    if state.get('reviewed_on') == str(date):
        observe_daily(data_dir)
        return
    pending = read_json(data_dir / 'pending.json')
    fresh = not pending
    if not pending:
        start = dt.date.fromisoformat(state['end_exclusive']) if state else date - dt.timedelta(days=7)
        if start >= date:
            observe_daily(data_dir)
            return
        report = snapshot(root, start, date)
        from agent_review import collect
        review = collect(root, state.get('reviewed_signals', []))
        report['instruction_review'] = review
        # Optional local pilot. Do not rescan on same-day calls or touch pending evidence.
        if (data_dir / "fact-watch.json").exists():
            try:
                from fact_watch import daily
                facts = daily(root, data_dir)
            except ImportError:
                facts = dict(mode="observation", checks=[], error="observer-unavailable")
            if facts is not None:
                report["fact_observations"] = facts
        report_path = data_dir / ('snapshot-' + str(date) + '.json')
        learning.atomic_write(report_path, json.dumps(report, ensure_ascii=False, indent=2) + '\n')
        # Reuse existing resource accounting; its rolling session cohort is NOT a calendar-day/task total.
        usage_path = data_dir / ('usage-' + str(date) + '.txt')
        try:
            usage = subprocess.run(['python3', '-B', str(root / 'general/scripts/token_usage.py'),
                                    '--days', '7', '--brief'], capture_output=True, text=True, timeout=30)
            usage_text = ('Rolling 7-day session-cohort reference; not the snapshot interval or task cost.\n'
                          + (usage.stdout if usage.returncode == 0 else 'Usage collection unavailable.\n'))
        except (OSError, subprocess.TimeoutExpired):
            usage_text = 'Usage collection unavailable; task cost remains unknown.\n'
        learning.atomic_write(usage_path, usage_text)
        pending = dict(snapshot=str(report_path), sha256=digest(report_path), usage=str(usage_path),
                       start=str(start), end_exclusive=str(date))
        learning.atomic_write(data_dir / 'pending.json', json.dumps(pending, indent=2) + '\n')
        if review['new'] or report.get('unnecessary_actions') or report.get('recurrences'):
            print('agent-metrics: review new evidence in instruction_review.new, '
                  'unnecessary_actions and recurrences before proposing changes.')
    if not Path(pending['snapshot']).is_file() or digest(Path(pending['snapshot'])) != pending['sha256']:
        raise learning.Invalid('pending snapshot missing or changed; do not mark reviewed')
    print('agent-metrics: daily analysis pending: ' + pending['snapshot'])
    print('agent-metrics: usage reference: ' + pending['usage'])
    print('agent-metrics: follow agent-learning Daily metrics; save findings before complete; sha256=' + pending['sha256'])
    observe_daily(data_dir, pending["sha256"], fresh)


def complete(root, data_dir, source):
    pending = read_json(data_dir / 'pending.json')
    if not pending:
        raise learning.Invalid('no pending daily review')
    if digest(Path(pending['snapshot'])) != pending['sha256']:
        raise learning.Invalid('snapshot changed since preparation')
    path = note_path(root, source)
    text = path.read_text()
    if pending['sha256'] not in text or any('\n## ' + h + '\n' not in text for h in ('Findings', 'Actions', 'Limits')):
        raise learning.Invalid('review note must reference snapshot hash and contain Findings, Actions, Limits')
    if len(text.strip()) < 300:
        raise learning.Invalid('review note is empty or incomplete')
    receipt = dict(pending, reviewed_on=str(today()), source=str(path.relative_to(root)), completed=stamp())
    report = read_json(Path(pending['snapshot']))
    if 'instruction_review' in report:
        receipt['reviewed_signals'] = report['instruction_review']['active']
    learning.atomic_write(data_dir / ('review-' + str(today()) + '.json'), json.dumps(receipt, indent=2) + '\n')
    learning.atomic_write(data_dir / 'state.json', json.dumps(receipt, indent=2) + '\n')
    (data_dir / 'pending.json').unlink()
    print('agent-metrics: daily review recorded: ' + str(path))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.home() / 'ai')
    parser.add_argument('--data-dir', type=Path)
    sub = parser.add_subparsers(dest='command', required=True)
    rec = sub.add_parser('record')
    for key in ('task-id', 'source', 'evidence'):
        rec.add_argument('--' + key, required=True)
    rec.add_argument('--state', choices=('open', 'closed'))
    rec.add_argument('--operation', action='append', metavar='KEY',
                     help='manual work worth checking for reuse at closure (repeatable, lowercase kebab-case)')
    rec.add_argument('--first-result', choices=OUTCOMES)
    rec.add_argument('--final-result', choices=(*OUTCOMES, 'partial'))
    for key in ('kind', 'model', 'session-id'):
        rec.add_argument('--' + key)
    for key in COUNTS:
        rec.add_argument('--' + key.replace('_', '-'), type=int)
    check = sub.add_parser('step', help='check a local step or save it after verification')
    for key in ('task-id', 'step', 'context'):
        check.add_argument('--' + key, required=True)
    check.add_argument('--input', type=Path, action='append', required=True)
    check.add_argument('--rule', type=Path, action='append', default=[])
    check.add_argument('--output', type=Path, action='append', required=True)
    check.add_argument('--verified', metavar='INPUT_HASH', help='save checked outputs for the prior input hash')
    repeats = sub.add_parser('recurrences', help='show repeat evidence in one layer, without writing')
    repeats.add_argument('--layer', choices=('personal', 'current'), required=True)
    sub.add_parser('prepare')
    sub.add_parser('status')
    done = sub.add_parser('complete')
    done.add_argument('--source', required=True)
    args = parser.parse_args(argv)
    root = args.root.expanduser().absolute()
    default_data = (Path.home() / 'ai-data/agent-metrics' if root.resolve() == (Path.home() / 'ai').resolve()
                    else root.parent / (root.name + '-metrics'))
    data_dir = args.data_dir or default_data
    try:
        if args.command == 'recurrences':
            signals = recurrences(root, tasks(root), learning.records(root))
            print(json.dumps([s for s in signals if s['layer'] == args.layer], indent=2))
            return 0
        if args.command == 'status':
            print(json.dumps(dict(state=read_json(data_dir / 'state.json'),
                                  pending=read_json(data_dir / 'pending.json')), indent=2))
            return 0
        with learning.locked(root):
            if args.command == 'step':
                return step(root, data_dir, args)
            if args.command == 'record':
                record(root, args)
            elif args.command == 'prepare':
                prepare(root, data_dir)
            else:
                complete(root, data_dir, args.source)
        return 0
    except (learning.Invalid, OSError, ValueError, KeyError, TypeError) as error:
        print('agent-metrics: ERROR: ' + str(error))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())

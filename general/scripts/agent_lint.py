#!/usr/bin/env python3
"""Run report-only agnix after agent configuration changes; cache successful input hashes.

Default scope: shared KB instructions/skills and this machine's Claude/Codex settings.
Additional files/directories may be supplied for repository-local agent instructions.
No installation, model calls, fixes or Git operations. Reports omit source/message text.
Use --check-links CLIENT to verify a full shared KB setup without running agnix.
"""
import argparse
from contextlib import contextmanager
import errno
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

INSTRUCTIONS = {'AGENTS.md', 'AGENTS.override.md', 'CLAUDE.md', 'GEMINI.md'}
EXTENSIONS = {'.md', '.py', '.sh', '.js', '.ts', '.json', '.toml', '.yaml', '.yml', '.txt'}
EXCLUDED = {'.git', '__pycache__', 'node_modules', '.venv', 'venv'}


class LintAccessError(Exception):
    pass


@contextmanager
def lint_access(stage):
    try:
        yield
    except (OSError, ValueError) as error:
        kind = type(error).__name__
        code = errno.errorcode.get(getattr(error, 'errno', None))
        if code:
            kind = f'{kind}/{code}'
        raise LintAccessError(f'{stage} failed ({kind})') from None


def eligible(path):
    return not any(p in EXCLUDED for p in path.parts) and not path.name.startswith('.env')


def walk_files(directory):
    """Prune excluded directories before opening them and surface walk errors."""
    def raise_error(error):
        raise error

    for parent, directories, files in os.walk(directory, onerror=raise_error):
        parent = Path(parent)
        directories[:] = [name for name in directories if eligible(parent / name)]
        for name in files:
            path = parent / name
            if eligible(path):
                yield path


def skill_resources(directory):
    return (path for path in walk_files(directory)
            if path.suffix in EXTENSIONS and path.is_file())


def discover(root, runtime_home, extra):
    """Return watched files and agnix entry points. Skill resources invalidate SKILL.md."""
    watched, entries = set(), {}
    def add(path, lint=True):
        path = Path(path)
        if not eligible(path) or not eligible(path.resolve()):
            raise ValueError('excluded input')
        watched.add(path)
        if lint and path.is_file():
            entries.setdefault((str(path.resolve()), path.name), path)
    kb_files = [path for path in walk_files(root) if path.name in INSTRUCTIONS | {'SKILL.md'}]
    for path in kb_files:
        add(path)
        if path.name == 'SKILL.md':
            for resource in skill_resources(path.parent):
                add(resource, lint=False)
    # Also monitor KB-local configuration/rules, without ever discovering .env files.
    for directory in {root, *(path.parent for path in kb_files if path.name == 'AGENTS.md')}:
        for rel in ['.codex/config.toml', '.claude/settings.json', '.claude/settings.local.json', '.mcp.json']:
            add(directory / rel)
        rules = directory / '.claude/rules'
        if rules.is_dir():
            for path in walk_files(rules):
                if path.suffix == '.md':
                    add(path)
    for rel in ['.codex/AGENTS.md', '.codex/AGENTS.override.md', '.codex/config.toml', '.claude/CLAUDE.md', '.claude/settings.json', '.claude/settings.local.json']:
        add(runtime_home / rel)
    rules = runtime_home / '.claude/rules'
    if rules.is_dir():
        for path in walk_files(rules):
            if path.suffix == '.md':
                add(path)
    # User skill links are settings too. Avoid installed system/plugin catalogs.
    for rel in ['.codex/skills', '.claude/skills', '.agents/skills']:
        directory = runtime_home / rel
        add(directory, lint=False)
        if directory.is_dir():
            for child in directory.iterdir():
                if child.name.startswith('.') or not (child / 'SKILL.md').is_file():
                    continue
                add(child, lint=False)
                add(child / 'SKILL.md')
                for resource in skill_resources(child):
                    add(resource, lint=False)
    add(root / '.agnix.toml', lint=False)
    add(root / 'general/knowledge/README.md', lint=False)
    for name in ['agent_lint.py', 'agnix_update.py', 'ai-sync.sh', 'ai_git_sync.sh',
                 'codex_maintenance.py', 'kb_post_edit.py']:
        add(root / 'general/scripts' / name, lint=False)
    for item in extra:
        path = Path(item).expanduser().absolute()
        if path.is_dir():
            found = False
            for candidate in walk_files(path):
                if candidate.name in INSTRUCTIONS | {'SKILL.md'}:
                    add(candidate)
                    found = True
                    if candidate.name == 'SKILL.md':
                        for resource in skill_resources(candidate.parent):
                            add(resource, lint=False)
            if not found:
                raise ValueError('no instruction or skill files in additional directory')
        elif path.is_file():
            add(path)
        else:
            raise ValueError('additional input does not exist')
    return watched, sorted(entries.values(), key=str)


def discover_with_retry(root, runtime_home, extra):
    try:
        return discover(root, runtime_home, extra)
    except FileNotFoundError:
        # A directory can disappear between enumeration and opening. Restart
        # discovery so the result comes from a complete walk.
        return discover(root, runtime_home, extra)


def snapshot(watched):
    result = {}
    for path in sorted(watched, key=str):
        result[str(path)] = {'sha256': hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None,
                             'link': os.readlink(str(path)) if path.is_symlink() else None}
    return result


def atomic_json(path, data):
    fd, temporary = tempfile.mkstemp(prefix=path.name+'.', dir=str(path.parent))
    try:
        os.fchmod(fd, 0o600)
        with os.fdopen(fd, 'w') as handle:
            json.dump(data, handle, indent=2); handle.write('\n')
        os.replace(temporary, str(path))
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def stale_service_tier_finding(item, root, entries):
    """Recheck service tier warnings independently of the agnix version; fail closed.

    Official Codex schema explicitly includes default and priority:
    https://learn.chatgpt.com/docs/config-schema.json
    Keep every other value, severity and rule under native validation.
    """
    if item.get('rule') != 'CDX-CFG-025' or item.get('level') != 'warning':
        return False
    try:
        try:
            import tomllib
        except ImportError:
            import tomli as tomllib
        path = Path(item['file'])
        if not path.is_absolute():
            path = root / path
        if path.name != 'config.toml' or path.parent.name != '.codex' or path.resolve() not in {p.resolve() for p in entries}:
            return False
        source = path.read_text()
        # A failed parse keeps the native warning, including invalid TOML inputs.
        tomllib.loads(source)
        line = item['line']
        if not isinstance(line, int) or isinstance(line, bool) or line < 1:
            return False
        lines = source.splitlines()
        # Parse the prefix too so text inside a multiline TOML string cannot qualify.
        tomllib.loads('\n'.join(lines[:line-1]))
        return bool(re.fullmatch(r'''\s*service_tier\s*=\s*(["'])(?:default|priority)\1\s*(?:#.*)?''', lines[line-1]))
    except (ImportError, OSError, ValueError, KeyError, TypeError, IndexError):
        return False


def accepted_instruction_finding(item, root):
    """Local exceptions for the shared policy file, never for repository instructions."""
    if item.get('level') != 'info' or item.get('rule') not in {'AGM-004', 'CDX-AG-008'}:
        return False
    try:
        path = Path(item['file'])
        if not path.is_absolute():
            path = root / path
        if path.resolve() != (root / 'AGENTS.md').resolve():
            return False
        # The shared policy intentionally delegates project context to CONTEXT.md.
        if item['rule'] == 'AGM-004':
            return True
        # The root override prevents loading the shared policy twice in Codex.
        return (root / 'AGENTS.override.md').is_file()
    except (OSError, ValueError, KeyError, TypeError):
        return False


def check(args):
    with lint_access('input discovery'):
        watched, entries = discover_with_retry(args.root, args.runtime_home, args.paths)
    with lint_access('linter lookup'):
        managed = args.runtime_home / '.local/share/agnix/current/agnix'
        pinned = args.runtime_home / '.local/share/agnix/v0.59.0/agnix'
        executable = args.agnix or str(managed if managed.is_file() else pinned)
        if not Path(executable).is_file():
            executable = shutil.which(args.agnix or 'agnix')
        if not executable:
            print('agent-lint: NOT CHECKED: agnix missing; install the documented version; retry remains pending')
            return 1
        executable = str(Path(executable).resolve())
    watched.add(Path(executable))
    with lint_access('input read'):
        before = snapshot(watched)
    state_path = args.state_dir / 'success.json'
    try:
        previous = json.loads(state_path.read_text()) if state_path.exists() else None
    except (ValueError, OSError):
        previous = None
    if not args.force and isinstance(previous, dict) and previous.get('schema') == 1 and previous.get('inputs') == before:
        return 0
    if not entries:
        print('agent-lint: NOT CHECKED: no supported inputs')
        return 1
    command = [executable, '--format', 'json'] + [str(p) for p in entries]
    try:
        process = subprocess.run(command, cwd=str(args.root), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                 text=True, timeout=args.timeout)
        raw = json.loads(process.stdout)
        diagnostics = raw['diagnostics']
        if not isinstance(diagnostics, list) or process.returncode not in (0, 1) or not isinstance(raw.get('files_checked'), int) or raw['files_checked'] < 1:
            raise ValueError('invalid result')
        # Never persist raw settings, source snippets or linter messages (may contain secrets).
        safe = []
        corrections = 0
        for item in diagnostics:
            if not isinstance(item, dict) or item.get('level') not in ('error', 'warning', 'info'):
                raise ValueError('unknown diagnostic severity')
            if stale_service_tier_finding(item, args.root, entries):
                corrections += 1
                continue
            if accepted_instruction_finding(item, args.root):
                continue
            safe.append({k: item.get(k) for k in ('level', 'rule', 'file', 'line', 'column')})
        # An executable can exit1 for a crash too; require real diagnostics in that case.
        if process.returncode == 1 and not safe:
            raise ValueError('failed without diagnostics')
    except (subprocess.TimeoutExpired, ValueError, KeyError, TypeError, OSError):
        print('agent-lint: NOT CHECKED: execution/timeout/JSON failure; success state retained; retry pending')
        return 1
    counts = {level: sum(d['level'] == level for d in safe) for level in ('error', 'warning', 'info')}
    report = {'version': raw.get('version'), 'files_checked': raw.get('files_checked'),
              'counts': counts, 'diagnostics': safe, 'exit': process.returncode}
    if corrections:
        report['compatibility_rechecks'] = {'CDX-CFG-025': corrections}
    with lint_access('report write'):
        atomic_json(args.state_dir / 'report.json', report)
    print('agent-lint: {} files; {} errors, {} warnings, {} info; report {}'.format(
        raw['files_checked'], counts['error'], counts['warning'], counts['info'], args.state_dir / 'report.json'))
    if counts['error'] or process.returncode:
        print('agent-lint: findings require review; no successful checkpoint saved; retry pending')
        return 1
    with lint_access('input rediscovery'):
        after_watched, _ = discover_with_retry(args.root, args.runtime_home, args.paths)
    after_watched.add(Path(executable))
    with lint_access('input reread'):
        after = snapshot(after_watched)
    if after != before:
        print('agent-lint: inputs changed during check; no successful checkpoint saved; retry pending')
        return 1
    with lint_access('checkpoint write'):
        atomic_json(state_path, {'schema': 1, 'inputs': before})
    return 0


def check_kb_links(root, home, client):
    runtime = home / ('.' + client)
    instruction = 'AGENTS.md' if client == 'codex' else 'prompt-overlay.md'
    # This skill has a documented direct entry point, even when it is unregistered.
    direct_source = root / 'general/skills/knowledge-review/SKILL.md'
    links = {
        runtime / instruction: root / 'AGENTS.md',
        runtime / 'skills/knowledge-review/SKILL.md': direct_source,
    }
    current = root / 'current'
    if current.is_symlink() and not current.is_dir():
        print(f'FAIL {current}: broken company layer link')
        return 1
    for layer in ('general', 'current'):
        skills = root / layer / 'skills'
        if not skills.exists() and not skills.is_symlink():
            continue
        for skill in sorted(skills.iterdir()):
            source = skill / 'SKILL.md'
            if skill.name.startswith('.') or source == direct_source or not source.is_file():
                continue
            destination = runtime / 'skills' / skill.name / 'SKILL.md'
            if destination in links:
                print('agent-links: ambiguous shared skill: ' + skill.name)
                return 1
            links[destination] = source

    failures = 0
    for destination, source in links.items():
        link = destination.parent if destination.name == 'SKILL.md' else destination
        if not source.is_file():
            status = 'source missing'
        elif link.is_symlink() and not destination.is_file():
            status = 'broken link'
        elif not link.exists():
            if source == direct_source:
                print(f'OK {source}: direct access (optional link absent)')
                continue
            status = 'missing link'
        elif not link.is_symlink():
            status = 'local copy, expected symlink'
        elif destination.resolve() != source.resolve():
            status = 'wrong target'
        else:
            print(f'OK {link}')
            continue
        failures += 1
        expected = source.parent if source.name == 'SKILL.md' else source
        print(f'FAIL {link}: {status} (expected {expected})')
    print(f'agent-links: {len(links) - failures}/{len(links)} valid for {client}')
    return int(bool(failures))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths', nargs='*', help='additional repository files or instruction/skill directories')
    parser.add_argument('--root', type=Path, default=Path(os.environ.get('AI_ROOT', str(Path.home() / 'ai'))))
    parser.add_argument('--runtime-home', type=Path, default=Path.home(), help='override only for isolated tests/other profiles')
    parser.add_argument('--state-dir', type=Path, default=Path(os.environ.get('AI_LINT_STATE_DIR', str(Path.home() / 'ai-data/agnix'))))
    parser.add_argument('--agnix', help='executable override, otherwise managed install, legacy pin, then PATH')
    parser.add_argument('--check-links', choices=('codex', 'jcode'), help='check shared instructions and skill links only')
    parser.add_argument('--force', action='store_true', help='check even if successful input hashes are unchanged')
    parser.add_argument('--timeout', type=float, default=30)
    args = parser.parse_args()
    args.root = args.root.expanduser().absolute()
    args.runtime_home = args.runtime_home.expanduser().absolute()
    args.state_dir = args.state_dir.expanduser().absolute()
    if args.check_links:
        if args.paths:
            parser.error('--check-links does not accept additional paths')
        try:
            return check_kb_links(args.root, args.runtime_home, args.check_links)
        except (OSError, RuntimeError):
            print('agent-links: NOT CHECKED: source or runtime path unreadable')
            return 1
    try:
        with lint_access('state directory setup'):
            args.state_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
        with lint_access('state lock'), (args.state_dir / 'check.lock').open('a') as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                print('agent-lint: NOT CHECKED: another check is running; retry pending')
                return 1
            return check(args)
    except LintAccessError as error:
        print(f'agent-lint: NOT CHECKED: {error}; retry pending')
        return 1


if __name__ == '__main__':
    raise SystemExit(main())

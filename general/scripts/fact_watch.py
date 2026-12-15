#!/usr/bin/env python3
"""Opt-in local fact observation. No network, command execution or KB writes."""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import sys

from agent_learning import atomic_write, locked
from kb_find import markdown_headings

REGISTRY = "fact-watch.json"
PROBES = ("submit-handler", "patch-handler", "fallback-metrics", "fallback-monitor",
          "agentgrep-sha256", "entrypoint-bytes")


def digest(value):
    return hashlib.sha256(value).hexdigest()


def scope(root):
    # A copied receipt is not evidence about another workstation or checkout.
    return digest(json.dumps([os.uname().nodename, str(Path.home()), str(root.resolve())]).encode())


def read_local(root, name):
    path = (root / name).resolve(strict=True)
    path.relative_to(root.resolve())
    if not path.is_file() or path.stat().st_size > 1024 * 1024:
        raise ValueError("invalid input")
    return path.read_bytes()


def evidence_section(root, ref):
    name, _, anchor = ref.partition("#")
    if not re.fullmatch(r"(personal|general)/knowledge/(?:[\w.-]+/)*[\w.-]+\.md", name):
        raise ValueError("expected a local knowledge note")
    if ".." in Path(name).parts or not re.fullmatch(r"[\w-]+", anchor):
        raise ValueError("expected a scoped heading")
    path = (root / name).resolve(strict=True)
    path.relative_to((root / Path(name).parts[0] / "knowledge").resolve())
    lines = read_local(root, name).decode().splitlines()
    headings = list(markdown_headings(lines))
    for index, (start, depth, _, key) in enumerate(headings):
        if key == anchor:
            stop = next((pos for pos, level, _, _ in headings[index+1:] if level <= depth), len(lines))
            body = "\n".join(lines[start:stop]).strip()
            if not any(line.strip() for line in lines[start+1:stop]):
                raise ValueError("empty evidence")
            return body
    raise ValueError("missing heading")


def probe(root, key):
    """Fixed observations, never commands loaded from claims or source material."""
    if key in ("submit-handler", "patch-handler"):
        try:
            import tomllib
        except ImportError:
            import tomli as tomllib
        cfg = tomllib.loads(read_local(root, "personal/codex/config.toml").decode())
        event, script = (("UserPromptSubmit", "codex_maintenance.py") if key == "submit-handler"
                         else ("PostToolUse", "kb_post_edit.py"))
        blocks = cfg.get("hooks", {}).get(event, [])
        # This checks declarations only. It cannot establish runtime hook trust.
        return any(h.get("type") == "command" and re.search(
            r"/general/scripts/" + re.escape(script) + r"""(?=["'\s]|$)""", h["command"])
                   for block in blocks for h in block["hooks"])
    if key in ("fallback-metrics", "fallback-monitor"):
        data = read_local(root, "general/scripts/ai-sync.sh").decode()
        script = "agent_metrics" if key == "fallback-metrics" else "practice_monitor"
        return bool(re.search(r"(?m)^[ \t]*if ! (?:timeout \d+s )?python3 -B general/scripts/"
                              + script + r'\.py --root "\$AI_ROOT" prepare;', data))
    if key == "entrypoint-bytes":
        return len(read_local(root, "AGENTS.md"))
    if key == "agentgrep-sha256":
        path = Path.home() / ".local/bin/agentgrep"
        if path.is_symlink() or not path.is_file() or path.stat().st_size > 32 * 1024 * 1024:
            raise ValueError("unavailable binary")
        with path.open("rb") as stream:
            h = hashlib.sha256()
            for chunk in iter(lambda: stream.read(65536), b""):
                h.update(chunk)
            return h.hexdigest()
    raise ValueError("unknown probe")


def assess(expected, original, current, *, origin_ok=True, same_scope=True, kind="fact"):
    """Compare two independent axes. None means unavailable, never a negative."""
    if kind != "fact" or not same_scope:
        return {"original": "unchecked", "current": "unchecked", "signal": "excluded"}
    def axis(value):
        if value is None or expected is None:
            return "unknown"
        return "match" if type(expected) is type(value) and expected == value else "conflict"
    before = axis(original) if origin_ok else "unknown"
    now = axis(current)
    if "conflict" in (before, now):
        signal = "disputed"
    elif "unknown" in (before, now):
        signal = "inconclusive"
    else:
        signal = "consistent"
    return dict(original=before, current=now, signal=signal)


def valid(key, value):
    if key not in PROBES:
        return False
    if key == "entrypoint-bytes":
        return type(value) is int and value >= 0
    if key == "agentgrep-sha256":
        return isinstance(value, str) and bool(re.fullmatch("[a-f0-9]{64}", value))
    return type(value) is bool


def register(root, state, key, source, expected):
    if not valid(key, expected):
        raise ValueError("invalid expected value")
    if key in state["watches"]:
        raise ValueError("already registered; no automatic rebasing")
    body = evidence_section(root, source)
    proof = digest(body.encode())
    if key in ("agentgrep-sha256", "entrypoint-bytes") and not re.search(
            r"(?<!\w)" + re.escape(str(expected)) + r"(?!\w)", body):
        raise ValueError("the measurement must occur in the cited section")
    observed = probe(root, key)
    if observed != expected:
        raise ValueError("source interpretation disagrees with observation; check before enrolling")
    state["watches"][key] = dict(source=source, section=proof, expected=expected,
                                 original=observed, registered=dt.date.today().isoformat())


def inspect(root, state):
    same = state["scope"] == scope(root)
    rows = []
    for key, watch in sorted(state["watches"].items()):
        if not all(valid(key, watch[field]) for field in ("expected", "original")):
            raise ValueError("malformed watch")
        if not isinstance(watch["source"], str) or not re.fullmatch(
                r"(personal|general)/knowledge/(?:[\w.-]+/)*[\w.-]+\.md#[\w-]+", watch["source"]):
            raise ValueError("invalid observation source")
        issues = []
        current, intact = None, False
        if same:
            try:
                intact = digest(evidence_section(root, watch["source"]).encode()) == watch["section"]
                if not intact:
                    issues.append("evidence-section-changed")
            except (OSError, ValueError, RuntimeError):
                issues.append("evidence-unavailable")
            try:
                current = probe(root, key)
            except (OSError, ValueError, ImportError, AttributeError, LookupError, TypeError, RuntimeError):
                issues.append("probe-unavailable")
        else:
            issues.append("different-environment")
        outcome = assess(watch["expected"], watch["original"], current,
                         origin_ok=intact, same_scope=same)
        rows.append(dict(key=key, source=watch["source"], issues=issues, **outcome))
    return rows


def load(path):
    data = json.loads(path.read_text())
    if (data["version"] != 1 or not isinstance(data["watches"], dict)
            or type(data["enabled"]) is not bool or not data["watches"]):
        raise ValueError("unsupported fact registry")
    return data


def daily(root, data_dir):
    """Keep observation failures visible without blocking the metrics review."""
    path = data_dir / REGISTRY
    if not path.exists():
        return None
    try:
        state = load(path)
        if not state["enabled"]:
            return None
        rows = inspect(root, state)
        # A healthy day needs only a count. Keep the report small on routine prompts.
        return dict(mode="observation", checked=len(rows),
                    checks=[row for row in rows if row["signal"] != "consistent"])
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError) as error:
        return dict(mode="observation", checks=[], error=type(error).__name__)


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path, default=Path.home() / "ai")
    cli.add_argument("--data-dir", type=Path)
    sub = cli.add_subparsers(dest="action", required=True)
    add = sub.add_parser("register", help="Enroll a manually checked local fact")
    add.add_argument("key", choices=PROBES)
    add.add_argument("--source", required=True, help="Local Markdown note with a heading anchor")
    add.add_argument("--expected", required=True, type=json.loads, help="JSON boolean, size or SHA-256 string")
    sub.add_parser("check", help="Compare now without changing the observation baseline")
    sub.add_parser("enable", help="Include checks in new daily snapshots on this PC")
    sub.add_parser("pause", help="Stop collecting without deleting evidence")
    args = cli.parse_args(argv)
    root = args.root.expanduser().resolve()
    directory = args.data_dir or (Path.home() / "ai-data/agent-metrics"
        if root == (Path.home() / "ai").resolve() else root.parent / (root.name + "-metrics"))
    path = directory / REGISTRY
    with locked(root):
        if path.exists():
            state = load(path)
        elif args.action == "register":
            state = dict(version=1, scope=scope(root), enabled=False, watches={})
        else:
            raise ValueError("no local watch registry")
        if args.action == "check":
            print(json.dumps(dict(enabled=state["enabled"], checks=inspect(root, state)), indent=2))
            return
        if args.action != "pause" and state["scope"] != scope(root):
            raise ValueError("different environment")
        if args.action == "register":
            register(root, state, args.key, args.source, args.expected)
        else:
            state["enabled"] = args.action == "enable"
        atomic_write(path, json.dumps(state, sort_keys=True, indent=2) + "\n")
        print("fact-watch:", args.action, len(state["watches"]), "watches, enabled:", state["enabled"])


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, TypeError, ImportError, AttributeError, RuntimeError) as error:
        sys.exit("fact-watch: " + type(error).__name__ + "; check registry, scope and evidence")

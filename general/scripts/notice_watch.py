#!/usr/bin/env python3
"""Measure possible repeats of local review notices. Never decide their delivery."""
import argparse
from collections import Counter
import datetime as dt
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import time

NAME = "notice-watch.json"
WINDOW = 300
RETENTION = 45
CHANNELS = ("daily", "practice", "submit", "stop")
KINDS = {"daily", "weekly", "monthly"}
CATEGORIES = ("first", "repeat", "protected", "unscoped")


def hashed(*parts):
    return hashlib.sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()


def known(versions):
    for kind, version in versions.items():
        if kind not in KINDS or not isinstance(version, str):
            return False
        if kind == "daily":
            if not re.fullmatch("[a-f0-9]{64}", version):
                return False
        else:
            try:
                dt.date.fromisoformat(version)
            except ValueError:
                return False
    return True


def read(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if (data["version"] != 1 or type(data["enabled"]) is not bool
            or not isinstance(data["days"], dict) or not isinstance(data["groups"], dict)):
        raise ValueError("invalid observer state")
    dt.date.fromisoformat(data["since"])
    return data


def write(path, data):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as out:
        try:
            json.dump(data, out, sort_keys=True)
            out.flush()
            os.replace(out.name, path)
        finally:
            Path(out.name).unlink(missing_ok=True)


def record(data, channel, session, versions, protected, now):
    """One event = one emitted review bundle in one channel. Never store its text."""
    if channel not in CHANNELS:
        raise ValueError("unknown notice channel")
    date = dt.datetime.fromtimestamp(now).date()
    day = str(date)
    cutoff = str(date - dt.timedelta(days=RETENTION - 1))
    data["days"] = {d: counts for d, counts in data["days"].items() if cutoff <= d <= day}
    groups = {k: g for k, g in data["groups"].items()
              if g["day"] == day and 0 <= now - g["first"] < WINDOW}
    data["groups"] = groups
    key = hashed(session, channel)
    if not versions:
        groups.pop(key, None)
        return
    if protected or not known(versions):
        category = "protected"
        groups.pop(key, None)
    elif not session:
        category = "unscoped"
    else:
        identity = hashed(versions)
        if key in groups and groups[key]["identity"] == identity:
            category = "repeat"
        else:
            category = "first"
            groups[key] = dict(day=day, first=now, identity=identity)
    counters = data["days"].setdefault(day, {}).setdefault(channel, {})
    counters[category] = counters.get(category, 0) + 1


def observe(directory, channel, versions, *, protected=False, session=None):
    """Best effort. Contention or damaged local state cannot delay or hide a notice."""
    path = directory / NAME
    try:
        if not path.is_file():
            return
        if session is None:
            session = os.environ.get("CODEX_THREAD_ID") or os.environ.get("CODEX_SESSION_ID")
        with (directory / "notice-watch.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            data = read(path)
            if not data["enabled"] or (not versions and not data["groups"]):
                return
            record(data, channel, session, versions, protected, time.time())
            write(path, data)
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        return


def summary(directory, since="", through="9999-12-31"):
    path = directory / NAME
    if not path.is_file():
        return None
    data = read(path)
    totals = Counter()
    channels = {}
    for day, entries in data["days"].items():
        if since <= day <= through:
            for name, counts in entries.items():
                if name in CHANNELS:
                    safe = {k: v for k, v in counts.items() if k in CATEGORIES and type(v) is int}
                    channels.setdefault(name, Counter()).update(safe)
                    totals.update(safe)
    return dict(enabled=data["enabled"], since=max(since, data["since"]), window_seconds=WINDOW,
                retention_days=RETENTION, observed=sum(totals.values()), candidates=totals["repeat"],
                channels=channels)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("enable", "pause", "status"))
    parser.add_argument("--directory", type=Path, default=Path.home() / "ai-data/agent-metrics")
    args = parser.parse_args()
    folder = args.directory
    path = folder / NAME
    if args.action != "status":
        folder.mkdir(parents=True, mode=0o700, exist_ok=True)
        with (folder / "notice-watch.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if path.exists():
                data = read(path)
            elif args.action == "enable":
                data = dict(version=1, enabled=False, since=str(dt.date.today()), days={}, groups={})
            else:
                parser.error("observation is not configured")
            if args.action == "pause":
                data["groups"].clear()
            data["enabled"] = args.action == "enable"
            write(path, data)
    print(json.dumps(summary(folder) or {"enabled": False}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        raise SystemExit("notice-watch: cannot read or update local counters (" + type(error).__name__ + ")")

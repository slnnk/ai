"""Four completed Moscow weeks of local Codex review. Emit references only."""
import argparse
import datetime as dt
import fcntl
import json
from pathlib import Path
import random
import re
import time

ROOT = Path(__file__).resolve().parents[2]
NOTE = ROOT / "personal/knowledge/log/2026-12-20-agents-session-review-pilot.md"
LEASE = ROOT.parent / "ai-data/agent-metrics/session-pilot.lock"
SESSIONS = ROOT.parent / ".codex/sessions"
ZONE = dt.timezone(dt.timedelta(hours=3))
START = dt.date(2026, 12, 21)
WEEK = dt.timedelta(days=7)
LIMITS = {"solo": (6, 2), "soft": (3, 1), "strict": (1, 1)}
SIGNALS = {
    "correction": r"неверно|не так\b|не то\b|ошиб|забыл|я (?:же )?просил|wrong|incorrect|forgot",
    "alternative": r"может (?:быть|стоит)|можно ли|а если|вместо|почему бы|what if|instead|how about",
    "friction": r"зачем|опять|слишком|долго|повтор|проще|again|too slow|simpler",
    "positive": r"отлично|помогло|получилось|сработало|спасибо|worked|thanks",
}


def schedule(today=None, note=NOTE):
    today = today or dt.datetime.now(ZONE).date()
    body = note.read_text() if note.exists() else ""
    for week in range(1, 5):
        end = START + week * WEEK
        if end > today:
            return dict(status="scheduled", week=week, due=str(end))
        if f"<!-- session-pilot:{week}:reviewed -->" not in body.splitlines():
            return dict(status="due", week=week, due=str(end))
    return dict(status="finished")


def busy(week, path=LEASE):
    try:
        return time.time() - path.stat().st_mtime < 3600 and path.read_text() == str(week)
    except FileNotFoundError:
        return False


def reminder():
    try:
        state = schedule()
        if state["status"] == "due" and not busy(state["week"]):
            return (f"Codex session pilot week {state['week']} due. Follow agent-learning "
                    "references/session-pilot.md on this turn after daily metrics.")
    except (OSError, ValueError):
        return "Session pilot status unavailable. Check session_pilot.py status."
    return ""


def claim(week, path=LEASE):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with path.open("a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if busy(week, path):
            return False
        lock.truncate(0)
        lock.write(str(week))
        lock.flush()
        return True


def inspect_session(path, start, end, counts):
    hits, prompts, final, calls = {}, [], 0, 0
    with path.open("rb") as stream:
        for i, raw in enumerate(stream, 1):
            if b'"response_item"' not in raw and b'"session_meta"' not in raw and b'"task_complete"' not in raw:
                continue
            try:
                row = json.loads(raw)
                p = row["payload"]
                if row["type"] == "session_meta":
                    if p.get("parent_thread_id") or "subagent" in str(p.get("source")):
                        counts["subagents"] += 1
                        return
                    continue
                stamp = dt.datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
                if not start <= stamp.astimezone(ZONE).date() < end:
                    continue
                if row["type"] == "event_msg" and p.get("type") == "task_complete":
                    final = i
                if row["type"] != "response_item":
                    continue
                if p.get("type") in ("function_call", "custom_tool_call"):
                    calls += 1
                if p.get("type") != "message":
                    continue
                if p["role"] == "assistant" and p.get("phase") == "final_answer":
                    final = i
                if p["role"] != "user":
                    continue
                text = " ".join(c.get("text", "") for c in p["content"]).strip()
                if not text or text.startswith(("# AGENTS.md", "<environment_context>", "<permissions")):
                    continue
                prompts.append(i)
                for label, pattern in SIGNALS.items():
                    if re.search(pattern, text[:4000], re.I):
                        hits.setdefault(label, i)
            except (ValueError, KeyError, TypeError, AttributeError):
                counts["invalid_events"] += 1
    if prompts:
        if calls >= 30:
            hits["many_calls"] = prompts[-1]
        return dict(session=path.stem[-36:], signals=hits, prompts=len(prompts),
                    calls=calls, last_prompt=prompts[-1], ended=final > prompts[-1])


def select(week, mode, sessions=SESSIONS):
    start = START + (week - 1) * WEEK
    end = start + WEEK
    counts = dict(subagents=0, unreadable=0, invalid_events=0, eligible=0)
    rows = []
    if not sessions.is_dir():
        raise FileNotFoundError("Codex session directory unavailable")
    for path in sorted(sessions.rglob("rollout-*.jsonl")):
        if not re.fullmatch(r"[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}", path.stem[-36:]):
            continue
        try:
            if path.is_symlink() or dt.datetime.fromtimestamp(path.stat().st_mtime, ZONE).date() < start:
                continue
            row = inspect_session(path, start, end, counts)
            if row:
                rows.append(row)
        except OSError:
            counts["unreadable"] += 1
    counts["eligible"] = len(rows)
    rng = random.Random(str(start))
    rng.shuffle(rows)
    limit, n = LIMITS[mode]
    flagged = [r for r in rows if r["signals"]]
    flagged.sort(key=lambda r: len(r["signals"]), reverse=True)
    sample = [r for r in rows if r["ended"] and not r["signals"]]
    return dict(week=week, start=str(start), end_exclusive=str(end), mode=mode,
                counts=counts, flagged=flagged[:limit], controls=sample[:n])


def usage(session, sessions=SESSIONS):
    """Last cumulative counters for one dedicated reviewer, never parent totals."""
    if not re.fullmatch(r"[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}", session):
        raise ValueError("expected a session UUID")
    files = list(sessions.rglob(f"rollout-*-{session}.jsonl"))
    if len(files) != 1 or files[0].is_symlink():
        return None
    last = None
    with files[0].open("rb") as stream:
        for raw in stream:
            if b'"token_count"' not in raw:
                continue
            try:
                row = json.loads(raw)
                p = row["payload"]
                if row["type"] == "event_msg" and p["type"] == "token_count":
                    total = p["info"]["total_token_usage"]
                    last = {key: int(total[key]) for key in
                            ("input_tokens", "cached_input_tokens", "output_tokens", "total_tokens")}
            except (ValueError, KeyError, TypeError):
                continue
    return last


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["status", "start", "usage"])
    parser.add_argument("--session", help="dedicated reviewer's UUID for usage")
    parser.add_argument("--week", type=int, choices=range(1, 5))
    args = parser.parse_args()
    state = schedule()
    if args.action == "usage":
        if not args.session:
            parser.error("usage requires --session")
        state = dict(tokens=usage(args.session))
    elif args.action == "start":
        if state["status"] != "due" or state["week"] != args.week:
            parser.error("specify the due week from status")
        import codex_delegation
        mode = codex_delegation.current_mode()
        if not claim(args.week):
            parser.error("already claimed, retry after one hour if interrupted")
        state = select(args.week, mode)
    print(json.dumps(state))


if __name__ == "__main__":
    main()

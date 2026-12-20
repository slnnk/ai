#!/usr/bin/env python3
"""Select a Codex delegation mode from the ChatGPT weekly Codex allowance."""
import argparse
import fcntl
import json
import math
import os
from pathlib import Path
import selectors
import subprocess
import sys
import tempfile
import time


STATE = Path(__file__).resolve().parents[3] / "ai-data/codex-maintenance/delegation"
MODES = ("strict", "soft", "solo")
WEEK = 10080
REFRESH_SECONDS = 60
CACHE_SECONDS = 300
RPC_SECONDS = 4.0
RPC_COMMAND = (
    "codex", "app-server", "--listen", "stdio://", "--disable", "hooks", "--disable", "plugins",
)


def number(value):
    return type(value) in (float, int) and math.isfinite(value)


def mode_for(remaining_percent):
    if not number(remaining_percent) or not 0 <= remaining_percent <= 100:
        return "soft"
    if remaining_percent > 60:
        return "solo"
    if remaining_percent > 30:
        return "soft"
    return "strict"


def context(mode):
    # Stable, short text on every prompt, including resumed conversations.
    action = {
        "solo": "Execute technical work directly in Astra.",
        "soft": "Execute short technical work directly in Astra. Delegate substantial technical work to one Sol executor.",
        "strict": "Delegate technical work, including short checks, to one Sol executor.",
    }[mode]
    return (
        f"CODEX_DELEGATION_MODE for this prompt: {mode}. {action} "
        "Apply the current Economical tool use exceptions, approvals and independent review. "
        "Supersedes earlier delegation defaults for the main agent. Explicit user overrides take precedence."
    )


def weekly(result, now):
    if not isinstance(result, dict):
        return None
    buckets = result.get("rateLimitsByLimitId")
    if isinstance(buckets, dict) and "codex" in buckets:
        bucket = buckets["codex"]
    else:
        bucket = result.get("rateLimits")
        if not isinstance(bucket, dict) or bucket.get("limitId") not in (None, "codex"):
            return None
    if not isinstance(bucket, dict) or bucket.get("limitId") not in (None, "codex"):
        return None
    for name in ("primary", "secondary"):
        window = bucket.get(name)
        if not isinstance(window, dict) or window.get("windowDurationMins") != WEEK:
            continue
        percent, reset = window.get("usedPercent"), window.get("resetsAt")
        if number(percent) and 0 <= percent <= 100 and number(reset) and reset > now:
            return dict(remaining_percent=100 - percent, reset=int(reset), at=now)
    return None


def rpc_read(command=RPC_COMMAND, timeout=RPC_SECONDS):
    """Use only the account read RPC, with no thread or model request."""
    deadline = time.monotonic() + timeout
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL) as proc:
        pending = bytearray()
        try:
            with selectors.DefaultSelector() as selector:
                selector.register(proc.stdout, selectors.EVENT_READ)

                def send(method, ident=None, params=None):
                    message = dict(method=method)
                    if ident is not None:
                        message["id"] = ident
                    if params is not None:
                        message["params"] = params
                    proc.stdin.write(json.dumps(message).encode() + b"\n")
                    proc.stdin.flush()

                def receive(ident):
                    while time.monotonic() < deadline:
                        newline = pending.find(b"\n")
                        if newline != -1:
                            raw = bytes(pending[:newline])
                            del pending[:newline + 1]
                            message = json.loads(raw)
                            if isinstance(message, dict) and message.get("id") == ident:
                                return message.get("result")
                            continue
                        if not selector.select(max(0, deadline - time.monotonic())):
                            return None
                        data = os.read(proc.stdout.fileno(), 65536)
                        if not data or len(pending) + len(data) > 1024 * 1024:
                            return None
                        pending.extend(data)
                    return None

                send("initialize", 1, {"clientInfo": {"name": "local_codex_delegation", "version": "1"}})
                if receive(1) is None:
                    return None
                send("initialized")
                send("account/rateLimits/read", 2)
                return receive(2)
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=0.15)
                except subprocess.TimeoutExpired:
                    proc.kill()


def fetch():
    try:
        result = rpc_read()
    except (OSError, ValueError, subprocess.SubprocessError):
        return None
    return weekly(result, time.time())


def read(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save(path, data):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False, encoding="utf-8") as file:
        json.dump(data, file, allow_nan=False)
    os.replace(file.name, path)


def valid_sample(sample):
    return (
        isinstance(sample, dict)
        and all(number(sample.get(key)) for key in ("at", "reset", "remaining_percent"))
        and sample["at"] < sample["reset"]
        and 0 <= sample["remaining_percent"] <= 100
    )


def cached_mode(state, now):
    sample = state.get("sample")
    if (
        valid_sample(sample)
        and sample["at"] <= now < min(sample["at"] + CACHE_SECONDS, sample["reset"])
    ):
        return mode_for(sample["remaining_percent"])
    return None


def observe(state, sample):
    old_sample = state.get("sample")
    stats = state.setdefault("stats", {})
    if sample:
        current = mode_for(sample["remaining_percent"])
        if valid_sample(old_sample):
            delta = old_sample["remaining_percent"] - sample["remaining_percent"]
            if (
                old_sample["reset"] == sample["reset"]
                and 0 <= sample["at"] - old_sample["at"] < CACHE_SECONDS
                and delta >= 0 and not state.get("gap")
                and mode_for(old_sample["remaining_percent"]) == current
            ):
                interval = stats.setdefault(current, {"intervals": 0, "observed_pp": 0})
                interval["intervals"] += 1
                interval["observed_pp"] = round(interval["observed_pp"] + delta, 4)
            else:
                stats["uncertain_intervals"] = stats.get("uncertain_intervals", 0) + 1
                if old_sample["reset"] != sample["reset"]:
                    stats["reset_boundaries"] = stats.get("reset_boundaries", 0) + 1
        state.update(sample=sample, gap=False)
    else:
        stats["unavailable_samples"] = stats.get("unavailable_samples", 0) + 1
        state["gap"] = True


def current_mode(folder=STATE):
    return cached_mode(read(folder / "state.json"), time.time()) or "soft"


def refresh_due(state, now):
    attempt = state.get("attempt")
    return not number(attempt) or now < attempt or now - attempt >= REFRESH_SECONDS


def schedule_refresh(folder=STATE):
    """Start one bounded worker when due. The worker inherits the held lock."""
    path = folder / "state.json"
    if not refresh_due(read(path), time.time()):
        return None
    try:
        folder.mkdir(parents=True, mode=0o700, exist_ok=True)
        with (folder / "lock").open("a") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                return None
            if not refresh_due(read(path), time.time()):
                return None
            return subprocess.Popen(
                [sys.executable, "-B", str(Path(__file__).resolve()), "--refresh-fd", str(lock.fileno())],
                pass_fds=(lock.fileno(),), start_new_session=True,
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
    except OSError:
        return None


def refresh(folder):
    """Record the attempt before the RPC, so failures count toward the throttle."""
    path = folder / "state.json"
    state = read(path)
    now = time.time()
    if not refresh_due(state, now):
        return
    unobserved_attempt = state.get("refreshing")
    if unobserved_attempt:
        state["gap"] = True
    state.update(attempt=now, refreshing=True)
    save(path, state)
    observe(state, fetch())
    state.pop("refreshing", None)
    save(path, state)


def transition(previous, current):
    if previous in MODES and previous != current:
        return f"Codex delegation changed from {previous} to {current}."
    return None


def fallback_transition(mode, folder=STATE):
    try:
        with (folder / "fallback-lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            path = folder / "fallback-mode.json"
            previous = read(path).get("mode")
            if previous != mode:
                save(path, {"mode": mode})
            return transition(previous, mode)
    except OSError:
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    checks = parser.add_mutually_exclusive_group(required=True)
    checks.add_argument("--mode", action="store_true", help="select the mode for the next prompt")
    checks.add_argument("--stats", action="store_true", help="read local aggregates without a network request")
    checks.add_argument("--probe", action="store_true", help="check the read RPC without saving local statistics")
    checks.add_argument("--refresh-fd", type=int, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.stats:
        state = read(STATE / "state.json")
        print(json.dumps({**{key: state[key] for key in ("sample", "stats") if key in state},
                          "mode": cached_mode(state, time.time()) or "soft"}))
    elif args.refresh_fd is not None:
        with os.fdopen(args.refresh_fd) as lock:
            if not os.path.samestat(os.fstat(lock.fileno()), (STATE / "lock").stat()):
                return 1
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            refresh(STATE)
    elif args.mode:
        schedule_refresh()
        mode = current_mode()
        print(mode)
        if message := fallback_transition(mode):
            print(message, file=sys.stderr)
    else:
        start = time.monotonic()
        sample = fetch()
        print(json.dumps({
            "seconds": round(time.monotonic() - start, 3),
            "week": sample,
            "mode": mode_for(sample["remaining_percent"] if sample else None),
        }))
        return 0 if sample else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

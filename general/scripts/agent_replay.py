#!/usr/bin/env python3
"""Offline diagnostics for saved task traces and explicitly defined plan fixtures.

No model calls, session discovery, command execution or changes to live replies.
"""
import argparse
import json
from pathlib import Path
import re
import sys


def trace(path):
    rows = []
    with path.open(encoding="utf-8") as stream:
        for index, line in enumerate(stream, 1):
            row = json.loads(line)
            if not isinstance(row, dict) or type(row.get("n")) is not int or row["n"] != index:
                raise ValueError(f"expected consecutive turn {index}")
            rows.append(row)
    if not rows:
        raise ValueError("empty trace")
    return rows


def events(rows):
    result = {}
    for row in rows:
        count = row.get("shell")
        tags, exits = row.get("tags"), row.get("exits")
        if (type(count) is not int or not isinstance(tags, list) or not isinstance(exits, list)
                or len(tags) != count or len(exits) != count):
            raise ValueError(f"incomplete event data at turn {row['n']}")
        for step, (labels, code) in enumerate(zip(tags, exits), 1):
            if (not isinstance(labels, list) or not all(isinstance(s, str) for s in labels)
                    or type(code) is not int):
                raise ValueError(f"invalid event at turn {row['n']}, step {step}")
            result[row["n"], step] = (labels, code)
    return result


def outcome(stream):
    failed = [pos for pos, (_, code) in stream.items() if code != 0]
    first = failed[0] if failed else None
    return {"shell_events": len(stream), "nonzero_count": len(failed), "first_nonzero": first,
            "later_success_same_turn": bool(first and any(
                pos[0] == first[0] and pos > first and code == 0
                for pos, (_, code) in stream.items()))}


def compare(reference, candidate):
    if len(reference) != len(candidate):
        raise ValueError("different turn counts; check trace completeness before comparison")
    left, right = events(reference), events(candidate)
    first = next((p for p in sorted(left.keys() | right.keys()) if left.get(p) != right.get(p)), None)
    changes = []
    if first:
        if first not in left or first not in right:
            changes.append("extra" if first in right else "missing")
        else:
            for field, a, b in zip(("tags", "exit"), left[first], right[first]):
                if a != b:
                    changes.append(field)
    return {"turns": len(reference), "first_observable_difference": first, "changed": changes,
            "reference": outcome(left), "candidate": outcome(right)}


def normalized(text):
    """Ignore presentation differences, retaining substantive wording and conditions."""
    return " ".join(text.replace("**", "").strip().rstrip(".:").casefold().split())


def check_plan(rows, contract):
    """Grade one specified completion turn, never a later answer or a clarification."""
    if not isinstance(contract, dict):
        raise ValueError("expected a plan contract object")
    turn, heading, items = (contract.get(k) for k in ("turn", "heading", "items"))
    if (type(turn) is not int or not 1 <= turn <= len(rows) or not isinstance(heading, str)
            or not normalized(heading) or not isinstance(items, list) or not items):
        raise ValueError("expected an existing turn, a heading and nonempty ordered items")
    expected = {}
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("invalid plan item")
        number, text = item.get("number"), item.get("text")
        if (type(number) is not int or number < 1 or number in expected
                or not isinstance(text, str) or not normalized(text) or "\n" in text):
            raise ValueError("expected unique positive numbers and exact single-line text")
        expected[number] = normalized(text)
    answer = rows[turn - 1].get("answer")
    if not isinstance(answer, str):
        raise ValueError("turn is missing answer text")
    actual = []
    sections = 0
    active = False
    fence = None
    for line in answer.splitlines():
        stripped = line.strip()
        marker = re.match(r"^(`{3,}|~{3,})", stripped)
        if marker:
            if not fence:
                fence = marker[1]
            elif stripped.startswith(fence) and not stripped.strip(fence[0]):
                fence = None
            continue
        if fence:
            continue
        if normalized(stripped.lstrip("#")) == normalized(heading):
            sections += 1
            active = True
        elif active and re.match(r"^(?:#{1,6}\s|\*\*[^*]+\*\*$)", stripped):
            active = False
        elif active:
            match = re.fullmatch(r"(?:[-•]\s+)?(\d+)\\?[.)]\s+(.+)", stripped.replace("**", ""))
            if match:
                actual.append((int(match[1]), normalized(match[2])))
    numbers = [n for n, _ in actual]
    wrong = [n for n, text in actual if n in expected and text != expected[n]]
    return {"turn": turn, "pass": sections == 1 and numbers == list(expected) and not wrong,
            "matched_headings": sections, "expected_order": list(expected),
            "actual_order": numbers, "text_mismatch": wrong}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(dest="action", required=True)
    pair = cmd.add_parser("compare", help="compare two aligned JSONL traces using [turn, step] positions")
    pair.add_argument("reference", type=Path)
    pair.add_argument("candidate", type=Path)
    plan = cmd.add_parser("plan", help="test one completion turn against a fixed JSON contract")
    plan.add_argument("trace", type=Path)
    plan.add_argument("contract", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "compare":
            report = compare(trace(args.reference), trace(args.candidate))
        else:
            report = check_plan(trace(args.trace), json.loads(args.contract.read_text(encoding="utf-8")))
        print(json.dumps(report, indent=2))
        return 0 if report.get("pass", True) else 1
    except (OSError, ValueError) as exc:
        print("agent-replay: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

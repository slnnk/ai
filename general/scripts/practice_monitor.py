#!/usr/bin/env python3
"""Prepare daily public discovery and evidence for agent-led weekly/monthly reviews."""
import argparse
import calendar
from collections import Counter
import datetime as dt
import json
import os
from pathlib import Path
import re
import sys
import tempfile

import agent_metrics as metrics
import practice_discovery as discovery
import todo
from kb_find import markdown_headings


PERIODS = ("weekly", "monthly")
SLOT_TARGETS = {"need": 20, "explore": 20, "surprise": 10}
WEEKLY_LIMIT = sum(SLOT_TARGETS.values())
MAX_SCAN_ATTEMPTS = 2
SOURCE_ERROR_CLASSES = frozenset({
    "AttributeError", "BadGzipFile", "BadStatusLine", "ConnectionAbortedError",
    "ConnectionRefusedError", "ConnectionResetError", "EOFError", "HTTPException",
    "IncompleteRead", "JSONDecodeError", "KeyError", "LookupError", "OSError",
    "ParseError", "RemoteDisconnected", "TimeoutError", "TypeError", "UnicodeDecodeError",
    "URLError", "ValueError",
})
REPORT = "Review weekly practice report"
MONTHLY_TASK = "Review deferred agent practices"
MONTHLY_SOURCE = "general/skills/agent-learning/references/practice-reviews.md"
MOVED = "  - Deferred studies moved to the monthly practice task."
REPORT_DEADLINE = re.compile(r"^due [0-9]{4}-[0-9]{2}-[0-9]{2}: ")
REPORT_ID = re.compile(r"^Review weekly practice report \(([0-9]{4}-[0-9]{2}-[0-9]{2}(?:-[1-9][0-9]*)?)\)")
EARLY_REPORT_ID = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}-[1-9][0-9]*")
EXTERNAL_ID_PATTERN = "|".join(f"external-{number}" for number in range(1, WEEKLY_LIMIT + 1))
OUTCOME = re.compile(rf"- (proposed|deferred|rejected) `([a-f0-9]{{12}}|{EXTERNAL_ID_PATTERN})` (\S.+)")
IMPLEMENTATIONS = {
    "accepted": ("not_started", "pilot", "partial", "implemented"),
    "merged": ("not_started", "pilot", "partial", "implemented"),
    "deferred": ("not_started", "pilot"),
    "rejected": ("not_applicable",),
}


def weekly_outcomes(text, selected):
    """Keep the agent's recommendation separate from the queue's reviewed status."""
    section = text.partition("\n## Recommendations\n")[2].split("\n## ", 1)[0].strip()
    outcomes = {}
    for line in section.splitlines():
        if not line.strip():
            continue
        match = OUTCOME.fullmatch(line)
        if not match or match[2] in outcomes or "[" in line or "]" in line:
            raise ValueError("use one plain recommendation per distinct study ID")
        outcomes[match[2]] = (match[1], match[3])
    queued = {key for key in outcomes if not key.startswith("external-")}
    if queued != set(selected) or len(outcomes) > WEEKLY_LIMIT:
        raise ValueError(f"recommendations must cover exactly the selected IDs and at most {WEEKLY_LIMIT} studies")
    if len(outcomes) < WEEKLY_LIMIT:
        shortfall = text.partition("\n## Study shortfall\n")[2].split("\n## ", 1)[0].strip()
        if not shortfall:
            raise ValueError(f"fewer than {WEEKLY_LIMIT} studies requires a nonempty Study shortfall section")
    return outcomes


def weekly_report_text(line):
    checkbox = todo.CHECKBOX.match(line)
    if checkbox:
        return REPORT_DEADLINE.sub("", checkbox[3])
    return ""


def todo_block_end(rows, start):
    end = start + 1
    while end < len(rows) and rows[end].startswith(("  ", "\t")) and not todo.CHECKBOX.match(rows[end]):
        end += 1
    return end


def save_todo(path, original, updated):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as tmp:
        try:
            tmp.write(updated)
            tmp.flush()
            os.fsync(tmp.fileno())
            os.fchmod(tmp.fileno(), path.stat().st_mode & 0o777)
            if path.read_text(encoding="utf-8") != original:
                raise ValueError("TODO changed during review, retry the operation")
            os.replace(tmp.name, path)
        finally:
            Path(tmp.name).unlink(missing_ok=True)


def report_task(root, report_id, source, outcomes):
    """Write the cache first, then the task, before acknowledging the review."""
    path = root / "TODO.md"
    original = path.read_text(encoding="utf-8")
    header = f"- [ ] {REPORT} ({report_id}) — [src]({source})"
    # A retry after a failed state save must leave the previous task intact.
    matches = []
    rows = original.splitlines()
    for index, line in enumerate(rows):
        text = weekly_report_text(line)
        if text.startswith(REPORT + " (") and (f"({report_id})" in text or f"[src]({source})" in text):
            if line.startswith("- [x] ") and MOVED in rows[index + 1:todo_block_end(rows, index)]:
                raise ValueError("weekly report already linked in monthly follow-up")
            matches.append(line)
    if matches:
        if (len(matches) != 1 or not matches[0].startswith("- [ ] ")
                or weekly_report_text(matches[0]) != weekly_report_text(header)):
            raise ValueError("weekly report already linked, check its date and source")
        header = matches[0]
    lines = [header] + [f"  - {category} `{key}` {reason}" for key, (category, reason) in outcomes.items()]
    item = "\n".join(lines)
    updated = original
    if not matches:
        rows = original.splitlines(keepends=True)
        positions = [i for i, level, name, _ in markdown_headings(rows)
                     if level == 2 and name == "Knowledge base"]
        if len(positions) != 1:
            raise ValueError("expected one Knowledge base heading in TODO.md")
        index = positions[0]
        if not rows[index].endswith("\n"):
            rows[index] += "\n"
        rows.insert(index + 1, item + "\n")
        updated = "".join(rows)
    if (("Knowledge base",), item) not in todo.entries(updated):
        raise ValueError("weekly report TODO differs from the saved recommendations or section")
    display = todo_display(root)
    cache = todo.load_display(display)
    cache.setdefault("headings", {}).setdefault("Knowledge base", "База знаний")
    titles = cache.setdefault("tasks", {})
    key = todo.task_key(item)
    title = weekly_title(report_id, header)
    if not EARLY_REPORT_ID.fullmatch(report_id) and todo.DUE_DATE.match(header):
        if todo.valid_description(titles.get(key)):
            title = titles[key]
    titles[key] = title
    todo.render([(("Knowledge base",), item)], cache)
    display.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    discovery.save(display, cache)
    if updated != original:
        save_todo(path, original, updated)
    return title


def todo_display(root):
    return (todo.DEFAULT_DISPLAY if root == todo.DEFAULT_FILE.parent else
            root.parent / (root.name + "-todo") / "display-ru.json")


def weekly_title(report_id, header):
    title = "Разобрать еженедельный отчёт об ИИ-агентах"
    if EARLY_REPORT_ID.fullmatch(report_id):
        date, serial = report_id.rsplit("-", 1)
        return title + f" за {dt.date.fromisoformat(date):%d.%m.%Y}, досрочный выпуск {serial}"
    if todo.DUE_DATE.match(header):
        return title
    return title + " за " + dt.date.fromisoformat(report_id).strftime("%d.%m.%Y")


def monthly_groups(lines):
    groups = {}
    for line in lines:
        if line.startswith("  - "):
            header = line[4:]
            match = REPORT_ID.match(header)
            if not match or match[1] in groups:
                raise ValueError("invalid or duplicate monthly report group")
            group = groups[match[1]] = [header]
        elif line.startswith("    - ") and groups:
            group.append(line)
        else:
            raise ValueError("invalid monthly report continuation")
    return groups


def deferred_rows(header, lines):
    for line in lines:
        match = OUTCOME.fullmatch(line.strip())
        if match and match[1] == "deferred":
            yield dict(report=header, id=match[2], reason=match[3])


def deferred_studies(root):
    """Open report tasks outlive the 90-day history of monitor receipts."""
    pending = []
    for _, task in todo.entries((root / "TODO.md").read_text(encoding="utf-8")):
        header, *lines = task.splitlines()
        report = weekly_report_text(header)
        if report.startswith(MONTHLY_TASK + " ("):
            for group in monthly_groups(lines).values():
                pending.extend(deferred_rows(group[0], group[1:]))
        elif REPORT_ID.match(report):
            pending.extend(deferred_rows(report, lines))
    return pending


def update_monthly_task(root, monitor, report_ids=()):
    """Move resolved report follow-ups and refresh the scheduled monthly task."""
    path = root / "TODO.md"
    original = path.read_text(encoding="utf-8")
    source_rows = original.splitlines(keepends=True)
    rows = original.splitlines()
    sections = [i for i, level, title, _ in markdown_headings(source_rows)
                if level == 2 and title == "Knowledge base"]
    if len(sections) != 1:
        raise ValueError("expected one Knowledge base heading in TODO.md")
    positions = [number - 1 for number, headings, item in todo.source_entries(original)
                 if weekly_report_text(item.splitlines()[0]).startswith(MONTHLY_TASK + " (")]
    if len(positions) > 1:
        raise ValueError("duplicate monthly practice task")
    start = positions[0] if positions else sections[0] + 1
    end = todo_block_end(rows, start) if positions else start
    groups = monthly_groups(rows[start + 1:end]) if positions else {}
    edits = {}
    titles = {}

    for report_id in report_ids:
        report = monitor["studies"][report_id]
        items = report["items"]
        matches = [(index, weekly_report_text(line)) for index, line in enumerate(rows)
                   if (match := REPORT_ID.match(weekly_report_text(line))) and match[1] == report_id]
        if not matches and report_id not in groups:
            continue
        if len(matches) != 1:
            raise ValueError("expected one source TODO for weekly report " + report_id)
        index, header = matches[0]
        stop = todo_block_end(rows, index)
        details = rows[index + 1:stop]
        moved = rows[index].startswith("- [x] ") and MOVED in details
        if not moved and not rows[index].startswith("- [ ] "):
            continue
        if f"[src]({report['source']})" not in header:
            raise ValueError("weekly report TODO source does not match " + report_id)
        keys = [key for key, item in items.items() if item["decision"] == "deferred"]
        unresolved = any(item["decision"] == "pending" or
                         (item["decision"] in ("accepted", "merged")
                          and item["implementation"] != "implemented") for item in items.values())
        if unresolved or (not moved and not keys):
            if moved:
                group = groups.pop(report_id, [])
                reasons = {row["id"]: row["reason"] for row in deferred_rows(header, group[1:])}
                reopened = [rows[index].replace("- [x] ", "- [ ] ", 1)]
                for line in details:
                    if line == MOVED:
                        continue
                    match = OUTCOME.fullmatch(line.strip())
                    if match and match[2] in items:
                        decision = items[match[2]]["decision"]
                        kind = decision if decision in ("deferred", "rejected") else "proposed"
                        line = f"  - {kind} `{match[2]}` {reasons.get(match[2], match[3])}"
                    reopened.append(line)
                edits[index] = (stop, reopened)
                titles["\n".join(reopened)] = weekly_title(report_id, reopened[0])
            continue
        previous = groups.get(report_id, [])
        reasons = {}
        for line in details:
            match = OUTCOME.fullmatch(line.strip())
            if match:
                reasons[match[2]] = match[3]
        reasons.update((row["id"], row["reason"]) for row in deferred_rows(header, previous[1:]))
        if any(key not in reasons for key in keys):
            raise ValueError("missing deferred study condition in TODO for " + report_id)
        if keys:
            current = set(keys)
            ordered = [key for key in reasons if key in current]
            links = dict.fromkeys(items[key]["result"] for key in ordered)
            groups[report_id] = [header, *(f"    - deferred `{key}` {reasons[key]}" for key in ordered),
                                 *(f"    - [Decisions]({link})" for link in links if link)]
        else:
            groups.pop(report_id, None)
        if not moved:
            edits[index] = (stop, [rows[index].replace("- [ ] ", "- [x] ", 1), *details, MOVED])

    count = sum(1 for group in groups.values() for _ in deferred_rows(group[0], group[1:]))
    replacement = []
    if count:
        due_date = monitor["periods"]["monthly"]["due"]
        study_count = f"{count} {'study' if count == 1 else 'studies'}"
        report_count = f"{len(groups)} {'report' if len(groups) == 1 else 'reports'}"
        replacement.append(f"- [ ] due {due_date}: {MONTHLY_TASK} ({study_count} from {report_count})"
                           f" — [src]({MONTHLY_SOURCE})")
        for header, *details in groups.values():
            replacement.extend([f"  - {header}", *details])
    patches = sorted([(index, stop, lines) for index, (stop, lines) in edits.items()]
                     + [(start, end, replacement)], key=lambda patch: (patch[0], patch[1]), reverse=True)
    for index, stop, lines in patches:
        source_rows[index:stop] = [line + "\n" for line in lines]
    updated = "".join(source_rows)
    if replacement:
        entry = "\n".join(replacement)
        titles[entry] = f"Пересмотреть отложенные идеи об ИИ-агентах (идей — {count}, отчётов — {len(groups)})"
    if titles:
        display = todo_display(root)
        cache = todo.load_display(display)
        cache.setdefault("headings", {}).setdefault("Knowledge base", "База знаний")
        entries = [(("Knowledge base",), entry) for entry in titles]
        if not set(entries).issubset(todo.entries(updated)):
            raise ValueError("practice tasks must remain under Knowledge base")
        cached_titles = cache.setdefault("tasks", {})
        wanted = {todo.task_key(entry): title for entry, title in titles.items()}
        if any(cached_titles.get(key) != title for key, title in wanted.items()):
            cached_titles.update(wanted)
            todo.render(entries, cache)
            display.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            discovery.save(display, cache)
    if updated != original:
        save_todo(path, original, updated)


def study_report_key(receipt):
    return receipt["report_id"] if "report_id" in receipt else receipt["due"]


def register_studies(monitor, receipt):
    """Keep decisions by report and revision, separate from the rolling receipts."""
    reports = monitor.setdefault("studies", {})
    report_id = study_report_key(receipt)
    if report_id in reports:
        raise ValueError("weekly report already registered")
    items = {key: dict(recommendation=kind, decision="pending", decision_date=None,
                       implementation=None, result=None)
             for key, kind in receipt["outcomes"].items()}
    reports[report_id] = dict(source=receipt["source"], through=receipt["through"], items=items)


def result_link(root, value):
    name, sep, anchor = value.partition("#")
    path = metrics.note_path(root, name)
    if sep and (not anchor or not any(h[3] == anchor for h in markdown_headings(path.read_text().splitlines()))):
        raise ValueError("unknown result heading")
    return str(path.relative_to(root.resolve())) + sep + anchor


def update_studies(monitor, root, day, args, report_id):
    """Validate a batch before the caller's single locked, atomic state save."""
    reports = monitor.get("studies", {})
    if report_id not in reports:
        matches = [r for r in monitor["history"] if r["period"] == "weekly" and study_report_key(r) == report_id]
        if len(matches) != 1:
            raise ValueError("unknown or ambiguous weekly report")
        receipt, = matches
        if metrics.digest(metrics.note_path(root, receipt["source"])) != receipt["sha256"]:
            raise ValueError("archived report digest mismatch")
        if "outcomes" not in receipt:
            selected = {key for group in receipt["selected"].values() for key in group}
            if not selected or set(dict(args.original)) != selected:
                raise ValueError("supply the original recommendations for every selected ID")
            receipt["outcomes"] = dict(args.original)
        register_studies(monitor, receipt)
    report = monitor["studies"][report_id]
    items = report["items"]
    if len(dict(args.original)) != len(args.original):
        raise ValueError("duplicate original recommendation")
    for key, kind in args.original:
        if (kind not in ("proposed", "deferred", "rejected")
                or items.get(key, {}).get("recommendation") != kind):
            raise ValueError("invalid or conflicting original recommendation")
    seen = set()
    changed = False
    for key, decision, implementation, date, result in args.item:
        if key in seen or key not in items:
            raise ValueError("duplicate or unknown study ID for this report")
        seen.add(key)
        if implementation not in IMPLEMENTATIONS.get(decision, ()):
            raise ValueError("invalid decision or incompatible implementation status")
        current = items[key]
        when = dt.date.fromisoformat(date)
        earliest = current["decision_date"] or report["through"]
        if str(when) != date or not earliest <= date <= str(day):
            raise ValueError("stale or future decision date")
        fields = dict(decision=decision, implementation=implementation,
                      decision_date=date, result=result_link(root, result))
        if any(current[k] != v for k, v in fields.items()):
            current.update(fields, updated=str(day))
            changed = True
    return changed


def study_summary(reports):
    items = [item for report in reports.values() for item in report["items"].values()]
    return dict(total=len(items), decisions=Counter(item["decision"] for item in items),
                implementations=Counter(item["implementation"] for item in items if item["implementation"]))


def monthly_studies(monitor, since, through):
    """Keep later decisions on old reports out of the new-study denominator."""
    reports, updates = {}, []
    for report_id, report in monitor.get("studies", {}).items():
        if since <= report["through"] <= through:
            reports[report_id] = report
        elif report["through"] < since:
            for key, item in report["items"].items():
                if since <= item.get("updated", "") <= through:
                    selector = "report_id" if EARLY_REPORT_ID.fullmatch(report_id) else "due"
                    updates.append({selector: report_id, "id": key, **item})
    return dict(summary=study_summary(reports), reports=reports, earlier_updates=updates)


def next_due(period, day, anchor):
    if period == "weekly":
        return day + dt.timedelta(days=7 - day.weekday())
    year, month = day.year, day.month
    candidate = day.replace(day=min(anchor, calendar.monthrange(year, month)[1]))
    if candidate <= day:
        year, month = year + month // 12, month % 12 + 1
        candidate = dt.date(year, month, min(anchor, calendar.monthrange(year, month)[1]))
    return candidate


def start(day):
    return dict(start=str(day), days={}, history=[], periods={
        p: dict(since=str(day), due=str(next_due(p, day, day.day))) for p in PERIODS})


def source_error_categories(errors):
    return sorted({error for error in errors if error in SOURCE_ERROR_CLASSES
                   or re.fullmatch(r"HTTP [1-5][0-9]{2}", error)})


def retry_pending(run):
    return run["attempts"] < MAX_SCAN_ATTEMPTS


def prepare(state, day):
    """Reuse a full same-day scan. Retry only failed feeds, once on the next task."""
    key = str(day)
    fresh = "monitor" not in state
    if fresh:
        state["monitor"] = start(day)
    monitor = state["monitor"]
    days = monitor["days"]
    catalog = discovery.sources(day)
    previous = days.get(key)
    if previous:
        if not previous["failed"] or not retry_pending(previous):
            return False
        catalog = {name: catalog[name] for name in previous["failed"] if name in catalog}
        if not catalog:
            return False
    last = state.get("last")
    reuse = (not previous and last and metrics.local_day(last["at"]) == day
             and set(last["sources"]) == set(catalog) and last["limit"] >= 8)
    if not reuse:
        discovery.scan(state, catalog, 8)
        last = state["last"]
    summary = days.setdefault(key, dict(attempts=0, failed=[], empty=[], requests=0,
                                        seconds=0, bytes=0, new=0, updated=0, duplicates=0))
    summary["attempts"] += 1
    summary["seconds"] = round(summary["seconds"] + last["seconds"], 2)
    for field in ("new", "updated", "duplicates"):
        summary[field] += last["counts"][field]
    for field in ("requests", "bytes"):
        summary[field] += sum(s[field] for s in last["sources"].values())
    failed = sorted(n for n, s in last["sources"].items() if s["errors"])
    if previous:
        summary["recovered"] = sorted(set(summary["failed"]) - set(failed))
    summary["failed"] = failed
    categories = {}
    for name in failed:
        known = source_error_categories(last["sources"][name]["errors"])
        if known:
            categories[name] = known
    if categories:
        summary["failure_categories"] = categories
    else:
        summary.pop("failure_categories", None)
    summary["empty"] = sorted((set(summary["empty"]) - set(catalog)) |
                              {n for n, s in last["sources"].items() if s["status"] == "empty"})
    if fresh and reuse:
        summary["baseline"] = True
    cutoff = str(day - dt.timedelta(days=89))
    monitor["days"] = {k: v for k, v in days.items() if k >= cutoff}
    monitor["history"] = [v for v in monitor["history"] if v["through"] >= cutoff]
    return True


def due(monitor, day):
    return [p for p in PERIODS if monitor["periods"][p]["due"] <= str(day)]


def reminders(monitor, day):
    today = monitor["days"].get(str(day), {})
    if today.get("failed"):
        sources = []
        for name in today["failed"]:
            categories = source_error_categories(today.get("failure_categories", {}).get(name, []))
            sources.append(f"{name} ({', '.join(categories)})" if categories else name)
        retry = "retry on the next task" if retry_pending(today) else "daily retry exhausted"
        print("practice-monitor: incomplete sources:", ", ".join(sources), "—", retry)
    for p in due(monitor, day):
        print("practice-monitor:", p, "review pending:", monitor["periods"][p]["due"],
              "— follow agent-learning Practice reviews; run practice_monitor.py brief", p)


def daily_evidence(folder, since, through):
    """Keep local pointers and deduplicated counts. Nothing here enters public queries."""
    reviews, tasks, signals, missing = [], {}, Counter(), []
    for path in sorted(folder.glob("review-????-??-??.json")):
        day = path.stem[7:]
        if not since <= day <= through:
            continue
        receipt = json.loads(path.read_text())
        snapshot = Path(receipt["snapshot"])
        if not snapshot.is_file() or metrics.digest(snapshot) != receipt["sha256"]:
            missing.append(day)
            continue
        data = json.loads(snapshot.read_text())
        reviews.append(dict(day=day, note=receipt["source"], snapshot=snapshot.name))
        for task in data["tasks"]:
            tasks[task["task_id"]] = task
        signals.update(item["kind"] for item in data["recurrences"])
    closed = [v for v in tasks.values() if v["state"] == "closed"]
    known = [v["tokens"] for v in closed if v.get("tokens") is not None]
    return dict(reviews=reviews, missing=missing, signals=signals,
                first_results=Counter(v["first_result"] for v in closed),
                tasks_with_known_tokens=len(known),
                known_task_tokens=sum(known) if known else None)


def brief(state, period, day, folder):
    monitor = state["monitor"]
    schedule = monitor["periods"][period]
    since, through = schedule["since"], str(day)
    rows = [v for v in state["records"].values() if v["review"] == "pending"]
    runs = {d: run for d, run in monitor["days"].items() if since <= d <= through}
    totals = {k: round(sum(v[k] for v in runs.values()), 2) for k in
              ("requests", "bytes", "seconds", "new", "updated", "duplicates")}
    result = dict(period=period, since=since, due=schedule["due"], through=through,
                pending=period in due(monitor, day), runs=len(runs), scan_totals=totals,
                failures={d: v["failed"] for d, v in runs.items() if v["failed"]},
                recovered={d: v["recovered"] for d, v in runs.items() if v.get("recovered")},
                empty=Counter(k for v in runs.values() for k in v["empty"]),
                coverage_limited=(day - dt.date.fromisoformat(since)).days >= 90,
                queue_by_kind=Counter(r["kind"] for r in rows),
                reviews=[h for h in monitor["history"] if since <= h["through"] <= through],
                daily=daily_evidence(folder, since, through))
    if period == "weekly":
        result.update(slot_targets=SLOT_TARGETS, study_limit=WEEKLY_LIMIT)
    fresh = [row for row in rows if discovery.unscreened(row)]
    result["screening"] = dict(unscreened=len(fresh), kept=len(rows) - len(fresh),
                               unscreened_by_kind=Counter(r["kind"] for r in fresh))
    if "harnesses" in state:
        result["harnesses"] = discovery.harness_summary(state)
    if period == "monthly":
        result["study_results"] = monthly_studies(monitor, since, through)
        if (folder / "notice-watch.json").is_file():
            try:
                from notice_watch import summary
                result["notice_observation"] = summary(folder, since, through)
            except (OSError, ImportError, SyntaxError, KeyError, ValueError, TypeError, AttributeError):
                result["notice_observation"] = {"error": "observation unavailable"}
        inventory = {}
        for row in state["records"].values():
            for name in row["revisions"]:
                inventory.setdefault(name, Counter())[row["review"]] += 1
        result["current_inventory_by_source"] = inventory
    return result


def complete(state, root, day, args):
    monitor, period = state["monitor"], args.period
    scheduled = monitor["periods"][period]
    if args.early:
        if (period != "weekly" or args.due or not args.report_id
                or not EARLY_REPORT_ID.fullmatch(args.report_id)
                or args.report_id[:10] != str(day)):
            raise ValueError("early weekly completion requires --report-id YYYY-MM-DD-N for today")
        report_id = args.report_id
    else:
        if args.report_id or period not in due(monitor, day) or args.due != scheduled["due"]:
            raise ValueError("period not pending or stale due date")
        report_id = args.due
    if str(day) not in monitor["days"]:
        raise ValueError("prepare today's scan first")
    path = metrics.note_path(root, args.source)
    text = path.read_text()
    marker = "practice-review %s %s" % (period, report_id)
    if marker not in text.splitlines() or len(text.strip()) < 300:
        raise ValueError("review must identify the pending period and contain analysis")
    source = str(path.relative_to(root.resolve()))
    saved_reports = monitor.get("studies", {})
    if period == "weekly" and report_id in saved_reports:
        raise ValueError("weekly report already registered")
    if any(r["source"] == source for r in monitor["history"]) or any(
            r["source"] == source for r in saved_reports.values()):
        raise ValueError("review source already registered")
    headings = ["Findings", "Actions", "Limits"]
    if period == "monthly":
        headings += ["Sources", "Effectiveness"]
    for title in headings:
        content = text.partition("\n## " + title + "\n")[2].split("\n## ", 1)[0].strip()
        if not content:
            raise ValueError("missing section " + title)
    selected = []
    for slot in SLOT_TARGETS:
        ids = getattr(args, slot)
        if period != "weekly" and ids:
            raise ValueError("invalid review allocation: " + slot)
        selected.extend(ids)
    if len(set(selected)) != len(selected):
        raise ValueError("duplicate selection")
    records = [r for r in state["records"].values() if r["id"] in selected and r["review"] == "pending"]
    if len(records) != len(selected) or any(i not in text for i in selected):
        raise ValueError("each selection needs a current pending ID in the note")
    if period != "weekly" and (args.keep or args.skip):
        raise ValueError("screening decisions are weekly only")
    receipt = dict(period=period, through=str(day),
                   source=source, sha256=metrics.digest(path), screening={},
                   selected={slot: getattr(args, slot) for slot in SLOT_TARGETS})
    receipt["report_id" if args.early else "due"] = report_id
    if period == "weekly":
        decisions = args.keep + args.skip
        if len(set(decisions + selected)) != len(decisions) + len(selected):
            raise ValueError("duplicate or conflicting screening decision")
        # A selection may come from an earlier week's retained candidates.
        fresh = [r for r in state["records"].values() if discovery.unscreened(r)]
        by_id = {r["id"]: r for r in fresh}
        if len(by_id) != len(fresh) or set(decisions) != set(by_id).difference(selected):
            raise ValueError("incomplete or stale screening: check queue --unscreened and decide each ID once")
        outcomes = weekly_outcomes(text, selected)
        receipt["outcomes"] = {key: value[0] for key, value in outcomes.items()}
        register_studies(monitor, receipt)
        title = report_task(root, report_id, source, outcomes)
        print("practice-monitor: TODO / Knowledge base /", title)
        for key in args.keep:
            by_id[key]["screened"] = str(day)
        for key in args.skip:
            by_id[key]["review"] = "skip"
        receipt["screening"] = dict(total=len(fresh), kept=len(args.keep), skipped=len(args.skip),
                                    selected_new=len(fresh) - len(decisions))
    for row in records:
        row["review"] = "reviewed"
        row.pop("screened", None)
    monitor["history"].append(receipt)
    if not args.early:
        monitor["periods"][period] = dict(since=str(day + dt.timedelta(days=1)),
            due=str(next_due(period, day, dt.date.fromisoformat(monitor["start"]).day)))


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path, default=Path.home() / "ai")
    sub = cli.add_subparsers(dest="action", required=True)
    sub.add_parser("prepare", help="Run from normal sync. No model or publication.")
    sub.add_parser("status", help="Local schedule and pending periods")
    decisions = sub.add_parser("decisions", help="Show a weekly report or record explicit user decisions")
    decision_report = decisions.add_mutually_exclusive_group(required=True)
    decision_report.add_argument("--due", help="scheduled or legacy weekly report date (YYYY-MM-DD)")
    decision_report.add_argument("--report-id", help="early weekly report ID (YYYY-MM-DD-N)")
    decisions.add_argument("--item", action="append", nargs=5, default=[],
                           metavar=("ID", "DECISION", "IMPLEMENTATION", "DATE", "RESULT"),
                           help="record one study with a local task log link, repeat for a batch")
    decisions.add_argument("--original", action="append", nargs=2, default=[], metavar=("ID", "KIND"),
                           help="recover documented recommendations for legacy receipts only")
    reconcile = sub.add_parser("reconcile-deferred", help="Move existing resolved report follow-ups")
    reconcile.add_argument("report_ids", nargs="+", metavar="REPORT_ID")
    sub.add_parser("brief", help="Review evidence, including prior daily reports").add_argument(
        "period", choices=PERIODS)
    done = sub.add_parser("complete", help="Acknowledge a saved review and its selected versions")
    done.add_argument("period", choices=PERIODS)
    completion_report = done.add_mutually_exclusive_group(required=True)
    completion_report.add_argument("--due", help="scheduled due date (YYYY-MM-DD)")
    completion_report.add_argument("--report-id", help="early weekly report ID (YYYY-MM-DD-N)")
    done.add_argument("--early", action="store_true", help="complete an additional weekly review without changing the schedule")
    done.add_argument("--source", required=True)
    done.add_argument("--keep", action="extend", nargs="+", default=[], metavar="ID",
                      help="Screened new versions to retain as pending")
    done.add_argument("--skip", action="extend", nargs="+", default=[], metavar="ID",
                      help="Screened new versions to exclude")
    for slot in SLOT_TARGETS:
        done.add_argument("--" + slot, action="append", default=[], metavar="ID")
    args = cli.parse_args(argv)
    root = args.root.expanduser().resolve()
    normal = root == (Path.home() / "ai").resolve()
    directory = discovery.DEFAULT_DIR if normal else root.parent / (root.name + "-discovery")
    folder = directory.parent / ("agent-metrics" if normal else root.name + "-metrics")
    day = metrics.today()
    with discovery.locked(directory) as path:
        state = metrics.read_json(path, {"version": 1, "records": {}})
        if state["version"] != 1 or not isinstance(state["records"], dict):
            raise ValueError("invalid discovery state")
        if args.action == "prepare":
            if prepare(state, day):
                discovery.save(path, state)
            reminders(state["monitor"], day)
            try:
                if (folder / "notice-watch.json").is_file():
                    from notice_watch import observe
                    monitor = state["monitor"]
                    versions = {p: monitor["periods"][p]["due"] for p in due(monitor, day)}
                    observe(folder, "practice", versions,
                            protected=bool(monitor["days"][str(day)]["failed"]))
            except (OSError, ImportError, SyntaxError):
                pass  # Observation is independent of collection and reminders.
        elif "monitor" not in state:
            raise ValueError("no prior preparation")
        elif args.action == "decisions":
            mon = state["monitor"]
            if args.report_id and not EARLY_REPORT_ID.fullmatch(args.report_id):
                raise ValueError("invalid early report ID; expected YYYY-MM-DD-N")
            report_id = args.report_id or args.due
            if args.original and not args.item:
                raise ValueError("legacy recommendations require a decision batch")
            if args.item:
                if update_studies(mon, root, day, args, report_id):
                    discovery.save(path, state)
                update_monthly_task(root, mon, (report_id,))
            report = mon.get("studies", {}).get(report_id)
            if report is None:
                raise ValueError("no registered studies for this weekly report")
            selector = "report_id" if args.report_id else "due"
            print(json.dumps({selector: report_id, "summary": study_summary({report_id: report}), **report},
                             ensure_ascii=False, indent=2))
        elif args.action == "complete":
            complete(state, root, day, args)
            if args.period == "monthly":
                update_monthly_task(root, state["monitor"])
            discovery.save(path, state)
            print("practice-monitor:", args.period, args.report_id or args.due, "review recorded")
        elif args.action == "reconcile-deferred":
            mon = state["monitor"]
            if not all(report_id in mon.get("studies", {}) for report_id in args.report_ids):
                raise ValueError("unknown weekly report")
            update_monthly_task(root, mon, dict.fromkeys(args.report_ids))
            print("practice-monitor: monthly deferred task reconciled")
        else:
            mon = state["monitor"]
            today = mon["days"].get(str(day))
            if today and today["failed"]:
                today = dict(today, retry_pending=retry_pending(today))
            value = (brief(state, args.period, day, folder) if args.action == "brief" else
                     dict(start=mon["start"], periods=mon["periods"], pending=due(mon, day),
                          today=today))
            if args.action == "brief" and args.period == "monthly":
                value["deferred_studies"] = deferred_studies(root)
            print(json.dumps(value, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError) as exc:
        sys.exit("practice-monitor: " + str(exc))

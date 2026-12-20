#!/usr/bin/env python3
"""Offer agent architecture reviews from the shared, locked daily sync."""

import fcntl
import os
import re
import stat
import sys
import tempfile
from datetime import date
from pathlib import Path


SKILL = "general/skills/knowledge-review/SKILL.md"


def insert_review(todo, title, body, *legacy_titles):
    names = "|".join(re.escape(name) for name in (title, *legacy_titles))
    if re.search(rf"^- \[[ xX]\] (?:{names})(?=[:,\s]|$)", todo, re.M):
        return todo, False
    entry = f"- [ ] {title}: {body} — [src]({SKILL})"
    heading = re.search(r"^## Knowledge base\r?\n(?:\r?\n)?", todo, re.M)
    if not heading:
        raise ValueError("Knowledge base section is absent")
    return todo[:heading.end()] + entry + "\n" + todo[heading.end():], True


def replace_todo(path, content):
    with tempfile.NamedTemporaryFile(dir=path.parent, encoding="utf-8", mode="w",
                                     prefix=".review-todo-", delete=False) as stream:
        temp = Path(stream.name)
        try:
            os.fchmod(stream.fileno(), stat.S_IMODE(path.stat().st_mode))
            stream.write(content)
            stream.close()
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


def offer(today):
    if today < date(2026, 11, 1):
        return
    path = Path("TODO.md")
    original = todo = path.read_text(encoding="utf-8")
    month = today.strftime("%Y-%m")
    quarter = f"{today.year}-Q{(today.month - 1) // 3 + 1}"
    todo, monthly = insert_review(
        todo, f"Monthly agent architecture review {month}",
        f"Offer the incremental architecture review and wait for agreement ({today}).",
        f"Monthly knowledge review {month}",
        f"Monthly staleness review {month}",
    )
    notices = []
    if monthly:
        notices.append(f"monthly agent architecture review {month}")

    if today >= date(2027, 1, 1):
        todo, quarterly = insert_review(
            todo, f"Quarterly agent architecture review {quarter}",
            f"Offer the strategic architecture review alongside the monthly review. "
            f"Wait for agreement ({today}).",
            f"Quarterly agent rules review {quarter}",
        )
        if quarterly:
            notices.append(f"quarterly agent architecture review {quarter}")

    if todo != original:
        replace_todo(path, todo)
    if notices:
        print(f"ai-sync: offer {' and '.join(notices)}; TODO.md updated. Wait for user agreement.")
        with Path(".sync-notes").open("a", encoding="utf-8") as notes:
            fcntl.flock(notes, fcntl.LOCK_EX)
            for notice in notices:
                notes.write(f"- knowledge-base: offered {notice}; TODO.md updated\n")


if __name__ == "__main__":
    try:
        offer(date.fromisoformat(sys.argv[1]))
    except (OSError, ValueError):
        sys.exit(1)

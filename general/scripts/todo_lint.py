"""Check edited open backlog entries without changing the report path."""
from collections import Counter
from datetime import date
import os
from pathlib import Path
import re
import subprocess

from kb_find import markdown_headings
import todo


LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\n]*)\)")
DATE = re.compile(r"(?<!\d)\d{4}-\d{2}-\d{2}(?!\d)")


def previous_text(root, git):
    """Use HEAD for both index and working-tree comparisons. New KBs start empty."""
    if not (root / ".git").exists():
        return ""
    head = subprocess.run(["git", "rev-parse", "--verify", "--quiet", "HEAD"],
                          cwd=root, stdout=subprocess.PIPE)
    if head.returncode == 1:
        return ""
    head.check_returncode()
    commit = head.stdout.decode("ascii").strip()
    if not git("ls-tree", commit, "--", "TODO.md"):
        return ""
    return git("cat-file", "blob", commit + ":TODO.md").decode("utf-8")


def changed_entries(markdown, previous):
    # Count occurrences so that copying a legacy row or moving it is a new edit.
    remaining = Counter((path, item) for _, path, item in todo.source_entries(previous))
    for number, path, item in todo.source_entries(markdown):
        if remaining[path, item]:
            remaining[path, item] -= 1
        else:
            yield number, path, item


def staged_files(git):
    files = {}
    for entry in git("ls-files", "--stage", "-z").split(b"\0"):
        if not entry:
            continue
        meta, name = entry.split(b"\t", 1)
        mode, oid, stage = meta.decode("ascii").split()
        if stage == "0":
            files[os.fsdecode(name)] = (mode, oid)
    return files


def source_exists(target, root, index, git):
    name, sep, anchor = target.partition("#")
    path = Path(name)
    if path.suffix != ".md" or path.is_absolute() or ".." in path.parts or ":" in name:
        return False
    if index is None:
        resolved = (root / path).resolve()
        if root.resolve() not in resolved.parents or not resolved.is_file():
            return False
        if not sep:
            return True
        text = resolved.read_text(encoding="utf-8")
    else:
        # current is a tracked alias. Never read a worktree target during staged lint.
        if path.parts[0] == "current" and index.get("current", ("",))[0] == "120000":
            alias = git("cat-file", "blob", index["current"][1])
            path = Path(os.fsdecode(alias)).joinpath(*path.parts[1:])
            if path.is_absolute() or ".." in path.parts:
                return False
        mode, oid = index.get(path.as_posix(), ("", ""))
        if mode not in ("100644", "100755"):
            return False
        if not sep:
            return True
        text = git("cat-file", "blob", oid).decode("utf-8")
    return bool(anchor) and any(key == anchor for _, _, _, key in markdown_headings(text.splitlines()))


def valid_dates(text):
    # Neither a source filename nor a code example supplies the entry date.
    dates = DATE.findall(LINK.sub("", text))
    try:
        for value in dates:
            date.fromisoformat(value)
    except ValueError:
        return False
    return bool(dates)


def findings(markdown, root, git, staged, finish, expected):
    changes = list(changed_entries(markdown, previous_text(root, git)))
    index = staged_files(git) if staged and changes else None
    display = todo.load_display(todo.DEFAULT_DISPLAY) if finish and changes else {}
    targets = Counter()
    for number, path, item in changes:
        line = f"line {number}"
        if not path or any(level != i for i, (level, _) in enumerate(path, 2)):
            yield "todo-section", f"{line}: use a layer and consecutive heading levels"
        plain = re.sub(r"`[^`\n]*`", "", item)
        if not valid_dates(plain):
            yield "todo-date", f"{line}: missing or invalid calendar date"
        links = LINK.findall(plain)
        refs = [target for label, target in links if label.casefold() == "src"]
        if not refs:
            # Earlier entries also cite a local plan or audit as their source.
            refs = [target for label, target in links if label.casefold() in ("plan", "audit")]
        if not refs or not all(source_exists(ref, root, index, git) for ref in refs):
            yield "todo-source", f"{line}: missing or unresolved Markdown source or heading"
        if finish:
            headings = tuple(title for _, title in path)
            if any(todo.missing_descriptions([(headings, item)], display).values()):
                yield "todo-display", f"{line}: refresh Russian titles with todo.py --missing"
            else:
                targets[" > ".join(headings), display["tasks"][todo.task_key(item)]] += 1
    for section, title in expected:
        if targets[section, title] != 1:
            yield "todo-section", "expected exactly one changed task with the requested heading path and title"

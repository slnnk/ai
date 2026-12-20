#!/usr/bin/env python3
"""Lint the ~/ai knowledge base against the conventions in AGENTS.md.

Usage:
    kb_lint.py              check all layers, print findings, exit 1 on errors
    kb_lint.py --staged     check only files staged in git (used by ai-sync.sh)
    kb_lint.py --paths FILE [FILE ...]  check selected working-tree Markdown files
    kb_lint.py --finish "system: result"  lint, rebuild and verify indexes, record result
        [--expect-todo "Layer > System" "Russian title"]  verify an added/edited task
    kb_lint.py --commit-message FILE  check a generated Git commit message for credentials
    kb_lint.py --quiet      print only the summary line

Checks (E = error, W = warning):
  E frontmatter    missing block, or system/status/checked missing or malformed
  E log-name       knowledge/log/ file not named YYYY-MM-DD-<system>-<slug>.md
  W log-system     the <system> part of a log filename differs from frontmatter
  W reference      unsupported local heading, Python symbol or CLI option in active guidance
  E link           relative or ~/ai link target does not exist
  E secret         token/password/private key pattern in any file
  E leak           company identifier in general/ (from companies/*/lint-identifiers.txt
                   plus private IP ranges and *.corp hosts)
  W language       more than 60 Cyrillic characters outside code (notes are English)
  E todo-*         changed open tasks: dates, sources, heading levels, display on finish

Exit codes: 0 clean or warnings only, 1 errors found, 2 usage or incomplete check.
"""
import argparse
import ast
import codecs
import fcntl
import functools
import os
import pathlib
import re
import subprocess
import sys

from kb_paths import DEFAULT_LAYERS, knowledge_dirs, markdown_files

AI_ROOT = pathlib.Path(os.environ.get("AI_ROOT", pathlib.Path.home() / "ai"))
STATUSES = {"verified", "hypothesis", "outdated"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LOG_NAME_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
SUMMARY_MIN_BYTES = 8 * 1024
AGENTS_MAX_BYTES = 5632
SKIP_NAMES = {"INDEX.md", "README.md", "CONTEXT.md", "TODO.md", "AGENTS.md"}
SECRET_RES = [
    re.compile(p) for p in (
        r"glpat-[A-Za-z0-9_-]{15,}",                 # GitLab PAT
        r"gh[pousr]_[A-Za-z0-9]{30,}",               # GitHub tokens
        r"AKIA[0-9A-Z]{16}",                          # AWS access key
        r"hvs\.[A-Za-z0-9]{20,}",                     # Vault token
        r"xox[abpr]-[A-Za-z0-9-]{20,}",               # Slack
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
        r"(?i)(password|passwd|secret|token)\s*[=:]\s*['\"](?![$<{%])[^'\"\s]{8,}['\"]",  # literal, not $VAR or <placeholder>
        r"eyJ[A-Za-z0-9_-]{20,}\.eyJ[A-Za-z0-9_-]{20,}",  # JWT
    )
]
DEFAULT_LEAK_RES = [
    re.compile(r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"),
    re.compile(r"\b192\.168\.\d{1,3}\.\d{1,3}\b"),
    re.compile(r"\b172\.(1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}\b"),
    re.compile(r"\b[a-z0-9.-]+\.corp\b"),
]
LEAK_ALLOW_RES = [re.compile(r"\b192\.168\.[01]\.1\b"), re.compile(r"\b172\.17\.0\.\d+\b")]  # home router, docker default bridge


def find_cause(text, regexes):
    for r in regexes:
        m = r.search(text)
        if m:
            return m.group(0)
    return None


def strip_code(text):
    out, code = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            code = not code
            continue
        if not code:
            out.append(line)
    prose = "\n".join(out)
    # Code spans close only with a backtick run of the same length. Unmatched
    # or escaped opening delimiters remain prose so they cannot hide warnings.
    runs = list(re.finditer(r"`+", prose))
    out, start, i = [], 0, 0
    while i < len(runs):
        opening = runs[i]
        pos = opening.start()
        while pos > 0 and prose[pos - 1] == "\\":
            pos -= 1
        if (opening.start() - pos) % 2:
            i += 1
            continue
        closing = next((j for j in range(i + 1, len(runs))
                        if len(runs[j].group()) == len(opening.group())), None)
        if closing is None:
            i += 1
            continue
        out.append(prose[start:opening.start()])
        out.append(" ")
        start = runs[closing].end()
        i = closing + 1
    out.append(prose[start:])
    return "".join(out)


def parse_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    meta = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return meta
        if ":" in line:
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
    return None


def load_leak_patterns():
    pats = list(DEFAULT_LEAK_RES)
    for f in AI_ROOT.glob("companies/*/lint-identifiers.txt"):
        for line in f.read_text(errors="replace").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                pats.append(re.compile(re.escape(line), re.I))
    return pats


def working_notes():
    for knowledge in knowledge_dirs(AI_ROOT, DEFAULT_LAYERS):
        # Validate the configured knowledge roots even though lint also checks
        # Markdown outside them and reads the company layer by its real path.
        with os.scandir(knowledge):
            pass
    for layer in ("general", "personal", "companies"):
        directory = AI_ROOT / layer
        if directory.exists() or directory.is_symlink():
            yield from markdown_files(directory)
    if (AI_ROOT / "AGENTS.md").exists():
        yield AI_ROOT / "AGENTS.md"
    if (AI_ROOT / "TODO.md").exists():
        yield AI_ROOT / "TODO.md"


def git(*args):
    return subprocess.run(["git", *args], cwd=AI_ROOT, stdout=subprocess.PIPE, check=True,
                          env={**os.environ, "GIT_NO_REPLACE_OBJECTS": "1"}).stdout


def staged_blobs():
    top = pathlib.Path(os.fsdecode(git("rev-parse", "--show-toplevel")[:-1]))
    if top.resolve() != AI_ROOT.resolve():
        raise ValueError(f"{AI_ROOT}: expected Git repository root")
    raw = git("diff", "--cached", "--raw", "--no-abbrev", "--no-renames",
              "--ita-invisible-in-index", "-z")
    entries = raw.split(b"\0")
    if entries[-1] or len(entries) % 2 != 1:
        raise ValueError("incomplete staged file inventory")
    for header, name in zip(entries[0:-1:2], entries[1::2]):
        _, mode, _, oid, status = header.split()
        path = AI_ROOT / os.fsdecode(name)
        if status == b"D":
            continue
        if status not in (b"A", b"M", b"T"):
            raise ValueError(f"{str(path)!r}: cannot inspect index entry ({os.fsdecode(status)})")
        # A gitlink stores a commit ID and has no file contents in this repo.
        if mode == b"160000":
            yield path, mode, None
            continue
        try:
            yield path, mode, git("cat-file", "blob", oid.decode("ascii"))
        except subprocess.CalledProcessError as error:
            raise ValueError(f"{str(path)!r}: cannot read staged blob") from error


def decode_blob(blob):
    if blob.startswith((codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE)):
        return blob.decode("utf-32", errors="replace")
    if blob.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
        return blob.decode("utf-16", errors="replace")
    return blob.decode("utf-8-sig", errors="replace")


def lint_inputs(staged, report_secret, paths=None):
    if not staged:
        for path in sorted(set(working_notes() if paths is None else paths)):
            text = path.read_text(errors="replace")
            if find_cause(text, SECRET_RES):
                report_secret(path, "looks like a credential")
            yield path, text
        return
    for path, mode, blob in staged_blobs():
        if path.name == ".env":
            report_secret(path, ".env files must not be staged")
        if blob is None:
            continue
        text = decode_blob(blob)
        if find_cause(text, SECRET_RES):
            report_secret(path, "looks like a credential")
        if path.suffix == ".md" and mode != b"120000":
            yield path, text


def reference_checker(staged):
    """Check explicit references without importing or executing a target script."""
    root = AI_ROOT.resolve()
    index = None

    @functools.lru_cache(maxsize=128)
    def definitions(relative):
        nonlocal index
        if staged:
            if index is None:
                from todo_lint import staged_files
                index = staged_files(git)
            mode, oid = index.get(relative.as_posix(), ("", ""))
            if mode not in ("100644", "100755"):
                return None
            text = git("cat-file", "blob", oid).decode("utf-8")
        else:
            path = (root / relative).resolve()
            if root not in path.parents or not path.is_file():
                return None
            text = path.read_text(encoding="utf-8")
        if relative.suffix == ".md":
            from kb_find import markdown_headings
            return {key for _, _, _, key in markdown_headings(text.splitlines())}
        tree = ast.parse(text)
        names = {node.name for node in tree.body
                 if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))}
        names.update(arg.value for call in ast.walk(tree)
                     if isinstance(call, ast.Call) and getattr(call.func, "attr", "") == "add_argument"
                     for arg in call.args if isinstance(arg, ast.Constant)
                     and isinstance(arg.value, str) and arg.value.startswith("--"))
        return names

    def references(note, line):
        for name, anchor in re.findall(r"\]\(([^\s)#]*)#([\w-]+)\)", line):
            if ":" in name or name.startswith(("/", "~")):
                continue
            target = pathlib.Path(os.path.normpath(note.parent / name)) if name else note
            if ".." in target.parts or target.suffix not in (".py", ".md"):
                continue
            if target.suffix == ".py" and re.fullmatch(r"L\d+(?:-L\d+)?", anchor):
                continue
            yield target, anchor, "heading" if target.suffix == ".md" else "Python symbol"
        for name, flag in re.findall(r"(?<![\w.-])([\w-]+\.py)\s+(--[\w-]+)", line):
            if flag != "--help":
                yield pathlib.Path("general/scripts") / name, flag, "CLI option"

    def check(note, text):
        # Historical reports intentionally refer to older versions.
        if note.parts[:2] not in (("general", "knowledge"), ("general", "skills")) or "log" in note.parts:
            return
        fence = None
        for number, line in enumerate(text.splitlines(), 1):
            marker = re.match(r"^\s*(`{3,}|~{3,})", line)
            if marker:
                if not fence:
                    fence = marker[1]
                elif marker[1].startswith(fence) and not line[marker.end():].strip():
                    fence = None
                continue
            if fence:
                continue
            for path, target, kind in references(note, line):
                try:
                    names = definitions(path)
                except (OSError, ValueError, SyntaxError, RuntimeError, subprocess.CalledProcessError):
                    yield f"line {number}: cannot verify {kind}"
                    continue
                if names is not None and target not in names:
                    yield f"line {number}: check {kind} against its source"
    return check


def finish(summary):
    """Rebuild only stale files, verify the result and record one local work line."""
    builder = pathlib.Path(__file__).resolve().with_name("build_index.py")
    for args in ([], ["--check"]):
        status = subprocess.run([sys.executable, str(builder), *args],
                                env={**os.environ, "AI_ROOT": str(AI_ROOT)}).returncode
        if status:
            print("kb-lint: index step failed; summary not recorded", file=sys.stderr)
            return status if status > 0 else 2
    path = AI_ROOT / ".sync-notes"
    entry = "- " + summary
    if path.is_symlink():
        raise OSError("refusing to append a KB result through a symlink")
    with path.open("a+", encoding="utf-8") as notes:
        fcntl.flock(notes, fcntl.LOCK_EX)
        notes.seek(0)
        previous = notes.read()
        if entry not in previous.splitlines():
            if previous and not previous.endswith("\n"):
                notes.write("\n")
            notes.write(entry + "\n")
            notes.flush()
        notes.seek(0)
        if entry not in notes.read().splitlines():
            raise OSError("could not verify .sync-notes")
    if pathlib.Path(__file__).with_name("codex_maintenance.py").is_file():
        from codex_maintenance import session_update
        session_update(AI_ROOT, finished=True)
    print("kb-lint: indexes and .sync-notes verified")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    inputs = ap.add_mutually_exclusive_group()
    inputs.add_argument("--staged", action="store_true")
    inputs.add_argument("--commit-message", type=pathlib.Path)
    inputs.add_argument("--paths", nargs="+", type=pathlib.Path)
    inputs.add_argument("--finish", metavar="SUMMARY", help="complete KB edits and record system: result")
    ap.add_argument("--expect-todo", nargs=2, action="append", default=[], metavar=("SECTION", "TITLE"),
                    help="with --finish, require an exact source heading path and Russian title")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--codes-only", action="store_true", help="omit diagnostic details that quote source text")
    args = ap.parse_args()
    if args.expect_todo and args.finish is None:
        ap.error("--expect-todo requires --finish")
    if args.finish is not None:
        args.finish = args.finish.strip()
        if (len(args.finish.splitlines()) != 1 or not re.fullmatch(r"[\w./-]+: +\S.*", args.finish)
                or find_cause(args.finish, SECRET_RES)):
            ap.error("expected a single non-secret summary in the form 'system: result'")
        if args.expect_todo and not (AI_ROOT / "TODO.md").is_file():
            ap.error("cannot verify expected tasks without TODO.md")

    if args.commit_message is not None:
        try:
            text = decode_blob(args.commit_message.read_bytes())
        except OSError:
            print("kb-lint: cannot read generated commit message", file=sys.stderr)
            return 2
        if find_cause(text, SECRET_RES):
            print("E secret      generated commit message: looks like a credential", file=sys.stderr)
            return 1
        return 0

    paths = None
    if args.paths is not None:
        root = AI_ROOT.resolve()
        paths = []
        for path in args.paths:
            path = (root / path.expanduser()).resolve()
            if root not in path.parents or path.suffix != ".md":
                ap.error("--paths requires Markdown files inside the knowledge base")
            paths.append(AI_ROOT / path.relative_to(root))

    leak_res = load_leak_patterns()
    errors, warnings = [], []
    check_references = reference_checker(args.staged)

    def err(f, code, msg):
        if args.codes_only:
            errors.append(f"E {code:<11} {str(f.relative_to(AI_ROOT))!r}")
        else:
            errors.append(f"E {code:<11} {f.relative_to(AI_ROOT)}: {msg}")

    def warn(f, code, msg):
        if args.codes_only:
            warnings.append(f"W {code:<11} {str(f.relative_to(AI_ROOT))!r}")
        else:
            warnings.append(f"W {code:<11} {f.relative_to(AI_ROOT)}: {msg}")

    def report_secret(path, message):
        # Escape newlines/control characters and never show credential bytes.
        if args.codes_only:
            errors.append(f"E secret      {str(path.relative_to(AI_ROOT))!r}")
        else:
            errors.append(f"E secret      {str(path.relative_to(AI_ROOT))!r}: {message}")

    for f, text in lint_inputs(args.staged, report_secret, paths):
        rel = f.relative_to(AI_ROOT)
        is_note = f.name not in SKIP_NAMES and "knowledge" in rel.parts and f.parent != AI_ROOT

        if f == AI_ROOT / "AGENTS.md" and len(text.encode()) > AGENTS_MAX_BYTES:
            warn(f, "size", f"{len(text.encode())} bytes, over {AGENTS_MAX_BYTES}; move details to "
                            "general/knowledge/README.md or CONTEXT.md")

        # leaks: general layer only
        if rel.parts[0] == "general" and (f.name == "README.md" or f.name not in SKIP_NAMES):
            # code blocks count too: recipes must be publishable as is
            matches = (m.group(0) for r in leak_res for m in r.finditer(text))
            leak = next((value for value in matches
                         if not any(a.fullmatch(value) for a in LEAK_ALLOW_RES)), None)
            if leak is not None:
                err(f, "leak", f"company identifier '{leak}'")

        if f == AI_ROOT / "TODO.md":
            from todo_lint import findings
            for code, message in findings(text, AI_ROOT, git, args.staged, args.finish is not None,
                                          args.expect_todo):
                err(f, code, message)

        for message in check_references(rel, text):
            warn(f, "reference", message)

        if not is_note:
            continue

        # frontmatter
        meta = parse_frontmatter(text)
        if meta is None:
            err(f, "frontmatter", "missing frontmatter block")
        else:
            if not meta.get("system"):
                err(f, "frontmatter", "system is missing")
            if meta.get("status") not in STATUSES:
                err(f, "frontmatter", f"status must be one of {sorted(STATUSES)}, got {meta.get('status')!r}")
            if not DATE_RE.match(meta.get("checked", "")):
                err(f, "frontmatter", f"checked must be YYYY-MM-DD, got {meta.get('checked')!r}")
            # Scoped decisions are independent of the note's evidence status.
            from kb_find import decision
            try:
                decision(meta, f, AI_ROOT)
            except (ValueError, OSError) as e:
                err(f, "decision", str(e))

        # log filename
        if "log" in rel.parts and rel.parts[rel.parts.index("log") - 1] == "knowledge":
            m = LOG_NAME_RE.match(f.name)
            if not m:
                err(f, "log-name", "expected YYYY-MM-DD-<system>-<slug>.md, lowercase, no dots")
            elif meta and meta.get("system") and not m.group(2).startswith(meta["system"]):
                warn(f, "log-system", f"filename does not start with system '{meta['system']}'")

        # links
        for m in re.finditer(r"\]\(([^)\s#]+)(#[^)]*)?\)", text):
            t = m.group(1)
            if re.match(r"^[a-z][a-z0-9+.-]*://", t) or t.startswith("mailto:"):
                continue
            p = pathlib.Path(os.path.expanduser(t)) if t.startswith(("~", "/")) else (f.parent / t)
            if not p.exists():
                err(f, "link", f"target not found: {t}")

        # summary: long maps and recipes are read on every task; logs are not
        if (len(text.encode()) > SUMMARY_MIN_BYTES and "log" not in rel.parts
                and f.name != "repos.md"
                and not re.search(r"^## Summary\b", text, re.M)):
            warn(f, "summary", f"{len(text.encode()) // 1024} KB and no '## Summary' section")

        # language
        cyr = len(re.findall(r"[А-Яа-яЁё]", strip_code(text)))
        if cyr > 60:
            warn(f, "language", f"{cyr} Cyrillic characters outside code blocks and inline code")

    if not args.quiet:
        for line in errors + warnings:
            print(line)
    print(f"kb-lint: {len(errors)} errors, {len(warnings)} warnings"
          + (" (staged files only)" if args.staged else ""))
    if errors:
        return 1
    if args.finish is not None:
        return finish(args.finish)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"kb-lint: error: {error}", file=sys.stderr)
        sys.exit(2)

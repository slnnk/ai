#!/usr/bin/env python3
"""Install or refresh the managed Codex Sol executor profile."""

import argparse
import fcntl
import hashlib
import os
from pathlib import Path
import stat
import tempfile


ROLE = "sol_executor.toml"
RECEIPT = ".sol_executor.sha256"


def atomic_write(path, data):
    handle = tempfile.NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False)
    temporary = Path(handle.name)
    try:
        with handle:
            handle.write(data)
        temporary.replace(path)
    finally:
        if temporary.exists():
            temporary.unlink()


def digest(data):
    return hashlib.sha256(data).hexdigest().encode() + b"\n"


def refresh(source, target, *, install):
    receipt = target.with_name(RECEIPT)
    if not install and not receipt.exists():
        return
    expected = receipt.read_bytes() if receipt.exists() else None
    content = source.read_bytes()
    checksum = digest(content)
    current = None
    try:
        mode = target.lstat().st_mode
    except FileNotFoundError:
        pass
    else:
        if stat.S_ISREG(mode):
            current = target.read_bytes()
            if current != content and digest(current) != expected:
                raise ValueError("the existing Sol executor profile has local changes")
        elif not (stat.S_ISLNK(mode) and target.resolve() == source.resolve()):
            raise ValueError("the Sol executor profile path is already in use")
    if current != content:
        atomic_write(target, content)
    if expected != checksum:
        atomic_write(receipt, checksum)
    if current != content:
        print("ai-sync: Sol executor profile updated")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--install", action="store_true", help="opt in or migrate the original role link")
    args = parser.parse_args()
    source = args.root / "personal" / "codex" / "agents" / ROLE
    directory = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "agents"
    try:
        if args.install:
            directory.mkdir(parents=True, exist_ok=True)
        elif not (directory / RECEIPT).exists():
            return 0
        fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            refresh(source, directory / ROLE, install=args.install)
        finally:
            os.close(fd)
    except (OSError, ValueError) as err:
        print(f"ai-sync: Sol executor profile sync failed ({err.strerror if isinstance(err, OSError) else err})")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

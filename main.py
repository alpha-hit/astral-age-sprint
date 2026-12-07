#!/usr/bin/env python3
"""Astral Age Sprint: One Minute of Star Magic.

make.fun entry for competition
u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.
The program reads its own repository, measures it honestly, and turns
those real numbers into exactly one line of star magic: a single astral
line describing the repo as a tiny constellation. Deterministic: the same
repository always charts to the same line. Writes the line to
/output/entry.txt and prints it. The line is original work, written for
this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines, TODOs, tests and comments."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    todos = 0
    comments = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        todos += sum(1 for line in lines if "TODO" in line or "FIXME" in line)
        comments += sum(1 for line in lines if line.strip().startswith("#"))
    tests = sum(
        1 for p in py_files
        if p.name.startswith("test_") or p.name.endswith("_test.py")
    )
    return {
        "files": len(py_files),
        "lines": total_lines,
        "todos": todos,
        "tests": tests,
        "comments": comments,
    }


def _count(n: int, singular: str, plural: str) -> str:
    """'1 file', '0 tests', '3 TODOs' — number plus the right word."""
    return f"{n} {singular if n == 1 else plural}"


def _verb(n: int, singular: str, plural: str) -> str:
    """'aligns' for one, 'align' for many."""
    return singular if n == 1 else plural


def astral_line(stats: dict) -> str:
    """One line: the repo as a constellation, charted from real numbers."""
    files = stats["files"]
    lines = stats["lines"]
    todos = stats["todos"]
    tests = stats["tests"]
    comments = stats["comments"]
    return (
        f"In one minute of star magic, {_count(files, 'Python file', 'Python files')} "
        f"{_verb(files, 'aligns', 'align')} into a constellation of "
        f"{_count(lines, 'line', 'lines')}, burning "
        f"{_count(todos, 'TODO', 'TODOs')} as shooting stars while "
        f"{_count(tests, 'test', 'tests')} "
        f"{_verb(tests, 'holds', 'hold')} the orbit and "
        f"{_count(comments, 'comment', 'comments')} "
        f"{_verb(comments, 'whispers', 'whisper')} the star chart — "
        f"look up, the sky already shipped."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = astral_line(measure(root))
    assert line.count("\n") == 0, "the line must be exactly one line"
    assert len(line) > 40, "the line is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

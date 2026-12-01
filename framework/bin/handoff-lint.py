#!/usr/bin/env python3
"""handoff-lint — is this handoff enough for a fresh agent to resume?

Usage: handoff-lint.py <project-path> [--handoff handoff/COORDINATOR.md]

Errors: missing file, no next step, no "do not replay", a possible secret.
Warnings: git HEAD not mentioned, nothing about what not to touch.
Read-only. Exit 1 on errors.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

SECRET = re.compile(
    r"(api[_-]?key|secret|password|BEGIN [A-Z ]*PRIVATE KEY|authorization:|bearer\s+[A-Za-z0-9._-]{20,})",
    re.I,
)
HEX = re.compile(r"\b[0-9a-f]{7,40}\b")


def run(cmd: list[str], cwd: Path) -> str:
    try:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:
        return ""


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: handoff-lint.py <project-path> [--handoff path]")
        return 2
    project = Path(sys.argv[1]).expanduser().resolve()
    handoff_rel = "handoff/COORDINATOR.md"
    if "--handoff" in sys.argv:
        handoff_rel = sys.argv[sys.argv.index("--handoff") + 1]
    handoff = project / handoff_rel

    if not handoff.exists():
        print(f"ERROR missing handoff: {handoff}")
        return 1
    text = handoff.read_text(encoding="utf-8", errors="replace")
    errors: list[str] = []
    warnings: list[str] = []

    # shortcut: the word "next" counts; tighten if a handoff games it
    if not re.search(r"next", text, re.I):
        errors.append("no next step (add a Next section)")
    if "replay" not in text.lower():
        errors.append("resume line must say not to replay the old chat")
    if "`" not in text and not re.search(r"\b(git|scripts/)\b", text):
        errors.append("no command to run (put the next command in `backticks`)")
    for line_no, line in enumerate(text.splitlines(), 1):
        if SECRET.search(line):
            errors.append(f"possible secret at line {line_no}")

    if not re.search(r"do not touch|ownership|never\b|do not (commit|sign|merge|stage)", text, re.I):
        warnings.append("nothing says what not to touch")

    head = run(["git", "rev-parse", "HEAD"], project)
    if head and not any(head.startswith(h) or h.startswith(head[:7]) for h in HEX.findall(text)):
        warnings.append(f"HEAD {head[:7]} is not in the handoff")

    for warning in warnings:
        print(f"WARN  {warning}")
    for error in errors:
        print(f"ERROR {error}")
    print(f"handoff-lint: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""handoff-lint — validate a project coordinator handoff before retirement.

Usage: handoff-lint.py <project-path> [--handoff handoff/COORDINATOR.md]

Checks the required schema, placeholders, contradictory worker rows, HEAD, secrets,
freshness, next-action commands, resume line, and the acceptance quiz score.
Read-only. Exit 1 on errors, 0 on warnings only.
"""
from __future__ import annotations

import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REQUIRED = [
    "## Header", "## State", "## Workers", "## Ownership", "## Decisions",
    "## Next 3 actions", "## Risks", "## User", "## Evidence",
    "## Known unknowns", "## Resume line",
]
SECRET = re.compile(
    r"(api[_-]?key|secret|password|BEGIN [A-Z ]*PRIVATE KEY|authorization:|bearer\s+[A-Za-z0-9._-]{20,})",
    re.I,
)
HEX = re.compile(r"\b[0-9a-f]{7,40}\b")
PLACEHOLDER = re.compile(r"<[^>\n]{1,80}>")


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

    errors: list[str] = []
    warnings: list[str] = []

    if not handoff.exists():
        print(f"ERROR missing handoff: {handoff}")
        return 1
    text = handoff.read_text(encoding="utf-8", errors="replace")

    for heading in REQUIRED:
        if heading not in text:
            errors.append(f"missing section: {heading}")

    for line_no, line in enumerate(text.splitlines(), 1):
        if PLACEHOLDER.search(line) and not line.lstrip().startswith(">"):
            errors.append(f"unfilled placeholder at line {line_no}: {line.strip()[:70]}")
        if SECRET.search(line):
            errors.append(f"possible secret at line {line_no}")

    # Contradictory worker rows: a row that says both done and running/queued.
    for line_no, line in enumerate(text.splitlines(), 1):
        low = line.lower()
        if low.startswith("|") and "done" in low and ("running" in low or "queued" in low):
            warnings.append(f"worker row may be stale (done + running/queued) at line {line_no}")

    # Next actions must contain at least one command or doc path.
    section = text.split("## Next 3 actions", 1)
    if len(section) == 2:
        block = section[1].split("## ", 1)[0]
        if "`" not in block and "handoff/" not in block and "docs/" not in block:
            errors.append("Next 3 actions has no command/doc path")

    # Resume line must be copy-pasteable and point to the playbook.
    if "PLAYBOOK" not in text or "replay" not in text.lower():
        errors.append("resume line must mention PLAYBOOK and 'do not replay'")

    # HEAD consistency.
    head = run(["git", "rev-parse", "HEAD"], project)
    if head:
        if not any(head.startswith(h) or h.startswith(head[:7]) for h in HEX.findall(text)):
            warnings.append(f"HEAD {head[:7]} not found in the handoff")

    # Freshness (warning only; a handoff may be read later).
    m = re.search(r"Time \(ISO\):\s*([0-9T:+\-Z.]+)", text)
    if m:
        try:
            stamp = datetime.fromisoformat(m.group(1).replace("Z", "+00:00"))
            age = datetime.now(timezone.utc) - stamp.astimezone(timezone.utc)
            if age.total_seconds() > 7200:
                warnings.append(f"handoff is {age.total_seconds()/3600:.1f}h old")
        except ValueError:
            warnings.append("could not parse handoff Time (ISO)")

    # Acceptance quiz.
    quiz = project / "handoff/ACCEPTANCE.md"
    if not quiz.exists():
        errors.append("missing handoff/ACCEPTANCE.md (run handoff-accept)")
    else:
        qtext = quiz.read_text(encoding="utf-8", errors="replace")
        score = re.search(r"Score:\s*(\d+)\s*/\s*10", qtext)
        if not score:
            errors.append("acceptance quiz has no 'Score: N/10'")
        elif int(score.group(1)) < 8:
            errors.append(f"acceptance quiz score {score.group(1)}/10 is below 8/10")
        answers = len(re.findall(r"^\s*\d+[.)]\s", qtext, re.M))
        if answers < 10:
            warnings.append(f"acceptance quiz has {answers}/10 numbered answers")

    for warning in warnings:
        print(f"WARN  {warning}")
    for error in errors:
        print(f"ERROR {error}")
    print(f"handoff-lint: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

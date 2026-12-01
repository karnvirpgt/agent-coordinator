#!/usr/bin/env python3
"""succession-check — does this handoff match the live tree?

Complements handoff-lint: lint checks that a handoff is *complete*, this checks that
it is *true*. Read-only. Exit 1 when any gap remains, so it can gate a relay.

Usage:
    succession-check.py <project-path> [--accepted]

    --accepted   also require the incoming coordinator's `## Accepted` block
                 (six lines: outcome, gate, HEAD, next command, top risk, unverified)
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

HANDOFF = "handoff/COORDINATOR.md"
ACCEPT_FIELDS = ["outcome", "gate", "head", "next command", "top risk", "unverified"]
FILE_PREFIX = re.compile(r"^[+-]{0,3}\s*[AMDRU?!]{1,2}\s+(\S+)")


def run(cmd: list[str], cwd: Path) -> str:
    try:
        out = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=15)
        return out.stdout.strip()
    except Exception:
        return ""


def section(text: str, heading: str) -> str:
    marker = f"## {heading}"
    if marker not in text:
        return ""
    block = text.split(marker, 1)[1]
    return block.split("\n## ", 1)[0].strip()


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: succession-check.py <project-path> [--accepted]")
        return 2
    project = Path(sys.argv[1]).expanduser().resolve()
    want_accept = "--accepted" in sys.argv
    handoff = project / HANDOFF
    gaps: list[str] = []
    notes: list[str] = []

    if not handoff.exists():
        print(f"GAP  missing {HANDOFF}")
        return 1
    text = handoff.read_text(encoding="utf-8", errors="replace")
    low = text.lower()

    # --- live facts ------------------------------------------------------------
    head = run(["git", "rev-parse", "HEAD"], project)
    short = head[:7] if head else ""
    branch = run(["git", "branch", "--show-current"], project)
    dirty = run(["git", "status", "--porcelain"], project)

    if not head:
        notes.append("not a git repo (or git unavailable): HEAD checks skipped")
    else:
        if not re.search(rf"\b{short}\b", text):
            gaps.append(f"handoff does not mention live HEAD {short}")
        if branch and branch not in text:
            notes.append(f"branch '{branch}' not named in the handoff")
        if dirty:
            if "dirty" not in low:
                gaps.append("tree is dirty but the handoff does not say dirty")
            for line in dirty.splitlines():
                m = FILE_PREFIX.match(line) or re.match(r"^\s*\S{1,2}\s+(\S+)", line)
                if m:
                    path = m.group(1).strip('"')
                    if path not in text:
                        gaps.append(f"dirty file not named in the handoff: {path}")
        elif "dirty" in low and "clean" not in low:
            gaps.append("tree is clean but the handoff claims dirty files")

    # --- the next move is executable ------------------------------------------
    nxt = section(text, "Next 3 actions")
    if not nxt:
        gaps.append("no ## Next 3 actions section")
    elif "`" not in nxt:
        gaps.append("next actions carry no command in backticks")

    # --- what is not proven is stated -----------------------------------------
    evidence = section(text, "Evidence")
    if evidence and "unverified" not in evidence.lower():
        gaps.append("Evidence section does not list what is unverified")

    risks = section(text, "Risks")
    if risks:
        rows = [r for r in risks.splitlines() if r.strip().startswith("|")]
        if len(rows) < 3:  # header + separator + at least one risk
            gaps.append("no concrete risk row")
    else:
        gaps.append("no ## Risks section")

    # --- ownership: someone is named ------------------------------------------
    own = section(text, "Ownership")
    if own and "active writer" in own.lower():
        line = [l for l in own.splitlines() if "active writer" in l.lower()][0]
        if not re.search(r"(none|nobody|no writer)", line.lower()):
            gaps.append("an active writer is named: do not relay mid-write")
    elif own:
        gaps.append("Ownership section does not name the active writer")

    # --- the incoming arrived ------------------------------------------------
    accepted = section(text, "Accepted")
    if want_accept:
        if not accepted:
            gaps.append("no ## Accepted block (incoming has not restated the relay)")
        else:
            body = accepted.lower()
            for field in ACCEPT_FIELDS:
                if field not in body:
                    gaps.append(f"Accepted block is missing '{field}'")
            if "round" in body and re.search(r"round\s*[4-9]", body):
                gaps.append("cross-check exceeded three rounds: escalate to the owner")

    for note in notes:
        print(f"NOTE {note}")
    for gap in gaps:
        print(f"GAP  {gap}")
    print(f"succession-check: {len(gaps)} gap(s), {len(notes)} note(s)")
    return 1 if gaps else 0


if __name__ == "__main__":
    raise SystemExit(main())

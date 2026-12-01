#!/usr/bin/env python3
"""Read-only relay check. Exit 0 on a match, 1 on a gap, 2 on invalid usage."""
import argparse
import hashlib
import os
import re
import subprocess
from pathlib import Path

HANDOFF = "handoff/COORDINATOR.md"
READBACK = {"Relay": "Relay", "Outcome": "Outcome", "Gate": "Gate", "HEAD": "HEAD",
            "Next command": "Next", "Top risk": "Risks", "Unverified": "Unverified"}


def git(project, *args, check=True):
    return subprocess.run(["git", *args], cwd=project, capture_output=True,
                          env={**os.environ, "LC_ALL": "C", "GIT_OPTIONAL_LOCKS": "0"},
                          timeout=15, check=check)


def facts(project):
    probe = git(project, "rev-parse", "--is-inside-work-tree", check=False)
    if probe.returncode:
        if b"not a git repository" not in probe.stderr or any(
            (p / ".git").exists() for p in (project, *project.parents)
        ):
            raise ValueError("Git state unavailable")
        return {"HEAD": "non-git", "Branch": "non-git", "Working tree": "verify manually"}
    if probe.stdout.strip() != b"true":
        raise ValueError("project is not a working tree")
    head = git(project, "rev-parse", "--verify", "HEAD").stdout.decode().strip()
    branch = git(project, "branch", "--show-current").stdout.decode().strip() or "detached"
    # Exclude the relay file itself: writing the receipt must not invalidate it.
    status = git(project, "status", "--porcelain=v1", "-z", "--untracked-files=all",
                 "--", ".", f":(exclude){HANDOFF}").stdout
    tree = "dirty " + hashlib.sha256(status).hexdigest() if status else "clean"
    return {"HEAD": head, "Branch": branch, "Working tree": tree}


def verify(text, live, accepted):
    chunks = re.split(r"^## ([^\n]+)$", text, flags=re.M)
    sections = {}
    for name, body in zip(chunks[1::2], chunks[2::2]):
        if name in sections:
            raise ValueError(f"duplicate section: {name}")
        sections[name] = body.strip()

    for name in {*READBACK.values(), *live, "Now", "Ownership", "Do not touch", "Resume"}:
        value = sections.get(name, "")
        if not value or re.search(r"<[^<>\n]+>", value):
            raise ValueError(f"missing or unfilled: {name}")
    for name, expected in live.items():
        if sections[name] != expected:
            raise ValueError(f"live {name} differs; refresh --facts and review")
    if not re.fullmatch(r"`[^`\n]+`", sections["Next"]):
        raise ValueError("Next must be one command in backticks")
    if any("\n" in sections[name] for name in READBACK.values()):
        raise ValueError("each read-back fact must fit on one line")
    if "Accepted" not in sections:
        raise ValueError("missing Accepted section")
    if accepted:
        expected = [f"{label}: {sections[name]}" for label, name in READBACK.items()]
        if sections["Accepted"].splitlines() != expected:
            raise ValueError("Accepted must match this relay ID and all six facts, in order")
    elif sections["Accepted"]:
        raise ValueError("clear previous acceptance before starting a new relay")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--facts", action="store_true", help="print current Git facts for the handoff")
    mode.add_argument("--accepted", action="store_true", help="require an exact read-back record")
    args = parser.parse_args()
    project = args.project.expanduser().resolve()
    try:
        live = facts(project)
        if args.facts:
            for name, value in live.items():
                print(f"{name}: {value}")
            return 0
        verify((project / HANDOFF).read_text(encoding="utf-8"), live, args.accepted)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"GAP: {exc}")
        return 1
    print("PASS: relay record matches checked facts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

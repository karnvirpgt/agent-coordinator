#!/usr/bin/env python3
"""coordinator-status — one short view of the coordinator's world (read-only)."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
ROOT = HOME / "OCRA PROJECTS/agent-coordinator"
MEM = ROOT / "memory"


def run(cmd: list[str]) -> str:
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=15).stdout.strip()
    except Exception:
        return ""


def main() -> None:
    print(f"coordinator repo: {ROOT}")
    print(f"memory: {MEM} ({'present' if MEM.exists() else 'missing'})")
    if MEM.exists():
        files = sorted(p.name for p in MEM.glob("*.md"))
        print("memory files:", ", ".join(files) if files else "none")

    projects = MEM / "PROJECTS.md"
    if projects.exists():
        print("\n-- projects --")
        print("\n".join(projects.read_text(encoding="utf-8", errors="replace").splitlines()[:30]))

    if len(sys.argv) > 1:
        project = Path(sys.argv[1]).expanduser().resolve()
        print(f"\n-- project: {project} --")
        print("HEAD:", run(["git", "-C", str(project), "rev-parse", "--short", "HEAD"]) or "not a git repo")
        status = run(["git", "-C", str(project), "status", "--short"])
        print("dirty:", "clean" if not status else f"{len(status.splitlines())} path(s)")
        handoff = project / "handoff/COORDINATOR.md"
        print("handoff:", "present" if handoff.exists() else "missing")
        quiz = project / "handoff/ACCEPTANCE.md"
        print("acceptance:", "present" if quiz.exists() else "missing")

    if shutil.which("orca"):
        print("\n-- quotas --")
        raw = run(["orca", "account", "list", "--json"])
        try:
            limits = json.loads(raw)["result"].get("rateLimits", {})
            for name in ("grok", "codex"):
                weekly = (limits.get(name) or {}).get("weekly") or {}
                print(f"{name:6} weekly={weekly.get('usedPercent')}% reset={weekly.get('resetDescription')}")
        except Exception:
            print("quota unavailable")

    print("\nNext: read PLAYBOOK.md, then the project handoff; handoff at 50% (normal).")


if __name__ == "__main__":
    main()

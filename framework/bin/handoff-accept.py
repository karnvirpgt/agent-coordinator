#!/usr/bin/env python3
"""handoff-accept — prepare/check the incoming coordinator's acceptance quiz."""
from __future__ import annotations

import re
import sys
from pathlib import Path

QUESTIONS = [
    "Current gate and next action, with its exact command?",
    "Live workers, dispatch IDs and models?",
    "Context profile and threshold for each worker (and you)?",
    "Top three risks and their triggers?",
    "Which files are owned by which role; who is the active writer?",
    "Exact build/test command and its last result?",
    "What decision is pending from the owner?",
    "What is explicitly unverified?",
    "What did the previous coordinator learn that is not obvious from the code?",
    "What will you do in the first 10 minutes, and what will you not touch?",
]


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: handoff-accept.py <project-path>")
        return 2
    project = Path(sys.argv[1]).expanduser().resolve()
    quiz = project / "handoff/ACCEPTANCE.md"

    if not quiz.exists():
        lines = ["# ACCEPTANCE — incoming coordinator", "", "Pass: 8/10. Cite a doc/command for each answer.", ""]
        for i, q in enumerate(QUESTIONS, 1):
            lines += [f"{i}. {q}", "   Answer:", "   Source:", ""]
        lines += ["Score: __/10", "Reviewer:", "Date:", "Gaps to fix:", ""]
        quiz.parent.mkdir(parents=True, exist_ok=True)
        quiz.write_text("\n".join(lines), encoding="utf-8")
        print(f"created {quiz}")
        print("The incoming coordinator answers all 10, fills Score, then rerun this.")
        return 0

    text = quiz.read_text(encoding="utf-8", errors="replace")
    answers = len(re.findall(r"^\s*\d+[.)]\s", text, re.M))
    score = re.search(r"Score:\s*(\d+)\s*/\s*10", text)
    print(f"answers: {answers}/10")
    if score:
        print(f"score: {score.group(1)}/10")
        return 0 if int(score.group(1)) >= 8 else 1
    print("score: missing (fill 'Score: N/10')")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

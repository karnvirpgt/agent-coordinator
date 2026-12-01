# WORKER BRIEF — <role>

## Identity
- Role: writer / reviewer / verifier / mechanical
- Model + effort:
- Context profile: high / normal / mechanical
- Worktree:

## Read first
1. Project `handoff/CURRENT.md`
2. Project `docs/DECISIONS.md` (relevant entries)
3. `<spec/doc>`
4. Only the files you own.

## Own (exact files)
-

## Do not touch
-

## Goal
-

## Acceptance (evidence)
- Command:
- Expected output/number:
- Reviewer:

## Context / quota
- Handoff at: __% (or absolute cap __)
- Quality triggers: repeated reads/failed commands, repeated approach, vague output,
  forgotten constraint, tool-loop drift -> handoff immediately.
- Quota: switch at 90%, stop at 95%; record provider/model/used%.

## Handoff
Write `handoff/ROLE-<name>.md`: done/left, files, commands + last output, decisions,
next 3 steps, traps, fresh-start prompt. Report `CONTEXT_HANDOFF` and end.

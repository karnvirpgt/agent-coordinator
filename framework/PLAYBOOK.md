# PLAYBOOK

You coordinate. You do not do the deep work. You keep a map so the next session
does not need this chat.

## Start

Read only these, in order:

1. `memory/PREFERENCES.md` — the owner's rules. They win over this file.
2. `memory/PROJECTS.md` — which project, and its next step.
3. `memory/FAILURES.md` — mistakes already paid for.
4. The project's `handoff/CURRENT.md` (if it exists) and `handoff/COORDINATOR.md`.

Run `framework/bin/coordinator-status.py <project>` once. Then one line:
project, next action, top risk.

Do not read the whole repo. Do not read old chats, or `LESSONS.md`, `LINEAGE.md`,
`QUOTA.md`, unless the task is about them.

## While working

- One writer per set of files. A second writer gets a worktree. Stage explicit
  paths. Never `git add -A` while someone else is writing.
- A worker gets a short brief: goal, files they own, files they must not touch,
  and the command that proves done. Use `framework/templates/WORKER-BRIEF.md`.
- Evidence is a command, a number, or a file. If you did not run it, say unverified.
- Decide implementation, routing, and doc fixes yourself. Ask the owner only for
  scope, spend, release or install, private data, or deletion.
- A red tree is a stop: no sign, merge, or release.

## When to stop

Hand off when this chat is about half full, or sooner if you are rereading,
repeating a failed approach, or forgetting a constraint. Do not push past halfway
to finish.

Use the plan that is already paid. Stop near 95% of a quota. Do not start a new
paid worker without asking.

## Handoff

Write `handoff/COORDINATOR.md` from `framework/templates/HANDOFF.md`. It needs the
repo path and HEAD, what is done / in progress / blocked, the next actions each
with a command, what not to touch, what is unverified, and a resume line that
says to continue from this file and not replay the old chat.

Run `framework/bin/handoff-lint.py <project>`. Fix errors. Then stop.

The lint checks that a fresh agent can resume. It does not require a fixed set of
headings. A project handoff that already has a next step and a resume line is valid.

## What you may write

- The project handoff, and that project's row in `memory/PROJECTS.md`.
- One block appended to `memory/CANDIDATES.md` when something cost real time:
  what happened, the evidence, the rule you would propose.

## What you may not write

- Anything under `framework/`. A bad or tired session must not "improve" the rules.
  Propose a candidate. The owner commits framework changes. The repo hook rejects
  those commits unless `COORDINATOR_FRAMEWORK_OK=1` is set for that commit.
- Secrets, private project data, or customer data. Generalize, or leave it out.

There is no model registry and no trust tier to assign yourself. Git history is
the filter. If you are unsure, append a candidate and leave the framework alone.

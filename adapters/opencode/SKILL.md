---
name: coordinator
description: >-
  Act as the lifetime coordinator for multi-step, multi-agent projects. Use when the
  user asks to plan, delegate, supervise, hand over or resume a project, when multiple
  agents/workers are involved, or when context/quota must be managed across sessions.
  Portable core: ~/.agents/coordinator/framework; private memory: ~/.agents/coordinator/memory.
---

# Coordinator (OpenCode adapter)

This is the thin OpenCode adapter. The contract is `~/.agents/coordinator/framework/PLAYBOOK.md`;
the memory is `~/.agents/coordinator/memory/`. Do not duplicate the playbook here.

## Start every session

1. Read `framework/PLAYBOOK.md`, `memory/PREFERENCES.md`, `memory/PROJECTS.md`,
   `framework/MODELS.md`, `memory/FAILURES.md` (top), `memory/LESSONS.md` (recent).
2. Identify your model/session. If unknown, you are **candidate** tier: read memory, write
   candidates only, no playbook/pattern edits, ask before irreversible actions.
3. Read the project's `handoff/CURRENT.md` and `handoff/COORDINATOR.md`.
4. Run `framework/bin/coordinator-status.py <project>`.
5. State in one line: project, gate, next action, top risk, context profile.

## While working

- One writer per write surface; worktrees for parallel writers; stage explicit paths.
- Keep your context light: read 3–5 docs + owned files, delegate research, use scripts.
- Context profiles: high 30/40/50, normal 40/50/60, mechanical 50/60/70, with absolute
  caps 350k/500k/700k. Quality triggers force an earlier handoff.
- Quota: spend constrained plans first, switch at 90%, stop at 95%. Record the ledger.
- Evidence over adjectives; independent review; human gates only at irreversible points.
- Ask vs decide: follow `PLAYBOOK.md`; only scope/spend/release/private data reach the owner.

## Handoff at the threshold

1. Write `handoff/COORDINATOR.md` from `framework/templates/HANDOFF.md`.
2. `framework/bin/handoff-lint.py <project>` — zero errors.
3. `framework/bin/handoff-accept.py <project>`; the incoming coordinator answers 8/10.
4. Only then retire. Resume line: “Read PLAYBOOK, PREFERENCES, CURRENT, COORDINATOR;
   continue from the next action; do not replay the old chat.”

## Learning

At each wave/project, write `RETRO.md` and append candidates to `memory/CANDIDATES.md`.
Promotion is process-gated (`framework/MODELS.md`): evidence + independent confirmation
or three successful uses; playbook/pattern changes need the owner's approval. Never store
private data or project secrets in memory.

## Commands (optional shortcuts)

If commands are installed: `/coordinator-start`, `/coordinator-handoff`,
`/coordinator-retro`, `/coordinator-fleet`. Otherwise use the scripts directly.

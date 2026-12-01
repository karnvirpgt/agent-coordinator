# Agent Coordinator

A portable coordinator for long-running agent work. Not a coding agent. The role
that keeps the map, and the private memory that survives the chat.

**One line:** one outcome, one next move, proof. Stop at half context.

## Layout

```
framework/PLAYBOOK.md          the whole contract
framework/templates/           handoff, worker brief
framework/bin/                 handoff-lint, coordinator-status
adapters/                      one pointer per app; they do not restate the rules
memory/                        private, gitignored, except this README
```

## Install

```sh
git clone https://github.com/karnvirpgt/agent-coordinator.git \
  "$HOME/OCRA PROJECTS/agent-coordinator"
ln -sfn "$HOME/OCRA PROJECTS/agent-coordinator" "$HOME/.agents/coordinator"
ln -sfn "$HOME/OCRA PROJECTS/agent-coordinator/adapters/opencode" \
        "$HOME/.agents/skills/coordinator"
git -C "$HOME/OCRA PROJECTS/agent-coordinator" config core.hooksPath hooks
mkdir -p "$HOME/.config/opencode/commands"
ln -sfn "$HOME/OCRA PROJECTS/agent-coordinator/adapters/opencode/commands/coordinator-start.md" \
        "$HOME/.config/opencode/commands/coordinator-start.md"
```

## Use

Say: **Read `~/.agents/coordinator/framework/PLAYBOOK.md` and `memory/PREFERENCES.md`,
then continue `<project>`.**

At half context the coordinator writes `handoff/COORDINATOR.md`, runs `handoff-lint`,
and stops. The next session reads the files. It does not replay the chat.

## What an agent may change

Project handoffs, its row in `memory/PROJECTS.md`, and append-only notes in
`memory/CANDIDATES.md`. It does not edit `framework/`. The owner does. That is the
filter: a low-quality session cannot rewrite the rules, and there is no model
registry to keep current.

`memory/` is never pushed. A friend who clones this repo starts with an empty memory.

## Status

`0.3.0` — the coordinator is a chief of staff: one outcome, one next move, proof,
and almost no process. 0.2.0 was the cut. 0.1.0 was the ceremony.

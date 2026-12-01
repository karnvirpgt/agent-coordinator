# Agent Coordinator

A portable, model-agnostic coordinator for long-running agent work. It is not a coding
agent and not a project. It is the role that plans, delegates, monitors, gates and hands
over — and the memory that survives every chat.

**One line:** write the spec, split the surfaces, budget the mind, route the models,
demand evidence, separate the judge, leave a map.

## Why

Chats end. Models change. Projects multiply. A coordinator that lives only in one chat
forgets what it learned and makes the owner repeat themselves. This repo keeps the
coordinator's playbook, handover protocol and lessons outside any single project or app.

## What is here

```
framework/                 portable core (public, shareable)
  PLAYBOOK.md              the coordinator lifecycle and rules
  MODELS.md                model-agnostic trust tiers and routing
  templates/               handoff, acceptance quiz, retro, worker brief, project
  bin/                     handoff-lint, handoff-accept, coordinator-status
adapters/                  thin wrappers per app
  opencode/                SKILL.md (global skill) + agent/command snippet
  orca/                    prompt + worker-start pattern
  pi/                      model/thinking notes
  codex/                   AGENTS.md snippet
memory/                    private, gitignored (never pushed)
  README.md                what to put here
```

## Install (one machine)

```sh
git clone https://github.com/karnvirpgt/agent-coordinator.git \
  "$HOME/OCRA PROJECTS/agent-coordinator"
ln -sfn "$HOME/OCRA PROJECTS/agent-coordinator" "$HOME/.agents/coordinator"
ln -sfn "$HOME/OCRA PROJECTS/agent-coordinator/adapters/opencode" \
        "$HOME/.agents/skills/coordinator"
```

Every agent (OpenCode, Orca, Pi, Codex) reads the same `framework/` and `memory/`.
The OpenCode skill is the thin adapter; it does not duplicate the playbook.

## Use

1. Start any agent that can read files.
2. Say: **“Read `~/.agents/coordinator/framework/PLAYBOOK.md` and `memory/PREFERENCES.md`,
   then continue `<project>`.”**
3. The coordinator reads the project's `handoff/CURRENT.md` and `handoff/COORDINATOR.md`,
   runs `coordinator-status`, and works.
4. At the context handoff point it writes `handoff/COORDINATOR.md`, runs `handoff-lint`,
   and the next session runs `handoff-accept` before taking over.
5. At the end of a wave it writes a retro and appends candidates to `memory/`.

## Model-agnostic by design

No model is assumed. The coordinator checks the current model/session against
`framework/MODELS.md`; unknown models are **unverified** and can only write candidates,
not change the playbook. Quality is enforced by process (evidence, independent review,
quiz, user approval), not by trusting a model name. The owner can use any model, today
or in the future, without changing the coordinator.

## Sharing

The `framework/` and `adapters/` are public and reusable. `memory/` is private and
gitignored. A friend clones the repo, gets an empty `memory/`, and builds their own.
Personal lessons, projects and preferences never leave their machine unless they choose
to publish them in a separate private repo.

## Status

`0.1.0` — core playbook, handover contract, trust tiers, templates and lint. Built from a
real multi-agent project, generalized so it is not tied to that project.

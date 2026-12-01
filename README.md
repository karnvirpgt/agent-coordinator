# Agent Coordinator

A coordinator any coding agent can use. Not an app, and not a coder. It keeps the
map, picks one next move, and gets smarter on your machine without changing the
shared rules.

**One line:** one outcome, one next move, proof.

## Install

```sh
git clone https://github.com/karnvirpgt/agent-coordinator.git
cd agent-coordinator
./install.sh
```

`install.sh` links the skill into `~/.agents`, installs the OpenCode command, turns
on the safety hook, and creates private memory files if you do not have them.
Running it again does not overwrite memory.

## Use

In OpenCode, Codex, Pi, Orca, or any agent that can read files, say:

> Read `~/.agents/coordinator/framework/PLAYBOOK.md` and `memory/PREFERENCES.md`, then continue `<project>`.

OpenCode also loads the `coordinator` skill when the work is planning, delegation,
or a handover. `/coordinator-start` does the same.

At the task's handoff threshold it writes `<project>/handoff/COORDINATOR.md`, runs `handoff-lint` and
`succession-check`, then relays: a fresh coordinator restates the handoff, the old one
corrects any drift, and only then does the old terminal close. `framework/SUCCESSION.md`
is the full contract: one coordinator in charge during overlap. The successor
closes the retired coordinator after confirmed takeover. Workers close only after
their work is saved and verified. Launch, messaging and closure require a host
that provides them; the read-only checks do not launch agents or close terminals.

## How it grows

Lessons go in `memory/LEARNED.md` on your machine. A note becomes a local rule only
after it would have prevented a second real mistake. Those rules can refine a
default. They cannot weaken privacy, one writer per file, "git wins over a stale
handoff", or the ban on editing `framework/`.

The shared playbook does not absorb one user's session. That is what keeps a bad
run from changing the skill for everyone else.

`memory/` is gitignored. A clone starts from the templates.

## Layout

```
install.sh
framework/PLAYBOOK.md       the contract
framework/templates/        handoff, worker brief, empty memory
framework/bin/              handoff-lint, succession-check, coordinator-status
adapters/                   pointers for OpenCode, Codex, Pi, Orca
memory/                     private, created on install
```

## License

MIT. See [LICENSE](LICENSE).

See `VERSION` for the installed framework version.

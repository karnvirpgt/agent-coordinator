# OpenCode adapter

The skill is the thin adapter; the playbook lives in `framework/`.

## Install (already done on this machine)

```sh
ln -sfn "$HOME/OCRA PROJECTS/agent-coordinator" "$HOME/.agents/coordinator"
ln -sfn "$HOME/OCRA PROJECTS/agent-coordinator/adapters/opencode" \
        "$HOME/.agents/skills/coordinator"
```

Optional command shortcut:

```sh
mkdir -p "$HOME/.config/opencode/commands"
ln -sfn "$HOME/OCRA PROJECTS/agent-coordinator/adapters/opencode/commands/coordinator-start.md" \
        "$HOME/.config/opencode/commands/coordinator-start.md"
```

## Use

Start any OpenCode tab and say:

> Read `~/.agents/coordinator/framework/PLAYBOOK.md` and `memory/PREFERENCES.md`,
> then continue `<project>`.

The skill loads automatically when the task looks like coordination, delegation,
supervision, handover or context/quota management.

## Dedicated tab (optional)

A dedicated tab is a normal OpenCode session that starts with the line above. No fixed
model is required; the skill reads `framework/MODELS.md` and treats an unknown model as
candidate tier. If your OpenCode build supports custom primary agents, point one at the
same start line; do not fork the playbook.

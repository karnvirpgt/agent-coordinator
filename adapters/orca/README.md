# Orca adapter

Use the same `framework/PLAYBOOK.md` and `memory/`. No model is fixed.

```sh
orca orchestration worker-start --environment local --run <run> \
  --spec-file <project>/handoff/specs/<task>.md --worktree current \
  --agent <agent> --model <model> --effort <level> --task-title "<title>" --json
```

- Monitor every 15–20 min with `framework/bin/coordinator-status.py <project>` and
  `orca account list --json`.
- Context profiles and handoff thresholds are in the playbook; a worker that reaches its
  threshold writes `handoff/ROLE-<name>.md` and reports `CONTEXT_HANDOFF`.
- One writer per surface; use a worktree when two writers run together.
- Handoff: `handoff-lint` + `handoff-accept` before the coordinator retires.
- Do not type into an agent terminal; use `orca orchestration send` to a dispatch/run.

# Codex adapter

Codex reads the same portable core:

1. `~/.agents/coordinator/framework/PLAYBOOK.md`
2. `~/.agents/coordinator/memory/PREFERENCES.md`
3. `~/.agents/coordinator/framework/MODELS.md`
4. The project `handoff/CURRENT.md` + `handoff/COORDINATOR.md`

Rules:
- Identify your trust tier. Unknown = candidate: candidates only, no playbook/pattern edits.
- One writer per surface; never bypass the project's pre-commit gate.
- Evidence over claims; independent review for your own work.
- At the context threshold write the handoff and pass `handoff-lint` + `handoff-accept`.
- No private data or project secrets in memory.

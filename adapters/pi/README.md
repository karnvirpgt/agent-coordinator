# Pi adapter

Pi can act as coordinator or worker with the same playbook and memory.

- Read `framework/PLAYBOOK.md` and `memory/PREFERENCES.md` first.
- Pi takes `--model provider/id --effort <thinking>`; model choice is not part of the
  coordinator's identity. Use the registry in `framework/MODELS.md`; unknown = candidate.
- Worker briefs: `framework/templates/WORKER-BRIEF.md`.
- At the threshold write the role handoff and report `CONTEXT_HANDOFF`.
- Never write private data into `memory/`; candidates only.

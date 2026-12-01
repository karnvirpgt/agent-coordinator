# MEMORY (private)

This directory is gitignored. It is the coordinator's lifetime memory. Create the files
from the templates as needed; never publish them.

| File | Purpose |
|---|---|
| `PREFERENCES.md` | Owner rules: language, interaction budget, gates, spending, privacy. |
| `PROJECTS.md` | Registry of projects and their next gate. |
| `LESSONS.md` | Validated lessons with evidence and confidence. |
| `CANDIDATES.md` | Raw observations/quarantine; not yet trusted. |
| `PATTERNS.md` | Lessons promoted after repeated success. |
| `FAILURES.md` | Anti-patterns with symptom and fix. |
| `LINEAGE.md` | Which coordinator, which project, what it learned and handed over. |
| `MODEL-TRUST.md` | Per-session trust notes and model changes. |
| `QUOTA.md` | Quota ledger across providers/projects. |

Read order: PREFERENCES -> PROJECTS -> MODELS -> FAILURES (top) -> LESSONS (recent/top)
-> project handoff. A candidate is not a lesson; see `framework/MODELS.md`.

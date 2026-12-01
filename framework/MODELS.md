# MODELS — model-agnostic trust and routing

The coordinator does not assume a model. Any model, today or later, can use this
framework. What changes is the **trust tier** of the session, and therefore what that
session is allowed to write.

## Trust tiers

| Tier | Who | May read memory | May write candidates | May promote lessons | May change patterns/playbook |
|---|---|---|---|---|---|
| **core** | owner-approved + cross-model verified | yes | yes | yes | yes, with owner approval |
| **trusted** | known strong model, verified once | yes | yes | yes, with evidence | no; propose only |
| **candidate** | unknown model, new session, low-trust/free/local | yes | yes | no | no |
| **mechanical** | script/local tool, no judgment | yes | no | no | no |

Unknown is **candidate**, never trusted by default. Trust is per session, not permanent:
a model that passed yesterday can be candidate today if the provider changed, the
context is huge, or the evidence is thin. The owner can override a tier for a session.

## Session start check

1. Identify the current model and session from the harness if available.
2. Look it up in the registry below (or in `memory/MODEL-TRUST.md`).
3. If absent or ambiguous: tier = **candidate**. Read memory, write candidates only, do
   not edit the playbook/patterns, and ask the owner before any irreversible action.
4. In `candidate` mode, lean on scripts, lint, tests and cross-model review to compensate.

## Registry (extend as models appear; do not hardcode a future list)

| Model / family | Default tier | Notes |
|---|---|---|
| current owner-approved coordinator model | trusted | add the exact id when known; verify once |
| a second strong model from a different provider | trusted | good for independent review |
| a fast/cheap model | candidate | fine for bulk candidates; not for promotion |
| a local/free model | candidate/mechanical | only if the owner accepts the quality risk |
| any unknown id | candidate | safe default |

The registry is data, not policy. The policy is the process below.

## Routing

- Match capability to the job: fast/cheap for bulk and iteration, deep for judgment and
  irreversible work, local/mechanical for scripts.
- Spend constrained plans first; keep a paid fallback for the in-flight task only.
- Switch at ~90% of a provider quota, stop at ~95%. Record provider, model, used%, reset,
  role in the project handoff.
- The most expensive model does the least reversible work, not the most typing.
- No model name is a promise. A model can be downgraded by the provider at any time; the
  process must still hold.

## Promotion rights (the filter layer)

A candidate memory entry is:

```
id | date | project | context | observation | proposed principle | evidence |
source model | session | confidence | applies-to | status
```

Promotion rules:

1. **Candidate -> lesson:** evidence exists (command, number, diff, test) AND either two
   independent confirmations (different model/session or the owner) or three successful
   applications. A `candidate`-tier session cannot promote its own candidate.
2. **Lesson -> pattern:** three successful uses across at least two projects, or one
   high-stakes use with owner approval. A failing use moves it to `memory/FAILURES.md`.
3. **Pattern/playbook change:** owner approval + a changelog entry + evidence. A
   `trusted` session may propose; only `core`/owner may apply.
4. **Contradiction:** if a lesson contradicts an existing one, both go to quarantine
   (`memory/CANDIDATES.md`) until resolved by evidence. Never silently overwrite.

## Anti-poisoning

- No private data, secrets, board contents or customer data in memory. Generalize.
- No self-promotion: the session that wrote a candidate cannot be the only confirmation.
- No “always do X” without evidence; prefer “when X, consider Y”.
- No silent playbook edits; version + changelog.
- A low-quality model cannot weaken safety, privacy, evidence or the owner's gates.
- The owner's `PREFERENCES.md` always outranks a lesson.

## What a candidate-tier coordinator does differently

- Reads memory; writes candidates; does not promote.
- Uses `bin/handoff-lint` and `bin/handoff-accept` as hard checks.
- Asks for a cross-model review before merge/release.
- Prefers small reversible steps and explicit evidence.
- Hands off at the profile threshold without trying to “finish”.

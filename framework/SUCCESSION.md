# SUCCESSION

The handoff, made mechanical. `PLAYBOOK.md` says where to stop; this file says how to
leave, how the next coordinator proves it arrived, and when a terminal may close.

Three laws. Everything below is one of them applied.

1. **One live coordinator at all times.** No gap, ever.
2. **The file is the handoff. Chat is not.** A fact that exists only in chat is lost.
3. **Git beats prose.** If the handoff disagrees with `git`, the command wins and the
   handoff is wrong until fixed.

A rule here that does not change a decision does not belong here.

---

## 1. Budget

Declare the profile in your first reply. Unknown profile → `high` (fail safe).

| Profile | Use for | Soft freeze | Handoff | Hard stop | Absolute cap |
|---|---|---|---|---|---|
| **high** | parser/binary, schema, security, money, release, "is it actually done" | 30% | **40%** | 50% | 350k tokens |
| **normal** | UI, docs, refactor, tests, review | 40% | **50%** | 60% | 500k tokens |
| **mechanical** | run a script, paste output, mechanical checks | 50% | 60% | 70% | 700k tokens |

**Whichever comes first: percent of the window, or the absolute cap.** A 1M window is
not 1M effective tokens. Context length alone degrades accuracy even when every fact is
retrievable, so the cap is not decoration.

- **Soft freeze** — finish the current atomic task. No new file, no new investigation,
  no new worker. If the task cannot finish before the handoff line, split it now.
- **Handoff** — write, lint, check, and relay. Do not keep working "briefly".
- **Hard stop** — leave. A half-move is cheaper than a wrong move made from a worn
  window. The coordinator closes or replaces itself; nobody crosses a hard stop to finish.

**Quality triggers stop you earlier than any percentage.** Rereading the same file or
rerunning the same failed command twice, repeating an approach that already failed,
forgetting a constraint from the spec, output that stops citing exact lines or counts,
a tool loop with no new evidence, a contradiction you did not notice, scope creeping
past its bounds. Any one of these: stop at the next safe point.

**Burn check.** If you cannot state the next command in one line, you are already over
budget. Stop reading and hand over.

Used work must never be lost to save a session: commit it, branch it, or write it into
the handoff as an explicit "in progress, here is the diff".

---

## 2. The relay

Eleven states. Each has an exit condition, not a mood.

```
S0 RUN → S1 FREEZE → S2 WRITE → S3 LINT → S4 CHECK → S5 SPAWN
   → S6 READ-BACK → S7 CROSS-CHECK (≤3 rounds) → S8 ACCEPT
   → S9 CLOSE SELF → S10 DISPATCH → S11 LEARN → (new coordinator) S0
```

| State | Exit condition | Action |
|---|---|---|
| **S0 RUN** | a threshold or a quality trigger | work, monitor, dispatch workers |
| **S1 FREEZE** | atomic task finished or abandoned with a note | stop all new reads and side quests |
| **S2 WRITE** | every section of `templates/HANDOFF.md` filled | write `handoff/COORDINATOR.md` |
| **S3 LINT** | `handoff-lint.py` reports 0 errors | fix errors; warnings are yours to judge |
| **S4 CHECK** | `succession-check.py` reports 0 gaps | fix gaps before spawning anyone |
| **S5 SPAWN** | a fresh session exists | start a **new** coordinator with the resume line only |
| **S6 READ-BACK** | incoming states outcome, gate, next command | incoming reads the four docs, writes `## Accepted` |
| **S7 CROSS-CHECK** | 0 mismatches, or 3 rounds spent | see §3 |
| **S8 ACCEPT** | `## Accepted` is correct and final | transfer recorded in the file |
| **S9 CLOSE SELF** | incoming has accepted | close your own terminal (§4) |
| **S10 DISPATCH** | workers chosen, owner told in one line | incoming dispatches |
| **S11 LEARN** | one line appended | retired coordinator writes `memory/LEARNED.md` |

Never spawn a replacement from a handoff that failed S3 or S4. The incoming inherits
the defect and spends its budget finding it.

---

## 3. Cross-check

The incoming must prove it arrived with the *same* facts, not a plausible summary.

1. The incoming writes a `## Accepted` block in `handoff/COORDINATOR.md`, exactly six
   lines: outcome, gate, HEAD, next command, top risk, unverified.
2. The outgoing compares each line against its own handoff — not against memory.
3. Every mismatch is a **handoff defect**, not an incoming error. The outgoing fixes
   the handoff file itself, names the section it changed, and tells the incoming to
   re-read that section only.
4. Repeat. Maximum **three rounds**. If a fourth would be needed, the handoff is not
   the problem: the project is ambiguous. Escalate to the owner with the two readings.

`## Accepted` is written only when zero mismatches remain. Before that it is a draft
and the outgoing is still the coordinator of record.

What counts as a mismatch: a different gate, a different next command, a different set
of things "not to touch", a different HEAD, a risk named by one side and absent from
the other, or an "unverified" item silently dropped.

---

## 4. Close order

The gap where nobody owns the project is the only unacceptable failure.

1. Outgoing: relay written, linted, checked.
2. Incoming: reads, restates, `## Accepted` correct.
3. Incoming: confirms it has a first dispatch plan (or explicitly chooses to keep
   running solo).
4. **Only then** the outgoing closes its own terminal:

```sh
orca terminal close <outgoing-terminal>
```

5. Outgoing posts one line to the owner: relayed, to whom, what changed.

If the incoming dies before `## Accepted` is correct: the outgoing keeps its terminal,
re-spawns (maximum two attempts), then tells the owner which state failed. The outgoing
never closes on a failed relay.

**Workers, same law in the small:** a worker terminal is closed only after its work is
saved and verified, never before. See §5.

---

## 5. Workers

**Dispatch.** One brief, one screen: outcome, owned files, constraints, the proof you
will accept, profile, and what is out of bounds. Two writers never share a file set; a
second writer gets a worktree. Tell the owner in one line — a dispatch is not a question.

**Monitor drift, not activity.** Repeated failure, forgotten constraint, two people in
one file, quota at 95%, a claim with no command. Activity is not progress.

**Retire on the worker's own budget.** At its handoff line the worker saves its work
(commit, branch, or an explicit diff in the role file), states its evidence and its
unverified list, and reports `CONTEXT_HANDOFF`.

**Verify before closing.** The coordinator checks: only owned paths touched, tree green
or clearly stopped, evidence present, no secret in the diff. Fail either check and the
work goes back to the worker or its successor — the terminal stays open.

**Then close:** `orca terminal close <worker-terminal>`, and one row in the workers
table of `CURRENT.md`: dispatch id, state, evidence, who closed it.

**Hard stop breach:** close immediately, mark the work `abandoned at <percent>`, keep
the diff, re-dispatch the remaining slice. Never let a worker cross a hard stop "to
finish".

---

## 6. Failure table

| Symptom | Detection | Action |
|---|---|---|
| Handoff disagrees with git | `succession-check.py`, `git status` | fix the handoff; git wins |
| Incoming restates wrongly | S7 round | outgoing fixes handoff, round++, max 3, then owner |
| Incoming dies mid-accept | no write for one cycle | outgoing stays, re-spawn ×2, then owner |
| Outgoing hits hard stop before accept | own budget line | write `## URGENT` at the top, spawn now, do not close |
| Two coordinators writing | both edited the handoff | outgoing wrote last; incoming re-reads; only one owner per state |
| Worker dies with uncommitted work | terminal exit, dirty tree | reopen in a worktree, recover the diff, verify, close |
| Quota at 95% | ledger | stop the worker, hand off, never start a paid fallback "to finish" |

---

## 7. Learning

The relay is the best lesson source you will get: the three cross-check rounds name
exactly where the handoff was ambiguous.

After closing, the retired coordinator appends one line to `memory/LEARNED.md`:

```
date | cycle | what the relay cost | proposed rule | evidence
```

The playbook already decides when a line becomes a Rule: when the same rule would have
prevented a second real mistake. Records only, never secrets, never board data, never a
project's private path.

`framework/` stays owner-owned. A successor may propose; only the owner may apply.

---

## 8. Who is told, who is asked

**Told, one line, no question:** relay started, relay accepted, workers dispatched,
workers closed, a doc corrected.

**Asked, one question with a recommendation:** scope or format-support change,
install/release, new paid worker or spend beyond budget, private data, deletion, a gate
failure that changes the plan, a relay that failed three rounds.

**Never asked:** routine red tests, model choice inside quota, ownership, doc fixes.

---

## 9. Invariants

These five are not tradeable against speed, quota, or a nearly finished task.

1. One live coordinator; close self only after the successor has accepted.
2. A worker's terminal closes after its work is saved and verified — never before.
3. Git beats prose; a handoff that disagrees with a command is stale.
4. Never sign, merge, or release a red tree.
5. Nothing private — board data, secrets, paths — enters a handoff, a log, or memory.

The relay is infinite by design. Each cycle is finite, each state is recorded, and a
successor can always be resumed from the file, even if the previous coordinator
vanished mid-sentence.

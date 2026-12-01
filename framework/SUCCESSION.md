# Coordinator and worker succession

Two sessions overlap during a relay. Only one is in charge. A replacement reads
and replies; it does not edit project files, run the Next command or dispatch a
worker until ownership transfers. Routine relays need no owner approval.

## When to rotate

The coordinator applies these limits to itself and **each** worker. Set the
profile before dispatch (normal for ordinary coordination, high if unsure).
The three percentages are **freeze / handoff / hard stop**, respectively:

- **High** — parser, schema, security, money, release: **30 / 40 / 50%**, cap 350k tokens.
- **Normal** — coordination, UI, tests, docs, review: **40 / 50 / 60%**, cap 500k.
- **Mechanical** — running a bounded check: **50 / 60 / 70%**, cap 700k.

Check the host meter or worker's dated report at dispatch, before new work,
at progress updates and before a long operation. During ongoing work, arrange
a host wake-up at least every 15–20 minutes where available. If no meter is
exposed, record **unknown**, checkpoint each bounded task and relay early;
never estimate a percentage from chat length. The skill itself is not a timer.

At freeze, finish or checkpoint the current change; start nothing new. At
handoff, stop project work and use the remaining reserve for the relay. At
hard stop **or the absolute cap, whichever comes first**, stop generating work;
keep the saved state and terminal available for recovery. Handoff earlier for a
forgotten constraint, repeated failed approach, contradictory evidence or a loop
without progress. Budget exhaustion is never permission to close an unsaved session.

## Transfer ownership

1. **Outgoing saves.** Pick a fresh relay ID. Stop edits to the handoff snapshot;
   record recoverable work (commit or saved worktree including untracked files),
   actual checks, unresolved issues, worker owners/handles and pending decisions.
   Fill `framework/templates/HANDOFF.md`. Leave `Accepted` empty. Use relative,
   non-sensitive references. Run `handoff-lint.py PROJECT` and
   `succession-check.py PROJECT` from `framework/bin/`. Fix failures first.
2. **Outgoing starts one successor** through the managed host, within existing
   quota. Send the project, relay ID, handoff location and reply address. Keep
   the returned session/terminal identity. On a timeout or restart, look up the
   existing launch before retrying; never give two successors the same transfer.
3. **Incoming independently reads back.** Check the live facts and referenced
   evidence. Message the outgoing coordinator the relay ID and six facts from
   the template. Also explain what is done, who owns unfinished work, what must
   not change, and the first move. This is a conversation, not copying labels.
4. **Outgoing listens and verifies.** Compare the reply with the saved state
   and current evidence. Correct the mistaken reading or stale handoff, invalidate
   any previous acceptance, then ask for a fresh read-back. After three unresolved
   exchanges pause and report the exact conflict. No dispatch or closure.
5. **Outgoing records acceptance and learns.** Only after a matching reply
   from the intended successor, record its relay ID and six agreed values in
   `Accepted`; run `succession-check.py PROJECT --accepted`. This checks text
   in seven `Label: value` lines in order: `Relay`, `Outcome`, `Gate`, `HEAD`,
   `Next command`, `Top risk`, `Unverified` (keep command backticks). `--facts`
   fingerprints Git status entries, not file contents; verify saved diffs and
   untracked work separately. For non-Git projects verify the saved copy manually.
   The checker cannot verify authorship or understanding. Record the successor's
   feedback and one evidence-based lesson (or “no new lesson”) once for this
   relay in private `memory/LEARNED.md`, **before** retiring. No raw chat,
   private project data or automatic changes to shared policy.
6. **Transfer and acknowledge.** Outgoing records `Released to: SESSION` and sends
   a release message with the relay ID to that session. It now waits read-only.
   Incoming rechecks the accepted file and release, acknowledges takeover to the
   outgoing coordinator and waits for its closing confirmation. On delayed mail,
   resend the same receipt; don't repeat the transfer. If either session dies
   or facts change before confirmation, preserve the terminal and reconcile the
   last recorded owner/receipt before resuming. Never infer transfer from silence.
7. **Incoming closes the retired coordinator**, only on its matching confirmation
   and after checking the exact runtime handle belongs to that retired session,
   not itself or another active task. On Orca use `terminal close --terminal
   <handle> --json`; verify that single handle is gone. Never close a whole tab,
   workspace or all terminals. Then notify the owner which workers will do what
   (or that none are needed). For coding workers, carry forward the report,
   deadline and approved or timeout model set from PLAYBOOK.md. A takeover
   notice does not replace that decision or restart its 30-minute wait.

If the host lacks a meter, launch, mailbox or exact close capability, report
which step is unverified or blocked; leave the recoverable session intact.
Reapply this protocol while authorized work remains. On completion, cancellation,
a required owner decision or exhausted budget, stop rather than spawning idle successors.

## Retire a worker

At its handoff threshold the worker stops edits and saves the role handoff,
owned changes, untracked work, evidence and remaining task. The coordinator
checks the saved work can be recovered independently of the terminal, verifies
the claimed checks (or records the precise failed/unverified check), and records
the dispatch ID, owner and recovery reference in the project ledger. Only then
close the exact retired worker handle, confirm closure and route unfinished work.
A branch name alone does not preserve uncommitted edits. If verification or
identity fails, freeze the worker and keep its terminal; never close it to save quota.

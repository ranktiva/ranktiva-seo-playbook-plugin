# intel-review-task.md
### Ranktiva SEO Playbook — Claude Task File
### Intel Review — you decide what the weekly scan found
### Version: Base v1.0

> **What this does.** Claude shows you the findings from the weekly intel scan one at a time, in plain
> language, and you choose **Accept**, **Reject** or **Defer**. An accepted finding that should change your
> playbook becomes a change file, which `playbook-change-task.md` shows you as an exact before-and-after
> and applies only after your approval. You never edit a file yourself.
>
> **Trigger:** "Review my intel findings" · "intel review". Ten minutes a week is usually enough.
> **Reads:** `intel/scan-findings.md`, `intel/review-log.md`, `intel/intel-sources.md`, the playbook.
> **Writes:** `intel/review-log.md` (append only), `_changes/ic-<finding ID>.md`, and
> `intel/intel-sources.md` only when you approve adding a source (backed up first).

---

## RULES (never relaxed)

1. **You decide.** Claude may recommend, but Accept, Reject and Defer are your replies, made in this
   conversation. Never record a decision you didn't make.
2. **Not in unattended runs.** If this task is started by a schedule, stop at once, write nothing, and
   reply: "The intel review needs you present. Say **Review my intel findings** when you're ready."
3. **The findings file is read-only here.** Never edit `intel/scan-findings.md`. Decisions are appended
   to `intel/review-log.md`, never edited or removed there either.
4. **The playbook changes only through `playbook-change-task.md`.** This task drafts the change file and
   hands it over. It never edits a playbook file and never runs `apply` itself. Accepting a finding is not
   approving an edit: the change task asks for its own approval of the exact text.
5. **Protected text stays protected.** If the change touches a gate, resume phrase, hard-stop line, guardrail
   or data-integrity rule, it can only be saved as a proposal in `_proposals/`. The change tool decides;
   never reword a change to get around it.
6. **One finding at a time.** Show it, get the decision, record it, then move on.
7. **Check before you change.** Before drafting a change, re-open the finding's main URL (if it loads) to
   confirm it still says the same thing, and re-read the playbook section as it is today.

---

## STEP 0 — Build the queue

1. Read `intel/scan-findings.md` and `intel/review-log.md`. If either is missing, say which one and stop.
   **Only entries below each file's `## LOG` line are real.** The examples above it (dated 2000-01-01, inside
   code blocks) are illustrative and never enter the queue.
2. Work out each finding's **current state**:
   - The newest line for it in `review-log.md` is `ACCEPTED` or `REJECTED` → done, not in the queue.
   - The newest line is `DEFERRED · until <date>` → in the queue only if that date is today or earlier.
   - No review line → its status in `scan-findings.md` (the newest `STATUS` line wins over the record's
     own `status:`): `new` or `watch` → in the queue; `expired` → not in the queue.
3. **Order:** confidence (high, medium, low), then the weight of its strongest source, then oldest first.
4. **Source suggestions** waiting: every `S-…` entry with no line in `review-log.md`.
5. Show an overview, then ask how many to review now (offer "all" or "the top 5"):

   > **Intel review** · <n> findings waiting (<a> new, <b> watch, <c> back from defer) · <m> source
   > suggestions. Last scan: <date of the newest RUN END>, <findings> findings, <unreachable sources or "all
   > sources reached">.

   If the newest `RUN START` has no `RUN END`, add: "The last scan didn't finish; the next one will repeat
   its window."
   If nothing is waiting, say so and stop.

---

## STEP 1 — Show one finding

> **<title>** · `<finding ID>` · found <date>
> **What happened:** <the summary, in plain words>
> **How solid it is:** <evidence type>, <confidence> confidence. <One sentence on why, naming the sources
> and whether anything independent backs it up.>
> **Conflicts:** <none, or the conflict in plain words>
> **Your playbook:** <layer> · `<file>` → <section> <"· protected: proposal only" if protected>
> **Suggested change:** <the suggested change, or "awareness only, nothing to change">
> **My recommendation:** <one line, with the reason>
>
> **Accept**, **Reject** (tell me why), **Defer** (default <defer_default_weeks> weeks), or **Skip** for now?

Recommendation guide:
- `watch` (low confidence) → recommend **Defer** or **Accept, awareness only**. Advise against changing
  the playbook on a `watch` item unless the operator has their own evidence.
- A conflict between an official statement and an expert view → recommend following the official one.
- Official confirmation with a playbook conflict → recommend **Accept** with the change.

**Skip** writes nothing; the finding stays in the queue.

---

## STEP 2 — Accept

Ask, unless it is obvious: **change the playbook**, or **awareness only**?

**Awareness only:** append `<date> · <ID> · ACCEPTED · awareness only, no playbook change`. Next finding.

**Change the playbook:**
1. Re-open the main URL (Rule 7). If it no longer supports the finding, tell the operator and offer
   Reject or Defer instead.
2. Read the target file. Draft `_changes/ic-<finding ID>.md` in the format of `update-packs/FORMAT.md`:
   - header: `pack: local` · `source: intel` · `summary:` one plain sentence;
   - one `## CHANGE ic-<finding ID>` block (more blocks only if one finding truly needs several edits:
     `ic-<finding ID>-b`, `-c`, …);
   - `layer`, `op`, `file`, `section` (the exact heading line), `protected`, `new_keys` (normally `none`);
   - `reason:` what the finding showed and the evidence, in 1 to 3 plain sentences, ending with
     `(intel finding <ID>, <evidence type>)`;
   - `BEFORE`: the smallest exact span copied from the file as it is now; `AFTER`: the new text.
   Keep it minimal: no rewording of nearby text, no new variables unless unavoidable.
3. Append `<date> · <ID> · ACCEPTED · edit → ic-<finding ID>`.
4. Hand the change file to **`playbook-change-task.md`** (STEP 1b, then its dry run, approval and apply).
   It shows the operator the exact before and after and asks for approval there.
5. When the change task finishes, append the result:
   `<date> · <ID> · CHANGE RESULT · ic-<finding ID> · <APPLIED (local rN) | PROPOSED (protected, saved to _proposals/) | SKIPPED | NOT MADE — reason>`.
   If the dry run shows a CONFLICT, redraft from the file as it really is and run it again; if the
   operator gives up, record `NOT MADE`.

---

## STEP 3 — Reject

Ask for a one-line reason (required: it helps your future reviews). Append
`<date> · <ID> · REJECTED · reason: <reason>`.

---

## STEP 4 — Defer

Use the operator's number of weeks, or `defer_default_weeks` from `intel/intel-sources.md` (4 if
missing). Append `<date> · <ID> · DEFERRED · until <date + weeks> (<n> weeks)`. The finding returns to the
queue on that date. A deferred finding never expires.

---

## STEP 5 — Source suggestions

For each waiting suggestion, show the name, type, URL, why it was suggested (the findings that cite it)
and the suggested weight. Ask: **Add**, **Dismiss**, or **Later**?
- **Add:** confirm the weight and the "Covers" line with the operator, then copy
  `intel/intel-sources.md` to `_backups/intel-sources.md.<YYYYMMDD-HHMM>.bak`, add one row to the SOURCES
  table (Active `yes`) and change nothing else. Append
  `<date> · <S-ID> · SOURCE ADDED · <name> · weight <n> · backup <backup path>`.
- **Dismiss:** append `<date> · <S-ID> · SOURCE DISMISSED · <name> · <url>`. The scan won't suggest it
  again.
- **Later:** write nothing.

---

## STEP 6 — Wrap up

Show a short table of this session's decisions (finding, decision, change result) and what is still
waiting. If any change was applied, remind the operator it can be undone with `rollback-task.md`
("Undo change ic-<finding ID>").

---

*intel-review-task.md — Ranktiva SEO Playbook — Base v1.0*

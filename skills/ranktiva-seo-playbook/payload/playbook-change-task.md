# playbook-change-task.md
### Ranktiva SEO Playbook — Claude Task File
### Playbook Change — every edit to the playbook, from any source
### Version: Base v1.1.1

> **This file is the only way the playbook is changed.** Your own requests, the dash-rule switch,
> accepted intel findings, new overlays and language packs, and official update packs all come through
> here and get the same treatment:
> plain-language summary → your approval → backup → exact replacement → version bump + log → verification
> → automatic restore if verification fails.
>
> **Triggers (examples):** "Change my playbook: …" · "Turn off the dash rule" · "Turn the dash rule back on" ·
> "Add a check to the local-service overlay: …" · "Update my packages" · "Install update pack 1.1.0" ·
> a hand-off from `intel-review-task.md`, `create-overlay-task.md` or `create-language-pack-task.md`.
>
> **To undo a change:** `rollback-task.md` ("Undo change lc-20261104-01", "Roll back update pack 1.1.0").
> **Format reference:** `update-packs/FORMAT.md`. **Protected text:** `protected-sections.md`.
> **History:** `playbook-changes-log.md`.

---

## RULES (apply to every step — never relaxed)

1. **Only the tool writes playbook files.** Every edit runs through `python3 tools/playbook_tool.py`.
   Never edit a playbook file directly (no file-write or text-edit tool, no shell redirection, no copying a
   backup over a file). This includes `protected-sections.md` and `playbook-changes-log.md`.
2. **Never delete.** Not a file, not a backup, not a log row. Anything that must go is moved by the tool
   into `_backups/` (or, for playbook maintainers, into `_working/`).
3. **One change at a time.** Show the summary, get the approval, apply, report the result, then move to
   the next change. **Three exceptions, where one approval covers one change file:**
   - **Official update packs:** one short summary and one approval cover every change in the pack that is READY, the
     final check, and the automatic undo if something fails. Only a change that meets the operator's own change, or
     touches protected text, is decided on its own (STEP U3 and U4).
   - **Guided setup:** a `START-HERE.md` stage may put all of that stage's settings into one change file,
     show one summary table of every change in it, and get one approval that covers that file. Each
     block is still checked, applied, verified and logged on its own.
   - **Create tasks:** a change file handed over by `create-overlay-task.md` or
     `create-language-pack-task.md` gets one summary of every file it creates and one approval that
     covers all of them. The summary says the files are installed **all or nothing**, and that a failure
     undoes the files already created; that one approval covers this automatic undo. Each block still
     runs its own `check` and `apply` and gets its own log line. First run `check` on every block: if any
     block is not READY, apply nothing and report it. Then apply the blocks in file order. If any block
     returns CONFLICT, INVALID, REFUSED or FAILED-RESTORED, stop at once, apply nothing more, and roll
     back every block from that file that was already applied (`rollback --id <ID>`, newest first,
     `--approved-by` the same approval reply), so no half-built pack or overlay is left. Then tell the
     operator what failed and that nothing from the file remains.
4. **Approval is an explicit reply from the operator in this conversation** ("approve", "yes, apply it",
   or similar). Silence, "looks fine?" or an approval of a *different* change is not approval. Pass the
   operator's exact reply to the tool as `--approved-by "…"`; it is written to the log.
5. **Unattended runs never apply.** In a scheduled or unattended run, stop after the dry run and summary,
   and leave the decision for the operator.
6. **Protected text.**
   - Changes you or the intel review propose that touch protected text are **proposal-only**: saved to
     `_proposals/` with `propose`, never applied.
   - Official update-pack changes to protected text need the operator to type exactly
     `I confirm this changes a safety gate` for that pack's protected set (see STEP U4). Only then use
     `--confirm-protected`. Never add that flag on your own judgement.
   - **Never work around protection.** Do not split a change, reword it, move text out of a protected
     section, or edit a neighbouring line to get the same effect. If it is protected, it is a proposal.
7. **Never fuzzy-apply.** If the BEFORE text is not found exactly once, the result is CONFLICT. Show it,
   and draft a fresh change for a fresh approval. Never "apply something close".
8. **No tool, no change.** If `python3` or `tools/playbook_tool.py` is not available → **HARD STOP**:
   "The playbook change tool is not available, so no change was made. Restore `tools/playbook_tool.py`
   from your original playbook download and try again." Do not fall back to hand edits.
9. **Plain language first.** The operator sees what changes and why in everyday words before any
   technical text. Exact before and after text is always shown too. For an official update pack it is shown when the
   operator asks for it.
10. **Changes while a month is running.** A change may be made at any time. It takes effect from the next step that
   reads the changed file; a step a client has already passed this month is not re-run. Before approval, list the
   clients whose cycle for this month has started and is not finished (`clients/<domain>/cycle-log.md` and the
   status tracker), and say which of their remaining steps the change affects.

Run every tool command from the playbook folder: `python3 tools/playbook_tool.py <command> …`
(the tool finds the playbook folder itself).

---

## STEP 0 — Preflight

1. Run `status` and `verify`.
2. If `protected-sections.md` or `playbook-changes-log.md` is missing → **HARD STOP**:
   "A file the change tool needs is missing. Restore it from `_backups/` or your original playbook download first."
3. If `verify` reports **mismatches**, someone edited protected text by hand (or a file was replaced).
   Tell the operator in plain words which file and which safety element, and that changes can still go
   ahead (each change is checked only for what *it* changes). Do not "repair" anything by hand; offer
   `rollback-task.md` or a fresh copy of the file from your original playbook download.
4. Decide the path:
   - Request in words, ready-made change, intel finding, overlay or language-pack hand-off → **STEP 1**.
   - Update pack → **STEP U1**.

---

## STEP 1 — Work out the change

**1a. Ready-made changes.** For "Turn off the dash rule" use `_changes/ready-made/dash-rule-off.md`; for
"Turn the dash rule back on" use `_changes/ready-made/dash-rule-on.md`. Copy the file to
`_changes/lc-<YYYYMMDD>-<NN>.md` (today's date; `NN` = next free number for today, starting `01`), and
replace the ID on its `## CHANGE` line with the same new ID. Go to STEP 2.

**1b. Hand-offs.** `create-overlay-task.md` and `create-language-pack-task.md` hand over a finished change
file (usually `op: create`). `intel-review-task.md` hands over an accepted finding with a suggested change.
For a finding, draft as in 1c with `source: intel` and ID `ic-<finding ID>`.

**1c. Drafting a change from a request.**
1. Ask a clarifying question if the request could mean two different edits. Do not guess.
2. Read the target file. Find the smallest exact span to change and the heading line it sits under.
3. Choose the layer and tell the operator which one and why:
   - only true for one type of site → `overlay:<site_type>` (file in `overlays/<site_type>/`);
   - wording, formats, labels or market settings of one language → `language-pack:<code>`;
   - everything else → `core`.
4. Keep the change minimal. Do not reflow paragraphs, fix unrelated typos or "tidy" nearby text.
5. Avoid new variables. If one is unavoidable, add its definition to the same change file and list it in
   `new_keys` (see FORMAT.md §3).
6. Write `_changes/lc-<YYYYMMDD>-<NN>.md` (or `_changes/ic-<finding ID>.md`) in the format of
   `update-packs/FORMAT.md`: header `pack: local`, `source: operator` (or `intel`), one or more
   `## CHANGE` blocks, each with layer, op, file, section, protected, new_keys, reason, BEFORE, AFTER.

---

## STEP 2 — Dry run

Run `check <change file>`. Nothing is written. Read the status of each change:

| Status | Next |
|---|---|
| READY | STEP 3 |
| CONFLICT | re-read the file, redraft the BEFORE text from what is really there, run `check` again |
| INVALID | fix the change file (the note says what is wrong), run `check` again |
| PROTECTED-PROPOSAL-ONLY | STEP 2P |
| ALREADY-APPLIED | tell the operator it is already in place; stop |

**STEP 2P — Protected proposal.** Tell the operator, in plain words, which safety element the change
touches (gate, resume phrase, HARD STOP, guardrail or data-integrity rule), what that element protects
against, and that changes from them or from intel cannot alter it. Offer to save the idea:
`propose <change file> --id <ID>`. It is written to `_proposals/<ID>.md` and logged as PROPOSED.
Nothing in the playbook changes. Suggest sharing the idea in the Ranktiva Community (members) or as a GitHub
issue, where an official update pack can change protected text safely.

---

## STEP 3 — Ask for approval

Show this, filled in, for one change at a time:

> **Playbook change `<ID>`** · <Core / Overlay: local-service / Language pack: en>
> **What changes:** <1 to 3 plain sentences>
> **Why:** <the reason>
> **Where:** `<file>` → <section heading>
> **Protected:** no
> **Exact text now:**
> ```
> <BEFORE>
> ```
> **Exact text after:**
> ```
> <AFTER>
> ```
> A backup is taken first, and the change is checked after it is made. If any check fails, the file is put
> back automatically. Reply **approve** to apply it, or tell me what to change.

If the operator asks for an adjustment, edit the change file, run `check` again, and show the summary again.

---

## STEP 4 — Apply

Run `apply <change file> --id <ID> --approved-by "<operator's exact reply>"`.

| Tool result | Tell the operator |
|---|---|
| `APPLIED and verified` | "Done. `<file>` updated (now `<version line>`). Backup: `<backup>`. Logged as `<ID>`. To undo: 'Undo change `<ID>`'." |
| `FAILED-RESTORED` | "The change was made but failed its check (<reason in plain words>), so the file was put back exactly as it was. Nothing changed." Do not retry the same change; redraft it if the reason shows how. |
| `restore verified: NO` | **HARD STOP.** "The automatic restore could not be confirmed for `<file>`. Do not run any SOP. The backup is `<backup>`. Run `rollback-task.md` or restore the file from your original playbook download." |
| `REFUSED` | explain the reason; nothing was changed |

After the last change, run `verify` and report the result in one line.

---

## UPDATE PACKS

### STEP U1 — Find and read the pack
1. The pack lives in `update-packs/update-pack-<version>/pack.md`. If the operator only has a download,
   ask them to put the unzipped folder into `update-packs/`.
2. Read the header. `example: yes` → explain this is the read-only example; run `check` to show what an
   install looks like, and stop.
3. Run `status`. If the pack's `min_base_version` is newer than the base version → stop: "This pack needs
   v<min>. Install the packs in between first, oldest first."

### STEP U2 — Dry run the whole pack
Run `check <pack.md>` (without `--id`; this also records the starting state for the final check).
If any change is INVALID → stop: "This update pack has a defect, so nothing was installed," and report it.

Show a short summary in plain words. Don't list the single changes:

> **Update <version> is ready.** <what is new for the operator, in 2 to 4 short sentences, from the pack's summary and
> its CHANGELOG entry>
> **Good to know:** <every new cost, and everything the operator has to do differently; leave this line out if there is nothing>
> **Clients in the middle of a month:** <the list from rule 10; leave this line out if there are none>
> Your own changes and your client files are kept. You can undo the whole update at any time: type **Roll back update pack <version>**.
> **Install it?** To see every change first, type **show me the changes**.

Add one line only when it applies: "<n> change(s) meet text you changed yourself. I'll ask you about those separately."
or "This update also changes a safety gate. I'll show you that part separately."

**show me the changes** → show the table (number, file, what it does, status) and the exact text of any change the
operator asks about. Then ask "Install it?" again.

**Several packs waiting:** show one summary for all of them and ask once. Install them oldest first. Each pack still gets
its own dry run and its own final check.

### STEP U3 — One yes installs the pack
- **Yes** → `apply` every READY and ALREADY-APPLIED change in pack order, with that reply as `--approved-by`. Don't ask
  again between the changes, and don't report each one: one line of progress is enough.
- **No** → install nothing.
- **The operator wants to leave a change out** →
  `skip <pack.md> --id <ID> --reason "<their words>" --approved-by "<their reply>"`, then install the rest.
- **A change ends in FAILED-RESTORED, REFUSED or INVALID** → stop. Undo the changes of this pack that were already applied
  (`rollback --pack <version>`, with the same reply) and say: "The update stopped, so I undid all of it. Your playbook is
  as it was before." Then say which change failed.
- **CONFLICT** → show the official change (its reason, BEFORE and AFTER) next to the operator's current text
  (the `check` output prints it). Explain the difference in plain words. Draft an adapted change that brings
  in the official improvement while keeping their customisation: `_changes/<ID>-a.md` with
  `pack: <version>`, `source: official-adapted`, `adapts: <ID>`, ID `<ID>-a`. Run `check`, show the STEP 3
  summary, and apply on approval. If they decline → `skip` the original ID with their reason.

### STEP U4 — Protected changes (only if the pack has any)
1. Show every protected change in the pack together, including the change to `protected-sections.md`:
   for each one, what the safety element does today, what it will do after, and the exact before and after.
2. Explain: "These changes alter safety gates. They install together or not at all."
3. Ask the operator to type exactly: `I confirm this changes a safety gate`
   - Typed exactly → apply each protected change in pack order with `--confirm-protected` and
     `--approved-by "I confirm this changes a safety gate"`.
   - Anything else → `skip` every protected change in the pack (and its registry change) with the reason
     "operator declined the safety-gate changes". The rest of the pack still installs.

### STEP U5 — Finish
Run `finish <pack.md> --approved-by "<operator's reply that started the install>"`.
- `PACK … FINISHED` → "Update pack <version> is installed. Your playbook is now on base v<version>."
  List skipped and adapted changes in one line each.
- `NOT FINISHED` → a change has no decision yet; go back to it.
- `FINAL VERIFICATION FAILED` → the tool restores the whole pack automatically. Tell the operator:
  "The pack failed its final safety check, so every change from it was undone. Your playbook is as it was
  before the install." Report the failing items.

*playbook-change-task.md — Ranktiva SEO Playbook — Base v1.1.1*

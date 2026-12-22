# rollback-task.md
### Ranktiva SEO Playbook — Claude Task File
### Rollback — undo a playbook change or a whole update pack
### Version: Base v1.0

> **What this task does.** Undoes any change made through `playbook-change-task.md`: one change, or every
> change from one update pack. You never copy backups or edit files by hand.
>
> **Triggers (examples):** "Undo change lc-20261104-01" · "Undo my last playbook change" ·
> "Roll back update pack 1.1.0" · "Something broke after the last change".
>
> **How it undoes a change:**
> - If the file has not changed since, the tool **restores the backup** taken just before the change.
> - If the file has changed since (a later change touched it), the tool applies the **exact inverse
>   replacement** (after-text back to before-text), which keeps the later changes. It is verified like any
>   other change.
> - A file that a change created is **moved** into `_backups/`, never deleted.

---

## RULES

1. The same rules as `playbook-change-task.md` apply: only the tool writes playbook files, never delete,
   explicit approval for each rollback, nothing applied in unattended runs, no tool → HARD STOP.
2. Undoing a protected change needs the operator to type exactly `I confirm this changes a safety gate`.
   A protected change that came from an update pack can only be undone **with its whole pack**, so the
   protected-sections registry is restored together with the text it describes.
3. Never restore a file by copying a backup yourself, even if the tool refuses. A refusal means something
   changed since; follow STEP 4.

Run every command from the playbook folder: `python3 tools/playbook_tool.py <command> …`

---

## STEP 0 — Find what to undo

1. Run `status`. It lists the base version, local revision and the latest log rows.
2. Work out the target:
   - a change ID the operator named;
   - "my last change" → the newest APPLIED row in `playbook-changes-log.md` that has not been rolled back
     (rows whose result starts with ROLLED-BACK carry `undoes <ID>` in their note);
   - "update pack <version>" → every live APPLIED row with that pack.
3. If more than one change could match the operator's words, list them (ID, date, file, reason) and ask.

## STEP 1 — Explain and ask

Read the archived change `_changes/applied/<ID>.md` and show:

> **Undo `<ID>`** · <Core / Overlay / Language pack> · `<file>`
> **What it changed:** <its reason, in plain words>
> **After undoing, this text:**
> ```
> <its AFTER text>
> ```
> **goes back to:**
> ```
> <its BEFORE text>
> ```
> **Method:** <restore the backup from <date> / exact inverse replacement, because the file changed since>
> Reply **approve** to undo it.

For a whole pack, show one line per change (newest first, the order they will be undone) and ask once.
If anything in the pack was protected, ask for `I confirm this changes a safety gate` as well.

## STEP 2 — Undo

- One change: `rollback --id <ID> --approved-by "<operator's exact reply>"`
  (add `--confirm-protected` only after the exact phrase was typed).
- Whole pack: `rollback --pack <version> --approved-by "<reply>"` (add `--confirm-protected` the same way).
  The tool undoes the pack's changes newest first and puts the base version back to what it was.

## STEP 3 — Report

| Tool result | Tell the operator |
|---|---|
| `ROLLED BACK … restored from its backup and verified` | "Undone. `<file>` is exactly as it was before `<ID>`." |
| `ROLLED BACK … inverse` / `APPLIED and verified` with `undoes <ID>` | "Undone. The text from `<ID>` is back to how it was; later changes to the same file were kept." |
| `ROLLED BACK … moved to …` | "Undone. The file `<ID>` created was moved to `<backup path>`." |
| `PACK … ROLLED BACK` | "Update pack <version> is fully undone. Base version: v<previous>." |
| `REFUSED` | explain the reason (protected; pack-level only); nothing changed |
| `CONFLICT` | STEP 4 |

Then run `verify` and report it in one line.

## STEP 4 — When the undo conflicts

A conflict means later edits overlap the text this change touched, so neither the backup nor the exact
inverse can be applied safely. Nothing was changed. Offer the operator two options:
1. Undo the later overlapping change(s) first, newest first, then undo this one.
2. Write a new change (through `playbook-change-task.md`) that puts the text the way they want it now.

**To redo a change that was undone:** run it again through `playbook-change-task.md` using its archived
file `_changes/applied/<ID>.md` (it gets a fresh dry run, approval and verification).

*rollback-task.md — Ranktiva SEO Playbook — Base v1.0*

# Update pack 1.1.1
### Ranktiva SEO Playbook — one yes installs an update

pack: 1.1.1
min_base_version: 1.1.0
source: official
summary: One yes now installs an official update. Claude asks more only when an update meets your own changes or a safety gate.
released: 2026-12-23

## CHANGE uc-1.1.1-01
layer: core
op: replace
file: playbook-change-task.md
protected: yes
new_keys: none
reason: The approval rule. The old rule asks for a yes for each change. Official updates now join the two exceptions that already existed.
BEFORE:
~~~~~~text
the next change. **Two exceptions, where one approval covers one change file:**
~~~~~~
AFTER:
~~~~~~text
the next change. **Three exceptions, where one approval covers one change file:**
   - **Official update packs:** one short summary and one approval cover every change in the pack that is READY, the
     final check, and the automatic undo if something fails. Only a change that meets the operator's own change, or
     touches protected text, is decided on its own (STEP U3 and U4).
~~~~~~

## CHANGE uc-1.1.1-02
layer: core
op: replace
file: playbook-change-task.md
protected: yes
new_keys: none
reason: Exact text only on request. Nobody needs 20 blocks of technical text to accept an update. Anyone who wants to see them can ask.
BEFORE:
~~~~~~text
technical text. Exact before and after text is always shown too.
~~~~~~
AFTER:
~~~~~~text
technical text. Exact before and after text is always shown too. For an official update pack it is shown when the
   operator asks for it.
~~~~~~

## CHANGE uc-1.1.1-03
layer: core
op: replace
file: playbook-change-task.md
protected: yes
new_keys: none
reason: What the user sees. The table with 20 rows and "I'll take them one at a time" are replaced by one short summary and one question.
BEFORE:
~~~~~~text
Show an overview:

> **Update pack <version>** · <summary>
> | # | Change | Layer | File | What it does | Status |
> |---|---|---|---|---|---|
> | 1 | uc-…-01 | Core | packages.md | <plain words> | Ready |
> | 2 | uc-…-02 | Core | sop3-task.md | <plain words> | ⚠️ Changes a safety gate |
> | 3 | uc-…-03 | Core | sop5-task.md | <plain words> | Conflict: you customised this section |
>
> I'll take them one at a time. Changes to safety gates are shown together at the end, and you decide on
> them as one set.
~~~~~~
AFTER:
~~~~~~text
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
~~~~~~

## CHANGE uc-1.1.1-04
layer: core
op: replace
file: playbook-change-task.md
protected: yes
new_keys: none
reason: One yes installs the update. The new step. If one change fails, the whole update is undone, so nobody is left with half an update.
BEFORE:
~~~~~~text
### STEP U3 — Non-protected changes, in pack order
- **READY** → STEP 3 summary → approval → `apply`. If the operator says skip:
  `skip <pack.md> --id <ID> --reason "<their words>" --approved-by "<their reply>"`.
- **ALREADY-APPLIED** → `apply` (it only logs it) and move on.
~~~~~~
AFTER:
~~~~~~text
### STEP U3 — One yes installs the pack
- **Yes** → `apply` every READY and ALREADY-APPLIED change in pack order, with that reply as `--approved-by`. Don't ask
  again between the changes, and don't report each one: one line of progress is enough.
- **No** → install nothing.
- **The operator wants to leave a change out** →
  `skip <pack.md> --id <ID> --reason "<their words>" --approved-by "<their reply>"`, then install the rest.
- **A change ends in FAILED-RESTORED, REFUSED or INVALID** → stop. Undo the changes of this pack that were already applied
  (`rollback --pack <version>`, with the same reply) and say: "The update stopped, so I undid all of it. Your playbook is
  as it was before." Then say which change failed.
~~~~~~

## CHANGE uc-1.1.1-05
layer: core
op: replace
file: CHANGELOG.md
protected: no
new_keys: none
reason: How updates arrive. Same rule, in the file users read.
BEFORE:
~~~~~~text
3. Claude checks the whole pack first and shows you every change in plain words. You approve, skip or
   adapt each one. A change that meets text you customised is shown next to your version, and Claude
   drafts an adapted change for you to approve, or you skip it.
~~~~~~
AFTER:
~~~~~~text
3. Claude checks the whole pack first, tells you in a few sentences what is new, and asks once whether to install it.
   Only a change that meets text you customised gets its own question: Claude shows it next to your version and
   drafts an adapted change for you to approve, or you skip it.
~~~~~~

## CHANGE uc-1.1.1-06
layer: core
op: replace
file: CHANGELOG.md
protected: no
new_keys: none
reason: Release notes. The new version in the changelog.
BEFORE:
~~~~~~text
## 1.1.0 — December 2026
~~~~~~
AFTER:
~~~~~~text
## 1.1.1 — December 2026

- **One yes installs an update.** Claude tells you in a few sentences what is new and asks once. It asks more only when
  the update meets text you changed yourself, or changes a safety gate. You can still see every change if you want to.
- If anything fails during an update, Claude undoes the whole update by itself.
- To install this version, Claude asks you to type `I confirm this changes a safety gate`, because the update rules are
  protected text. No approval gate for your client work changed.

## 1.1.0 — December 2026
~~~~~~

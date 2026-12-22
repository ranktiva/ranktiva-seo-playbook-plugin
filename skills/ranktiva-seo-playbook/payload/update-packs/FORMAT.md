# FORMAT.md — Change files and update packs
### Ranktiva SEO Playbook — Change format reference
### Version: Base v1.0

> **Who this is for.** Claude reads this when it drafts a change or installs an update pack. You do not
> need to read it to use the playbook. It is also the reference for whoever writes official update packs.

Every edit to the playbook, whatever its origin, is written in **one format**: a *change file* holding one
or more *change blocks*. The same tool applies all of them (`tools/playbook_tool.py`, run by
`playbook-change-task.md`), so official updates, your own requests and accepted intel findings all get the
same backup, approval, verification and rollback.

---

## 1. Where change files live

| Kind | Location | Written by |
|---|---|---|
| Official update pack | `update-packs/update-pack-<version>/pack.md` (you drop the folder in) | Ranktiva |
| Your own change | `_changes/lc-<YYYYMMDD>-<NN>.md` | Claude, from your request |
| Accepted intel finding | `_changes/ic-<finding ID>.md` | Claude, from `intel-review-task.md` |
| Adapted official change (after a conflict) | `_changes/<official ID>-a.md` | Claude |
| Ready-made changes (e.g. the dash rule) | `_changes/ready-made/` (copied, never run in place) | Ranktiva |
| Applied changes (archive, used by rollback) | `_changes/applied/<ID>.md` | the tool |
| Protected proposals (never applied) | `_proposals/<ID>.md` | the tool |
| Backups | `_backups/<file>.<timestamp>-<ID>.bak` | the tool |

Nothing in these folders is ever deleted. A rolled-back or failed new file is **moved** into `_backups/`.

---

## 2. The header (manifest)

The lines before the first `## CHANGE` heading:

```
pack: 1.1.0                 ← official: the version this pack brings you to. Local changes: local
min_base_version: 1.0       ← official only: the oldest base this pack can be installed on
source: official            ← official | operator | intel   (a block may override it)
summary: One plain sentence about the whole pack or change.
released: 2026-11-01        ← official only, informational
example: yes                ← only in the read-only example pack; blocks installing
```

## 3. A change block

```
## CHANGE uc-1.1.0-03
layer: core                  ← core | overlay:<site_type> | language-pack:<code>
op: replace                  ← replace (default) | create (a new file)
file: sop4-task.md           ← path inside the playbook folder, with /
section: ## STEP 13 — HTML Report    ← the exact heading line the BEFORE text sits under
protected: no                ← yes if it touches protected text (the tool double-checks)
new_keys: none               ← variables this change set introduces, comma-separated, or none
reason: Plain language, 1 to 3 sentences. This is what the operator reads first.
adapts: uc-1.1.0-03          ← only on an adapted change (see §6)
BEFORE:
~~~~~~text
<exact current text>
~~~~~~
AFTER:
~~~~~~text
<exact new text>
~~~~~~
```

**Exact means exact.** The tool does a literal replacement. It never guesses, re-wraps or "fuzzy-matches".

- The text between the `~~~~~~` fences is used as-is, without the final line break before the closing fence.
- BEFORE must appear **exactly once** inside the named section (or in the whole file if no section is
  given). If it appears twice, make it longer or name the section. If it appears zero times, the result is
  a **CONFLICT** (see §6), never a guess.
- Keep BEFORE short but unique: the smallest exact span that pins the change down. Long BEFORE blocks
  conflict with harmless customisations nearby.
- Nothing outside BEFORE changes, except the file's version line (see §5). The tool proves this after
  writing by re-deriving the result from the backup and comparing byte for byte.
- `op: create` has no BEFORE. AFTER is the whole new file. The file must not exist yet.
- A text may not contain a line of six tildes (the fence).

**Layer** tells you what kind of change it is, and the tool enforces it:

| Layer | Allowed files | Use it for |
|---|---|---|
| `core` | anything outside `overlays/` and `language-packs/` | rules that apply to every client |
| `overlay:<site_type>` | `overlays/<site_type>/…` | something true only for one type of site |
| `language-pack:<code>` | `language-packs/<code>/…` | wording, formats, labels or market settings of one language |

**Variables.** Every `{{variable}}` in AFTER must already exist somewhere in the playbook. A new one must
be listed in `new_keys`, and the same change file must define it (a `{{pkg.*}}` key as a row in
`packages.md`; a `{{lang.*}}` or `{{label.*}}` key in **every** language pack, including `_template`).
A change that leaves a variable undefined is refused.

---

## 4. Change IDs

| ID | Meaning |
|---|---|
| `uc-<pack>-<NN>` | official update-pack change, e.g. `uc-1.1.0-03` |
| `uc-<pack>-<NN>-a` | your adapted version of an official change that conflicted |
| `lc-<YYYYMMDD>-<NN>` | your own change (local) |
| `ic-<finding ID>` | a change from an accepted intel finding |
| `rb-<ID>` | a rollback (made by the tool) |

IDs are never reused. A change that is already in the log as applied is reported as ALREADY-APPLIED.

---

## 5. Versions

- **Base version** (official) lives in `playbook-changes-log.md`. Only an official pack changes it, and
  only after the whole pack passes its final check (`finish`).
- **Local revision** counts every change you or the intel review make on top of the base. It only goes up.
- Each changed file's header and footer version line is updated by the tool:
  `Base v1.0` → your change → `Base v1.0 · local r1` → official pack 1.1.0 → `Base v1.1.0 · local r1`.
  A file without a version line is still logged; only its header is not updated.

---

## 6. Statuses from a dry run (`check`)

| Status | What it means | What Claude does |
|---|---|---|
| READY | applies cleanly | shows the summary and asks for approval |
| CONFLICT | BEFORE not found once (the file was customised), or the target file is missing | shows the official change next to your current text and drafts an adapted change (`<ID>-a`, `source: official-adapted`, `adapts: <ID>`) for a fresh approval. If you decline, the change is logged SKIPPED |
| PROTECTED-NEEDS-CONFIRM | official change to protected text | explains the safety element and asks you to type `I confirm this changes a safety gate` |
| PROTECTED-PROPOSAL-ONLY | your own or intel change to protected text | offers to save it to `_proposals/`; it is never applied |
| ALREADY-APPLIED | already in place | logs it and moves on |
| INVALID | the change file is broken (bad layer, unknown variable, missing reason…) | stops and reports; nothing is applied |

---

## 7. Protected text

`protected-sections.md` lists the safety-critical text: approval gates (⏸), resume phrases, HARD STOP
lines, mandatory checks (⛔), and whole sections holding guardrails and data-integrity rules, plus the
change machinery itself.

- The tool decides whether a change is protected by comparing the protected text before and after the
  change, not by trusting the `protected:` line.
- Your own and intel changes to protected text can only be **proposed**.
- An official pack may change protected text only if (a) you type `I confirm this changes a safety gate`
  and (b) **the same pack updates `protected-sections.md`** so the registry describes the new text. The
  final check (`finish`) verifies every file against the registry as it stands after the pack. If anything
  does not match, the whole pack is restored automatically.

---

## 8. Writing an official pack (maintainers)

1. Make the change in a clean maintainer copy of the previous release and test it.
2. Write one change block per edit, in the order they should be applied. Keep BEFORE minimal. Every
   BEFORE must exist in the previous release as shipped: never chain a block onto text that an earlier
   block in the same pack creates (the whole pack is dry-run against the starting state).
3. If any protected text changed, run `python3 tools/playbook_tool.py registry-build` on the maintainer copy
   and add a change block for `protected-sections.md` replacing the affected registry rows (copy them
   exactly, tabs included).
4. Add a change block for `CHANGELOG.md` describing the release in plain language.
5. Test on a fresh copy of the previous base: `check`, then `apply` each change, then `finish`. Then test
   `rollback --pack <version>` and confirm the files match the previous base byte for byte.
6. Ship the folder as `update-pack-<version>/pack.md`. Never ship replacement SOP files: operators'
   customisations would be lost.

*FORMAT.md — update-packs — Ranktiva SEO Playbook — Base v1.0*

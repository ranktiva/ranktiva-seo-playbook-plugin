# create-overlay-task.md
### Ranktiva SEO Playbook — Claude Task File
### Create a Site-Type Overlay
### Version: Base v1.0

> **What this does.** Builds a new **site-type overlay**: a small file holding only what is different
> about one kind of website (for example SaaS, e-commerce, publisher, multi-location franchise). The seven
> SOPs stay the same; each one reads its section of the overlay at its OVERLAY HOOK (H1–H7). Claude
> interviews you, drafts every addition, and creates the overlay through `playbook-change-task.md`, so you
> see the exact files, approve them in one go, and can undo them with `rollback-task.md`.
>
> **Trigger:** "Create an overlay for <site type>" · "Build a site-type overlay".
> **Takes:** about 20 minutes. **Background:** `overlays/local-service/README.md` explains hooks with an
> example; `overlays/_template/overlay.md` is the starting point.
> **To change an overlay that already exists**, don't run this task: ask "Add … to the <name> overlay",
> which goes straight to `playbook-change-task.md`.

---

## RULES (never relaxed)

1. **Not in unattended runs.** If a schedule starts this task, stop at once, write nothing, and reply:
   "Creating an overlay needs you present. Say **Create an overlay** when you're ready."
2. **Only the change tool writes the overlay.** This task drafts a change file and hands it to
   `playbook-change-task.md`. It never writes into `overlays/` itself.
3. **Additive only.** An addition adds a seed, check, page type, content type, schema type or KPI at a
   step that already exists. It never:
   - adds, removes or changes a gate (⏸), a resume phrase, a mandatory check (⛔) or a HARD STOP. If an
     overlay check fails, the result is recorded as a finding for the strategy or the report, never as a
     stop;
   - overrides a data-integrity, white-label, package-limit (`{{pkg.*}}`) or language-pack rule;
   - tells an SOP to skip a step.
4. **No new variables.** An addition may use only `{{variables}}` that already exist in the playbook. If
   it needs client information that has no variable, it reads it from the client's
   `CLIENT-RULES-AND-DECISIONS.md` or `client-inputs/` (every content SOP reads these first) and says
   which one.
5. **Every addition names its step, its output and its use:** which SOP step it runs at, where its result
   is written, and how a later step uses it.
6. **Check against the real files.** Before writing an addition, open the SOP and confirm the step it
   names exists. Check `protected-sections.md`: an addition must not depend on changing protected text.
7. **Plain language.** Explain each hook in everyday words before asking about it.

---

## STEP 0 — Preflight

1. Run `python3 tools/playbook_tool.py status` and `verify`. If the tool is missing, stop as
   `playbook-change-task.md` Rule 8 says.
2. List the overlays that exist (every folder in `overlays/` except `_template`) and what each covers
   (its README's first lines).

## STEP 1 — Name and scope

Ask:
1. "What kind of website is this overlay for?" Then: "Which businesses would use it? Give one or two
   examples." (Use fictional or public examples; never a client's name.)
2. Propose a folder name: lowercase letters, digits and hyphens (e.g. `saas`, `ecommerce`,
   `multi-location`). It may not be `none`, `_template`, or the name of an existing overlay. If an
   overlay for this site type already exists, stop and offer to add to it instead (see the box above).
3. Ask whether the core's local steps still apply to these sites. (`{{local_seo}}` keeps switching the
   local steps on or off per client; the overlay doesn't change that.)

## STEP 2 — Interview, hook by hook

For each hook, explain it in one sentence, suggest two to four typical differences for this site type,
and ask the operator to keep, change, add or drop each one. "Nothing different" is a fine answer and is
written as `none`.

| Hook | SOP | Ask about | Example suggestions (SaaS) |
|---|---|---|---|
| `H1-research` | SOP-1 research | extra keyword seeds, SERP features to record | "<product> alternatives", "<product> vs <competitor>", integration and pricing queries |
| `H2-analytics` | SOP-2 analytics | extra analytics or KPI pulls | sign-up or demo-request events, if the client tracks them |
| `H3-audit` | SOP-3 audit | extra page checks | pricing page clarity, documentation indexability, feature pages with thin copy |
| `H4-strategy` | SOP-4 strategy | page types and site structure | feature pages, comparison pages, integration pages, use-case pages |
| `H5-content` | SOP-5 content | extra content types and their rules | comparison article rules (fair, sourced), use-case page template |
| `H6-execution` | SOP-6 execution | schema types, page templates | `SoftwareApplication` schema on product pages |
| `H7-report` | SOP-7 report | extra KPIs | sign-ups or demo requests from organic search, comparison-page rankings |

Suggestions are yours to make from what you know about the site type; the table is only an example.
Keep each hook to the few additions that matter most. An overlay with three good additions beats one
with twenty.

## STEP 3 — Draft each addition

Write each kept item in this shape, under its hook:

```
- At <SOP step ID and name>: <what to add, in one or two sentences>.
  Write the result to <file the step already writes, or a named section of it>.
  Used by: <the later step that reads it, and how>. <Never a HARD STOP.>
```

Then check each one against Rules 3 to 6. Remove or rewrite any that fail, and tell the operator why in
one line. Show the operator the full list, hook by hook, and ask for changes before the next step.

## STEP 4 — Write the change file

Create `_changes/lc-<YYYYMMDD>-<NN>.md` (today's date; NN = next free number) in the format of
`update-packs/FORMAT.md`:
- header: `pack: local` · `source: operator` · `summary: New site-type overlay: <name>.`
- **Block 1:** `## CHANGE lc-<YYYYMMDD>-<NN>` · `layer: overlay:<name>` · `op: create` ·
  `file: overlays/<name>/overlay.md` · `protected: no` · `new_keys: none` · a plain reason · `AFTER:` the
  whole file, built from `overlays/_template/overlay.md`:
  - title `# overlay.md — <name>`, the second header line naming the site type, the template's version
    line unchanged;
  - replace the template's "How to use this template" box with two sentences: which sites the overlay is
    for, and that additions are additive only;
  - keep the template's rules box and all seven hook headings in order; under each, `**Additions:**`
    followed by the drafted items, or `none`;
  - footer `*overlay.md — overlays/<name> — Ranktiva SEO Playbook — Base v1.0*`.
- **Block 2:** `## CHANGE lc-<YYYYMMDD>-<NN+1>` · same layer · `op: create` ·
  `file: overlays/<name>/README.md` · `AFTER:` a short README: what the overlay is for, which businesses
  it fits, one line per addition saying **why** it is there (the operator's reasons from the interview),
  and how to use it (STEP 6). No `{{variables}}` in the README except ones the overlay uses.

## STEP 5 — Hand over

Hand the change file to **`playbook-change-task.md`** (STEP 1b → dry run of both blocks → one summary of
both files → one approval → apply each block). Under its Rule 3 create-task exception the overlay is
installed **all or nothing**: if either block fails its dry run, nothing is applied; if the second block
fails when applied, the first is rolled back at once, so no half-built overlay is left. Each block is
still checked, applied and logged on its own. When both are applied, run `verify`. If `verify` reports a
problem, roll back both blocks with `rollback-task.md` and report what failed.

## STEP 6 — How to use it

Tell the operator:
- **New clients:** at onboarding, `{{site_type}}` can now be `<name>`.
- **Existing clients:** offer to switch named clients. `{{site_type}}` lives in each client's own
  `clients/<domain>/client-onboarding.md`, which is a client file, not a playbook file: show the one-line
  change, copy the file to `_backups/` first, then edit it. Never change a client the operator didn't
  name.
- The overlay is used from the next SOP run. To add or change something later: "Add … to the <name>
  overlay". To remove the whole overlay: `rollback-task.md` ("Undo change lc-…"); the files are moved to
  `_backups/`, never deleted.

---

*create-overlay-task.md — Ranktiva SEO Playbook — Base v1.0*

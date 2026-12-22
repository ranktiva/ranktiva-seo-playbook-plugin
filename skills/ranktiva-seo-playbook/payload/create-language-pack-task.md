# create-language-pack-task.md
### Ranktiva SEO Playbook — Claude Task File
### Create a Language Pack
### Version: Base v1.0

> **What this does.** Builds a new **language pack** so you can deliver client content and reports in
> another language or regional variant (for example French, German, or Spain Spanish as `es-ES`). A pack is
> three files in `language-packs/<code>/`: `locale.md` (formats and market settings), `labels.md` (every
> fixed client-facing phrase) and `writing-standards.md` (rules for writing well in that language). Claude
> drafts all three, checks every market code live, and creates them through `playbook-change-task.md`, so
> you approve all three files in one go and can undo them with `rollback-task.md`.
>
> **Trigger:** "Create a language pack for <language>" · START-HERE Stage 5 ("Another language").
> **Takes:** about 30 minutes, plus a native speaker's review before you use the pack with a client.
> **To change a pack that already exists**, don't run this task: ask "Change the <code> pack: …", which
> goes straight to `playbook-change-task.md`.

---

## RULES (never relaxed)

1. **Not in unattended runs.** If a schedule starts this task, stop at once, write nothing, and reply:
   "Creating a language pack needs you present. Say **Create a language pack** when you're ready."
2. **Only the change tool writes the pack.** This task drafts a change file and hands it to
   `playbook-change-task.md`. It never writes into `language-packs/` itself.
3. **The key list comes from the `en` pack, read now.** Every key in the tables of
   `language-packs/en/locale.md` and `language-packs/en/labels.md` must be in the new pack, with a value.
   Never work from a remembered or hard-coded list: the `en` pack is the reference, and it can grow
   with updates. The change tool refuses a pack file that misses a key or leaves a value empty, and
   `verify` checks the whole pack.
4. **Every file is a draft.** Each of the three files carries, under its title lines:
   `> ⚠️ **DRAFT — needs native-speaker review before release.** …` The tool lists packs carrying this
   line as "draft packs" in `status`. Only the operator removes it, after a native speaker's review
   (STEP 7).
5. **Market codes are checked, not guessed.** DataForSEO location and language codes are confirmed live
   (STEP 2). Codes that couldn't be checked are marked `UNVERIFIED — confirm before the first client run`.
6. **Translate for meaning.** Labels are written the way a native professional would write them for a
   client, not word for word. They follow the new pack's writing standards and the universal rules in
   `language-packs/en/writing-standards.md` §1–§8 (including the dash setting).
7. **One secondary language at a time.** The playbook uses English plus at most one
   `{{secondary_language}}` (business-profile.md). Creating a pack doesn't switch it; STEP 6 asks.
8. **No client data** in any pack file: no client names, domains, phone numbers or keywords tied to a
   client. Examples are generic.

---

## STEP 0 — Preflight

1. Run `python3 tools/playbook_tool.py status` and `verify`. If the tool is missing, stop as
   `playbook-change-task.md` Rule 8 says. Note the "Language packs" and "draft packs" lines.
2. Read `language-packs/en/locale.md`, `language-packs/en/labels.md` and `language-packs/en/writing-standards.md`
   (the reference), `language-packs/_template/` (the starting point) and `language-packs/es/` (a worked
   example of a secondary pack).
3. Read `{{secondary_language}}` from `business-profile.md`.

## STEP 1 — Language, variant, code

1. Ask which language, and which variant or market comes first (for example French for France or for
   Canada; Portuguese for Brazil or Portugal). Explain that variants that differ in grammar or
   vocabulary are separate packs.
2. Set the pack code = the folder name: the ISO 639-1 code (`fr`, `de`, `pt`), plus a region when a
   variant needs its own pack (`es-ES`, `pt-BR`). Lowercase language, region as written in ISO 3166 (two
   capital letters).
3. If `language-packs/<code>/` already exists, stop and offer to change it instead (see the box above).
   `en` and `_template` can never be created.

## STEP 2 — `locale.md`

Start from `language-packs/_template/locale.md` and fill **every** key in the `en` table, using the `en`
value and notes as the reference for meaning and format. Ask the operator only what is a business
choice: the default market, and any formats they want different from the market's normal ones (dates,
phone numbers). Fill the rest from what is standard for the language and market.

**Check the market codes live with DataForSEO** (all three lookups are free; *Verified October 2026*):

| Key | Lookup | What to confirm |
|---|---|---|
| `labs_language_code`, `language_name` | `GET /v3/dataforseo_labs/locations_and_languages` | the language is listed under the default market's country; use its `language_code` and `language_name` exactly |
| `default_location_code`, `market_table` | the same call | each market's country-level `location_code` (rows with `location_type` Country, or Region for places such as Hong Kong), and that the language is available there |
| `ads_language_code` | `GET /v3/keywords_data/google_ads/languages` | the code Google Ads accepts (it can differ from the Labs code) |

Don't use `/v3/serp/google/locations/<country>` for this: it lists every city and region in the country
(thousands of rows) and is only needed for city-level targeting.

Use the DataForSEO connection set up in START-HERE Stage 2b (`api_request`). If it isn't connected or a
lookup fails, fill the most likely value and add `UNVERIFIED — confirm before the first client run` in
that row's notes column. Never leave the value empty.

Set `text_direction` to `rtl` for right-to-left scripts and say so to the operator: reports and documents
will flip direction. Set `grammatical_gender` to `yes` when verb and adjective forms change with the
reader's gender.

## STEP 3 — `labels.md`

Start from `language-packs/_template/labels.md`. For **every** key in the `en` table, write the value in
the new language (Rule 6) in the last column; keep the "Used in" and "English reference" columns.
- `gate_banned_phrases`: a Python list of lower-case phrases in this language that disown the data
  ("according to the tool", "the software says", and the like; see the `es` pack). Use `[]` only if there
  are none.
- Keep placeholders such as `{n}` or `{month}` exactly as they appear in the English value, if any.

## STEP 4 — `writing-standards.md`

Start from `language-packs/_template/writing-standards.md` and fill each section with short, checkable
rules for this language: register and variant (formal or informal address, words to avoid, how to treat
English SEO terms), orthography, punctuation (quotes, ranges, numbers; right-to-left notes if any),
gender and agreement, and anything else the `es` pack covers that applies. Keep it short: it adds to the
universal rules in `en` §1–§8, it doesn't repeat them.

## STEP 5 — Write the change file and hand over

1. Run a key check yourself before writing: list the `en` keys (both tables) and confirm each has a
   non-empty value in your draft. Fix any gap.
2. Create `_changes/lc-<YYYYMMDD>-<NN>.md` (format: `update-packs/FORMAT.md`):
   - header: `pack: local` · `source: operator` · `summary: New language pack: <language> (<code>).`
   - three blocks, in this order, each `layer: language-pack:<code>` · `op: create` · `protected: no` ·
     `new_keys: none` · a plain reason · `AFTER:` the whole file:
     `language-packs/<code>/locale.md`, `language-packs/<code>/labels.md`,
     `language-packs/<code>/writing-standards.md`.
   - Each file: title lines naming the language and variant, the version line copied from the `en` file,
     the DRAFT line (Rule 4), then the content, then a footer like the `es` pack's.
3. Hand the change file to **`playbook-change-task.md`** (STEP 1b → dry run of all three blocks → one
   summary of all three files → one approval → apply each block). Under its Rule 3 create-task exception
   the pack is installed **all or nothing**: if any block fails its dry run, nothing is applied; if one
   fails when applied, the files already applied are rolled back at once, so no half-built pack is left.
   Each file is still checked, applied and logged on its own.
4. After all three are applied, run `verify`. It must show "key coverage complete" and list the new pack.
   If it reports a problem for the new pack, roll back all three blocks with `rollback-task.md`, fix the
   draft and start STEP 5 again.

## STEP 6 — Switch the secondary language? (ask)

- `{{secondary_language}}` is `none` → ask whether to set it to `<code>` now.
- It is already another code (for example `es`) → explain that the playbook uses one secondary language
  at a time, and ask whether to switch to `<code>` now. If yes, first list, read-only, every client whose
  `clients/<domain>/client-onboarding.md` has `language_pack` or `report_language` set to the old code,
  and warn that those clients must be moved to `en` or the new code before their next run (otherwise the
  run stops).
- If the operator says yes, change `{{secondary_language}}` in `business-profile.md` through
  `playbook-change-task.md` (an `lc-` change, `source: operator`). If no, leave it; they can switch later
  by asking.

## STEP 7 — Closing reminder

Tell the operator, in these words or close to them:

> Your `<code>` pack is created **as a draft**. Before using it with a client, have a native-speaking SEO
> professional review all three files in `language-packs/<code>/`. `status` lists it under "draft packs"
> until then. When the review is done, say **"Mark the <code> pack reviewed"**: Claude removes the DRAFT
> line from each file as a normal playbook change (`lc-`), which you can undo like any other.

**"Mark the <code> pack reviewed"** (later, any time): draft one `lc-` change file with one replace block
per DRAFT line in the pack's files (layer `language-pack:<code>`), replacing the DRAFT line with
`> Reviewed by a native speaker on <date>.`, plus one block per footer that still says "DRAFT, needs
native-speaker review" (drop those words), and hand it to `playbook-change-task.md`. Then run `status`:
the pack no longer appears under "draft packs".

---

*create-language-pack-task.md — Ranktiva SEO Playbook — Base v1.0*

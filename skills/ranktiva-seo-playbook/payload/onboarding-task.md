# onboarding-task.md
### Ranktiva SEO Playbook — Claude Onboarding Task
### Version: Base v1.0

> **This file is the task that runs when a new client is onboarded.**
> Inputs: Form 1 (client, completed) + Form 2 (operator, completed).
> Run this task once per new client. Do not re-run unless explicitly instructed — most steps are one-time only.
> Work through all steps in order (1, 1B, 2, 3, 4, 4B, 4C, 5, 6). Do not skip ahead.

---

**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.

## INPUTS REQUIRED BEFORE STARTING

The operator names the client: `Run onboarding-task.md for <domain>`. Read both completed forms from that
client's intake folder (START-HERE Stage 9):

- [ ] `clients/<domain>/client-inputs/form-1.md` — Form 1 (`onboarding-form-1-client.md`), completed by the client (all 26 questions answered)
- [ ] `clients/<domain>/client-inputs/form-2.md` — Form 2 (`onboarding-form-2-operator.md`), completed by the operator (all sections filled in)

If the operator attached the forms in chat instead, save them at these two paths first (create
`clients/<domain>/client-inputs/` if needed). If the client returned Form 1 as a Word or PDF file, keep the
original in `client-inputs/` and copy its answers, unchanged, into `form-1.md`.

If either form is missing or has blank required fields, **stop here** and request the missing information. Do not proceed with incomplete inputs.

---

## STEP 1 — Folder Setup

Read `{{domain}}` from Form 2, Section A. It must match the client folder the forms were saved in
(`clients/<domain>/client-inputs/`); if it doesn't, stop and ask the operator which is right.

**Check if `clients/{{domain}}/` already exists.**

### If the folder does NOT exist — create from scratch:

Create the following structure exactly:

```
clients/{{domain}}/
├── client-onboarding.md           ← created in Step 2
├── brand-voice-card.md            ← created in Step 4
├── CLIENT-RULES-AND-DECISIONS.md  ← created in Step 1B (distilled standing rules)
│
├── client-inputs/                 ← raw client-provided material, saved verbatim (Step 1B)
│   └── media/                     ← client-supplied images / files
│
├── sop1-dfso/
├── sop2-analytics/
├── sop3-onpage/
├── sop4-strategy/
├── sop5-content/
│   └── approved/
├── sop6-execution/
├── sop7-reports/
├── pulse-checks/
└── quarterly-reviews/
```

Log: `CREATED — full folder structure for clients/{{domain}}/`

### If the folder already exists — run folder audit:

Check for each expected subdirectory listed above. For any that are missing:
- Create the missing directory
- Log: `CREATED — missing subdirectory: [name]`

If all directories are present:
- Log: `CONFIRMED — folder structure complete, no changes needed`

### Status tracker (`clients/MASTER-CLIENT-STATUS.xlsx`)

- If it does not exist (usually your first client): copy `TEMPLATE-MASTER-CLIENT-STATUS.xlsx` from the
  playbook folder to `clients/MASTER-CLIENT-STATUS.xlsx`.
  Log: `CREATED — clients/MASTER-CLIENT-STATUS.xlsx from the template`
- If it exists: never overwrite or replace it.
  Log: `CONFIRMED — status tracker exists`

The row for `{{domain}}` is added at the end of Step 3.

**Proceed to Step 1B.**

---

## STEP 1B — Preserve Client Inputs & Seed Standing Rules

Client-supplied instructions and work orders must LIVE in the client folder — not only as
session attachments. As attachments they are lost between sessions and no content SOP can read
them. This step captures them permanently and distils the standing rules from them, so that
SOP-4/5/6 can read the client's committed instructions on every future run.

### 1. Create the input folders (if Step 1 did not already create them)

- `clients/{{domain}}/client-inputs/`
- `clients/{{domain}}/client-inputs/media/`

### 2. Save every client-provided document — verbatim

For EVERY document, content brief, work order, instruction doc, or reference material the
client handed to onboarding (attached to this session, or supplied alongside Form 1 / Form 2
as a file or link), save an UNCHANGED copy into `clients/{{domain}}/client-inputs/`:

- Keep the original filename where sensible; otherwise give it a clear descriptive name.
- Do NOT edit, summarise, reformat, translate, or "clean up" the content. This folder is the
  verbatim record of what the client actually asked for — it is the source of truth the content
  SOPs cite.
- Save any client-supplied images, logos, screenshots, PDFs, or other media files into
  `clients/{{domain}}/client-inputs/media/`.
- If NO client documents were supplied beyond the two forms, still create `client-inputs/` and
  write a one-line `client-inputs/README.md`: "No client-supplied documents at onboarding — {{today's date}}."

Log: `SAVED — [n] client input file(s) to client-inputs/ (+[m] media file(s))` (or the no-inputs note).

### 3. Create `CLIENT-RULES-AND-DECISIONS.md`

Read every file just saved in `client-inputs/`, plus the operator notes in Form 2, and distil
the standing hard rules, preferences, committed scope, and open decisions into
`clients/{{domain}}/CLIENT-RULES-AND-DECISIONS.md`. This is the single distilled rules file that
every content SOP (SOP-4/5/6) reads FIRST, before producing anything. Use this exact structure:

```markdown
# Client Rules & Decisions — {{client_name}} ({{domain}})
**Seeded at onboarding: {{today's date YYYY-MM-DD}} — from client-inputs/ + Form 2 operator notes.**
**BINDING. SOP-4/5/6 read this file before producing anything. Update it whenever the client commits a new instruction — append with a dated changelog line, never silently overwrite.**

## HARD RULES (binding — never violate)
[Non-negotiable client instructions from the inputs / operator notes — e.g. "never mention competitor X", "always link the booking page", "British spelling only", off-limits topics. One rule per line, in the client's own words where possible. If none stated: "None recorded at onboarding."]

## STANDING PREFERENCES (apply unless a later client instruction overrides)
[Softer standing preferences — tone, formatting, recurring asks, page-structure likes/dislikes. One per line. If none: "None recorded at onboarding."]

## COMMITTED SCOPE / WORK ORDERS
[What the client has committed to for the engagement or a specific cycle — deliverables promised, pages/keywords in scope, agreed volumes. Cite the source file in client-inputs/ for each. If none: "None recorded at onboarding."]

## PENDING DECISIONS (awaiting client / operator answer)
[Open questions or unresolved choices surfaced by the inputs or operator notes, each with who owns the answer. If none: "None open at onboarding."]

## CHANGELOG
- {{today's date}} — seeded at onboarding from client-inputs/ + Form 2 operator notes.
```

Every line must be traceable to a client input or an operator note — do NOT invent rules. Where a
rule quotes the client, keep their exact words. This file is about the CLIENT's instructions only —
do not record any of your own (the provider's) internal process here.

Log: `CREATED — CLIENT-RULES-AND-DECISIONS.md seeded for {{domain}}`

**Proceed to Step 2.**

---

## STEP 2 — Compile `client-onboarding.md`

Read all answers from Form 1 (client) and Form 2 (operator). Map every answer to the correct variable. Write the completed file to `clients/{{domain}}/client-onboarding.md`.

Use the exact template structure from `TEMPLATE-client-onboarding.md`. Do not rename sections or variables.

### Variable mapping reference

| Variable | Source | Form field |
|---|---|---|
| `{{client_name}}` | Form 1 | Q1 — full business name |
| `{{domain}}` | Form 2 | Section A — root domain |
| `{{contact_name}}` | Form 1 | Q1a / Form 2 Section A |
| `{{contact_email}}` | Form 2 | Section A |
| `{{contact_phone}}` | Form 2 | Section A (the client's direct line, from Form 1 Q1a); the public number customers call is Form 1 Q6a and feeds the canonical NAP |
| `{{address}}` | Form 1 | Q5 / Form 2 Section A |
| `{{city}}` | Form 1 | Q5 / Form 2 Section A |
| `{{in_business_since}}` | Form 1 | Q4 |
| `{{business_hours}}` | Form 1 | Q6 |
| `{{client_gender}}` | Form 2 | Section A — male / female; never infer from the name |
| `{{practitioner_name}}` | Form 2 | Section A |
| `{{practitioner_title}}` | Form 2 | Section A |
| `{{practitioner_experience}}` | Form 2 | Section A |
| `{{practitioner_credentials}}` | Form 2 | Section A — published/confirmed only |
| `{{practitioner_profiles}}` | Form 2 | Section A |
| `{{business_type}}` | Form 2 | Section B |
| `{{industry}}` | Form 2 | Section B |
| `{{target_country}}` | Form 2 | Section B |
| `{{location_code}}` | Form 2 | Section B |
| `{{language_code}}` | Form 2 | Section B — filled from the content pack's `labs_language_code` |
| `{{language_pack}}` | Form 2 | Section B — `en` or the business's `{{secondary_language}}`; HARD STOP if `language-packs/<code>/` is missing |
| `{{site_type}}` | Form 2 | Section B — default from `{{business_type}}` (local service → `local-service`, otherwise `none`); HARD STOP if set and `overlays/<site_type>/overlay.md` is missing |
| `{{language}}` | Form 2 | Section B |
| `{{report_language}}` | Form 2 | Section B |
| `{{local_seo}}` | Form 2 | Section B |
| `{{service_delivery}}` | Form 1 | Q9 / Form 2 Section B |
| `{{service_area}}` | Form 1 | Q10 / Form 2 Section B |
| `{{main_services}}` | Form 1 | Q7 |
| `{{usp}}` | Form 1 | Q8 |
| `{{target_audience}}` | Form 1 | Q12 |
| `{{known_competitors}}` | Form 1 | Q21 |
| `{{future_plans}}` | Form 1 | Q25 |
| `{{google_maps_url}}` | Form 1 | Q11 |
| `{{package}}` | Form 2 | Section C — must exactly match a package name in packages.md (HARD STOP if not) |
| `{{project_start_month}}` | Form 2 | Section C |
| `{{seo_plugin}}` | Form 2 | Section C |
| `{{cms}}` | Form 2 | Section G — `wordpress` / `other`. If blank: fetch `https://{{domain}}/wp-json/`; a WordPress REST response → propose `wordpress`, anything else → propose `other`; confirm with the operator before writing |
| `{{cms_name}}` | Form 2 | Section G — optional platform name, used only to word the SOP-6 change list |
| `{{ga4_property_id}}` | Form 2 | Section D |
| `{{gsc_site_url}}` | Form 2 | Section D |
| `{{gbp_location_id}}` | Form 2 | Section D |
| `{{brand_terms}}` | Form 2 | Section D — if blank, write `{{client_name}}` + the domain name without its extension |
| `{{paid_ads}}` | Form 2 | Section D (pre-filled from Form 1 Q24b) |
| `{{site_state}}` | Form 2 | Section E |
| `{{agency_id}}` | Form 2 | Section F |

### Sections 7 and 8 (Monthly and Per-Session Variables)

Leave all Section 7 variables **blank** — Claude fills these automatically at the start of each monthly run. Do not pre-fill.

Leave all Section 8 variables **blank** — these are filled at runtime during specific SOP steps.

### NAP grounding & reconciliation — identity integrity (mandatory)

Identity fields (especially accented or non-Latin text) are corruption-prone when transcribed from the form. Before this
file can be trusted, name / address / phone / email / hours must be reconciled against the
client's own live site. Do not skip this — a silently mis-transcribed value propagates into
every downstream deliverable.

1. RE-CHECK TRANSCRIPTION (form → md):
   Re-read {{client_name}}, {{contact_name}}, {{address}}, {{city}}, {{contact_phone}},
   {{contact_email}}, {{business_hours}} from the forms. Confirm each was written into
   client-onboarding.md character-for-character. If any differs, it is a transcription
   error: correct the md to match the form exactly and log
   `CORRECTED (transcription) — [field]: "[md value]" → "[form value]"`.

2. FETCH THE LIVE SITE:
   Fetch https://{{domain}} and the contact/about page (try the `{{lang.slugs_contact}}` and
   `{{lang.slugs_about}}` candidates). If {{google_maps_url}} is present (Form 1 Q11), fetch it too. Extract the
   business's published NAP: business/contact name, full street address, phone, email,
   and hours where shown.

3. RECONCILE each field (form/md value vs live value):
   - Address, business name, contact name, email: compare as exact strings (character-for-character,
     including accents; email case-insensitive).
   - Phone: compare by digits only — ignore formatting and country-code / leading-0 (trunk prefix) differences.
   - Hours: compare the substance.
   For each field:
   - MATCH → mark confirmed.
   - MISMATCH → STOP. Do not auto-overwrite. Flag the operator with BOTH values and ask
     which is correct (the live site is strong evidence, but the operator decides — the
     business may have moved, or the site may be stale). Record the resolution.
   - Live value ABSENT → keep the form value, mark "unverified against live".
   Any unresolved MISMATCH blocks Step 3, exactly like a missing required field.

4. WRITE THE CANONICAL NAP BLOCK:
   Once every NAP field is confirmed (or operator-resolved), write this block at the top of
   Section 1 of client-onboarding.md, verbatim values only. This is the single source every
   content SOP copies from — it is never re-typed downstream.

   ## CANONICAL NAP — COPY VERBATIM, NEVER RE-TYPE
   These values are reconciled against the live site and are authoritative. SOP-3/4/5/7 copy
   them character-for-character. Never infer, reformat, or "correct" them.
   | Field | Value |
   |---|---|
   | Business name | [confirmed name] |
   | Contact name | [confirmed contact name] |
   | Address | [confirmed full address] |
   | City | [confirmed city] |
   | Phone (local display) | [{{lang.phone_local_format}} — client-facing format] |
   | Phone (international) | [+{{lang.country_calling_code}}… — schema/technical only] |
   | Email | [confirmed email] |
   | Hours | [confirmed hours] |
   | Last reconciled | {{today's date}} vs https://{{domain}} |

   Log: `CONFIRMED — CANONICAL NAP reconciled against live site` (or list resolved mismatches).

### Missing or incomplete fields

After writing the file, scan every field. For any field that is still blank, marked `[PENDING]`, or unclear:

- Add it to a **MISSING FIELDS** list
- Flag it clearly in the output summary
- **Do not proceed to Step 3 until all required fields for SOP-1 are confirmed:**
  - `{{domain}}`, `{{location_code}}`, `{{language_code}}`, `{{target_country}}`, `{{local_seo}}`, `{{business_type}}`

Fields flagged `[PENDING]` in analytics sections (D) do not block onboarding — but note them as required before the first SOP-2 run.

Blank practitioner fields do not block onboarding — list them under OUTSTANDING ITEMS as 'required before SOP-5 S5D'.

---

## STEP 3 — Verify Agency File

Read `{{agency_id}}` from the `client-onboarding.md` just written.

Check whether `clients/agencies/agency-{{agency_id}}.md` exists.

### If the agency file does NOT exist:

**Stop.** Instruct the operator:

> The agency file `clients/agencies/agency-{{agency_id}}.md` does not exist yet.
> Please create it from `clients/agencies/agency-template.md` before continuing.
> The file must be complete — no unfilled `[CONFIRM]` fields — before this onboarding task can proceed.
> When the file is ready, re-run from Step 3.

Do not proceed to Step 4 until the operator confirms the agency file exists.

### If the agency file exists:

- Confirm it contains no unfilled `[CONFIRM]` fields in Sections A–D (identity, branding, report delivery, partnership details).
- If any `[CONFIRM]` fields remain in Sections A–D: flag each one by name. These will cause SOP-7 report generation to fail.
- Section E (notes) may contain anything — it is not injected into prompts.

Log: `CONFIRMED — agency file found: clients/agencies/agency-{{agency_id}}.md`

**Add the client to the status tracker.** If the **All Clients** sheet of
`clients/MASTER-CLIENT-STATUS.xlsx` has no row for `{{domain}}`, add one: Domain = `{{domain}}`,
Client Name = `{{client_name}}`, Agency = `{{agency_id}}`, Package = `{{package}}`, Current Status =
`Onboarded — awaiting first run`, Last Updated = today's date. Leave the other columns blank; the SOPs fill
them. Follow master-runner's backup and lock rules for the tracker, and never change another client's row.
Log: `CREATED — status tracker row for {{domain}}` (or `CONFIRMED — status tracker row exists`)

**Proceed to Step 4.**

---

## STEP 4 — Generate Brand Voice Card

Read the following inputs:
- `clients/{{domain}}/client-onboarding.md` (just written — Sections 1 and 2)
- Form 1 client answers: Q15 (tone in 3 words), Q16 (admired websites), Q17 (what to avoid), Q18 (words used), Q19 (words avoided), Q20 (sample copy paragraph)
- Form 1 Q12–14 (audience description, problem language, outcomes)

Generate the Brand Voice Card using the structure below. Write it entirely from these inputs — the operator does not fill this in, and the client does not review it separately. This is Claude's synthesis.

**LANGUAGE RULE:** Write the entire Brand Voice Card in `{{language}}`. If `{{language}}` is not English, every section is in that language (per `language-packs/{{language_pack}}/writing-standards.md`) — including the Voice Reference Sentences, Natural Vocabulary, and What We Never Sound Like. Keep domain names, URLs, and tool names in their original form.

---

### Brand Voice Card structure to generate:

```
# Brand Voice Card — {{client_name}}

**Domain:** {{domain}}
**Language:** {{language}}
**Created:** {{today's date YYYY-MM-DD}}
**Status:** APPROVED — generated at onboarding from client intake

---

## Voice in Three Words
[Three specific adjectives from Q15. Not generic. If the client's three words are weak or interchangeable with any brand
(e.g. "professional, warm, friendly"), generate better alternatives from Q20 sample copy and note: (Refined from client input).]

---

## Tone Descriptors
[4–6 adjectives. For each one, write one sentence explaining what it means for THIS brand specifically.
Do not use the adjectives from "Voice in Three Words" — expand from them.]

---

## Natural Vocabulary — Words We Use
[25–35 words and short phrases. Source primarily from Q20 (sample copy), Q18 (words the client uses),
and any vocabulary patterns apparent in Q8 (USP), Q13 (how clients describe their problem), Q14 (outcomes).
These are words this brand already uses or would naturally use.]

---

## Vocabulary to Avoid
**Standard AI-writing blocklist (applies to all clients — never use these):**
delve, intricate, tapestry, pivotal, underscore, landscape (figurative), foster, testament, enhance,
crucial, innovative, transformative, groundbreaking, seamlessly, leverage (verb), navigate (figurative),
realm, elevate, empower, robust, holistic, cutting-edge, game-changing, paradigm

**Brand-specific — this client:**
[Words or phrases from Q19 (what to avoid) plus any terms detected in Q17 (what they never want to sound like)
that translate to specific vocabulary avoidances. Be concrete — not "don't be salesy" but "avoid: 'book now',
'limited time offer', 'results guaranteed'".]

---

## How Our Clients Describe Their Problem
[Direct language from Q13. Use the client's words — or their clients' words as the client described them.
These phrases are used by SOP-5 to open content where the reader already is, emotionally.]

---

## Voice Reference Sentences
[5–8 sentences that represent this brand's voice at its BEST — the aspirational target version, not a transcription of current site copy. Derive from Q20 (sample copy) and detected tone patterns. Label (Sourced) only if the sentence is taken from existing copy AND that copy is strong. Label (Suggested) for original sentences written to the target standard. CRITICAL: If the client's existing copy is weak or generic, the Voice Reference Sentences must be noticeably better — write (Suggested) sentences that demonstrate what this brand should sound like. At least 3 of the 5–8 sentences should be (Suggested) for any client whose Q20 sample is average or below. For clients whose {{language}} is not English: all sentences in {{language}}.]

---

## What We Never Sound Like
[One short paragraph written in the WRONG voice for this brand — what a generic competitor in this space would write.
Follow it with two bullet points explaining specifically what is wrong about it for this brand.]

---

## Audience Address
[How this brand speaks to its audience — derived from Q12 (ideal client), Q14 (outcomes), Q20 (sample copy).
Choose 1–3 descriptors from: direct / nurturing / authoritative / conversational / peer-to-peer / protective / empowering.
Write one sentence explaining the address style in practice.]

---

## Content Themes
[4–6 topics this brand naturally gravitates toward, derived from Q7 (services), Q8 (USP), Q13 (problem language),
Q25 (future plans). These are the thematic wells SOP-5 draws from — not keywords, but subject territories.]

---

## What to Avoid
[Any off-brand flags from Q17 (what they never want to sound like), Q19 (words to avoid), Q23 (standing out
from competitors), and Q26 (anything else). Phrased as actionable rules, not descriptions.]

---

## Sample Copy Reference
[Paste the client's own paragraph from Q20 verbatim — exactly as they wrote it. No editing.
Label it: "Style anchor — client's own words — do not edit."]

---

## Content-Type Notes
[Assess whether the voice requires any adjustment per content type, based on Form 1 answers and Q20 sample copy.
Consider each content type this client will receive under their package:
- Service pages: typically more structured and direct — note any adjustment
- Blog posts: often a more personal or exploratory register — note if this brand should shift
- Local landing pages: often more location-direct and action-oriented — note if relevant
- Meta descriptions: compressed and action-oriented by nature — note any brand-specific CTA style
- GBP description: often more formal and location-focused — note if this brand departs from that

If no content-type-specific adjustments are warranted — the general voice applies throughout — write:
"No content-type-specific notes — apply general voice throughout."

Do not invent adjustments that are not supported by the inputs. Only note genuine shifts.]

---

## Cultural Context Note
[Non-English and culturally specific clients only. Write this section in English regardless of {{language}} — it is an operator reference, not client-facing content.

Assess and describe:
(a) Formality register: the appropriate level of formality for this audience in this language and cultural context.
(b) Communication norms: how this service type is typically discussed in this culture — including professional distance, directness, and what is or is not openly discussed.
(c) Phrasing and topics to avoid: specific phrasings or framings that would read as inappropriate or tone-deaf to this specific audience.
(d) SOP-5 implication: one sentence summarising how this cultural context should affect content production.

Source: {{language}}, {{target_country}}, Q12 (audience), Q17 (what to avoid), any relevant cultural signals in Q20.

If {{language}} is English and {{target_country}} is a standard English-speaking market with no specific cultural considerations: write "Not applicable — English content, no specific cultural context required."]

---

*brand-voice-card.md — {{client_name}} — {{domain}} — generated: {{today's date YYYY-MM-DD}}*
*This file is locked after creation. Do not overwrite unless the operator explicitly instructs a brand voice update.*
```

---

**Operator approval:** show the card to the operator and ask them to approve it or say what to change. Point out
every (Suggested) sentence and every avoid-word that did not come from Form 1, so the operator can keep or strike
each one. The client does not review it separately. Apply any requested changes, then save.

Save the completed file to: `clients/{{domain}}/brand-voice-card.md`

> **LOCK RULE:** This file is written once at onboarding and not re-generated in future runs. If the operator requests a brand voice update in a future session, they must explicitly instruct: "Update the brand voice card for {{domain}}." Do not overwrite on any scheduled monthly or quarterly run.

Log: `CREATED — brand-voice-card.md saved to clients/{{domain}}/`

**Proceed to Step 4B.**

---

## STEP 4B — Design Profile (WordPress with automated execution; required before the first SOP-6 page build)

*(Skip when `{{cms}}` ≠ `wordpress`: manual mode needs no design profile.)*

Every WordPress client needs `clients/{{domain}}/site-formatting-{{domain}}.md` documenting the site's REAL design
system (sop6-task.md RULE 3.8). Without it, SOP-6 page builds (E1 and E3) wait.

1. Ask the operator to name **at least 2 live pages that look right** (designed pages of the main page type, for
   example two service pages). Never use pages the playbook built.
2. Create the file from `TEMPLATE-site-formatting.md`. Read those pages (Respira `respira_extract_builder_content`
   and the builder's design-system read, plus the rendered page; reads only) and fill every required item of
   Section 14: banner settings, section and card patterns, background rhythm, typography, image usage, the standard
   contact block, an **approved template page ID** and the **page skeleton** (section order).
3. Show the operator the filled profile next to the reference pages. Only on their confirmation set
   `operator_verified: true` with the reference page IDs and the date.
4. If Respira is not connected yet, or the operator has not named the pages, list the profile in OUTSTANDING ITEMS
   with Blocks = `SOP-6 E1/E3 (page builds)`. It does not block SOP-1.

**Proceed to Step 4C.**

---

## STEP 4C — Tracked AI Questions (only when `{{pkg.ai_tracked_questions}}` = yes)

*(Package without tracked AI questions: skip this step and create nothing.)*

1. Copy `TEMPLATE-ai-tracked-prompts.md` to `clients/{{domain}}/ai-tracked-prompts.md` when that file is missing.
   Never overwrite an existing one.
2. Propose up to 5 questions a real customer might ask an AI assistant where this client should be named, from
   Form 1 (services, city). Fill in the settings: the market's country code, and `client_match_terms` from
   `{{brand_terms}}` and `{{domain}}`.
3. Show the operator the questions and ask for approve / edit. Save only what they approve.
4. If the operator skips this, list it in OUTSTANDING ITEMS with Blocks = `SOP-7 AT (tracked AI questions)`.
   It does not block SOP-1.

**Proceed to Step 5.**

---

## STEP 5 — Schedules

Schedules are set once for the whole playbook, not per client (`START-HERE.md` Stage 7: **SEO monthly run**,
**SEO weekly pulse**, **SEO weekly intel scan**). They pick up every active client folder in `clients/`
automatically, so this client needs no schedule of its own.

Check `setup-status.md`: if Stage 7 is not `DONE`, give the operator the Stage 7 instructions now. Remind them
that scheduled tasks run in the cloud and reach the playbook folder through the Claude desktop app, so the
computer must be on, online and running the app at the scheduled time.

> Quarterly re-strategy is not scheduled separately — master-runner detects quarter-boundary months and runs it inline.

---

## STEP 6 — Onboarding Completion Summary

Print a structured summary of everything completed in this run. Use this exact format:

---

### ✅ Onboarding Complete — {{client_name}} ({{domain}})

**Date:** {{today's date}}

**Created:**
- [ ] `clients/{{domain}}/` — folder structure complete
- [ ] `clients/{{domain}}/client-inputs/` (+ `media/`) — every client-provided document/work-order saved verbatim; media saved
- [ ] `clients/{{domain}}/CLIENT-RULES-AND-DECISIONS.md` — hard rules, standing preferences, committed scope, and pending decisions seeded from the inputs + operator notes
- [ ] `clients/{{domain}}/client-onboarding.md` — all variables populated + CANONICAL NAP block reconciled against live site
- [ ] `clients/{{domain}}/brand-voice-card.md` — generated and saved
- [ ] Agency file confirmed: `clients/agencies/agency-{{agency_id}}.md`
- [ ] WordPress with automated execution: `clients/{{domain}}/site-formatting-{{domain}}.md` — built from at least 2 operator-approved pages and operator-verified (STEP 4B), or listed in OUTSTANDING ITEMS
- [ ] Package with tracked AI questions: `clients/{{domain}}/ai-tracked-prompts.md` — questions approved by the operator (STEP 4C), or listed in OUTSTANDING ITEMS
- [ ] Status tracker row for `{{domain}}` in `clients/MASTER-CLIENT-STATUS.xlsx` (tracker copied from the template if it was missing)

**Package:** {{package}}
**Site State:** {{site_state}}
**Content Language:** {{language}}
**Project Start:** {{project_start_month}}

---

**OUTSTANDING ITEMS — resolve before first SOP run:**

| Item | Priority | Blocks |
|---|---|---|
| *(list any [PENDING] or missing fields here)* | | |

If no outstanding items: write `None — all fields complete. Ready for the first run: Run master-runner.md for {{domain}}`

---

**OPERATOR ACTION REQUIRED:**

- [ ] Playbook schedules set up (`START-HERE.md` Stage 7 — once for all clients; see Step 5 above)
- [ ] (No upload needed) `brand-voice-card.md` is saved in the client folder at `clients/{{domain}}/brand-voice-card.md` — Claude reads it directly from there in every SOP-5 session. There are no "project files" in local runs.
- [ ] Resolve any outstanding items listed above, then start the first run: `Run master-runner.md for {{domain}}` (it collects the SOP-1 and SOP-2 baseline itself; no SOP is run by hand)

---

*onboarding-task.md — Ranktiva SEO Playbook — Base v1.0*

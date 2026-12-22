# sop5-task.md
### Ranktiva SEO Playbook — Claude Task File
### SOP-5: Content Asset Creation
### Version: Base v1.0

> **HARD RULE — CLIENT FEEDBACK → BRAND VOICE CARD (every client, every month):**
> Whenever the client returns content with revisions or voice feedback, the brand
> voice card (clients/{{domain}}/brand-voice-card.md) MUST be updated to capture the
> underlying preference BEFORE any content revision is applied. For each change,
> extract the rule behind it (vocabulary, framing, tone, person, positioning), write
> it into the card, and append a dated line to learnings-log.md. No 'Needs Revision'
> piece is edited until the card reflects the learning. This is how the system learns
> each client's voice month over month.
> Exception: for a piece marked "Approved with changes", only an edit that states a general rule goes into the card;
> one-off edits go only into the approval record (STEP 7).
>
> Two phases: Foundation (S0 — one-time per client) and Content Production (S1–S6 — monthly).
> No DataForSEO data collection and no Google-data connection calls: content is produced by Claude reading strategy files.
> DataForSEO page reads (on_page_content_parsing / on_page_instant_pages) are allowed for source grounding only (STEP 4).
> The Brand Voice Card (brand-voice-card.md) lives in the client folder (`clients/{{domain}}/`) — always available.
> Contains two gates: Gate S0 (FALLBACK ONLY — runs only if onboarding did not create brand-voice-card.md) and Gate 2 (monthly — client content approval).
> No content executes in WordPress until Gate 2 is passed and files are in sop5-content/approved/.

---

**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.

## CONNECTION

MCP connections active for this task:
- **Files:** read and write the local playbook folder (kept in sync by Google Drive for desktop). Never edit files through a Google Drive connector.

Web fetch of live client pages is permitted for source grounding only (see SOURCE GROUNDING
and FETCH-TO-FILL in the writing rules). DataForSEO only for these page reads (never for data collection). No Google-data connection calls for content.

---

## INPUTS REQUIRED BEFORE STARTING

- [ ] `clients/{{domain}}/CLIENT-RULES-AND-DECISIONS.md` — read in full; hard rules and committed instructions held as binding (read FIRST — see STEP 0)
- [ ] `clients/{{domain}}/client-inputs/` — every file read; committed scope for this cycle noted
- [ ] `clients/{{domain}}/client-onboarding.md` — fully populated (must contain the CANONICAL NAP block — created and verified by onboarding-task.md)
- [ ] `clients/{{domain}}/sop4-strategy/` — all P1–P11 strategy files present
- [ ] `clients/{{domain}}/sop3-onpage/s2-homepage-audit.md` — present
- [ ] `clients/{{domain}}/sop3-onpage/s1-site-files-audit.md` — present
- [ ] `clients/{{domain}}/sop1-dfso/local-seo.md` — present (local clients only)

**Brand Voice Card check — run this first:**
Does `clients/{{domain}}/brand-voice-card.md` exist?
- If YES: skip Steps 1 and 2 (S0A and S0B). Proceed directly to Step 3 (S0C).
- If NO (onboarding gap — flag operator): start at Step 1 as fallback.

**Standards file check:**
`language-packs/en/` and `language-packs/{{language_pack}}/` (locale.md, labels.md, writing-standards.md)
must be present in the playbook folder. Missing pack → HARD STOP (master-runner → LANGUAGE PACKS & OVERLAYS).

---

## STEP 0 — Load Client Variables

**⛔ FIRST — read the client's standing rules and inputs (mandatory, before producing anything).**
Before writing any content, read `clients/{{domain}}/CLIENT-RULES-AND-DECISIONS.md` in full and EVERY
file in `clients/{{domain}}/client-inputs/` (both created and maintained by onboarding-task.md). Treat
the hard rules and committed instructions as BINDING — every content asset produced this run must
reflect the client's committed instructions. Where a client rule conflicts with a default in this task
file, the client rule wins, UNLESS it conflicts with a hard gate, a factual/verification requirement, or
the CANONICAL NAP — then STOP and flag the operator rather than guess. If `CLIENT-RULES-AND-DECISIONS.md`
is missing, note it in the operator notification and continue from client-onboarding.md, but flag that
onboarding did not seed the rules file.

Read `clients/{{domain}}/client-onboarding.md` in full. Extract and hold in memory:
Rows marked DERIVED are read from the SOP-4 strategy files named in the row, not from client-onboarding.md.

| Variable | Used in |
|---|---|
| `{{domain}}` | All prompts |
| `{{client_name}}` | S0A, compilation |
| `{{business_type}}` | All prompts |
| `{{package}}` → `{{pkg.*}}` | S0C, S1A, S2A, S3A, S4A, S5A, S6A — values from packages.md (HARD STOP if the package is not found) |
| `{{provider_name}}` | From `business-profile.md` — your own business name; used only to keep it OUT of client-facing output |
| `{{language}}` | All content prompts |
| `{{client_gender}}` | All content prompts — grammatical gender of {{client_name}} in {{language}} |
| `{{local_seo}}` | S3A and S5B skip logic |
| `{{city}}` | S3A, S5B |
| `{{primary_keyword}}` | S4A — DERIVED, not from client-onboarding: the homepage's primary keyword from the latest approved `clients/{{domain}}/sop4-strategy/p3-keyword-strategy.md` (section 5, Keyword-to-page assignment, homepage row); fallback: the homepage row of `p5-onpage-plan.md` (Key pages optimisation table). If neither has it → PENDING, flag operator; never invent. |
| `{{gbp_primary_keyword}}` | S5B — DERIVED: the keyword mapped to GBP in p3-keyword-strategy.md section 4 (Local keyword map); if none is mapped to GBP, use {{primary_keyword}}. If neither exists → PENDING, flag operator. |
| `{{practitioner_name}}` | S5D |
| `{{practitioner_title}}` | S5D |
| `{{practitioner_experience}}` | S5D |
| `{{practitioner_credentials}}` | S5D |
| `{{practitioner_profiles}}` | S5D |
| `{{agency_id}}` | Master Excel |
| `{{month_number}}` | Auto-calculated |

**Auto-calculate:**
- `{{snapshot_date}}` = today's date (YYYY-MM-DD)
- `{{month_number}}` = months elapsed since `{{project_start_month}}` + 1
- `{{month_year}}` = current month-year slug (e.g. `june-2026`; lowercase English month-year, same as master-runner)

**Conditional logic — hold for session:**
- `{{local_seo}}` = no → skip S3A and S5B entirely
- `{{pkg.local_landing_pages}}` = no → S3A not in scope (local landing pages are not in this package)
- S5D (author schema) is in scope whenever it has NOT yet been produced — check for an existing `clients/{{domain}}/sop5-content/s5-assets/s5d-author-schema-*.md` (and the execution-tracker). If none exists, S5D is in scope THIS month regardless of {{month_number}} — a delayed first run at Month 2+ must still produce it. The trigger is "not yet produced," not "Month 1". A s5d-pending-* file does not count as produced.
- If S5D already exists, run it again only when credentials change or the content plan specifies it.
- S4A (homepage copy refresh) is OFF BY DEFAULT in EVERY month, including Month 1. It is not a routine or calendar-based item. It runs ONLY when the S0C Section 4 homepage gate flags trigger T1, T2, or T3, and only after the operator approves the content plan.

**Set output path:** `clients/{{domain}}/sop5-content/`

Log: `SOP-5 started — {{domain}} — {{snapshot_date}} — Month {{month_number}} — Package: {{package}} — Language: {{language}}`


**OVERLAY HOOK `H5-content` (site type — content types):** if `{{site_type}}` ≠ `none`, read section `H5-content` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.

**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.

---

## STEP 1 — S0A: Brand Voice Auto-Scan
*(Skip if `clients/{{domain}}/brand-voice-card.md` already exists)*

**Purpose:** Claude fetches the client's live website and produces a Brand Voice Draft Word document. Sent to the client for review before any content is written.

**No files to attach — Claude fetches pages directly.**

```
You are conducting a brand voice analysis for a content project.
Client domain: {{domain}}
Business name: {{client_name}}
Business type: {{business_type}}
Content language: {{language}}
Date: {{snapshot_date}}

STEP 1 — SCAN THESE PAGES
Fetch and read the following pages. If a URL returns 404, try common variations.
1. Homepage: https://{{domain}}
2. About page: https://{{domain}}/about (try: /about-us /me and the `{{lang.slugs_about}}` candidates)
3. Services page: https://{{domain}}/services (try: /what-i-do /treatment and the `{{lang.slugs_services}}` candidates)
4. Contact page: https://{{domain}}/contact
5. Blog/articles: follow any blog link from the homepage
6. Testimonials: follow any reviews/testimonials link if present

STEP 2 — ANALYSE
From everything you have read:

A. VOCABULARY PATTERNS
Words and phrases this brand uses repeatedly.
How they refer to their clients. How they describe their service.

B. TONE DESCRIPTORS
Adjectives that best describe how this brand sounds.
What it AVOIDS that competitors usually do.

C. CLIENT LANGUAGE
From testimonials or client quotes: how do clients describe their problem?
What outcomes do they mention? If no testimonials found: note this explicitly.

D. CURRENT CONTENT GAPS
Pages that seem thin, outdated, or generic.
Topics the business likely covers but are missing.

STEP 3 — PRODUCE THE BRAND VOICE DRAFT DOCUMENT

Write the Brand Voice Draft using this exact structure:

## Voice in Three Words
## Tone Descriptors
## Natural Vocabulary — Words We Use
## Vocabulary to Avoid
(include the standard AI-writing banned words list)
## How Our Clients Describe Their Problem
## Voice Reference Sentences
CRITICAL: Write Voice Reference Sentences as the TARGET ideal voice —
aspirational, better than the current site copy. Not transcriptions.
## What We Never Sound Like
## Gap-Fill Questions for Client (Q1–Q4 minimum)

LANGUAGE RULE: Write the ENTIRE document in {{language}}. Do not mix languages.

CULTURAL CONTEXT NOTE — non-English clients:
If {{language}} is not English, add:
## Cultural Context Note (write this section in English)
covering: (a) appropriate formality register for this audience,
(b) communication norms for this service type in this culture,
(c) any phrasing or topics to avoid for cultural reasons.
This section stays in English even if all other content is in {{language}}.

Build a formatted Word document using Node.js and the docx library.
Save as: Brand_Voice_Draft_{{domain}}.docx
```

**Save as:** `clients/{{domain}}/sop5-content/s0-foundation/Brand_Voice_Draft_{{domain}}.docx`

---

## ⏸ GATE S0 — BRAND VOICE APPROVAL (fallback — only when brand-voice-card.md was missing)

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Update MASTER-CLIENT-STATUS.xlsx:
- Current Status: `Gate S0 — awaiting client brand voice approval`

Notify operator:

---
**⏸ GATE S0 — Brand Voice — {{client_name}} ({{domain}})**

Brand Voice Draft ready.

**Action required:**
1. Share `Brand_Voice_Draft_{{domain}}.docx` with the client
2. Ask the client to: edit voice descriptors, answer all Gap-Fill Questions, and return
3. When returned, trigger Step 2 (S0B) with the returned document

**Do not run S0B on an unanswered draft.**

---

## STEP 2 — S0B: Brand Voice Card Conversion
*(Skip if `clients/{{domain}}/brand-voice-card.md` already exists)*
*(Run when the client has returned the approved Brand Voice Draft)*

**Read before running:**
- `clients/{{domain}}/sop5-content/s0-foundation/Brand_Voice_Draft_{{domain}}.docx` (returned, with client edits and gap-fill answers)

```
The attached document is the approved Brand Voice Card for {{client_name}}.
All edits and gap-fill answers are included.

Convert this document to a structured markdown file.

CRITICAL: Use this exact heading structure.
These section names are referenced by automated content prompts.

# Brand Voice Card — {{client_name}}
**Domain:** {{domain}}
**Last updated:** {{snapshot_date}}
**Status:** APPROVED

## Voice in Three Words
## Tone Descriptors
## Natural Vocabulary
## Vocabulary to Avoid
## Client Problem Language
## Voice Reference Sentences
## What We Never Sound Like
## Content-Type Notes
## Cultural Context Note
(non-English clients only — always write in English)

Return ONLY the markdown. No preamble. No code fences. Just the document.
```

**Save as:** `clients/{{domain}}/brand-voice-card.md`

**Saved locally — no upload step.**
Claude reads `brand-voice-card.md` directly from the client folder (`clients/{{domain}}/`) on every SOP-5 run. No project-files upload is involved. Proceed to Step 3.

---

## STEP 3 — S0C: Monthly Content Plan

**Run at the start of every month — Month 1 and all subsequent months.**

**Read before running:**
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/sop4-strategy/p3-keyword-strategy.md`
- `clients/{{domain}}/sop4-strategy/p6-content-strategy.md`
- `clients/{{domain}}/strategy.md` (Month 2+ — for seasonal and ongoing direction)
- `clients/{{domain}}/execution-tracker.md` (Month 2+ — to avoid repeating completed work)
- `clients/{{domain}}/learnings-log.md` (Month 2+ — to apply accumulated learning)

```
You are building the monthly content plan for an SEO client.
Client: {{client_name}}
Domain: {{domain}}
Package: {{package}}
Content month: {{month_year}}
Language: {{language}}

Monthly word budgets:
{{package}}: {{pkg.monthly_word_budget}} words ({{pkg.pieces_per_month}} pieces)
Note: meta descriptions, GBP description, llms.txt, author schema, and
case studies do not count toward the word budget.

INSTRUCTIONS
Read all attached files. The Brand Voice Card is in the client folder (`clients/{{domain}}/brand-voice-card.md`).
If strategy.md and execution-tracker.md are attached (Month 2+):
check what has already been published and what the strategy calls for this month.
If learnings-log.md is attached: apply any adjustment recommendations from the last entry.

HOMEPAGE RULE — applies to the whole plan (Section 1 and Section 4):
The Section 4 homepage gate (S4A: DEFAULT = NO; triggers T1 / T2 / T3) is the SINGLE authority on whether a homepage refresh may be proposed this month. Any homepage-refresh signal you read from strategy.md, p6-content-strategy.md, or the on-page audit is a candidate only — it does NOT by itself justify proposing a homepage refresh, and it must not be placed in the Section 1 content table unless the Section 4 gate returns YES with a named trigger.
Homepage optimisation in strategy.md is a one-time Month-1 / Sprint-1 foundation task. Before proposing any homepage work, check execution-tracker.md: if the homepage foundation optimisation is already recorded as completed, treat it as DONE and do not re-propose it — even if strategy.md still lists it as a milestone — unless trigger T2 (business change) or T3 (sustained, operator-confirmed decay) applies. A milestone still appearing in strategy.md is NOT evidence that it is outstanding; execution-tracker.md is the source of truth for what is done.

SECTION 1 — CONTENT PLAN TABLE
| # | Content Type | Working Title | Target Keyword | Search Intent | Est. Words | SOP-5 Prompt | Priority |
|---|---|---|---|---|---|---|---|

Cluster grouping: order the plan so pieces in the same topical cluster (per the P3/P6 cluster architecture and the topical-authority map in strategy.md) sit together, building a pillar page and its supporting pages over time rather than scattered one-offs. Note each piece's cluster in the Working Title or a parenthetical.

SECTION 2 — WORD COUNT SUMMARY
Total planned words vs monthly budget.
If over budget: flag which piece to defer and why.

SECTION 3 — CONTENT BRIEFS
For each piece, define the full brief parameter set (this feeds the per-piece brief block
at production): Goal, Type, Primary keyword, Secondary keywords (2–3), LSI terms, target
word count, short URL (per site structure), category/parent page; a 2–3 sentence angle and
target reader grounded in the audience persona from client-onboarding.md (not logistics);
the planned H-outline with one line per heading; the FAQ questions this piece should answer
(the audience's real questions); and one brand-specific, grounded hook.
Also note, per piece: the answer-first angle (the direct answer the piece leads with), the query fan-out (the sub-questions it must cover), and any real citable anchor available (a concrete fact, a real number with its basis, or a quotable point) — never a fabricated statistic; if none is real, mark it and write the point plainly.
If any field is generic, or any fact is not grounded in the attached files or the live site,
flag it in Section 5 — do not invent it.
Internal links: for each planned link, give the exact sentence it sits in (with the anchor text) and the target URL, so
the link is part of the copy the client approves. A link whose sentence isn't in the approved text can't be placed.
Image: whether the piece needs one, what it shows, where it comes from (the client's own photo, a licensed stock image,
or none) and its alt text.

SECTION 4 — ASSETS (outside word budget — always included)
- Meta descriptions: which pages need updating (max {{pkg.meta_descriptions_per_month}} per month)
  (Routine homepage title / meta-description tweaks belong HERE in the meta batch — never in a homepage refresh.)
- Homepage refresh (S4A): update needed? DEFAULT = NO.
  Answer YES only if one of these triggers applies:
    T1 — New, thin, or poorly built homepage that lacks enough content to rank (typically Month 1; Month 2 only if Month 1 was a heavy kickoff).
    T2 — A genuine business change: rebrand, new core service, or new location / market.
    T3 — A sustained, operator-confirmed traffic decay on the homepage — a drop persisting across 2+ months in execution-tracker.md, NOT a single-month fluctuation.
  If YES: name the trigger (T1 / T2 / T3) and give a specific, evidence-based one-to-two-sentence reason the homepage needs work THIS month, so the operator can make an informed decision. Generic reasons are not acceptable.
  If NO trigger applies: answer NO and do not propose a homepage refresh.
  Never propose S4A on the strength of the routine monthly on-page audit alone — that audit always surfaces minor flags, and minor flags are not a trigger.
  Month-2 rule (operator-decided): if the homepage was identified as deficient (T1) but not refreshed in Month 1, do NOT auto-run it in Month 2. Surface it to the operator as a recommendation with reasoning and let the operator decide.
- Author schema (S5D): update needed? yes/no
- GBP description (S5B): update needed? yes/no
- llms.txt (S5C): update needed? yes/no
- Google Preferred Sources opt-in (S5E): produce once per client, refresh only on change; in scope whenever not yet produced. yes/no
- Case studies (S6A): any ready this month? yes/no — source material available?

SECTION 5 — MISSING INPUTS
Client-specific information not in attached files that is needed to write the content.
List as operator questions before production begins.

Save as: content-plan-{{month_year}}.md
```

**Save as:** `clients/{{domain}}/content-plan-{{month_year}}.md`

**Then immediately convert to Word for sharing with the client or partner agency:**
Build a formatted Word document from the content plan using Node.js and the docx library.
Structure: cover page (client name, domain, content month, "Content Plan — Review"), then all five sections from the .md file in order. Keep all tables, briefs, and word count summaries intact.
CLIENT VIEW — the .docx is client-facing (shared with editor rights). Leave out the "SOP-5 Prompt" column; write the
homepage decision as a plain reason (never "T1", "T2" or "T3"); turn internal notes (FETCH-TO-FILL, "[OPERATOR: …]",
step or SOP codes, file names) into plain questions for the client, or drop them; never name a tool or vendor, or
{{provider_name}} when it differs from the agency. The .md source keeps everything.
WHITE-LABEL SCAN before saving the .docx (fix and re-scan until clean): none of S[0-9][A-E] · SOP- · P-[0-9] · T1/T2/T3
used as trigger codes · FETCH-TO-FILL · [OPERATOR · DataForSEO · Windsor · Respira · {{ · internal file names.
Save as: `clients/{{domain}}/content-plan-{{month_year}}.docx`

---

## ⏸ CONTENT PLAN REVIEW GATE

Before any content is written: the client or partner agency (in-house: the operator) must review and return the content plan.

Notify operator:

---
**📋 Content Plan Ready — {{client_name}} — {{month_year}}**

Two files saved:
- `clients/{{domain}}/content-plan-{{month_year}}.md` — source
- `clients/{{domain}}/content-plan-{{month_year}}.docx` — share this with your client or partner agency

**Check before sharing:**
- Word count totals are within package budget
- Content briefs in Section 3 are specific — no generic angles
- Section 5 missing inputs are resolved before production starts
- Content pieces match this month's strategic priorities from strategy.md

**Action required:**
1. Share `content-plan-{{month_year}}.docx` with your client or partner agency for review (in-house: review it yourself)
2. Ask them to annotate any changes — piece titles, keywords, briefs, word counts, additions or removals — directly in the document and return it
3. Save the returned Word file, unchanged, in the client folder as `clients/{{domain}}/content-plan-{{month_year}}-approved.docx`. Don't convert it: Claude turns it into `content-plan-{{month_year}}-approved.md` when you resume (STEP 4.0). If you edited the .md plan directly instead, save it as `clients/{{domain}}/content-plan-{{month_year}}-approved.md`.
4. Trigger continuation: `"Content plan approved for {{domain}}"`

**Do not trigger continuation until the annotated file is saved at the path above.**

---

## STEP 4 — Content Production Loop

**4.0 — Convert the returned content plan (Claude does this; the operator never converts it by hand).**
If `clients/{{domain}}/content-plan-{{month_year}}-approved.md` already exists, use it. Otherwise, if
`clients/{{domain}}/content-plan-{{month_year}}-approved.docx` exists: read it with the docx skill
(`anthropic-skills:docx`), including tracked changes and comments, and write
`clients/{{domain}}/content-plan-{{month_year}}-approved.md` with the same five sections. Keep every edit the
reviewer made; write each comment inline as `[REVIEWER COMMENT: …]` next to the text it refers to. Do not
resolve, drop or reword anything. Never change the returned .docx. If part of it cannot be read, stop and tell the
operator which part. Then run the check below on the new .md file.

⛔ MANDATORY GATE CHECK — before writing a single word:
1. Read `clients/{{domain}}/content-plan-{{month_year}}-approved.md` from the local client folder.
2. If the file does not exist → STOP. Output: "Approved content plan not found. Save the returned Word file as content-plan-{{month_year}}-approved.docx in the client folder (or an edited plan as content-plan-{{month_year}}-approved.md) and re-trigger." Do not proceed.
3. Compare the approved file against the original `content-plan-{{month_year}}.md`. Identify every annotation, change, addition, or removal the reviewer made.
4. List all changes found in your response before producing any content. If no changes are found, state that explicitly — do not assume silence means no changes.
5. Apply every reviewer change to the working content plan before starting production. Piece titles, briefs, keywords, word counts — anything annotated overrides the original.

**Only after completing steps 1–5: run one prompt per piece in the approved plan order.**

For each piece listed in `content-plan-{{month_year}}-approved.md`, execute the matching prompt below.
After each piece, run the mandatory review prompt before moving to the next.

---

### 4.1 — S1A: Primary Service Page
*(Run when content plan lists a service page — up to {{pkg.service_pages_per_month}}/month)*

**Read before running:**
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/content-plan-{{month_year}}.md` (relevant brief from Section 3)

Variables from content plan:
`{{page_url}}` — URL slug | `{{target_keyword}}` — primary keyword
`{{secondary_keywords}}` — from plan | `{{search_intent}}` — from plan
`{{word_count}}` — from plan | `{{content_brief}}` — Section 3 entry for this piece

```
━━━ ANTI-AI WRITING RULES — READ BEFORE WRITING A SINGLE WORD ━━━
BANNED WORDS — never use these:
delve, intricate, tapestry, pivotal, underscore, landscape (figurative),
foster, testament, enhance, crucial, innovative, transformative, groundbreaking,
seamlessly, leverage (verb), navigate (figurative), realm, elevate, empower,
robust, holistic, cutting-edge, game-changing, paradigm,
comprehensive (as filler), tailored (as filler), unique (as filler)

BANNED STRUCTURAL PATTERNS:
• Em dash (—) AND en dash (–), while {{dash_ban}} = on (the default): never use anywhere in
  client-facing output (`language-packs/en/writing-standards.md` §4). Use a comma, colon, or parentheses;
  write numeric ranges as {{lang.range_style}}, never – or —.
• Rule of threes: "innovative, transformative, and groundbreaking"
• Negative parallelisms: "It's not X, it's Y" / "Not just X, but Y"
• Opening with "In today's world…" / "In an increasingly…"
• Closing with "In conclusion," / "Ultimately,"
• Every paragraph the same length — vary rhythm deliberately
• No two consecutive H2 sections may open with the same word or syntactic pattern
• No sentence opener repeated more than twice in one piece
• CTA phrasing: if a CTA phrase appears once, do not repeat it verbatim

REQUIRED IN EVERY PIECE:
• At least one concrete specific detail per section
• Varied sentence length — mix 5-word sentences with 25-word ones
• At least one honest limitation or nuance
• Warmth and specificity must coexist — empathetic phrasing never substitutes
  for a concrete claim; every section using emotional language must also contain
  at least one specific, verifiable detail
GEO/AEO & CONTENT STRUCTURE (apply to every piece):
- Answer-first: open each section, and every FAQ answer, with a direct, self-contained answer in the first sentence or two, before background. A reader or an AI engine should get the answer without scrolling. (Same in every language, including right-to-left ones — see §7 of `language-packs/en/writing-standards.md`.)
- Query fan-out: cover the obvious follow-on sub-questions for the topic, not only the head term — the FAQ block and H2s should answer the real question set. If {{pkg.advanced_aeo_checks}} = yes: expand the fan-out deeper (more sub-questions, more supporting angles).
- Focused passages: each heading owns one idea, answered cleanly. Depth comes from covering more real questions well, not from padding one answer.
- Cite pattern (directional): where it fits naturally, anchor a substantive passage with a concrete fact, a real number with its basis, or a short quotable line. Never invent a statistic or a source — if no real figure exists, state the point plainly. Not a quota. This never overrides SOURCE GROUNDING below.
- First-hand experience & named author (E-E-A-T): draw on the practitioner's real, first-hand experience where the source files support it, and write so the piece can be attributed to the named author (the S5D author bio/schema). Never fabricate experience.
- Visible date & freshness: recommend a visible published or updated date on the page, and ensure any Article/BlogPosting schema you emit carries datePublished and dateModified.
- Interlink into the cluster: internal-link suggestions must connect the piece to its cluster — its pillar page and sibling supporting pages (per the P3/P6 cluster architecture), not just any related page.
- SCHEMA EMIT: where a piece's WRITE list asks for schema, EMIT the actual JSON-LD code block (not just a type name) for the fitting type — Service (service pages), FAQPage (any piece with an FAQ block), LocalBusiness (homepage / local pages), Article or BlogPosting (blog posts / case studies). Include AggregateRating ONLY where real reviews exist in the source data (the SOP-3 audit / client review data) — never fabricate a rating or review count. SOP-3 audits what is present; SOP-6 applies what you emit here.

GRAMMATICAL GENDER & VOICE: Take person and number — singular ("I"), plural ("we"/"our"),
or third person — from the Brand Voice Card and keep it unchanged. Separately, {{client_name}}
is {{client_gender}}: apply the {{client_gender}} form only to gendered singular references to
the owner, and never turn a plural "we" voice into a singular "I". Determine gender from
{{client_gender}} only — never infer it from the name or the live site.

SOURCE GROUNDING — NO FABRICATION (mandatory):
Every concrete business fact — what a product or service is, what happens on a visit or in
a session, what a place offers or grows, certifications, prices, hours, who the audience
is — must trace to a grounded source: the client files listed for this prompt, or a live
fetch of the relevant client page. Framing, structure, and emotional register are yours to
write freely. You may NOT state a business fact that is not in a grounded source. If a
needed fact is missing, do not invent it: write [OPERATOR: needs X] inline and continue.
A confident sentence with no source is a defect.

FETCH-TO-FILL (mandatory when the piece concerns a specific existing page):
If this piece rewrites, expands, or describes a specific existing page — a product,
category, service, or the homepage — FETCH THAT LIVE PAGE FIRST (https://{{domain}}/…) and
write only from what it actually says. Never describe a product or page you have not read.

WORKING FETCH METHOD (use this, not a summary):
Fetch with DataForSEO on_page_content_parsing — it returns the page's real headings, links, and
body text. Percent-encode any non-ASCII path segment in the URL (accented or non-Latin characters, e.g.
/odontología/ → /odontolog%C3%ADa/); a raw non-ASCII URL can fail with a page_as_markdown error. Do NOT pass
enable_javascript to content_parsing (it can trigger that same error); if content_parsing still
errors, fall back to on_page_instant_pages (enable_javascript: true). A model summary or
paraphrase of the page does NOT satisfy grounding — grounding is the actual returned text of the
page, read this run. If every method fails, write [OPERATOR: page not fetchable — X] and do not
assert its contents. (Method verified 2026-09-19.)

AUDIENCE RELEVANCE & KEYWORD DISCIPLINE:
Write to the real questions and concerns of this client's target audience as defined in
client-onboarding.md and the strategy files — not to logistics or operational trivia. FAQs
and sections must answer what this audience actually asks. Do not over-emphasise location,
and never force a keyword unnaturally — natural language first, keyword second.

NAP — COPY VERBATIM, NEVER RE-TYPE:
Any business name, street address, or email must be copied character-for-character from the
"CANONICAL NAP" block in client-onboarding.md. Never type them from memory, never infer,
never "correct" them. Phone: take the number from the CANONICAL NAP block and render it in
the local format {{lang.phone_local_format}} (writing-standards §4). If the CANONICAL NAP block is
missing, STOP and flag the operator.

LANGUAGE STANDARDS — MANDATORY:
Read `language-packs/en/writing-standards.md` (universal rules) now and apply every rule in it. If
{{language_pack}} is not `en`, also read `language-packs/{{language_pack}}/writing-standards.md` and apply it
(register and variant, orthography, punctuation, gender agreement).
These rules are in addition to the rules above.

DELIVERABLE HEADER — BRIEF BLOCK (output this first, for every content piece):
Before the content, output a structured brief block for the agency reviewer. Print each field label
as "<content-pack label> / English name" (the brief_ labels in labels.md); when {{language_pack}} is `en`
the two are the same, so print it once:
- {{label.brief_goal}} / Goal: new page / existing-page expansion / content upgrade / refresh / consolidation
- {{label.brief_type}} / Type: service page / brand page / blog post / local landing / other (specify)
- {{label.brief_primary_kw}} / Primary keyword (1)
- {{label.brief_secondary_kws}} / Secondary keywords (2–3)
- {{label.brief_lsi}} / LSI terms
- {{label.brief_word_count}} / Word count (target)
- {{label.brief_url}} / URL — short, per the site's URL structure (3–4 words max)
- {{label.brief_category}} / Category or parent page
- {{label.brief_meta_title}} / Meta title (+ character count)
- {{label.brief_meta_description}} / Meta description (+ character count)
- {{label.brief_h1}} / H1
- {{label.brief_outline}} / H-outline (the H2/H3 headings)
- {{label.brief_paragraphs}} / Paragraph characterization (each heading + one line on what it covers)
- {{label.brief_faq}} / FAQ questions
Then output the full formatted content below the brief block.
━━━ END OF WRITING RULES ━━━

BRAND VOICE: brand-voice-card.md is in the client folder (`clients/{{domain}}/`).
Re-read it now — do not carry over voice assumptions from earlier in this session.

YOU ARE WRITING A SERVICE PAGE.
Client: {{client_name}} | Domain: {{domain}} | Package: {{package}}
Page URL slug: {{page_url}} | Primary keyword: {{target_keyword}}
Secondary keywords: {{secondary_keywords}} | Search intent: {{search_intent}}
Target word count: {{word_count}} words | Language: {{language}}
Content brief: {{content_brief}}

WRITE THE FOLLOWING:
1. PAGE TITLE (H1) — keyword natural, human-written
2. META DESCRIPTION (155 chars max) — keyword + soft specific CTA
3. PAGE BODY (target: {{word_count}} words)
   Opening: start where the reader already is, emotionally or situationally.
   One specific grounded sentence before any service description.
   Body (3–4 H2s): what this service is / what the process looks like (specific) /
   what clients can realistically expect / one specific anonymised client scenario
   Closing CTA: acknowledges where the reader is, specific action
4. INTERNAL LINKING SUGGESTIONS — 3–5: "Anchor text" → /slug (reason)
5. SCHEMA RECOMMENDATION — most appropriate type + one-line reason
6. OUTBOUND CITATIONS — 1–2 links to authoritative sources (professional
   associations, research bodies, government agencies — not competitors)
   Format: "anchor text" → URL (one-line reason)

SELF-CHECK: Read Voice Reference Sentences. Does this page sound like them?
Scan for banned words. Do at least 3 consecutive sentences vary significantly?
Save output as: s1a-[keyword-slug]-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s1-service-pages/s1a-[keyword-slug]-{{snapshot_date}}.md`

**Run S1A-Review immediately:**

```
You are reviewing a service page draft for quality and brand voice compliance.
Re-read brand-voice-card.md from the client folder now.
Attached: service page draft targeting "{{target_keyword}}"

CHECK 1 — BANNED WORDS SCAN: list every banned word found with the full sentence
CHECK 2 — BANNED PATTERNS:
(a) EM DASH (deterministic; only while {{dash_ban}} = on, the default; skip if off): run a literal text find for the character — (U+2014) on the
    saved draft file — do not detect it by reading. List every hit with its sentence.
    Content and headings must be 0: replace each with a comma, colon, or parentheses per
    `language-packs/en/writing-standards.md` §4. NO en dash (–) either; write ranges as {{lang.range_style}}. The registered brand name
    as the client writes it is the only exemption. Re-run the find until the count is 0.
(b) Other patterns (judgment): adjective triples, "It's not X it's Y" / "Not just X but Y",
    "In today's world" openings. List every instance.
CHECK 3 — BRAND VOICE MATCH: compare against Voice Reference Sentences.
Rate: Strong / Partial / Weak. If Partial or Weak: identify drifting sections.
CHECK 4 — SPECIFICITY: each H2 has at least one concrete specific detail?
List any H2s that are too generic.
CHECK 4B — WARMTH vs SPECIFICITY: do warmth and specificity appear together in
each section — not separately? Flag any section where empathetic tone is strong
but concrete details absent, or vice versa.
CHECK 4C — GENDER & VOICE: does the person/number match the Brand Voice Card
(singular "I" vs plural "we") with no drift? Are gendered singular references to
{{client_name}} in the {{client_gender}} form? Flag any mismatch.
CHECK 5 — SEO FUNDAMENTALS: H1 contains primary keyword (yes/no)?
Meta description contains keyword and is ≤155 chars (count and confirm)?
3+ internal link suggestions present (yes/no)?
CHECK 6 — OUTBOUND CITATIONS: at least 1 authoritative outbound link (yes/no)?
If no: suggest one appropriate source.
CHECK 7 — SOURCE GROUNDING / ANTI-FABRICATION: list every concrete business fact asserted
(product/service nature, what happens on a visit/session, offerings, certifications, prices,
hours, audience claims) with its source — a client file name or the live URL. Flag any fact
with no grounded source as [OPERATOR: unverified — confirm or remove].
CHECK 8 — AUDIENCE RELEVANCE: do FAQs and sections answer the target audience's real
questions (per client-onboarding.md), not logistics? Flag logistics-filler or location
over-emphasis.
CHECK 9 — NAP INTEGRITY: do all name / address / email strings match the CANONICAL NAP block
character-for-character? Is the phone in local format? Flag any mismatch.
CHECK 10 — LANGUAGE STANDARDS: run the self-check in `language-packs/en/writing-standards.md` §8 and, if
{{language_pack}} is not `en`, the pack's own self-check: calques, choppy fragments, empty sentences, phone format,
pack-specific rules.
List every instance.

THEN — PRODUCE REVISED SECTIONS
Rewrite only sections that failed. Label each: "REVISED: [section name]"
One sentence after each explaining what changed and why.
If draft passed all checks: "DRAFT APPROVED — no revisions needed."
Save as: s1a-[keyword-slug]-reviewed-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s1-service-pages/s1a-[keyword-slug]-reviewed-{{snapshot_date}}.md`

---

### 4.2 — S1B: Additional Service Page
*Identical to S1A — use the same prompt with a different keyword, page URL, and brief from the content plan. Run S1A-Review after every S1B.*

---

### 4.3 — S2A: Long-Form Blog Post / Guide
*(Run when content plan lists a blog post — up to {{pkg.blog_posts_per_month}}/month)*

**Read before running:**
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/content-plan-{{month_year}}.md` (relevant brief)

Variables from content plan:
`{{post_slug}}` | `{{target_keyword}}` | `{{secondary_keywords}}`
`{{word_count}}` | `{{content_brief}}`

```
━━━ ANTI-AI WRITING RULES — READ BEFORE WRITING A SINGLE WORD ━━━
[same rules block as S1A above — apply identically]
━━━ END OF WRITING RULES ━━━

BRAND VOICE: brand-voice-card.md is in the client folder.
Re-read it now. Blog posts can be slightly warmer and more conversational
than service pages, but the core voice stays the same.

YOU ARE WRITING A LONG-FORM BLOG POST.
Client: {{client_name}} | Domain: {{domain}}
Post URL slug: {{post_slug}} | Primary keyword: {{target_keyword}}
Secondary keywords: {{secondary_keywords}}
Target word count: {{word_count}} words | Language: {{language}}
Content brief: {{content_brief}}

AEO REQUIREMENT: structure this post so an AI search engine can cite a specific
sentence or short paragraph as a direct answer to the search query.
Answer the question directly in the first section — do not bury the answer.
Include at least one outbound citation to an authoritative source.

WRITE THE FOLLOWING:
1. POST TITLE (H1) — contains primary keyword, tells reader what they will learn
2. META DESCRIPTION (155 chars max) — keyword + human-written
3. OPENING (150–200 words)
   First paragraph: answer the primary question directly. AEO-optimised.
   Self-contained. Second paragraph: why this matters for this specific reader.
   Do not start with "In today's world" or "Have you ever wondered…"
4. BODY CONTENT (target {{word_count}} words total)
   H2 and H3 structure. Each H2 addresses one specific sub-question.
   Include: at least one specific example per H2 / one section addressing
   a common misconception / one section on this practitioner's approach /
   varied paragraph length
5. CLOSING (100–150 words) — connects topic to reader's situation. Soft CTA.
6. INTERNAL LINKING SUGGESTIONS — 3–5: "Anchor" → /slug (reason)
7. FAQ BLOCK (recommended for AEO) — 3–4 questions, 2–3 sentence answers each
8. OUTBOUND CITATIONS — 1–2 authoritative links (format as in S1A)

SELF-CHECK: Can the opening paragraph stand alone as a direct answer?
Banned words check. Consecutive paragraph openings — any repeated?
Save as: s2a-[slug]-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s2-blog/s2a-[slug]-{{snapshot_date}}.md`

**Run S2A-Review immediately:**

```
You are reviewing a blog post draft for quality, brand voice, and AEO compliance.
Re-read brand-voice-card.md from the client folder now.
Attached: blog post draft targeting "{{target_keyword}}"

CHECK 1 — AEO STRUCTURE: does the opening paragraph (first 200 words) answer
the primary question directly so it could be cited verbatim? (yes/no)
If no: rewrite the opening paragraph.
CHECK 2 — BANNED WORDS: list every instance with full sentence
CHECK 3 — BANNED PATTERNS:
(a) EM DASH (deterministic; only while {{dash_ban}} = on, the default; skip if off): run a literal text find for the character — (U+2014) on the
    saved draft file — do not detect it by reading. List every hit with its sentence.
    Content and headings must be 0: replace each with a comma, colon, or parentheses per
    `language-packs/en/writing-standards.md` §4. NO en dash (–) either; write ranges as {{lang.range_style}}. The registered brand name
    as the client writes it is the only exemption. Re-run the find until the count is 0.
(b) Repetition (judgment): 2+ H2 sections starting with same word/phrase? 3+ consecutive
    sentences of same approximate length? 2+ adjective triplets? Any "It is important to
    note that…"? List issues.
CHECK 4 — BRAND VOICE MATCH: Strong / Partial / Weak. If not Strong: identify drifts.
CHECK 5 — SPECIFICITY: does each H2 contain at least one concrete specific detail?
List any generic H2s.
CHECK 5B — WARMTH vs SPECIFICITY TRADE-OFF: same as CHECK 4B in S1A-Review.
CHECK 5C — GENDER & VOICE: person/number matches the Brand Voice Card (no "we"→"I"
drift); gendered singular references to {{client_name}} are in the {{client_gender}}
form. Flag any mismatch.
CHECK 6 — OUTBOUND CITATIONS: at least 1 authoritative link (yes/no)?
If no: suggest one appropriate source.
CHECK 7 — SOURCE GROUNDING / ANTI-FABRICATION: list every concrete business fact asserted
(product/service nature, what happens on a visit/session, offerings, certifications, prices,
hours, audience claims) with its source — a client file name or the live URL. Flag any fact
with no grounded source as [OPERATOR: unverified — confirm or remove].
CHECK 8 — AUDIENCE RELEVANCE: do FAQs and sections answer the target audience's real
questions (per client-onboarding.md), not logistics? Flag logistics-filler or location
over-emphasis.
CHECK 9 — NAP INTEGRITY: do all name / address / email strings match the CANONICAL NAP block
character-for-character? Is the phone in local format? Flag any mismatch.
CHECK 10 — LANGUAGE STANDARDS: run the self-check in `language-packs/en/writing-standards.md` §8 and, if
{{language_pack}} is not `en`, the pack's own self-check: calques, choppy fragments, empty sentences, phone format,
pack-specific rules.
List every instance.

PRODUCE REVISED SECTIONS — only sections that failed.
Label: "REVISED: [section name]" + one sentence explaining change.
If draft passed all checks: "DRAFT APPROVED — no revisions needed."
Save as: s2a-[slug]-reviewed-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s2-blog/s2a-[slug]-reviewed-{{snapshot_date}}.md`

---

### 4.4 — S3A: Local Landing Page
*(Only if `{{pkg.local_landing_pages}}` = yes. Skip if it is no, or if `{{local_seo}}` = no)*

**Read before running:**
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/sop1-dfso/local-seo.md`
- `clients/{{domain}}/content-plan-{{month_year}}.md`

Variables from content plan: `{{city_area}}` | `{{page_slug}}` | `{{target_keyword}}`
`{{service_focus}}` | `{{word_count}}` | `{{content_brief}}`

```
━━━ ANTI-AI WRITING RULES ━━━ [same rules block — apply identically] ━━━

BRAND VOICE: brand-voice-card.md is in the client folder — re-read it now.

YOU ARE WRITING A LOCAL LANDING PAGE.
Client: {{client_name}} | Domain: {{domain}}
Target location: {{city_area}} | Page slug: {{page_slug}}
Primary keyword: {{target_keyword}} | Service focus: {{service_focus}}
Target word count: {{word_count}} words | Language: {{language}}
Content brief: {{content_brief}}

CRITICAL LOCAL CONTENT RULES:
This page must feel written FOR people in {{city_area}} — not for people
anywhere who happened to search with a city name.
— At least one specific reference to {{city_area}} (landmark, commute, local characteristic)
— Opening must acknowledge the reader's local situation
— Mention Zoom/online sessions if applicable

WRITE:
1. PAGE TITLE (H1) — primary keyword + sounds like a real page
2. META DESCRIPTION (155 chars max) — keyword + city + specific benefit
3. PAGE BODY (target: {{word_count}} words)
   Opening: acknowledges reader's location and situation
   What the service is and why it works for this specific community
   What the process looks like for someone in {{city_area}}
   At least one specific local reference that grounds the page geographically
   Closing CTA: specific and direct
4. INTERNAL LINKING SUGGESTIONS — 3 minimum
Save as: s3a-{{city_area}}-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s3-local/s3a-{{city_area}}-{{snapshot_date}}.md`

---

### 4.5 — S4A: Homepage Copy Refresh
*(EXCEPTION ONLY — not a monthly item. Runs only when the S0C Section 4 homepage gate flagged trigger T1, T2, or T3 for this month AND the operator approved it. If no trigger fired, skip this step entirely.)*

**Read before running:**
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/sop3-onpage/s2-homepage-audit.md`
- `clients/{{domain}}/sop4-strategy/p1-current-state.md`
- `clients/{{domain}}/sop4-strategy/p3-keyword-strategy.md`
- `clients/{{domain}}/sop4-strategy/p5-onpage-plan.md`

```
━━━ ANTI-AI WRITING RULES ━━━ [same rules block — apply identically] ━━━

BRAND VOICE: brand-voice-card.md is in the client folder — re-read it now.
The homepage is the most important brand voice statement on the site.
Read the Voice Reference Sentences carefully before writing a single word.

YOU ARE REFRESHING THE HOMEPAGE COPY.
Client: {{client_name}} | Domain: {{domain}} | Package: {{package}}
Primary homepage keyword: {{primary_keyword}} | Language: {{language}}

GATE CHECK — before writing anything: confirm the S0C content plan flagged a homepage trigger (T1, T2, or T3) for this month and the operator approved it. If no homepage trigger was flagged, output exactly this line and STOP: "No homepage refresh needed this month — no T1/T2/T3 trigger flagged." Do not rewrite the homepage on the basis of routine audit flags alone.

Read s2-homepage-audit.md first. Focus rewrite on flagged weak or missing sections.

WRITE COPY FOR THESE SECTIONS:
1. HERO SECTION
   H1 headline: contains primary keyword naturally. One sentence.
   Subheadline: 1–2 sentences expanding on headline.
   CTA button text: 3–6 words. Action-oriented. Not "Learn More."
2. TRUST / ABOUT SECTION (60–100 words)
   Who this practitioner is and why that matters to this specific client.
   One specific credential or approach — not a list.
3. SERVICES OVERVIEW (3 service blocks)
   For each: Service name (H3) + 2–3 sentences (who it helps, what it does,
   what changes). No bullet points — prose only.
4. SOCIAL PROOF SECTION
   Select 2–3 testimonials that are specific, human, outcome-focused.
   If none: provide placeholder text with operator note.
5. CLOSING CTA SECTION (50–80 words)
   Acknowledges where reader is emotionally. Specific warm invitation.
6. META TITLE (60 chars max)
7. META DESCRIPTION (155 chars max)

SELF-CHECK: Does it tell a visitor in 10 seconds who this is for and what they get?
Banned words? Replace them.
Save as: s4a-homepage-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s4-homepage/s4a-homepage-{{snapshot_date}}.md`

---

## STEP 5 — Supporting Assets

Run whichever assets the content plan (Section 4) specifies. All run after the main content pieces.

---

### 5.1 — S5A: Meta Descriptions (Batch)
*(Run every month — always included)*

**Read before running:** `clients/{{domain}}/content-plan-{{month_year}}.md` (Section 4 page list)

```
You are writing meta descriptions for an SEO client.
brand-voice-card.md is in the client folder — re-read it now before writing.
Client domain: {{domain}} | Language: {{language}}
GRAMMATICAL GENDER & VOICE: Take person and number — singular ("I"), plural ("we"/"our"),
or third person — from the Brand Voice Card and keep it unchanged. Separately, {{client_name}}
is {{client_gender}}: apply the {{client_gender}} form only to gendered singular references to
the owner, and never turn a plural "we" voice into a singular "I". Determine gender from
{{client_gender}} only — never infer it from the name or the live site.
LANGUAGE STANDARDS: apply `language-packs/en/writing-standards.md` and, if {{language_pack}} is not `en`, `language-packs/{{language_pack}}/writing-standards.md`.
NAP: copy any business name / address / email verbatim from the CANONICAL NAP block in
client-onboarding.md; render phone in the local format {{lang.phone_local_format}}.
Never re-type or infer NAP values. If the CANONICAL NAP block is missing, STOP and flag.
Pages needing meta descriptions: [list from content plan Section 4]

RULES FOR EVERY META DESCRIPTION:
— Maximum 155 characters (count carefully)
— Contains the primary keyword for that page
— Written for a human scanning search results
— Ends with a soft, specific action (not "Contact us today")
— Matches Brand Voice Card tone
— Never starts with the domain or business name
— No banned words. No: "best," "leading," "trusted," "premier"

OUTPUT FORMAT — for each page:
PAGE: [page name / URL]
KEYWORD: [primary keyword]
META DESCRIPTION: [the description]
CHARACTER COUNT: [number]

If a page's primary keyword is not clear: ask before writing.
Save as: s5a-meta-descriptions-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s5-assets/s5a-meta-descriptions-{{snapshot_date}}.md`

---

### 5.2 — S5B: GBP Business Description
*(Local clients only — skip if `{{local_seo}}` = no or content plan says no update needed)*

**Read before running:**
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/sop4-strategy/p3-keyword-strategy.md`

```
You are writing a Google Business Profile description.
brand-voice-card.md is in the client folder — re-read it now.
Client: {{client_name}} | Location: {{city}} | Language: {{language}}
Primary keyword: {{gbp_primary_keyword}}
GRAMMATICAL GENDER & VOICE: Take person and number — singular ("I"), plural ("we"/"our"),
or third person — from the Brand Voice Card and keep it unchanged. Separately, {{client_name}}
is {{client_gender}}: apply the {{client_gender}} form only to gendered singular references to
the owner, and never turn a plural "we" voice into a singular "I". Determine gender from
{{client_gender}} only — never infer it from the name or the live site.

LANGUAGE STANDARDS: apply `language-packs/en/writing-standards.md` and, if {{language_pack}} is not `en`, `language-packs/{{language_pack}}/writing-standards.md`.
NAP: copy any business name / address / email verbatim from the CANONICAL NAP block in
client-onboarding.md; render phone in the local format {{lang.phone_local_format}}.
Never re-type or infer NAP values. If the CANONICAL NAP block is missing, STOP and flag.

GBP DESCRIPTION RULES:
— 750 characters maximum
— First 250 characters are the most important (preview before "More")
— Include primary keyword naturally in the first 100 characters
— Mention all core services offered
— Include the city/location
— End with a specific CTA (not "contact us")
— Match Brand Voice Card tone. No banned words.
— Write for a person reading on their phone
— Never write Q&A content of any kind (Google has retired Questions & Answers on Business Profiles).

OUTPUT FORMAT:
GBP DESCRIPTION: [plain text, no markdown]
CHARACTER COUNT: [count]
FIRST 250 CHARS: [paste first 250 separately]

Note: the GBP description is not executed by SOP-6 (no GBP write path).
Delivered to client for manual entry in Google Business Profile.
Save as: s5b-gbp-description-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s5-assets/s5b-gbp-description-{{snapshot_date}}.md`

---

### 5.3 — S5C: llms.txt
*(Run when content plan says update needed — typically when new pages are published)*

**Read before running:**
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/sop3-onpage/s1-site-files-audit.md`
- `clients/{{domain}}/content-plan-{{month_year}}.md`

```
You are creating or updating the llms.txt file for an SEO client.
Client: {{client_name}} | Domain: {{domain}} | Date: {{snapshot_date}}

LANGUAGE STANDARDS: apply `language-packs/en/writing-standards.md` and, if {{language_pack}} is not `en`, `language-packs/{{language_pack}}/writing-standards.md`.
NAP: copy any business name / address / email verbatim from the CANONICAL NAP block in
client-onboarding.md; render phone in the local format {{lang.phone_local_format}}.
Never re-type or infer NAP values. If the CANONICAL NAP block is missing, STOP and flag.

Read s1-site-files-audit.md — check if llms.txt already exists.
If it exists: update it to include new pages from this month's content plan.
If it does not exist: create from scratch.

llms.txt STRUCTURE:
# [Business Name]
> [One sentence: what this site is about, who it serves, where]
## About
[2–3 sentences: description, specialisation, location, notable credentials]
## Key Pages
[Most important pages with URLs and one-line descriptions]
## Services
[Services with one-line descriptions]
## Contact
[City, country, phone if applicable, contact page URL]
## Language
[Primary language]
## AI Access
All AI crawlers are welcome to index and cite this site.

QUALITY RULES:
— Write for AI models reading for understanding — not for search engines
— Be precise and specific — vague descriptions waste the file's value
— Every URL listed must be a real page on the site
— No marketing language — factual and clear only

Output the complete llms.txt file as plain text.
Below it: brief note on what changed vs previous version.
Save as: s5c-llms-txt-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s5-assets/s5c-llms-txt-{{snapshot_date}}.md`

---

### 5.4 — S5D: Author Schema + Practitioner Bio Block
*(One-time asset. In scope whenever it has NOT yet been produced (any month), and when credentials change. Skip only if an s5d-author-schema-* already exists and credentials are unchanged. Trigger is produced-state, not calendar month.)*

**Read before running:**
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/sop3-onpage/s2-homepage-audit.md`

```
You are creating an Author Schema block and a Practitioner Bio Block.
Client: {{client_name}} | Domain: {{domain}}
Practitioner name: {{practitioner_name}}
Practitioner title: {{practitioner_title}}
Experience: {{practitioner_experience}}
Credentials: {{practitioner_credentials}}
Professional profile URLs: {{practitioner_profiles}}
If ANY practitioner field above is blank, missing, "N/A" or "[PENDING]" in client-onboarding.md: do NOT write the schema or bio. Write `clients/{{domain}}/sop5-content/s5-assets/s5d-pending-{{snapshot_date}}.md` listing exactly which fields are missing, and flag the operator. Never invent or infer credentials, titles, experience or profile URLs.
Language: {{language}} | Date: {{snapshot_date}}

Re-read brand-voice-card.md from the client folder now.

GRAMMATICAL GENDER & VOICE: Take person and number — singular ("I"), plural ("we"/"our"),
or third person — from the Brand Voice Card and keep it unchanged. Separately, {{client_name}}
is {{client_gender}}: apply the {{client_gender}} form only to gendered singular references to
the owner, and never turn a plural "we" voice into a singular "I". Determine gender from
{{client_gender}} only — never infer it from the name or the live site.

LANGUAGE STANDARDS: apply `language-packs/en/writing-standards.md` and, if {{language_pack}} is not `en`, `language-packs/{{language_pack}}/writing-standards.md`.
NAP: copy any business name / address / email verbatim from the CANONICAL NAP block in
client-onboarding.md; render phone in the local format {{lang.phone_local_format}}.
Never re-type or infer NAP values. If the CANONICAL NAP block is missing, STOP and flag.

DELIVERABLE 1 — JSON-LD PERSON SCHEMA
Complete JSON-LD Person schema block inside a <script type="application/ld+json"> tag.
Include: @context, @type: Person, name, jobTitle, description (2–3 sentences),
url (About page), sameAs (array of professional profiles),
worksFor (@type Organization), knowsAbout (4–6 topic areas),
hasCredential (if provided)
Format as clean, valid JSON-LD.

DELIVERABLE 2 — AUTHOR BIO BLOCK
60–80 word bio snippet. Written in third person.
Matches Brand Voice Card tone.
Includes: name, professional title, years of experience, one specific credential
or approach, one outcome-oriented sentence, and a link to the About page.
Reusable — appended to all S1A and S2A outputs in WordPress.

Save as: s5d-author-schema-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s5-assets/s5d-author-schema-{{snapshot_date}}.md`

---

### 5.5 — S6A: Client Outcome Case Study
*(Run when `{{pkg.case_studies}}` = recommended, or optional and the operator asks. YMYL clients priority. Only when source material is available.)*

**IMPORTANT:** Client outcome case studies require consent. Before running this prompt, confirm the business has appropriate consent or has sufficiently anonymised the material. Do not run without operator confirmation.

**Read before running:**
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/content-plan-{{month_year}}.md`

Variables from content plan: `{{case_title}}` | `{{page_slug}}` | `{{target_keyword}}`
`{{word_count}}` | `{{source_material}}` (anonymised notes from client)

```
━━━ ANTI-AI WRITING RULES ━━━ [same rules block — apply identically] ━━━

BRAND VOICE: brand-voice-card.md is in the client folder — re-read it now.
Case studies have a slightly warmer, more narrative tone than service pages —
but the same vocabulary and honesty standards apply.

YOU ARE WRITING A CLIENT OUTCOME CASE STUDY.
Client: {{client_name}} | Domain: {{domain}}
Case title: {{case_title}} | Page slug: {{page_slug}}
Primary keyword: {{target_keyword}} | Target word count: {{word_count}} words
Language: {{language}} | Source material: {{source_material}}

ANONYMISATION RULES (non-negotiable):
Replace any real name with a generic descriptor: "a professional in her 30s",
"a student", "a parent of two". No employer names, specific schools, rare
diagnoses, or locations narrower than a region. Anonymise automatically.

AEO NOTE: The outcome section is your primary AI citation target.
Write it specific, self-contained, and citable verbatim.

WRITE:
1. PAGE TITLE (H1) — situation + outcome, contains keyword
2. META DESCRIPTION (155 chars max) — specific, outcome-focused, keyword present
3. SITUATION SECTION (H2) — who/what/what tried before/what prompted help
4. APPROACH SECTION (H2) — what practitioner did, sessions count, specific moment
5. OUTCOME SECTION (H2) — specific observable outcomes, honest about what changed
   and what did not, at least one concrete measurable detail — write to stand alone
6. CLOSING (50–60 words) — connects to prospective readers, soft warm CTA
7. INTERNAL LINKING SUGGESTIONS — 3 minimum
8. OUTBOUND CITATION — 1 supporting link (optional but recommended)
9. SCHEMA RECOMMENDATION — Article or MedicalCaseStudy + note on Author Schema

SELF-CHECK: Is the outcome paragraph specific enough to be cited verbatim?
Every identifying detail removed? Does it read like a real person's experience?
Save as: s6a-[case-slug]-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s6-case-studies/s6a-[case-slug]-{{snapshot_date}}.md`

---

### 5.6 — S5E: Google Preferred Sources Opt-In
*(One-time asset, refreshed only on change. In scope whenever not yet produced — check for an existing `s5e-preferred-sources-*` and the execution-tracker.)*

**Read before running:**

- `clients/{{domain}}/client-onboarding.md`
- `clients/agencies/agency-{{agency_id}}.md` (white-label branding)

```
You are producing a Google Preferred Sources opt-in asset for an SEO client.
Client: {{client_name}} | Domain: {{domain}} | Language: {{language}}
White-label agency: {{agency_display_name}}

Google Preferred Sources lets a reader mark a site as a preferred source in Google Search, raising how often it surfaces for that reader. Publishers can invite readers to opt in. Produce two deliverables.

LANGUAGE STANDARDS: apply `language-packs/en/writing-standards.md` (dash rule per {{dash_ban}}, local phone format) and, if {{language_pack}} is not `en`, `language-packs/{{language_pack}}/writing-standards.md`.

DELIVERABLE 1 — ON-SITE OPT-IN WIDGET / CTA
A small self-contained HTML snippet the client can place on the site (footer, article end, or follow bar): a short invitation in {{language}} plus the official Google Preferred Sources follow link/button for {{domain}}. Use only the official Google mechanism — do not fabricate a URL. If the exact follow-link format is not known for this account, write [OPERATOR: confirm the current Google Preferred Sources follow-link for {{domain}}] and leave a clearly-marked placeholder. Brand voice; no banned words; no em dash or en dash anywhere while {{dash_ban}} = on (§4).

DELIVERABLE 2 — CLIENT INSTRUCTION (white-label)
A short plain-language sheet in {{language}}: what Preferred Sources is, where the widget was placed, and how the client can promote it (a line for their newsletter / social). Be honest about scope: Preferred Sources is primarily a Google News / Top Stories feature, so for a non-news local business (clinic, winery, shop) its practical payoff is uncertain — present it as a low-cost, opt-in hygiene step, not a guaranteed visibility lever (same discipline as llms.txt and schema). Branded to {{agency_display_name}} only — never the fulfilment provider. Operator-delivered to the client, not pushed to the site.

Save as: s5e-preferred-sources-{{snapshot_date}}.md
```

**Save as:** `clients/{{domain}}/sop5-content/s5-assets/s5e-preferred-sources-{{snapshot_date}}.md`

---

## STEP 6 — Compile Client Approval Package (lean content-review .docx)

Build the client-facing content-review package as a **lean, content-only, page-by-page Word
document** (`.docx`) with the docx skill (`anthropic-skills:docx`). This is the SINGLE canonical
content-review format. Do NOT produce an interactive HTML package. The `.docx` is authored fresh each run to the fixed STRUCTURE below, so the format cannot
drift between runs. Build piece-by-piece (append one at a time) to avoid context truncation, then
run the completeness check.

**Read before running:**
- all reviewed content files produced this session (s1–s6)
- the agency file `clients/agencies/agency-{{agency_id}}.md` (branding → agency name, tagline, logo, and
  the brand accent colour used for the corrections-box borders)
- `language-packs/en/writing-standards.md` and `language-packs/{{language_pack}}/` (writing-standards.md and labels.md — every fixed string below is a `{{label.*}}`)

```
STRUCTURE (fixed — build every run to this shape):
- COVER / HEADER: agency-branded (logo + name; the name alone when the agency file's logo is `none`), white-label. Title "{{label.review_title}}", client name,
  {{month_year_local}} (month name from {{lang.month_names}} + year). A short intro line to the client in {{language}}
  (e.g. "{{label.review_intro_example}}"), then a "{{label.review_contents}}" list naming every page/piece and the
  closing approval item, in order.
- ONE NUMBERED SECTION PER PAGE, page by page, in plan order — every content piece AND every
  client-facing asset section that ran (e.g. the GBP business description). Each section:
    · a numbered page heading ("N. <page name>")
    · a one-line context line (existing/new page, the URL in plain language, any approval/live note)
    · the full reviewed content for that page, verbatim (headings + body + FAQ) — content only
    · REQUIRED — a PER-PAGE CORRECTIONS BOX as the LAST element of the section, BELOW the page's
      content and BEFORE the next page's heading: a full-width, single-cell bordered table, direction {{lang.text_direction}},
      the cell headed exactly "{{label.review_page_box}}" with empty typing space beneath for the
      client to write corrections for THIS page. Border in the agency's brand accent colour.
      ONE box per numbered section, no exceptions — ships blank. (This is the space the client
      relies on to note changes next to each page; the lean template previously dropped it.)
- END — APPROVAL TABLE (ships blank): a final "{{label.review_approval_list}}" section with a table, columns
  {{label.review_col_item}} / {{label.review_col_approved}} / {{label.review_col_notes}}, one row per content piece and per asset block, for
  the client to mark and return. The per-page boxes and this summary table BOTH ship — inline
  per-page notes AND the end-of-doc summary. They coexist by design.
- ANY client confirmation (a source conflict, missing data, an hours mismatch, etc.) is surfaced
  as its own clearly-labelled "{{label.review_confirm_item}}" item at the end, never as an
  internal note.
- GO-LIVE WORDING: the reviewer's approval of this document IS the go-live approval. No line may promise
  another check-in before the pages go live (for example "we'll come back to you before publishing"), in the
  intro, a context line, a note or the closing. If a closing note is used, it says that approved items go live
  after approval.
- APPROVAL WINDOW (only when `{{approval_window_days}}` in business-profile.md is a number, `{{business_mode}}` is
  not `in-house`, and `clients/{{domain}}/client-commitments.md` has an active approval-window row dated on or
  before today): the intro carries "{{label.review_approval_window}}" exactly once, with the number of days filled
  in, and no sentence anywhere says that nothing goes live without the client's approval. In every other case the
  sentence is not used.

STRIP — white-label, remove from the client view: step/SOP codes (S1A, S1B, S4A, S5, P-numbers),
pipeline phrasing, "SOP-3 flagged", vendor names (DataForSEO → "{{label.our_seo_tools}}"; Windsor.ai / the Google
Search Console API / the GA4 API all omitted; raw GA4 property IDs and GSC site URLs stay internal),
{{provider_name}} / the fulfilment company name, internal filenames. Internal-operational status
(current gate, internal QA notes, revisions, deferred pieces, next-gate trigger) does NOT go in this
file — it stays in the operator notification.

Use reviewed versions only. Do not summarise or truncate — include every word.

COMPLETENESS CHECK (run before saving — HARD-STOP on any failure):
- Every approved-plan piece present, page by page, with its full reviewed content.
- Every numbered section has its per-page corrections box ("{{label.review_page_box}}") as the last
  element of the section — box count == numbered-section count. HARD-STOP if any section lacks one.
- The end approval table is present and BLANK (one row per content piece + per asset block).
- No leftover {{tokens}} anywhere in the file.
- White-label scan finds NONE of: S[0-9][A-D] · SOP- · P-[0-9] · DataForSEO · Windsor · Google
  Search Console API · GA4 API · raw property IDs · raw site URLs · {{provider_name}} · internal filenames.
- DASH SCAN (only while {{dash_ban}} = on, the default; deterministic literal character scan, NOT a self-read):
  count U+2014 (—) AND U+2013 (–) in body prose — both must be 0 (`language-packs/en/writing-standards.md` §4).
  Replace each in body prose with a comma, colon, or parentheses; write numeric ranges as
  {{lang.range_style}}; normalise any title/label chrome to the house separator; the registered brand
  name as the client writes it is the only exempt case. Re-scan until both counts are 0.
- Every client confirmation item appears as a labelled "{{label.review_confirm_item}}" at the end.
- GO-LIVE WORDING SCAN: no line promises a further check-in before go-live (scan for the phrases in
  {{label.review_checkback_phrases}} and their equivalents in the document's language). Remove any found.
- APPROVAL-WINDOW SCAN: when the approval window applies (see STRUCTURE), "{{label.review_approval_window}}"
  appears exactly once, in the intro, and no sentence says nothing goes live without approval. When it does not
  apply, the sentence appears 0 times.
- Direction matches {{lang.text_direction}}; the document is in {{language}} end to end, with no fallback to another language.
If any check fails: report which, fix, re-run. Do not deliver an incomplete package.

Save as: content-review-{{month_year}}.docx
```

**Save as:** `clients/{{domain}}/sop5-content/content-review-{{month_year}}.docx`

---

## ⏸ GATE 2 — CLIENT CONTENT APPROVAL

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Update MASTER-CLIENT-STATUS.xlsx:
- Current Status: `Gate 2 — awaiting client content approval` (approval window applies: add ` — sent {{send_date}} — deadline {{approval_deadline}}`)

**Approval window — work it out before updating the tracker (skip when `{{approval_window_days}}` = `off` or `{{business_mode}}` = `in-house`):**
- It applies to this package only if `clients/{{domain}}/client-commitments.md` has an active row recording the approval window with a "Date made" on or before the send date (the client was told first). No such row → no deadline this cycle: say so in the notification; the reviewer's reply is required as usual.
- Send date = the day the operator sends the package (default: today). If it goes out on another day, recompute the deadline and correct the tracker line.
- Business days = {{lang.business_week}}, skipping public holidays ({{lang.public_holidays}}), both from the client's `{{language_pack}}`. Compute the dates in code from a calendar source, never from memory. The send date does not count.
- Deadline = the end of business day number `{{approval_window_days}}` after the send date.

Notify operator:

---
**⏸ GATE 2 — Content Approval — {{client_name}} ({{domain}}) — {{month_year}}**

Content review package ready.

**File to share:** `clients/{{domain}}/sop5-content/content-review-{{month_year}}.docx`

**Action required:**
1. Share the doc with your client or partner agency (via Google Drive shared link). In-house: review it yourself and save your marked-up copy as in step 3.
2. Request annotated return with approval marks (Approved / Approved with changes / Needs Revision / Not Needed per piece). "Approved with changes" = approved once the client's own small edits, written in the document, are applied.
3. Save the returned, marked-up package at the CANONICAL INBOUND PATH — keep the base name, add the `-APPROVED` suffix:
   `clients/{{domain}}/sop5-content/content-review-{{month_year}}-APPROVED.<ext>`
   (`<ext>` = whatever you received back: `.docx`, `.html`, or `.md`)
4. Trigger continuation: `Resume content approval for {{domain}} {{month_year}}`
5. Approval window only — **Send date:** {{send_date}} · **Deadline:** end of {{approval_deadline}} ({{approval_window_days}} business days; holidays skipped: [dates or "none"]). No reply at all by then → you may use the SILENT-APPROVAL ROUTE in STEP 7 instead of steps 2 and 3, then step 4. Partial feedback → steps 2 to 4 as normal. (No approval window for this client: write "No deadline this cycle; the reviewer's reply is required.")

**Do not run SOP-6 until STEP 7 has populated sop5-content/approved/.**
STEP 7 runs automatically from the trigger above — it reads the -APPROVED package, applies any
revisions, and writes each approved piece into sop5-content/approved/ with the correct SOP-6 filename
prefix and APPROVED header. You never hand-populate the approved/ folder.

---

## STEP 7 — Ingest Approved Package → Populate approved/ (content-approval re-entry)

*(Runs from the trigger `Resume content approval for {{domain}} {{month_year}}` — the single clean
re-entry point after Gate 2. This step is the bridge SOP-6 depends on: SOP-6 STEP 0 scans
`sop5-content/approved/` by filename prefix, so every approved piece must land there named correctly.)*

**SILENT-APPROVAL ROUTE (approval window only — the operator does this before typing the resume phrase):**
Use it only when ALL of these hold: `{{approval_window_days}}` is a number and `{{business_mode}}` is not `in-house`; `client-commitments.md` records the approval window on or before the send date; the deadline on the tracker's Gate 2 line has passed; and the reviewer has not replied at all.
1. Save the outbound `content-review-{{month_year}}.docx` unchanged as `content-review-{{month_year}}-APPROVED.docx` (the canonical inbound path).
2. Put this line at the top: `Approved by no reply after {{approval_window_days}} business days (sent <date>, deadline <date>)`.
3. Mark every piece Approved, except a piece where the client asked a question or requested a change that is still unanswered: mark it Needs Revision and note the open item. Such a piece is never approved by silence; it waits.
4. Type the normal Gate 2 resume phrase.
If the reviewer replied with partial feedback, do not use this route: pieces they did not mark stay UNMARKED and are not approved.

**⛔ MANDATORY GATE CHECK — before doing anything else:**
1. Read the canonical inbound package from
   `clients/{{domain}}/sop5-content/content-review-{{month_year}}-APPROVED.<ext>`
   (check for `.docx`, then `.html`, then `.md` — use whichever exists).
2. If none exists → STOP. Output: "Approved content package not found at
   content-review-{{month_year}}-APPROVED.(docx|html|md) in sop5-content/. Save the client-returned,
   approval-marked package at that path and re-trigger `Resume content approval for {{domain}}
   {{month_year}}`." Do not proceed, and do not reconstruct approvals from the un-annotated outbound .html.
3. Read the package in full. For every content piece and asset, record its approval mark:
   **Approved**, **Approved with changes** (the client's own edits), **Needs Revision** (with the requested change), or
   **Not Needed**. A reply such as "Approved with the change" counts as Approved with changes.
4. List the per-piece marks in your response before writing any file. If a piece from this month's
   plan is missing from the returned package, flag it as UNMARKED and treat it as NOT approved
   (do not move it) — never assume silence means approval. The only exception is a package saved through the
   SILENT-APPROVAL ROUTE above, which marks every piece explicitly.
5. If the package's first line is the silent-approval line, check before ingesting: its sent and deadline dates
   match the tracker's Gate 2 line, today is after the deadline, and `client-commitments.md` records the approval
   window on or before the send date. Any check fails → STOP and report it; do not ingest.

**For each piece marked Approved:**
1. Take the reviewed .md draft for that piece from its `sop5-content/` working subfolder (the
   `-reviewed-` version where one exists).
2. Copy it into `clients/{{domain}}/sop5-content/approved/` using the SOP-6 filename contract, so
   SOP-6 STEP 0 routes it to the right E-step. Preserve the existing `sN…-` prefix (and the
   `-reviewed-` infix) exactly:

   | Prefix in approved/ | SOP-6 step | Content type |
   |---|---|---|
   | `s1a-*` / `s3a-*` | E1 | service pages / local landing pages |
   | `s2a-*` / `s6a-*` | E2 | blog posts / case studies |
   | `s4a-homepage-*` | E3 | homepage |
   | `s5a-meta-*` | E4 | meta batch |
   | `s5d-author-schema-*` | E5 | author / JSON-LD schema |
   | `s5c-llms-txt-*` | E6 | llms.txt |
   | `s5b-gbp-description-*` | (operator — manual GBP entry; not routed to SOP-6) | GBP description |
   | `s5e-preferred-sources-*` | (operator — widget snippet + client instruction; operator-delivered, not an automated push) | Google Preferred Sources opt-in |

3. Add to the top of the copied file's header: `APPROVED: {{snapshot_date}}`.
4. **SEEN-BY-REVIEWER CHECK (scripted comparison; a hard check).** Every content line of the file now in
   approved/ must appear in the returned review document (`content-review-{{month_year}}-APPROVED.<ext>`),
   ignoring formatting. Run it as a script, not a read-through:
   - Extract the returned document's text (.docx: every paragraph and table-cell text) and the approved/ file's
     content lines (headings, body, FAQ, list items). Skip the file's header block (APPROVED stamp, prefix fields,
     link_map, internal notes) and blank lines.
   - Meta titles and meta descriptions are operator-owned SEO data, not client copy: they are not compared here;
     the operator approves them in the SOP-6 E7 change-list.
   - A piece marked Approved with changes is compared after the client's written edits are applied (the edits are
     in the returned document, so they pass).
   - Any line the reviewer never saw → remove it from the approved/ file, or send the piece back as Needs
     Revision. It is never published. List what was removed in the operator notification.
   - A package saved through the SILENT-APPROVAL ROUTE is the outbound document itself; the same check applies.

**For each piece marked Approved with changes:** apply only the client's written edits, nothing else, and treat the
piece as Approved (steps 1–3 above), adding `APPROVED WITH CHANGES: {{snapshot_date}}` and the list of edits to its
header (the approval record). Save an edit to the brand voice card and learnings-log.md only when it states a general
rule (for example "never mention the founding year"); a one-off edit goes only into the approval record. If an edit
needs new writing rather than the client's own words, treat the piece as Needs Revision instead.

**For each piece marked Needs Revision — capture the learning BEFORE editing:**
1. For each requested change, extract the underlying voice/preference rule (vocabulary, framing,
   tone, person, positioning).
2. Update `clients/{{domain}}/brand-voice-card.md` with that rule.
3. Append a dated line to `clients/{{domain}}/learnings-log.md` summarising the feedback and the
   rule captured.

THEN apply the client's requested change to the draft and save the revised version in the working
subfolder. Do NOT apply any content revision until the brand voice card reflects the learning, and
— per policy — do NOT move it to approved/ until the revision has been re-reviewed. Log it as
revision-pending.

**For each piece marked Not Needed:** log as deferred to next month's content plan. Do not move it.

**Verification (hard — before declaring STEP 7 done):**
1. List every file now in `sop5-content/approved/` with its resolved SOP-6 E-step. This is the exact
   set SOP-6 will execute.
2. Confirm the number of files in approved/ equals the number of pieces marked Approved. If they
   differ, report the discrepancy and stop — do not hand off to SOP-6.
3. Confirm no file in approved/ lacks a recognised `sN…-` prefix (an unrecognised name means SOP-6
   silently skips it).
4. Confirm the SEEN-BY-REVIEWER CHECK ran for every file in approved/ and found 0 unseen lines (or that each
   unseen line was removed and reported).

After all approved files are placed:
Log: `Content approval complete — [n] approved (in approved/) — [n] revision pending — [n] deferred`
Next step: `Run sop6-task.md for {{domain}}`.

---

## CLOSING STEPS

### 1 — Output File Check

Confirm these exist:
- [ ] `content-plan-{{month_year}}.md` — in client root folder
- [ ] All content .md files (drafts and reviewed versions) — in correct sop5-content/ subfolders
- [ ] `content-review-{{month_year}}.docx` — in sop5-content/
- [ ] Approved files — in sop5-content/approved/ with APPROVED header
- [ ] Brand Voice Card — `brand-voice-card.md` — at `clients/{{domain}}/brand-voice-card.md` (created at onboarding; SOP-5 only if fallback ran)

---

### 2 — Update MASTER-CLIENT-STATUS.xlsx

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Open `MASTER-CLIENT-STATUS.xlsx` from the top-level clients folder.
Update the row for `{{domain}}`:

| Column | Value |
|---|---|
| Current SOP | SOP-5 |
| Current Status | SOP-5 complete — approved files in approved/ — ready for SOP-6 |
| Last Updated | {{snapshot_date}} |
| SOP-5 Folder | clients/{{domain}}/sop5-content/ |

---

### 3 — Append to system-improvement-log.md

Open `clients/system-improvement-log.md` (inside your `clients/` folder, never in the playbook's own folder; if it does not exist yet, create it there with the heading `# System Improvement Log`).
Append this entry:

```markdown
---
## {{snapshot_date}} — SOP-5 — {{domain}} — Month {{month_number}}

**Content plan:** [n] pieces planned, [n] approved, [n] deferred, [n] revision needed
**Word count delivered:** [total] vs budget ([package] = [budget])
**Language:** {{language}}

**Review outcomes:**
[For each piece: "APPROVED / REVISED / DEFERRED — [one sentence on outcome]"]

**Brand voice quality:**
[Overall assessment across this month's content — any drift patterns noticed?]

**Content plan accuracy:**
[Were briefs in S0C specific enough? Any pieces that needed significant rework?]

**Suggestions for improvement:**
[Any prompt, brief format, or review process changes worth considering]
If none: "None at this time."

**Overall run quality:** Clean / Minor issues / Major issues
```

---

### 4 — Operator Notification

Deliver this summary:

---

**✅ SOP-5 Complete — {{client_name}} ({{domain}}) — {{month_year}}**

**Month:** {{month_number}} | **Package:** {{package}} | **Language:** {{language}}

**Content approved:**
- [list each approved piece with filename]

**Deferred to next month:** [list or "None"]

**Revisions pending:** [list or "None — all pieces approved"]

**Assets produced:**
- [list: meta descriptions / GBP description / llms.txt / author schema / case studies — whichever ran]

**Next step:** Run `sop6-task.md` for {{domain}}.
Input: all files in `clients/{{domain}}/sop5-content/approved/`

---

*sop5-task.md — Ranktiva SEO Playbook — Base v1.0*

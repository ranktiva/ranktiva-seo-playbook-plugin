# sop4-task.md
### Ranktiva SEO Playbook — Claude Task File
### SOP-4: SEO Strategy Generation
### Version: Base v1.1.0

> Runs after SOP-3 S5B is complete and "SOP-4 Cleared" is confirmed.
> No live data calls — reads from sop1-dfso/, sop2-analytics/, sop3-onpage/, client-onboarding.md, and the agency file only.
> Produces 11 strategy section files, ONE self-contained HTML strategy report (English, plus the secondary language behind a toggle when set for this client; inline-SVG charts, white-labelled), an internal operator-notes.md file, and three living memory files.
> No .docx output — the report is a single self-contained .html file the agency opens locally or publishes.
> On Month 1 only: also creates strategy.md, site-intelligence.md, and kpi-tracker.md in the client root.

---

**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.

## CONNECTION

MCP connections active for this task:
- **Files:** read and write the local playbook folder (kept in sync by Google Drive for desktop). Never edit files through a Google Drive connector.

No DataForSEO. No Google-data connection calls. All data comes from previously saved output files.

---

## CLIENT-FACING OUTPUT RULES — apply to every word in the strategy document

The strategy report (a single `.html` file — English, plus the secondary language behind a
toggle when set for this client) is delivered to the END CLIENT through the
agency. It is a white-label document. The following rules govern what may appear in
it. They override any wording suggested elsewhere in this task file. (These rules
apply to the DELIVERED DOCUMENT only — not to this task file's internal instructions,
your logs, or the operator-notes file.)

**1. White-label identity.**
- Cover page: "Prepared by: {{agency_display_name}}" and "For: {{client_name}}".
- Footer: "{{agency_display_name}}" — never the fulfilment provider.
- The fulfilment provider ({{provider_name}}) must NOT appear anywhere — not on the
  cover, footer, headers, metadata, or body. Honour `{{agency_report_notes}}`.

**2. Never name internal vendors or tools.** In the client document, replace:
- "DataForSEO" → "our SEO platform" (or "SEO tool")
- "DataForSEO + GSC" → "SEO tool + GSC"
- "GSC via Windsor.ai" → "GSC"
- "Windsor.ai" → omit entirely (the data is "GSC", "GA4", or "GBP")
- "Respira" / "InstaWP" → omit (say "your website" / "WordPress")
- "GSC via the Google Search Console API" / "Google Search Console API" / "GSC API" → "GSC"
- "GA4 API" → "GA4"
- Raw GA4 property IDs and GSC site URLs → omit entirely; they are internal identifiers and never appear in the client document
- Google's own products the client owns may be named: GSC, GA4, GBP, Google Maps.
- Any data-source/attribution column in a client table uses these client-safe labels
  only — never the vendor names.

**3. Never expose internal process.** The client does not know our SOPs or file
system. In the client document, do NOT mention: "SOP-1/2/3/4", "S5A/S5B", step codes,
internal filenames (e.g. `technical-seo.md`, `gsc-index-coverage.md`), "reconciliation",
"preliminary scan", "full crawl pending", or any description of how we collect data.
Where the reasoning matters to the client, explain it in plain terms WITHOUT the
internal reference. Example: instead of "Competitor set per SOP-3 S5B reconciliation
([a large directory site] removed — large directory)", write "We excluded [a large directory site] as
a benchmark because it is a large directory rather than a direct competitor."

**4. No operator to-dos or pending-data notes in the client document.** Anything that
is a task for us or the agency (manual GSC checks, pending data, "verify in dashboard",
crawl decisions) does NOT go in the client strategy. It goes in the separate
operator-notes file (see Step 16). The client document states findings and strategy
in finished form; if a data point is unavailable, either omit it or state the
client-relevant conclusion plainly without flagging the internal gap.

**5. No promises of specific outcomes at specific dates.** The document commits to
DELIVERABLES (what we do this cycle) and sets EXPECTATIONS (what typically follows, as
ranges with the drivers named). It must NEVER promise a specific ranking, position, or
traffic number by a specific date ("first page in 90 days", "X visits by month 3"). The
action-plan section states what we deliver and what to reasonably expect; KPI-section
numbers are labelled targets/forecasts, not guarantees. Where a timeframe appears it
describes when WORK happens, not when a RESULT is guaranteed.

**6. No fear or scare framing.** Do NOT frame the client's situation around threat,
decline, or loss — no market-decline percentages, "traffic could drop X%", "losing N
clients", or catastrophe framing, even when technically supportable. Lead with the
current baseline and the opportunity. State real risks, where they must be stated,
plainly and briefly, never dramatized. (Enforced by review, not the gate.)

**7. No internal-variable or state-code leaks.** Internal classification variables and
codes must NEVER appear in the client document: `site_state` / State A|B|C, raw
`{{package}}` codes, `month_number` as a variable, sprint/step codes, or any
`{{variable}}` token. Render everything in plain client language. (Step 13.5 gate bans
`site_state` and `State A/B/C`.)

**8. Continuation-safe framing — never disown prior work.** For a continuation account
(client handed over from a prior provider), the document must NEVER attribute the
baseline to "not our work", say the numbers "pre-date this engagement", blame or name a
predecessor, or frame it as a fresh start. From the client's side the engagement is
continuous. The INTERNAL rule "do not attribute pre-engagement data to us" governs
internal files and reasoning ONLY — it must never surface as client-facing disowning.
Present the baseline neutrally as the current starting point we measure progress from.
(Step 13.5 gate bans the disowning phrases, in English and in the secondary language.)

**9. Gloss unavoidable jargon.** SEO terms of art the client may not know (canonical,
cannibalization, anchor text, disavow, schema, ETV) get a short plain-language gloss at
first use — a parenthetical in prose, or an inline tooltip/hover where the interactive
tooltip component exists. Never let an internal code or unexplained term of art carry
meaning alone. Respect per-client reading-level overrides in the client's rules file
(e.g. a client who reads SEO fluently needs lighter glossing).

**Collect-as-you-go:** While writing each section, whenever you would have written an
internal note, pending flag, or manual-check item, do NOT put it in the section file.
Instead append it to an in-memory OPERATOR NOTES list with the section name. Step 16
writes these to the operator-notes file.

---

## INPUTS REQUIRED BEFORE STARTING

**⛔ HARD STOP — Gate 1 enforcement (run this check before anything else):**
1. Read `clients/{{domain}}/sop3-onpage/reconciliation-summary-{{month_year}}.md` from the local project folder
2. If the file does not exist → STOP immediately. Output: "GATE 1 BLOCKED — reconciliation-summary-{{month_year}}.md not found. S5B has not been completed. SOP-4 cannot run until the file exists and contains 'SOP-4 Cleared'. Notify operator." Do not proceed.
3. If the file exists but does not contain the exact string `SOP-4 Cleared` → STOP immediately. Output: "GATE 1 BLOCKED — reconciliation-summary-{{month_year}}.md found but 'SOP-4 Cleared' confirmation is absent. Review the file and re-run S5B if needed. SOP-4 cannot proceed." Do not proceed.
4. Only if the exact string `SOP-4 Cleared` is present in the file → continue to the checklist below.

This check is not optional and cannot be waived by operator instruction. Past verbal confirmation, informal feedback, or a prior session's work does not substitute for this file check.

Confirm the following before proceeding:

- [ ] `clients/{{domain}}/CLIENT-RULES-AND-DECISIONS.md` — read in full; hard rules and committed scope held as binding (read FIRST — see STEP 0)
- [ ] `clients/{{domain}}/client-inputs/` — every file read; committed scope for this cycle noted
- [ ] `clients/{{domain}}/client-onboarding.md` — fully populated
- [ ] `clients/{{domain}}/sop3-onpage/reconciliation-summary-{{month_year}}.md` — exists AND contains the exact string "SOP-4 Cleared" (confirmed by hard stop above)
- [ ] `clients/{{domain}}/sop1-dfso/` — all SOP-1 output files present
- [ ] `clients/{{domain}}/sop2-analytics/` — all SOP-2 output files present
- [ ] `clients/{{domain}}/sop3-onpage/` — s0 through s4 files present

---

## STEP 0 — Load Client and Agency Variables

**⛔ FIRST — read the client's standing rules and inputs (mandatory, before producing anything).**
Before building any strategy, read `clients/{{domain}}/CLIENT-RULES-AND-DECISIONS.md` in full and
EVERY file in `clients/{{domain}}/client-inputs/` (both created and maintained by onboarding-task.md).
Treat the hard rules and committed instructions as BINDING — every section of the strategy and the
delivered report must reflect the client's committed instructions. Where a client rule conflicts with a
default in this task file, the client rule wins, UNLESS it conflicts with a hard gate, a
factual/verification requirement, or the CANONICAL NAP — then STOP and flag the operator rather than
guess. If `CLIENT-RULES-AND-DECISIONS.md` is missing, note it in OPERATOR NOTES and continue from
client-onboarding.md, but flag that onboarding did not seed the rules file. (This is separate from the
Gate-1 hard stop above, which still runs first.)

Read `clients/{{domain}}/client-onboarding.md` in full. Extract and hold in memory:

| Variable | Used in |
|---|---|
| `{{domain}}` | All prompts — output paths and prompt context |
| `{{client_name}}` | Report cover/header — the "For:" name |
| `{{contact_name}}` | Report cover/header — alternate "For:" name |
| `{{business_type}}` | All strategy prompts |
| `{{target_country}}` | P2, P3 context |
| `{{package}}` → `{{pkg.*}}` | P3, P6, P8, P9, P10 scope calibration — values from packages.md (HARD STOP if the package is not found) |
| `{{provider_name}}` | From `business-profile.md` — your own business name; used only to keep it OUT of client-facing output |
| `{{language_pack}}` · `{{report_language}}` · `{{secondary_language}}` | Decide `{{report_l2}}`, whether the HTML report carries a secondary-language version (see conditional steps) |
| `{{local_seo}}` | Controls P7 — skip if no |
| `{{city}}` | P7 — local SEO plan |
| `{{agency_id}}` | Identifies the agency file to load (below) |
| `{{month_number}}` | Auto-calculated |

**Then load the agency file — REQUIRED for white-label branding:**
Read `clients/agencies/agency-{{agency_id}}.md` in full. Extract:

| Variable | Used in |
|---|---|
| `{{agency_display_name}}` | Cover page "Prepared by:" name; footer |
| `{{agency_website}}` | Cover page / footer if needed |
| `{{agency_report_notes}}` | Standing white-label rules (e.g. no mention of the fulfilment provider) |
| `{{agency_primary_colour}}` | Step 13 HTML report `--blue` (headers, section bands). Stored as hex WITHOUT `#`; prefix `#` in CSS |
| `{{agency_secondary_colour}}` | Step 13 HTML report `--orange` (key metrics, callouts). Stored as hex WITHOUT `#`; prefix `#` in CSS |
| `{{agency_logo}}` | Report cover/header logo, embedded as a base64 data URI (file in `clients/agencies/`), or `none` (the agency name is shown as text) |
| `{{agency_tagline}}` | Report footer |

If `clients/agencies/agency-{{agency_id}}.md` cannot be found: stop and notify the operator.
Do NOT proceed and do NOT fall back to any default provider name. The client document
must never be built without the agency's white-label identity loaded.

**Auto-calculate:**
- `{{snapshot_date}}` = today's date (YYYY-MM-DD)
- `{{month_number}}` = calculate as follows:
  - Count the number of complete calendar months between `{{project_start_month}}` and the current month.
  - ⚠️ `project_start_month` = the month the client's first monthly run starts (the first `CYCLE STARTED` line in `cycle-log.md`), normally the onboarding month. It is NOT a later month picked for convenience. If in doubt: check `client-onboarding.md` and correct it before continuing.
  - **Edge case rule:** If fewer than 30 days have elapsed since the project start date, `{{month_number}}` = 1 regardless of calendar month boundaries. This prevents a project started on the last day of a month from incorrectly calculating as Month 2 on the first days of the following month.
  - Example: project started 2026-05-31, run date 2026-06-02 → 2 days elapsed → Month 1.
  - Example: project started 2026-05-01, run date 2026-06-02 → 32 days elapsed → Month 2.

> 🔍 **Sanity check:** Log: `month_number = {{month_number}}` (project_start_month: `{{project_start_month}}`, run date: `{{snapshot_date}}`). If this looks wrong — e.g. Month 2 on a first run — STOP. Correct `project_start_month` in `client-onboarding.md` before continuing.
- `{{month_year}}` = current month-year slug (e.g. `june-2026`)

**Determine conditional steps:**
- `{{local_seo}}` = yes → run P7 normally
- `{{local_seo}}` = no → skip P7 data prompts; create a `p7-local-seo-plan.md` placeholder
- **Secondary report language** `{{report_l2}}` = `{{secondary_language}}` when `{{secondary_language}}` ≠ none AND
  (`{{language_pack}}` = `{{secondary_language}}` OR `{{report_language}}` = `{{secondary_language}}`); otherwise `none`.
- `{{report_l2}}` ≠ none → the HTML report carries English plus a full `{{report_l2}}` version behind a toggle and
  opens in `{{report_language}}`. Load `language-packs/{{report_l2}}/` (locale, labels, writing-standards); missing → HARD STOP.
- `{{report_l2}}` = none → the HTML report is English-only; no language toggle.

**Determine run mode:**
The master-runner passes the mode: `first-build` (Month 1) or `quarterly` (a quarter-boundary month — months 4, 7, 10…). If no mode is passed, derive it: `first-build` when `{{month_number}} == 1`; `quarterly` when `{{month_number}} > 1` AND `({{month_number}} − 1) mod 3 == 0`. Hold as `{{sop4_mode}}`.
- `first-build` → build the strategy fresh from the current SOP-1/2/3 data (the existing flow: P1–P11 → STEP 13 client HTML → STEP 15 creates strategy.md). No reconciliation, no merge.
- `quarterly` → regenerate P1–P11 from the fresh Phase-1 SOP-1/2/3 data, SKIP the client HTML (STEP 13), run STEP 14 (Quarterly Reconciliation) to cross the regenerated strategy against 3 months of history and produce the reconciliation summary for the Strategy Approval Gate, then — only after the `Strategy approved…` resume — MERGE the approved adjustments into the existing strategy.md (STEP 15, path 15-Q). See STEP 14 and STEP 15.
Also derive, for quarterly mode: `{{quarter_number}}` = ( `{{month_number}}` − 1 ) / 3 (integer — Month 4 → Q1, 7 → Q2, 10 → Q3…).

**Determine keyword file to use:**
Check which exists:
- `clients/{{domain}}/sop1-dfso/keywords-established.md` — use if present
- `clients/{{domain}}/sop1-dfso/keywords-prospecting.md` — use if established not present
Hold the correct filename in memory as `{{keywords_file}}`.

**Create output folder if needed:** `clients/{{domain}}/sop4-strategy/`

**Set output path:** `clients/{{domain}}/sop4-strategy/`

Log: `SOP-4 started — {{domain}} — {{snapshot_date}} — Month {{month_number}} — Package: {{package}}`


**OVERLAY HOOK `H4-strategy` (site type — strategy architecture):** if `{{site_type}}` ≠ `none`, read section `H4-strategy` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.

**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.

---

## STEP 1 — P1: Current State Assessment

**Read before running:**
- `clients/{{domain}}/BASELINE-SNAPSHOT.md`
- `clients/{{domain}}/sop1-dfso/domain-health.md`
- `clients/{{domain}}/sop2-analytics/gsc-performance-overview.md`

```
You are writing Section 1 of an SEO strategy document.
Client domain: {{domain}}
Business type: {{business_type}}
Date: {{snapshot_date}}

All attached files have been read. If any file is marked PENDING or has no data,
note the data gap and use industry benchmarks for this business type instead.

Write a Current State Assessment covering:

1. Authority snapshot
   Domain Rank (DR), Estimated organic traffic (ETV), total referring domains,
   total backlinks. Interpret what these numbers mean for a site of this type and age.

2. Organic traffic snapshot
   Estimated monthly organic traffic, total organic keywords,
   traffic trend (growing / declining / flat).
   (Internal: ETV history is capped at 6 months; supplement with DR trend from
   the backlinks timeseries. Do NOT name the data vendor in the document — see
   CLIENT-FACING OUTPUT RULES. Any source label in the document is "SEO tool",
   "GSC", or "GA4".)
   GSC total clicks and impressions if available.

3. Technical health snapshot
   On-page scores and top 3 technical issues flagged.
   (Internal: if the technical data covers only a sample of pages, do NOT say
   "preliminary scan" or "full crawl pending" in the client document. State the
   confirmed issues plainly. Record the sample-coverage caveat and any full-crawl
   recommendation in the OPERATOR NOTES list, not in the section.)
   GSC index coverage summary only if available; if not, omit silently.

4. Keyword footprint
   Keywords in top 3 / top 10 / top 20. Position distribution.
   What this tells us about the site's current Google visibility.

5. Overall verdict
   One paragraph: is this site in good shape, needs work, or starting from scratch?
   What is the single biggest opportunity?

Format: professional SEO strategy prose with sub-headers.
Include a data table for key metrics.
Tone: direct, analytical, agency-grade. This section IS delivered to the client — apply the CLIENT-FACING OUTPUT RULES (white-label, no vendor names, no SOP/internal references, no operator notes). Language: English.
```

**Save as:** `clients/{{domain}}/sop4-strategy/p1-current-state.md`

---

## STEP 2 — P2: Business & Competitive Context

**Read before running:**
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/sop1-dfso/competitors.md`
- `clients/{{domain}}/sop3-onpage/reconciliation-summary-{{month_year}}.md`
- `clients/{{domain}}/sop1-dfso/local-seo.md` (or note as not applicable)

```
You are writing Section 2 of an SEO strategy document.
Client domain: {{domain}}
Business type: {{business_type}}
Date: {{snapshot_date}}

All attached files have been read.

Write a Business and Competitive Context section covering:

1. Business profile
   Who the client is, what they offer, their USP, service area,
   target audience, and any future plans mentioned in onboarding.
   What makes this business differentiated from competitors.

2. SEO implications of the business model
   Based on the business type, explain what kind of SEO strategy is appropriate.

3. Competitive landscape
   Who the top organic competitors are. Competitor benchmark table:
   Domain Rank (DR), ETV, keywords vs the client.
   Identify 2–3 specific competitive gaps we can exploit.
   (Internal: compare all competitors on the same tool baseline; do NOT name the
   vendor in the document. If DR / referring-domain values are missing for a
   competitor in the source data, do NOT show a blank or a dash with no context in
   the client document — either omit that competitor's authority row, or note in
   plain client language that the competitor is confirmed present in search results
   for core terms even where full authority metrics weren't available. Record the
   missing-data fact in the OPERATOR NOTES list.)

   ⛔ COMPETITOR BENCHMARKING RULE — apply before building the table:
   Read reconciliation-summary-{{month_year}}.md. Identify any domains the agency
   flagged as not valid benchmarks (directories, portals, large institutes, aggregators,
   or businesses not comparable in model or scale to this client). These domains MUST
   NOT appear as benchmark rows in the competitor table. They may be mentioned in prose
   as "present in search results for core terms" — but never as a DR/authority gap the
   client is expected to close. Only businesses of comparable model and scale to the
   client belong in the benchmark table. If the reconciliation-summary contains no
   competitor exclusions, apply the system default: any domain that is a directory,
   aggregator, or multi-location chain is SERP context only — not a benchmark.
   Record all excluded domains in the OPERATOR NOTES list with the reason for exclusion.

4. Content gap summary
   What topics and content types competitors cover that the client does not.
   Where is the most accessible opportunity?

5. Strategic positioning statement
   One paragraph defining how this client should position themselves
   in search relative to competitors. Be specific to their niche.

Format: professional SEO strategy prose with sub-headers.
Include a competitor benchmark table.
Tone: direct, analytical. This section IS delivered to the client — apply the CLIENT-FACING OUTPUT RULES (white-label, no vendor names, no SOP/internal references, no operator notes). Language: English.
```

**Save as:** `clients/{{domain}}/sop4-strategy/p2-business-context.md`

---

## STEP 3 — P3: Keyword Strategy

**Read before running:**
- `clients/{{domain}}/sop1-dfso/{{keywords_file}}`
- `clients/{{domain}}/sop2-analytics/gsc-keyword-performance.md`
- `clients/{{domain}}/sop1-dfso/local-seo.md` (if local)
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/sop3-onpage/reconciliation-summary-{{month_year}}.md`

```
You are writing Section 3 of an SEO strategy document.
Client domain: {{domain}}
Business type: {{business_type}}
Date: {{snapshot_date}}
Package: {{package}}

All attached files have been read.

Read reconciliation-summary-{{month_year}}.md before building the keyword clusters.
Apply any keyword exclusions, intent reclassifications, or strategic directions the
agency specified. These override the raw source data.

Write a Keyword Strategy section covering:

1. Keyword clusters
   Organise all keywords into clusters by topic and intent. For each cluster:
   - Cluster name and topic
   - Intent (informational / commercial / transactional / local)
   - Top 5 keywords with volume and difficulty
   - Strategic priority (High / Medium / Low)
   - Recommended page type to target this cluster
   - Cluster architecture: designate a pillar page per cluster plus its supporting pages and how they interlink (pillar ↔ support). Prioritise within a cluster by the best volume-to-winnability ratio, not raw volume alone.

   CLUSTER PRIORITY RULE — if `{{local_seo}}` = yes:
   The highest-priority clusters must be geo-specific and purchase-intent terms
   (city + service type, practitioner type + location). These are the terms with
   the highest conversion probability and must be listed and treated as Group A
   priority. Generic national terms with lower purchase intent are secondary.
   Within local clusters, include both service-type terms (e.g. "[service] in [city]")
   and practitioner-type terms (e.g. "[practitioner title] in [city]") —
   these reflect different but equally valid purchase-intent searcher patterns
   and each maps to its own page or GBP target.

2. Quick wins
   Keywords currently ranking in positions 5–20 with decent volume.
   List top 10 with current position and opportunity.
   Also factor in the SERP-feature gap data from the keyword research (internal
   source file — do NOT name it in the document). Any keyword with an active
   featured snippet, people-also-ask, local pack, or AI overview signal is a
   high-priority quick win.

3. Low-competition opportunities
   Keywords with KD under 20 and meaningful volume.
   Note: KD may show as — for low-traffic or smaller-language market keywords —
   use ETV and position as primary signals where KD is unavailable.
   Volume is the keyword volume already in the source data (primary signal; internal: Labs `keyword_overview` for the client's location and language — the same figure Google Ads returns). If a term has no volume in the source, mark it PENDING and lean on ETV/position — never write 0 or an estimate.

4. Local keyword map (if local business)
   City and region-specific keyword clusters.
   Map each to a page type (homepage, service page, GBP).

5. Keyword-to-page assignment
   Table mapping each cluster to either an existing page (to optimise)
   or a new page (to create).
   Include primary and secondary keyword per page.
   DE-CANNIBALIZATION RULE — when two or more existing or planned pages target the
   same intent/cluster (cannibalization), resolve DIFFERENTIATE-FIRST: check demand —
   if distinct, demand-backed long-tails exist for each, assign each page its own
   differentiated primary intent so they stop competing. Only where NO distinct demand
   exists to separate them, consolidate — via canonical + internal linking (or a pillar
   page), NEVER a 301, consistent with the standing high-bar rule (default keep-and-
   improve; a 301/merge is consequential, needs explicit per-item justification and
   approval, never a routine step). Verify demand with real search-volume data before
   deciding; never consolidate pages that hold independent demand.

Package scope: {{package}}
Scope to {{pkg.pieces_per_month}} pages/posts per month ({{pkg.monthly_word_budget}}-word budget). Flag clusters as Month 1–6 vs Future.

Format: prose intro then structured tables per cluster.
Tone: direct, analytical. This section IS delivered to the client — apply the CLIENT-FACING OUTPUT RULES (white-label, no vendor names, no SOP/internal references, no operator notes). Language: English.
```

**Save as:** `clients/{{domain}}/sop4-strategy/p3-keyword-strategy.md`

---

## STEP 4 — P4: Technical SEO Priorities

**Read before running:**
- `clients/{{domain}}/sop1-dfso/technical-seo.md`
- `clients/{{domain}}/sop2-analytics/gsc-index-coverage.md`
- `clients/{{domain}}/sop3-onpage/s4-schema-ai-readiness-summary.md`
- `clients/{{domain}}/sop3-onpage/reconciliation-summary-{{month_year}}.md`

```
You are writing Section 4 of an SEO strategy document.
Client domain: {{domain}}
Business type: {{business_type}}
Date: {{snapshot_date}}

All attached technical audit files have been read.
If any file is PENDING, base recommendations on best practice.

Write a Technical SEO Priorities section covering:

1. Technical health overview
   2–3 sentence summary of the site's technical state.
   Is it blocking rankings or just suboptimal?

2. Priority technical fixes (max 10)
   Ranked table of the most impactful technical issues. For each:
   - Issue name
   - Impact on rankings (High / Medium / Low)
   - Effort to fix (Easy / Medium / Complex)
   - Specific recommendation (what exactly to do)
   - Where applied (WordPress admin / Yoast / RankMath / theme / GSC) — use only
     client-safe destinations; do NOT name internal SEO data vendors in this column.

   ⛔ HEADING HIERARCHY RULE — apply before building the fixes table:
   Read reconciliation-summary-{{month_year}}.md. If the agency expanded or merged
   heading hierarchy issues (missing H1, multiple H1s, H2/H3 disorder, heading tag
   misuse across templates or archive pages), treat all heading hierarchy problems
   as a single consolidated priority item in the table — not split into separate rows
   by symptom. The consolidated item's scope must reflect the full extent the agency
   defined: if the reconciliation-summary says to address all heading levels across
   all pages, the recommendation must say so. Do not narrow the scope back to only
   the specific pages or H-levels visible in the source data files.
   If the reconciliation-summary contains no heading hierarchy guidance, apply the
   system default: list missing H1 and multiple H1 issues separately only if they
   affect different page types; otherwise consolidate.

3. Schema implementation plan
   Based on the schema & AI-readiness findings:
   list every schema type to add, which page it goes on,
   and minimum required properties.

4. Index coverage actions
   Pages to de-index, canonicalise, or submit to GSC.
   Any crawl budget issues to address.
   (Internal: if exact index counts require a manual GSC check, do NOT write that
   instruction into the client document — record it in the OPERATOR NOTES list and
   state only the client-relevant action here.)

5. Full crawl status — INTERNAL ONLY, do NOT write into the client document.
   If the technical data covers only a sample of pages, record in the OPERATOR NOTES
   list that a full site crawl should be run before the next cycle to complete the
   technical picture. The client document must NOT mention "preliminary scan",
   "full crawl pending", sample sizes, internal filenames, or any data vendor.

INTERNAL TOOL CONSTRAINT (governs what you recommend; the vendor names here are for
YOUR reasoning and must be concealed in the document per CLIENT-FACING OUTPUT RULES):
Only recommend tools from the active stack:
- our SEO platform (internal: DataForSEO) — SEO data, crawls, keyword/backlink research
- GA4 / GSC / GBP — the client's own Google properties (internal source: the Google-data connection in connectors.md)
- Google Search Console (manual operator check) — index coverage, CWV
- Google PageSpeed Insights (manual operator check) — Core Web Vitals
- WordPress admin / Yoast / RankMath / Elementor — on-site implementation
- our WordPress connection (internal: Respira) — direct-on-live, snapshot-backed execution

Do NOT recommend Screaming Frog, Ahrefs, SEMrush, Moz, or any other external
third-party tools. If a full site crawl capability is needed, route it internally
through our SEO platform — never to an external tool, and never named in the document.

Format: prose overview then prioritised fixes table.
Rank by impact first, then effort.
Tone: direct, actionable. Client-facing language (this section IS delivered to the
client) — apply the CLIENT-FACING OUTPUT RULES. Language: English.
```

**Save as:** `clients/{{domain}}/sop4-strategy/p4-technical-seo.md`

---

## STEP 5 — P5: On-Page Optimisation Plan

**Read before running:**
- `clients/{{domain}}/sop3-onpage/s2-homepage-audit.md`
- `clients/{{domain}}/sop3-onpage/s4-schema-ai-readiness-summary.md`
- `clients/{{domain}}/sop2-analytics/gsc-page-performance.md`
- `clients/{{domain}}/sop4-strategy/p3-keyword-strategy.md`

```
You are writing Section 5 of an SEO strategy document.
Client domain: {{domain}}
Business type: {{business_type}}
Date: {{snapshot_date}}

All attached files have been read.

Write an On-Page Optimisation Plan covering:

1. On-page issues summary
   Brief overview of the most common issues found across the audited pages.
   How many pages are affected? What are the most critical gaps?

2. Homepage optimisation brief
   Based on s2-homepage-audit.md, specific recommendations:
   - Recommended title tag (write the actual suggested text)
   - Recommended meta description (write the actual text)
   - H1 recommendation (write the actual text)
   - Content additions needed
   - Internal linking improvements
   - Schema to add (with minimum properties)

3. Key pages optimisation table
   For each page identified in the keyword strategy (P3):
   - Page URL
   - Current title tag (fetch and show the actual existing text — do not describe the issue, show the tag)
   - Issue with current title tag (if any)
   - Recommended new title tag
   - Primary keyword to target
   - Content action (rewrite / expand / create new)
   - Schema to add

   TITLE TAG RULES — apply to every recommended title tag in this section:
   (a) Separator: always use | (pipe) between elements. Never use – (hyphen/dash)
       or : (colon) as a separator. Every title in this document must be consistent.
   (b) Marketing hook: every recommended title must include a distinctive, specific
       element that goes beyond restating the primary keyword — a benefit, a
       differentiator, a unique qualifier, or an audience signal. Do not write two
       variants of the same keyword phrase as the full title. The title must give a
       searcher a reason to click beyond keyword relevance alone.
   (c) Brand name: include the brand name at the end of every title, separated by |.

4. Internal linking strategy
   Which pages should link to which, and with what anchor text.
   Focus on isolated pages (low internal links) and strong pages
   (high referring domains) that can pass link equity.

5. WordPress / plugin recommendations
   Based on CMS detection from the audit, specific Yoast, RankMath,
   or theme-level settings to configure.

INTERNAL TOOL CONSTRAINT (governs your reasoning; conceal vendor names in the output
per CLIENT-FACING OUTPUT RULES): only recommend tools from the active stack —
our SEO platform (internal: DataForSEO), the client's GA4/GSC/GBP (internal: the Google-data connection in connectors.md),
GSC manual check, WordPress admin, Yoast, RankMath, Elementor, our WordPress connection (internal: Respira). Do not recommend
Screaming Frog or any external third-party tools. In the document, WordPress-side
destinations (Yoast, RankMath, theme) may be named; never name the WordPress connection (Respira); data vendors may NOT.

Format: prose overview then page-level tables.
Write actual suggested title tags and meta descriptions.
Tone: direct, actionable. This section IS delivered to the client — apply the CLIENT-FACING OUTPUT RULES (white-label, no vendor names, no SOP/internal references, no operator notes). Language: English.
```

**Save as:** `clients/{{domain}}/sop4-strategy/p5-onpage-plan.md`

---

## STEP 6 — P6: Content Strategy

**Read before running:**
- `clients/{{domain}}/sop1-dfso/content-analysis.md`
- `clients/{{domain}}/sop1-dfso/{{keywords_file}}`
- `clients/{{domain}}/sop1-dfso/competitors.md`
- `clients/{{domain}}/client-onboarding.md`
- `clients/{{domain}}/sop3-onpage/reconciliation-summary-{{month_year}}.md`

```
You are writing Section 6 of an SEO strategy document.
Client domain: {{domain}}
Business type: {{business_type}}
Date: {{snapshot_date}}
Package: {{package}}

All attached files have been read.

Write a Content Strategy section covering:

1. Existing content assessment
   Which pages are performing well (maintain or expand)?
   Which are declining (refresh)?
   Which have no traffic (consolidate or delete)?

   ⛔ PRODUCT PAGE RULE — apply if the client has eCommerce or product pages:
   "Performing well" is not sufficient grounds to exclude a product page from the
   content calendar. For every product page, assess independently:
   (a) content depth — is the copy thin (under 200 words)?
   (b) copy quality — does it lead with experience/benefit or just technical specs?
   (c) schema completeness — is Product, AggregateRating, and FAQPage schema present?
   Any product page failing on any of (a), (b), or (c) must appear in the content
   calendar as an explicit work item labelled Rebuild, Refresh, or Optimise — never
   left as "maintain" without a scheduled action. A product page with thin content
   and missing schema is not performing well by SEO standards, regardless of its
   current click volume.

2. Content gap opportunities
   Top 10 content topics the client is missing. For each:
   - Topic / title idea
   - Content type (blog post / service page / FAQ / guide)
   - Target keyword and volume
   - Strategic reason (competitor covers it / high intent / common niche question)
   - Topical-authority map: group these gaps and the P3 clusters into a few pillar topics, each with its supporting sub-topics, so the site builds depth on a handful of themes rather than scattered one-offs. Map each pillar to a pillar page + supporting pages and note the internal links between them. Seed from the keyword clusters and the keyword-ideas data in the source files; where that data is absent, build the map from the clusters alone and note the gap. If {{pkg.advanced_aeo_checks}} = yes: expand each pillar into its query fan-out (the full sub-question set) for deeper coverage.

3. Content calendar (6 months)
   Prioritised plan in three 2-month blocks:

   FOUNDATION (months 1–2): service pages, local pages, core evergreen content.
   Commercial keywords. Unblocks and immediately improves rankings.

   GROWTH (months 3–4): informational content, FAQ pages, blog posts.
   Informational keyword clusters.

   AUTHORITY (months 5–6): in-depth guides, comparison content,
   longer-tail and competitive keywords.

   For each piece include: title, type, keyword, volume, intent,
   estimated effort (hours), priority, estimated word count.
   Seasonality: where a keyword's `monthly_searches` series in the source data shows a clear seasonal peak, schedule its piece to publish ahead of that peak. Use the `monthly_searches` array (and the deeper `historical_keyword_data` series where the 12-month array is thin) — do NOT use Google or DataForSEO Trends for seasonal timing (verified noisy/sparse for smaller markets and languages, 2026-09-21). If no clear monthly signal exists, keep the piece in its priority-ordered slot — never invent a seasonal peak.

4. Digital content and product opportunities
   Any digital products or formats the client mentioned in onboarding
   (guides, webinars, downloadable resources) to factor into strategy.

5. Content production notes
   Language, tone, or format guidelines specific to this business.
   - E-E-A-T signals (every substantive piece): a named author with a real byline, author credentials or bio, outbound citations to authoritative sources, and a visible published/updated date. Weight these heavily for YMYL topics (health, finance, legal). Add author/credential/about content to the plan where the site lacks it.
   - Citation-worthiness (directional): where it fits naturally, give each piece a clear citable claim, a relevant statistic, and a quotable line — the elements AI engines and other sites lift. Not a quota; no forced figures.
   - Focus over bloat: prefer focused, single-intent pieces over bloated catch-all pages that dilute the topic and are hard to extract a clean answer from.
   Package content budget:
   {{package}}: {{pkg.monthly_word_budget}} words/month = {{pkg.pieces_per_month}} pieces
   Add estimated word count to every calendar item.

Format: prose overview then content calendar table.
Tone: direct, strategic. This section IS delivered to the client — apply the CLIENT-FACING OUTPUT RULES (white-label, no vendor names, no SOP/internal references, no operator notes). Language: English.
```

**Save as:** `clients/{{domain}}/sop4-strategy/p6-content-strategy.md`

---

## STEP 7 — P7: Local SEO & GBP Plan

*(Skip data queries if `{{local_seo}}` = no — create placeholder file and proceed to Step 8)*

**If `{{local_seo}}` = no:**
Create file with content: `NOT APPLICABLE — non-local client ({{domain}})`
Save as `clients/{{domain}}/sop4-strategy/p7-local-seo-plan.md` and proceed to Step 8.

**If `{{local_seo}}` = yes — read before running:**
- `clients/{{domain}}/sop1-dfso/local-seo.md`
- `clients/{{domain}}/sop2-analytics/gbp-visibility-actions.md`
- `clients/{{domain}}/sop2-analytics/gbp-search-terms.md`
- `clients/{{domain}}/sop2-analytics/gbp-reputation-reviews.md`
- `clients/{{domain}}/client-onboarding.md`

```
You are writing Section 7 of an SEO strategy document.
Client domain: {{domain}}
Business type: {{business_type}}
City: {{city}}
Date: {{snapshot_date}}

All attached files have been read.
If GBP files are PENDING, base recommendations on best practice for this business type.

Write a Local SEO and GBP Plan covering:

1. Local SEO current state
   How visible is the client in local search currently?
   GBP impressions, discovery vs direct split, call clicks and direction trends.

2. Google Business Profile optimisation checklist
   Specific GBP improvements needed:
   - Business name, categories, and attributes
   - Description (write a suggested optimised description — actual text)
   - Services list: write out the complete list of services to add in the
     client's language, using the exact service names that should appear in GBP
   - Photos (quantity and type needed)
   - Posts strategy: provide a specific post-by-post schedule for months 1–2.
     For each week specify: post topic, content angle, and call to action.
     Do not describe content types in general — write the actual schedule.
   - No Q&A: Google has retired Questions & Answers on Business Profiles. Do not write Q&A pairs and
     do not recommend a Q&A section.
   - Google Maps link (flag if not connected)

3. Local keyword priorities
   Top local keywords by city and service type.
   Which keywords targeted on GBP vs website.

4. Local content plan
   City or area-specific pages or content to create.

5. Review and reputation strategy
   Current review count and rating.
   Target review count and rating at 6 months.
   Strategy for generating reviews (ethical methods only).
   Response policy for negative reviews.

6. Local citation and directory strategy
   Top 5–10 local directories and professional associations
   relevant to this business type and country.

Format: prose overview then checklists and tables.
Tone: direct, actionable. This section IS delivered to the client — apply the CLIENT-FACING OUTPUT RULES (white-label, no vendor names, no SOP/internal references, no operator notes). Language: English.
```

**Save as:** `clients/{{domain}}/sop4-strategy/p7-local-seo-plan.md`

---

## STEP 8 — P8: Link Building Strategy

**Read before running:**
- `clients/{{domain}}/sop1-dfso/backlinks.md`
- `clients/{{domain}}/sop1-dfso/competitors.md`
- `clients/{{domain}}/sop1-dfso/domain-health.md`

```
You are writing Section 8 of an SEO strategy document.
Client domain: {{domain}}
Business type: {{business_type}}
Date: {{snapshot_date}}

All attached files have been read.

Write a Link Building Strategy section covering:

1. Current backlink profile summary
   Domain Rank (DR), total referring domains, link quality assessment.
   Flag any referring domains with a spam score above 60
   (internal: this is the SEO tool's spam-score threshold — recommend formal disavow
   only if Google signals a manual penalty; do NOT name the data vendor or its internal
   metric field names in the document).
   New vs lost link velocity from the link-velocity data.

2. Competitor authority gap
   DR gap between client and top competitors.
   How many referring domains needed to close the gap?
   Is the gap closeable in 12 months?
   Note: DR scales 0–1000 (vs SEMrush AS 0–100).
   A DR of 100–200 is a healthy baseline for a local service site.

   ⛔ COMPETITOR BENCHMARKING RULE — apply the same exclusion logic used in P2:
   Any domain excluded from the P2 benchmark table must also be excluded here.
   Directories, aggregators, portals, and businesses not comparable in model or scale
   to this client must NOT appear as authority gap targets. Include only businesses
   of comparable model and scale. Note excluded domains in prose as SERP context only
   — never as a gap to close. Record all exclusions in the OPERATOR NOTES list.

3. Link building tactics (calibrated to business size)
   Only recommend tactics realistic for this business type.
   For each tactic:
   - Tactic name
   - Effort (Easy / Medium / Hard)
   - Expected links per month
   - How to execute (specific steps)
   Consider: local citations, professional directories,
   guest posts, PR opportunities, complementary business partnerships,
   broken link building, unlinked brand mention outreach.
   Brand mentions & entity signals: treat brand mentions (linked AND unlinked), off-site profiles, citations, and digital-PR placements as an entity-authority play, not just a link tactic — consistent brand presence across the web strengthens how search and AI engines recognise the business as an entity, which supports both ranking and AI visibility. Include a brand-mention / digital-PR line in the tactics table. If {{pkg.link_prospecting}} = yes: a heavier PR and thought-leadership push; otherwise: citations, profiles, and lightweight mention outreach.

4. Quick wins
   Referring domains that link to multiple competitors but not this client.
   Warm outreach prospects.

5. Monthly link building target
   Realistic new referring domains target per month given the
   business size, team capacity, and package.

   PACKAGE VELOCITY CAP — the monthly target must not exceed the package scope:
   {{package}}: {{pkg.new_referring_domains_per_month}} new referring domains per month.
   Free/organic link acquisition (citations, directory listings, unlinked mention
   outreach) may supplement these targets but must be flagged as non-guaranteed —
   do not count them toward the committed monthly target since approval,
   acceptance, or indexing is not within our control.

Format: prose overview then tactics table.
Be realistic — do not recommend tactics requiring a full-time link builder
for a solo practitioner.
Tone: direct, actionable. This section IS delivered to the client — apply the CLIENT-FACING OUTPUT RULES (white-label, no vendor names, no SOP/internal references, no operator notes). Language: English.
```

**Save as:** `clients/{{domain}}/sop4-strategy/p8-link-building.md`

---

## STEP 9 — P9: AI Readiness Recommendations

**Read before running:**
- `clients/{{domain}}/sop3-onpage/s1-site-files-audit.md`
- `clients/{{domain}}/sop3-onpage/s4-schema-ai-readiness-summary.md`

```
You are writing Section 9 of an SEO strategy document.
Client domain: {{domain}}
Business type: {{business_type}}
Date: {{snapshot_date}}

All attached files have been read.

Write an AI Readiness Recommendations section covering:

Framing (state this up front in the section): AI visibility is built on classic search ranking, not separate from it — an AI engine surfaces and cites pages that already rank and are cleanly structured. Treat everything below as amplifying strong SEO, never a substitute for it. A page that does not rank will not be cited.

1. Current AI visibility status
   Accessible to AI crawlers? Which crawlers allowed / blocked in robots.txt?
   Does llms.txt exist and is it well structured?
   Overall AI readiness verdict from the audit.

2. AI crawler access recommendations
   If any important AI crawlers are blocked, which should be unblocked and why.
   GPTBot, ClaudeBot, PerplexityBot, Google-Extended.
   Note: blocking these means being invisible to ChatGPT browsing, Claude search,
   Perplexity, and Google AI Overviews respectively.

   ACTIVE INVITATION RULE: do not treat "not blocked" as sufficient. Recommend
   adding explicit User-agent + Allow: / directives for each major AI crawler
   in robots.txt. Passive permission (absence of a Disallow) is not the same as
   an active crawl invitation. Write the exact robots.txt lines to add in a
   code block. Note: robots.txt is Agency scope (server root — outside WordPress
   integration reach); flag it accordingly in the action table.

3. Bing Webmaster Tools registration
   Registering the site in Bing Webmaster Tools is a standard action for every
   client. Bing's index feeds ChatGPT's browsing capability — being verified and
   indexed in Bing directly improves the site's presence in GPT-generated answers.
   Include this as a Sprint 1 action regardless of whether the site is already
   registered. If registration status is unknown, flag it for the operator to verify.

4. llms.txt implementation plan
   If llms.txt is missing, write a complete template llms.txt for this business.
   Include: business name and description, main services, target audience,
   key pages to surface to AI engines, contact information.
   Follow the llms.txt standard format. Present in a code block.

5. Content structuring for AI citation
   What content formats are most likely to be cited by AI engines?
   Which existing pages should be restructured for better AI citability?
   Structuring directive (directional): the most liftable formats are answer-first passages that open with a direct answer, carrying a clear citable claim, a relevant statistic, and a quotable line where they fit naturally — not a quota or forced figures. Recommend restructuring key pages to lead with the answer.
   If {{pkg.advanced_aeo_checks}} = yes: prioritise this restructuring on mid-ranked pages (roughly positions ~4–15), where structure and AI-citability move the needle most; pages already at #1 gain little, and buried pages need ranking work first. Directional — use the position bands in the source data, not a hard cutoff.

6. Schema for AI understanding
   Which schema types most improve AI engine understanding of this business?
   Map to the schema implementation plan from Section 4 (P4).
   Framing: present schema as an SEO / rich-result / entity-clarity signal that helps engines understand the business — NOT as a lever that makes AI assistants cite the site. Do not promise or imply AI citations from adding schema.

Format: prose overview then action table.
Include complete llms.txt template in a code block.
Tone: forward-looking, practical. This section IS delivered to the client — apply the CLIENT-FACING OUTPUT RULES (white-label, no vendor names, no SOP/internal references, no operator notes). Language: English.
```

**Save as:** `clients/{{domain}}/sop4-strategy/p9-ai-readiness.md`

---

## STEP 10 — P10: 90-Day Action Plan

**Read before running:**
- `clients/{{domain}}/sop4-strategy/p1-current-state.md`
- `clients/{{domain}}/sop4-strategy/p2-business-context.md`
- `clients/{{domain}}/sop4-strategy/p3-keyword-strategy.md`
- `clients/{{domain}}/sop4-strategy/p4-technical-seo.md`
- `clients/{{domain}}/sop4-strategy/p5-onpage-plan.md`
- `clients/{{domain}}/sop4-strategy/p6-content-strategy.md`
- `clients/{{domain}}/sop4-strategy/p7-local-seo-plan.md`
- `clients/{{domain}}/sop4-strategy/p8-link-building.md`
- `clients/{{domain}}/sop4-strategy/p9-ai-readiness.md`

```
You are writing Section 10 of an SEO strategy document.
Client domain: {{domain}}
Business type: {{business_type}}
Date: {{snapshot_date}}
Package: {{package}}

All P1–P9 strategy section files have been read.
Extract every actionable recommendation from all sections.

Write a 90-Day Action Plan in three sprints:

SPRINT 1 — Days 1–30: Foundation
Quick wins, critical technical fixes, GBP setup, homepage optimisation
(one-time foundation task — done once here, not repeated in later months),
baseline content creation. Focus: things that unblock or immediately improve rankings.

SPRINT 2 — Days 31–60: Growth
New content creation, on-page optimisation of key pages, schema implementation,
link building outreach begins, local citation building.
Focus: building the ranking infrastructure.

SPRINT 3 — Days 61–90: Authority
Deeper content, link building follow-up, content promotion,
GSC monitoring and quick-win optimisation based on early data.
Focus: compounding the work from Sprints 1 and 2.

For each task in every sprint include:
- Task name (specific, actionable)
- Section it comes from (Technical / On-Page / Content / Local / Links / AI / GBP)
- Owner (System / Agency / Client) — assign using the OWNERSHIP RULES below
- Estimated effort in hours
- Expected impact (High / Medium / Low)
- Priority rank within the sprint (1 = highest)

OWNERSHIP RULES — assign each task's Owner by what can actually execute it:
- **System** = work delivered through our automation + WordPress connection. Assign
  System to: schema (JSON-LD) deployment, meta description and title-tag edits,
  on-page content edits, internal-link implementation, llms.txt creation and
  configuration via the active SEO plugin, publishing approved content to WordPress
  (draft on live → publish), SEO plugin settings changes (e.g. generator tag removal, sitemap
  enable/disable, llms.txt toggle), GSC data monitoring and position checks (via
  analytics integration), plugin installation and activation where the decision to
  install has already been made. These are produced and pushed by the system via the
  WordPress integration and analytics integrations.
- **Agency** = work that needs a human but not the client: backlink outreach and
  placement, citation / NAP management, GBP description, posts and photos entry (no Q&A: Google retired it; the
  WordPress integration cannot reach GBP), favicon upload (requires a client-provided
  image asset before System can act), security plugin installation and hardening
  (operator must approve the plugin choice before installation), caching plugin
  configuration (requires a server compatibility decision), GA4 conversion goal
  configuration (requires Google Analytics admin write access), any item requiring
  credentials or accounts we do not hold.
- **Client** = work only the business owner can do: supplying information, approvals,
  business decisions, providing photos/credentials, anything requiring their accounts
  or sign-off.
- **Confirmed out of System scope** — always assign Agency for these regardless of
  context: robots.txt editing (the WordPress integration writes to theme/plugin
  directories only, not the server root — Yoast/Rank Math virtual rewrite is the
  only available route and requires operator action); GBP tasks of any kind (no
  integration available); GA4 write operations (read-only analytics access only).
- If a task could be System but depends on access not listed above, assign it to
  Agency and add a line to the OPERATOR NOTES list flagging "confirm whether the
  WordPress integration can do X directly."
- Do NOT use "Both". Pick the single owner that executes the task. If a task has a
  produce-step and an approve-step, split it into two rows with distinct owners.

Note: "System" is a client-safe label — it does not reveal any vendor or tool. Do not
expand it to a product name in the document.

Also write:
- 2–3 sentence sprint summary for each sprint
- Closing paragraph: what should the site look like at 90 days
  if this plan is executed well?

Package calibration ({{package}} — values from packages.md):
{{pkg.monthly_word_budget}}w/month ({{pkg.pieces_per_month}} pieces), {{pkg.new_referring_domains_per_month}} new referring domains/month, report depth: {{pkg.report_depth}}, strategy call: {{pkg.strategy_call}}. Package includes: {{pkg.deliverables_summary}}.
Mark tasks beyond package scope: [UPGRADE — beyond the {{package}} package]

Format: sprint summaries then task tables per sprint.
Be specific — no vague tasks like "improve content".
Client-facing language (this section IS delivered to the client) — apply the
CLIENT-FACING OUTPUT RULES. Language: English.
```

**Save as:** `clients/{{domain}}/sop4-strategy/p10-action-plan.md`

---

## STEP 11 — P11: KPIs & Tracking

**Read before running:**
- `clients/{{domain}}/BASELINE-SNAPSHOT.md`
- `clients/{{domain}}/client-onboarding.md`

```
You are writing Section 11 of an SEO strategy document.
Client domain: {{domain}}
Business type: {{business_type}}
Date: {{snapshot_date}}

Both attached files have been read.

Write a KPIs and Tracking section covering:

1. Baseline metrics table
   Month-0 values from BASELINE-SNAPSHOT.md.
   Include: Domain Rank (DR), ETV, monthly organic traffic,
   total organic keywords, referring domains, total backlinks,
   keywords in top 3 / top 10 / top 20.
   If a source column is shown, use the client-safe label "SEO tool" for DR and ETV
   metrics — do NOT name the data vendor.

2. Target metrics table
   For each baseline metric, set a realistic target for:
   - 90 days (end of action plan)
   - 6 months
   - 12 months
   Base targets on business type, current baseline, and typical SEO growth rates.
   Be conservative and realistic — not aspirational.
   Make targets specific numbers, not ranges.

3. Primary KPIs (what to track monthly)
   5–7 most important metrics to review each month. For each:
   - Metric name
   - Where to find it (GSC / SEO tool / GA4 / GBP — client-safe labels only,
     never the data vendor name)
   - What a positive trend looks like
   - Red flag threshold (when to investigate)

4. Monthly reporting checklist
   Simple checklist for the monthly SEO review.
   What to check, in what order, how long it should take.

5. When to revise the strategy
   Specific triggers that should prompt a strategy review.
   Example: organic traffic drops more than 20% MoM,
   core algorithm update announced, new competitor emerges.

Format: baseline and target tables, then prose.
Tone: direct, measurable. This section IS delivered to the client — apply the CLIENT-FACING OUTPUT RULES (white-label, no vendor names, no SOP/internal references, no operator notes). Language: English.
```

**Save as:** `clients/{{domain}}/sop4-strategy/p11-kpis-tracking.md`

---

## STEP 12 — QA Check Before Building the Report

Confirm all required strategy files exist in `clients/{{domain}}/sop4-strategy/`:

- [ ] `p1-current-state.md` — baseline metrics table present
- [ ] `p2-business-context.md` — competitor benchmark table present
- [ ] `p3-keyword-strategy.md` — keyword-to-page assignment table present
- [ ] `p4-technical-seo.md` — priority fixes table present (max 10 items)
- [ ] `p5-onpage-plan.md` — actual suggested title tags and meta descriptions written
- [ ] `p6-content-strategy.md` — 6-month content calendar table present
- [ ] `p7-local-seo-plan.md` — present (data or NOT APPLICABLE placeholder)
- [ ] `p8-link-building.md` — tactics table and monthly target present
- [ ] `p9-ai-readiness.md` — llms.txt template written in code block
- [ ] `p10-action-plan.md` — three sprint tables present
- [ ] `p11-kpis-tracking.md` — target metrics at 90 days / 6 months / 12 months present

Also confirm: no `{{variables}}` remaining unfilled in any file.

If any file is missing or incomplete: produce it before continuing.

---

## STEP 13 — Build the HTML Strategy Report (English + optional secondary language)

*(Runs in `first-build` mode only. In `quarterly` mode, SKIP STEP 13 — the quarterly re-strategy is reviewed via the STEP 14 reconciliation summary at the Strategy Approval Gate, not a fresh client HTML. Proceed to STEP 14.)*

This step replaces the former Word-document compile and translation steps.
SOP-4 now produces ONE self-contained `.html` file — not `.docx`. This
removes the document-conversion mechanism entirely (the source of the font-embedding
and revision-ID corruption that affected every `.docx` build) and makes English/secondary-language
parity structural rather than instruction-dependent: both languages live in one file
built in one pass, so they cannot diverge.

**Read before running:** all 11 strategy section files from `clients/{{domain}}/sop4-strategy/`,
plus the agency file `clients/agencies/agency-{{agency_id}}.md` (for branding) already loaded in Step 0.

**LANGUAGE STANDARDS (every report):** every client-facing block follows `language-packs/en/writing-standards.md`
(universal rules; dash rule per `{{dash_ban}}`). When `{{report_l2}}` ≠ none, the secondary-language (`l2-content`)
blocks of every section — including the Committed Scope section — also follow
`language-packs/{{report_l2}}/writing-standards.md`, with phone and range formats from that pack's locale.md.
Read them before writing.

### 13.1 — How the file is built (anti-corruption core — follow exactly)

- Write the report as a PLAIN-TEXT `.html` file, authored directly, the same way the
  `.md` section files are written. Do NOT generate it through any document-conversion
  path, docx/docx-js, headless browser export, or office library. There is no binary
  packaging step — it is just HTML text.
- The file MUST be a SINGLE self-contained `.html` file: all CSS in a `<style>` block,
  all JavaScript inline in a `<script>` block, all charts as inline `<svg>` drawn in
  the markup. Do NOT link external stylesheets, external JS, or CDN libraries. Do NOT
  reference separate image/asset files — if a logo is needed, embed it as a base64
  data URI. The result is ONE file the agency double-clicks to open in a browser, no folder.
- Charts are hand-built inline SVG (bars, lines, simple donuts). No charting library.

**⚠️ SECTION-BY-SECTION BUILD — required to prevent context-window truncation:**
Do NOT generate the entire HTML document in one pass. Build it in sequential passes,
each appending to the file. This keeps context pressure low for every section and makes
truncation detectable before it propagates to later sections.

**Pass 0 — Scaffold:**
Write the complete `<html>`, `<head>`, `<style>`, `<script>`, language toggle bar,
cover (with metric band), and table of contents. Save to file. Context for this pass:
agency file + BASELINE-SNAPSHOT.md only.

**Passes 1–11 — One pass per section (N = 1 to 11):**
a. Read `pN-*.md` from the strategy folder. This is the ONLY source file for this pass
   (plus the partially-built HTML for structure reference). Do NOT load all 11 source
   files simultaneously.
b. Write the complete section HTML for section N:
   `<div class="section" id="sN">` containing the EN block
   (`<div class="en-content">`) and, when `{{report_l2}}` ≠ none, immediately followed by the
   secondary-language block (`<div class="l2-content" lang="{{report_l2}}">`). Both blocks must be
   written in this pass. Follow the INTERLEAVED ORDER rule — S1-EN then S1-L2, S2-EN then S2-L2.
c. **Section completeness check before appending** (bilingual reports):
   - Count `<table>` elements written in the EN block.
   - Count `<table>` elements written in the L2 block.
   - If L2 has fewer tables than EN: the section is incomplete. Regenerate the L2
     block before proceeding. Do not append a truncated section to the file.
   - For section 10 (p10): also apply the P10 TASK FIDELITY RULE from Step 13.4 before
     considering the section complete.
d. Append the verified section to the file.
e. Do NOT start pass N+1 until step (c) passes.

**Pass 12 — Close:**
Write the footer and `</body></html>`. Save.

Each pass has only one source `.md` file plus the partial HTML in context — a fraction
of the total document. This is the structural fix for the truncation failures observed
across all three initial client runs.

### 13.2 — Required structure (this is prescriptive — keep it consistent every run)

The design craft (layout polish, spacing, motion) is yours, but the STRUCTURE below is
fixed so every client's report is consistent and verifiable:

1. **Language toggle** (only when `{{report_l2}}` ≠ none) — a control at the top with two states:
   `EN` and `{{lang.toggle_label}}` (from the `{{report_l2}}` pack). Both language versions are fully
   present in the file. CSS shows the active language and hides the other. Open in
   `{{report_language}}` (English unless the client's report language is the secondary language).
   When the secondary language is active, set `dir` on the report container to that pack's
   `text_direction` and `lang` to its `html_lang`; English is `dir="ltr"`. English-only reports have no toggle.
2. **Cover / header band** — "SEO Strategy Document", the client business name
   ({{client_name}}), the client domain, and the date. White-label attribution:
   "Prepared by: {{agency_display_name}}" and "For: {{client_name}}".
3. **Contents / section nav.**
4. **Committed Scope — This Cycle** (a dedicated section, placed right after the contents and
   BEFORE the 11 strategy sections, so it is clearly separated from the forward strategy).
   Source it from `CLIENT-RULES-AND-DECISIONS.md` (COMMITTED SCOPE / WORK ORDERS + HARD RULES) and
   the files in `clients/{{domain}}/client-inputs/`. Present, in plain client-facing language, what
   the client has committed to / instructed for THIS cycle — the deliverables, pages, keywords, or
   constraints they asked for — so the report visibly reflects their instructions. This section
   states what was *agreed/requested*; the 11 sections that follow are {{provider_name}}'s *forward
   strategy* — keep the two visibly distinct (e.g. a short intro line: "This section reflects what
   you asked us to focus on this cycle; the strategy that follows is our recommendation building on
   it."). It obeys the CLIENT-FACING OUTPUT RULES (no internal SOP/vendor references). If
   `CLIENT-RULES-AND-DECISIONS.md` has no committed scope, write one line: "No specific client-committed
   scope on file for this cycle — the strategy below is our recommendation." Build this in its own pass
   (append after the cover/contents, before Pass 1); it is NOT one of the 11 strategy sections and does
   not change the Passes 1–11 mapping. In bilingual reports, write its secondary-language block natively per
   the `{{report_l2}}` pack's writing-standards.md (plus the universal en rules).
5. **The 11 sections, in order**, each rendered from its source `.md` file with every
   table and data point preserved:
   1 Current State · 2 Business & Competitive Context · 3 Keyword Strategy ·
   4 Technical SEO Priorities · 5 On-Page Optimisation Plan · 6 Content Strategy ·
   7 Local SEO & GBP Plan (include only if not NOT APPLICABLE) · 8 Link Building ·
   9 AI Readiness · 10 90-Day Action Plan · 11 KPIs & Tracking.
6. **Footer** — "{{agency_display_name}}" and the date. Never the fulfilment provider.

**Required charts (inline SVG), each fed from the named source data:**
- Authority/traffic trend (from p1 — DR/ETV/traffic trend).
- Keyword distribution: top 3 / top 10 / top 20 (from p1 / p3).
- Competitor benchmark bars: client vs competitors on DR / keywords (from p2). If a
  competitor's authority value is missing in source, omit that bar — do not render a
  zero — and keep the competitor in the table with the plain-language note.
- 90-day sprint timeline as a visual (from p10).
- KPI targets: baseline → 90d → 6m → 12m (from p11).
A section's tables remain as HTML tables; charts supplement, not replace, the data.

### 13.2b — SVG CHART CONSTRAINTS (apply to every inline chart)

These rules prevent label clipping, legend overflow, and bar-label truncation.
Apply them to every `<svg>` chart before finalising the file.

- **viewBox height** must accommodate all visible elements including axis labels and legend.
  Add a minimum of 40px below the lowest data element for axis labels; add 25px per legend row below that.
  If the legend would fall outside the declared viewBox, expand the viewBox height before drawing.
- **Value labels on full-width or near-full-width bars** must be placed INSIDE the bar
  (`text-anchor="middle"`, white fill, vertically centred), never at or beyond the right edge of the viewBox.
- **Chart direction lock — REQUIRED for all SVGs (every report).**
  When a secondary-language pack has `text_direction: rtl`, the report container uses `dir="rtl"` in
  that language. This flips SVG `text-anchor` values and breaks chart labels. To keep every report
  safe in every language, lock all charts left-to-right.
  **Fix: add `style="...;direction:ltr;unicode-bidi:embed"` to every `<svg>` opening tag.**
  Apply to ALL SVGs in the file — not just the three data charts.

- **Before finalising any chart SVG, verify:**
  (a) No `<text>` element has a `y` value exceeding the viewBox height.
  (b) No `<rect>` element has a `y` value < 0 (clips at top).
  (c) All labels are readable against their background colour.
  (d) The legend is fully within the viewBox bounds.
  (e) Every `<svg>` tag contains `direction:ltr;unicode-bidi:embed` in its style attribute.

---

### 13.2c — DESIGN SPECIFICATION (mandatory — apply exactly, no ad-hoc variation between clients)

These rules produce a consistent visual identity across all client reports. Structural
and component rules below are fixed. Design variation within sections (prose layout,
content phrasing) is permitted; the specification below is not.

**Toggle architecture — CSS-class-on-root (mandatory):**
- Single root div: `<div id="report" lang="en" dir="ltr">`. No sub-containers with separate `dir` attributes.
- English-only report (`{{report_l2}}` = none): no toggle bar and no `.l2-content` anywhere; every
  language-bearing element carries `.en-content`.
- Bilingual report: English is the base state. JS adds the `lang-l2` class to `#report` and sets its
  `dir` / `lang` to the secondary pack's `text_direction` / `html_lang`.
- Language visibility entirely via CSS — do NOT show/hide individual elements in JS:
  ```css
  .en-content { display: block }
  .l2-content { display: none }
  .lang-l2 .en-content { display: none }
  .lang-l2 .l2-content { display: block }
  ```
- JS function body (only): `var r=document.getElementById('report'); r.classList.toggle('lang-l2', lang==='l2'); r.setAttribute('dir', lang==='l2' ? '{{lang.text_direction}}' : 'ltr'); r.setAttribute('lang', lang==='l2' ? '{{lang.html_lang}}' : 'en');` (`{{lang.*}}` from the `{{report_l2}}` pack). If `{{report_language}}` = `{{report_l2}}`, call it with `'l2'` on load.
- Apply `.en-content` and `.l2-content` (with `lang="{{report_l2}}"`) to all bilingual elements. Do NOT use
  `.lang-en` / `.lang-l2` as element classes — `.lang-l2` is reserved for the root toggle.

**CSS variables (mandatory — no hardcoded hex in CSS rules):**
Declare at the top of the `<style>` block, before all other rules:
```css
:root {
  --blue:   #{{agency_primary_colour}};
  --orange: #{{agency_secondary_colour}};
  --dark:   #111;
  --mid:    #444;
  --border: #dce8f5;
  --light:  #f4f8fd;
  --white:  #fff;
}
```
All CSS colour references use `var(--name)`. Inline `color:#hex` style attributes are
permitted only inside `<svg>` elements, where CSS variables may not inherit reliably.

**Section layout (mandatory):**
- Report container: `max-width: 960px; margin: 0 auto`
- Sections: full-width, `padding: 40px 40px 36px`, `border-bottom: 1px solid var(--border)`
- No `box-shadow` on `.section` — document-style layout, not floating cards
- Alternating background: `.section:nth-child(even) { background: var(--light) }`
- Section header: circular number badge + section title text

**Cover (mandatory elements, in order):**
1. Agency display name — "Prepared by: {{agency_display_name}}"
2. Document title — `{{label.sop4_doc_title}}` from the en pack (EN) / from the `{{report_l2}}` pack (secondary language)
3. Client name and domain
4. Date
5. Metric band — key baseline metrics as tiles with `background: rgba(255,255,255,.12)`.
   Minimum four tiles: DR, organic keywords, referring domains, and one additional
   client-relevant metric (e.g. GSC clicks, GBP rating, or monthly traffic estimate).

**Standard component class names (mandatory — never renamed between clients):**

| Component | Class name(s) |
|---|---|
| Metric/KPI cards | `.metric-card` inside `.metric-grid` |
| Priority / impact tags | `.tag` with modifiers `.tag-high` `.tag-med` `.tag-low` |
| Code / preformatted block | `.code-block` — dark bg `#1e2030`, light monospace text, `direction:ltr` |
| Sprint summary boxes | `.sprint-box` inside `.sprint-grid` |
| Callout / highlight box | `.callout` — `var(--orange)` `border-left` accent |

**Mobile responsiveness (mandatory — must be present in every file):**
```css
@media (max-width: 680px) {
  .sprint-grid  { grid-template-columns: 1fr }
  .metric-grid  { grid-template-columns: repeat(2, 1fr) }
  .section      { padding: 24px 20px }
  #cover        { padding: 40px 20px 32px }
  .footer       { padding: 20px }
}
```

**Print rule (mandatory):**
```css
@media print {
  #lang-bar { position: static }
  .lang-btn { display: none }
}
```

---

### 13.3 — Branding (from the agency file, not hard-coded)

Use the agency's brand identity loaded in Step 0:
- Primary colour `{{agency_primary_colour}}` and accent `{{agency_secondary_colour}}`
  (agency file stores hex WITHOUT '#', e.g. 1A2B4C / F4A61D; never fall back to an example colour). Use the primary for headers
  and section bands, the accent for key metrics and callouts.
- Agency logo (`{{agency_logo}}`) embedded as a base64 data URI when the agency file names a logo file. When it says `none`, the agency name as text is the only mark: never an empty image box or a broken image. Agency
  tagline (`{{agency_tagline}}`) in the footer.
- This is a white-label document: it is the agency's deliverable. The fulfilment
  provider ({{provider_name}}) must NOT appear anywhere — header, footer, body,
  comments, or HTML metadata/`<title>`.

### 13.4 — Client-facing content rules

The CLIENT-FACING OUTPUT RULES (top of this file) apply to all visible text in BOTH
languages: white-label identity; no internal vendor names ("SEO tool", "GSC", "GA4",
"GBP" only — never DataForSEO, the Google Search Console API, the GA4 API, or Windsor.ai (and never a raw property ID or site URL)); no SOP/step codes, internal filenames,
"preliminary scan", "full crawl pending", or "reconciliation"; no operator to-dos or
pending-data notes (those go to Step 16). The secondary-language text is written NATIVELY (compose
in that language from the source files — do not translate the English string-by-string), and
must match the English in substance: same sections, same recommendations, same numbers,
same table rows. Keep in English within secondary-language text: URLs, domains, numbers, and SEO
terms (CTR, DR, KD, H1–H3, meta description, title tag, backlink, schema, sitemap,
robots.txt, llms.txt, GSC, GA4, GBP, KPI, ETV) plus the agency name.

**⚠️ GENERATION ORDER — write in INTERLEAVED section order:**
Write S1-EN then S1-L2, S2-EN then S2-L2, continuing through S11-EN then S11-L2.
Do NOT write all 11 English sections first and all 11 secondary-language sections after.
Interleaving distributes context pressure evenly across the document and prevents
secondary-language sections from being truncated or dropped due to context exhaustion in later sections.

**⚠️ P10 TASK FIDELITY RULE — action plan (section 10 only):**
The 90-day action plan is the operational deliverable. Every dropped task is a missed
work item. This section has the highest fidelity requirement in the entire document.

Before generating the S10-EN sprint tables:
1. Open `p10-action-plan.md` and count the numbered tasks in Sprint 1, Sprint 2, and
   Sprint 3 separately. Record the three counts.
2. Write each sprint table so that one source task = exactly one `<tr>` row. Do NOT
   merge two tasks into one row. Do NOT drop any task. If context pressure makes you
   want to shorten or combine, STOP — close the section and regenerate it from scratch
   with only `p10-action-plan.md` in context.
3. After writing S10-EN, count your `<tr>` rows per sprint. Verify they match the
   source counts from step 1 before writing S10-L2.

S10-L2 must have the same sprint task row counts as S10-EN. If a secondary-language sprint is
shorter than its English counterpart, regenerate S10-L2 before appending to file.

**Save as:** `clients/{{domain}}/sop4-strategy/{{domain}}-SEO-Strategy-{{snapshot_date}}.html`

**OUTPUT DISCIPLINE:** write exactly ONE `.html` file with the name above. No
alternate-name copies, no `test.html`/scratch files. Delete any scratch file you
create. When the step finishes, `sop4-strategy/` contains only the 11 section `.md`
files and this single `.html` (plus the operator-notes `.md` from Step 16). There is
NO `.docx` output from SOP-4 any more.

### 13.5 — VALIDATION GATE (verify the SAVED .html file)

After saving, read the saved `.html` from disk and check it. Because it is plain text,
verification is direct — there is no decoding or corruption-signature hunting.

```bash
python3 - <<'PY'
import os, re, sys
f = "clients/{{domain}}/sop4-strategy/{{domain}}-SEO-Strategy-{{snapshot_date}}.html"
L2 = "{{report_l2}}"                        # secondary-language pack code, or "none" for an English-only report
L2_BANNED = {{label.gate_banned_phrases}}   # from the {{report_l2}} pack's labels.md; [] when L2 = none
L2 = "" if L2.strip().lower() in ("", "none") else L2.strip()
html = open(f, encoding="utf-8").read()
size = os.path.getsize(f)
low = html.lower()
low = re.sub(r'data:[^"\')\s]+', '', low)
fails = []
# Self-contained: no external resources
if re.search(r'<link[^>]+stylesheet', low):            fails.append("external stylesheet linked")
if re.search(r'<script[^>]+src=', low):                fails.append("external script src present")
if re.search(r'src=["\']https?://', low):              fails.append("remote http(s) resource referenced")
if "cdn" in low:                                       fails.append("CDN reference present")
# Banned strings (white-label + vendor + internal process) — English list + the secondary pack's phrases
# The provider name is banned only when it differs from the agency on the cover (D2: provider = agency is valid)
_prov = "{{provider_name}}".strip().lower(); _agency = "{{agency_display_name}}".strip().lower()
BANNED = ([_prov] if _prov and _prov != _agency else []) + ["dataforseo","windsor","instawp","google search console api","ga4 api","sop-1","sop-2","sop-3","sop-4",
          "s5a","s5b","technical-seo.md","gsc-index-coverage.md","connectors.md","not available on this connection",
          "preliminary technical scan","full crawl pending","reconciliation",
          "site_state","not a result of our work","pre-dates this engagement","pre-date this engagement"] + [p.lower() for p in L2_BANNED]
hits = [b for b in BANNED if b in low] + (["respira"] if re.search(r'\brespira\b', low) else [])
# Internal state classification codes must never surface in client output
if re.search(r'\bState [ABC]\b', html):               fails.append("internal state code (State A/B/C) present")
if hits:                                               fails.append(f"banned strings: {hits}")
# Raw internal source identifiers — raw-ID forms only (a URL-prefix Search Console property is just the site URL, which may appear)
if "sc-domain:" in low:                                fails.append("raw Search Console property string (sc-domain:) present")
if re.search(r'\bproperties/\d{6,}', low):            fails.append("raw GA4 property path present")
if re.search(r'\blocations/\d{6,}', low):             fails.append("raw Business Profile location ID present")
_ga4 = "{{ga4_property_id}}".strip()
if _ga4.isdigit() and re.search(r'(?<!\d)' + _ga4 + r'(?!\d)', html): fails.append("raw GA4 property ID present")
# Structure: languages + charts + agency present
if not re.search(r'class="[^"]*\ben-content\b', html): fails.append("no English (en-content) blocks found")
_l2_tags = re.findall(r'<[^>]*\bl2-content\b[^>]*>', html)
if L2:
    if not any(re.search(r'\blang="' + re.escape(L2) + r'"', t) for t in _l2_tags):
        fails.append(f"no secondary-language blocks (l2-content with lang=\"{L2}\") found")
elif _l2_tags:                                         fails.append("English-only report contains l2-content blocks")
if low.count("<svg") < 3:                              fails.append(f"too few inline SVG charts: {low.count('<svg')}")
if "{{" in html:                                      fails.append("unfilled {{variables}} present")
print(f"{os.path.basename(f)}: size={size} svg={low.count('<svg')} languages={'EN+' + L2 if L2 else 'EN only'} banned={hits}")
# === CONTENT FIDELITY CHECKS ===
# Check A: S10 action plan minimum task row count
_s10 = re.search(r'id=["\']s10["\'].*?(?=\bid=["\']s11["\']|\bid=["\']footer["\']|</body>)',
                  html, re.DOTALL | re.IGNORECASE)
_min = 20 if L2 else 10
if not _s10:
    fails.append("S10 action plan section not found in HTML")
else:
    _s10_tr   = _s10.group().count('<tr>')
    _s10_hdr  = _s10.group().lower().count('<thead>')
    _s10_data = _s10_tr - _s10_hdr
    print(f"S10 task rows ({'EN+' + L2 if L2 else 'EN'}): {_s10_data}")
    if _s10_data < _min:
        fails.append(f"S10 has only {_s10_data} task rows — sprints likely truncated (expected {_min}+)")
# Check B: secondary-language table parity (bilingual reports only)
if L2:
    _en_t = _l2_t = 0; _cur = None
    for _m in re.finditer(r'class="[^"]*\b(en|l2)-content\b[^"]*"|<table\b', html, re.IGNORECASE):
        if _m.group(1):      _cur = _m.group(1).lower()
        elif _cur == "en":   _en_t += 1
        elif _cur == "l2":   _l2_t += 1
    print(f"Table parity: EN={_en_t} {L2}={_l2_t}")
    if _en_t >= 3 and _l2_t < 0.55 * _en_t:
        fails.append(f"secondary-language content truncated: {_l2_t} tables vs {_en_t} in English — expected at least 55%")
if fails:
    print("VALIDATION FAILED:"); [print("  -",x) for x in fails]; sys.exit(1)
print("VALIDATION PASSED")
PY
```

**Gate rule — do NOT report SOP-4 success unless this prints "VALIDATION PASSED".**
Never edit, patch or replace this gate script during a run, not even in a working copy. If you believe the gate is
wrong, stop, show the operator the failing check and its output, and log it in `clients/system-improvement-log.md`.
On failure: fix the cause (remove external/CDN references and inline everything; remove
banned strings and correct the white-label attribution; add missing charts or the
secondary-language version; fill any unfilled variables), re-save, and re-run the gate. Report the
gate's ACTUAL printed output. This file will also be read and verified independently
from the local file during the validation phase, so reported numbers must match the saved file.

**Operator note:** to send the end client a PDF, open the `.html` in a browser and
Print → Save as PDF. The language toggle flattens in PDF, so export once per language
if both are needed.

---

## STEP 14 — Quarterly Reconciliation (quarterly mode only)

*(Runs ONLY when `{{sop4_mode}}` == `quarterly`. In `first-build` mode, skip STEP 14 entirely and go to STEP 15.)*

By this point P1–P11 have regenerated the strategy from the fresh Phase-1 SOP-1/2/3 data. STEP 14 crosses that freshly-derived strategy against 3 months of lived history, produces the analysis and the reconciliation summary the operator approves at the Strategy Approval Gate, and hands off. It does NOT modify strategy.md — that happens in STEP 15 only after approval.

**14.0 — Setup.** `{{review_period}}` = the 3 calendar months just completed. Create `clients/{{domain}}/quarterly-reviews/` if needed.

**14.1 — Quarterly Analysis.** Read: `clients/{{domain}}/kpi-tracker.md`, `execution-tracker.md`, `learnings-log.md` (the last 3 monthly entries, or however many exist), the current `clients/{{domain}}/strategy.md`, the just-regenerated `sop4-strategy/` P-files, `clients/{{domain}}/sop2-analytics/ai-visibility.md`, and the prior `quarterly-reviews/quarterly-analysis-Q*.md` if one exists. Produce `clients/{{domain}}/quarterly-reviews/quarterly-analysis-Q{{quarter_number}}-{{snapshot_date}}.md` with these sections (data only — never invent a figure; cite the source row or write PENDING):
- **KPI TREND** — the 3 most recent kpi-tracker rows vs baseline and vs the p11 targets: for each core KPI (DR, ETV, Organic Sessions, GSC Clicks, Keywords Top10, Referring Domains) the net move over the quarter and on-track / behind / ahead.
- **WHAT WORKED** — patterns across the learnings-log entries: content types / clusters / tactics that drove consistent positive movement; 2–3 repeatable tactics to continue or scale.
- **WHAT DID NOT WORK** — patterns of underperformance; tested-and-disproved hypotheses; 1–2 approaches to deprioritise.
- **EXECUTION GAP** — planned (p10 sprints / prior content-plans) vs delivered (execution-tracker): planned-not-delivered, delivered-not-planned, and whether monthly scope (word budget, backlink target) is being met.
- **COMPETITOR MOVEMENT** — from the monthly learnings-log competitor entries + the regenerated P2/competitor data: who gained, which clusters are more competitive, any new competitor not in the current strategy.
- **STRATEGY HEALTH** — rate each pillar ON TRACK / NEEDS ADJUSTMENT / RETHINK: keyword targeting, content output, technical health, link building, local SEO (if applicable), AI readiness.
- **CONTENT FRESHNESS & DECAY (refresh list)** — from the "Content decay flags" in the learnings-log entries and any `clients/{{domain}}/sop7-reports/*/dd-content-decay-*.md` files, list pages flagged DECAY (not SEASONAL, not TECHNICAL), plus, from execution-tracker, published pages last meaningfully updated ~3+ months ago that still rank/get traffic. Output a REFRESH PRIORITY LIST: page, reason (decayed / aged ~N months), recommended action (refresh + re-date / re-date only / retire). Cite the source flag or last-updated date — never invent a decay figure. This feeds next quarter's SOP-5 plan.
- **AI-VISIBILITY TREND (Google AI Overview, quarter-over-quarter)** — from ai-visibility.md (latest) and the prior quarterly-analysis figures: the QoQ change in the client's Google AI Overview presence (mention footprint + AIO citation presence), per surface, labelled AI-answer visibility NOT traffic, no composite score, Google AIO only (no ChatGPT line). No prior quarter → record as the AI-visibility baseline. ai-visibility.md absent/stale → PENDING; never fabricate a trend. Factor into the AI-readiness pillar above.

**14.2 — Reconciliation Summary (the approval artifact).** Read the quarterly-analysis just produced, the current strategy.md, and the regenerated P-files (esp. p3-keyword-strategy.md and p10-action-plan.md). Cross the freshly-regenerated strategy against the current strategy.md AND the analysis, and produce `clients/{{domain}}/quarterly-reviews/strategy-update-Q{{quarter_number}}-{{snapshot_date}}.md` — a PRIORITIZED, evidence-tagged list of proposed adjustments to strategy.md:
- This is the artifact the operator approves at the Strategy Approval Gate — keep it scannable, lead with the highest-impact adjustments.
- Every proposed adjustment states: WHAT changes in strategy.md (which section, old → new), WHY (the evidence — cite the analysis section AND whether fresh data or history drove it, e.g. "fresh P3 says push cluster X; learnings say cluster X stalled 3 months while Y overperformed → shift priority to Y"), and EXPECTED IMPACT (one line).
- Preserve what is working — do not propose changing sections the data and history both still support; list those under "Confirmed unchanged."
- Magnitude is emergent: propose as few or as many adjustments as the evidence warrants — do not pad, do not force a fixed count.
- Mark every proposed adjustment `[PROPOSED — AWAITING OPERATOR APPROVAL]`.
- End with a one-paragraph "Next-quarter focus" and attach the REFRESH PRIORITY LIST from 14.1.

**14.3 — Hand off to the Strategy Approval Gate.** Update MASTER-CLIENT-STATUS.xlsx: `Q{{quarter_number}} — awaiting strategy approval` (Backup & retention + lock handling per the master-runner manifest). Notify the operator that two files are ready — `quarterly-analysis-Q{{quarter_number}}-{{snapshot_date}}.md` (full synthesis) and `strategy-update-Q{{quarter_number}}-{{snapshot_date}}.md` (the proposed adjustments to approve) — and that on `Strategy approved for {{domain}} {{month_year}}` STEP 15 (15-Q) will apply the approved adjustments to strategy.md. Do NOT modify strategy.md here. STOP and wait for the approval resume.

---

## STEP 15 — Living Memory Files (first-build: create on Month 1 · quarterly: merge strategy.md after approval)

**Mode branch:**
- `{{sop4_mode}}` == `first-build` → run the Month-1 create logic below (15a/15b/15c). Existing behavior, unchanged.
- `{{sop4_mode}}` == `quarterly` → do NOT create fresh files. Run **15-Q** below and skip 15a/15b/15c. 15-Q runs ONLY on the approval resume (`Strategy approved for {{domain}} {{month_year}}`), never before the Strategy Approval Gate.

**15-Q — Quarterly strategy.md merge (quarterly mode, after approval).**
Triggered by the resume `Strategy approved for {{domain}} {{month_year}}`. Read: `clients/{{domain}}/strategy.md` (current), `clients/{{domain}}/quarterly-reviews/strategy-update-Q{{quarter_number}}-{{snapshot_date}}.md`, and the operator's approval decisions (which proposed adjustments were approved / rejected / modified).
Snapshot strategy.md first (Backup & retention per the master-runner manifest).
Apply ONLY the approved adjustments to the existing strategy.md: for an approved adjustment, replace the affected section text; for a rejected one, leave the current text exactly as-is; for a modified one, apply the operator's modified version. Preserve every section the operator did not change. Do NOT rebuild strategy.md from scratch and do NOT overwrite it with the regenerated P-file compile — this is a targeted merge into the existing file.
Then update the strategy.md header "Updated: …" line to "Updated: {{snapshot_date}} — Q{{quarter_number}} review", and append at the bottom of strategy.md a changelog entry: "## Changelog" / "### Q{{quarter_number}} — {{snapshot_date}} — applied: [approved adjustments, one line each]; rejected: [rejected ones, brief reason]". Save (overwrite) strategy.md.
Do NOT touch site-intelligence.md or kpi-tracker.md in quarterly mode — they are already maintained (site-intelligence appended monthly; kpi-tracker updated by SOP-7). 15b/15c are first-build only.
Log: "Strategy updated — Q{{quarter_number}} — [n] adjustments applied — {{snapshot_date}}."

The first-build path (Month 1) — 15a/15b/15c — is unchanged below.

**Check first — two conditions, both must be true to skip:**
1. `{{month_number}}` > 1, AND
2. `strategy.md` already exists at `clients/{{domain}}/strategy.md`

If BOTH conditions are true: skip this step entirely.
Log: "Month {{month_number}} — living memory files confirmed present — skipped."

If EITHER condition is false (month_number = 1, OR strategy.md does not exist):
run this step and create all three files.
This handles the edge case where month_number calculated incorrectly,
or where files were not created in a prior run.

**Create all three files:**

**15a — strategy.md** (client root)

Read `p3-keyword-strategy.md`, `p6-content-strategy.md`, `p4-technical-seo.md`, `p8-link-building.md`, `p10-action-plan.md`, `p11-kpis-tracking.md`.

Extract and compile:

```markdown
# strategy.md — {{domain}}
# Created: {{snapshot_date}} | Updated: {{snapshot_date}}
# Source: SOP-4 Month 1
# This file is the living strategy reference. Updated quarterly.
# Read by SOP-5 every month and SOP-4 at every quarterly review.

## Priority Keywords (Month 1–6)
[Top keyword clusters from p3 with assigned pages and monthly scope]

## Monthly Content Plan
[6-month calendar summary from p6 — title, type, keyword, month, word count]

## Technical Fix List
[Top 10 fixes from p4 — issue, priority, status: PENDING]

## Backlink Targets
[Monthly target and priority tactics from p8]

## Quarterly Milestones
[90-day targets from p10 sprint summaries + 6-month and 12-month KPI targets from p11]
[Tag homepage optimisation explicitly as a ONE-TIME Month-1 / Sprint-1 foundation task — not a recurring milestone. Once execution-tracker.md records it complete, it is done and is not re-planned in later months unless a business change or a sustained, confirmed decay occurs.]

## Seasonal Calendar
[Seasonal peaks from the keyword monthly_searches series via p6 — not Trends; leave flat/PENDING where no clear monthly signal exists]
```

**Save as:** `clients/{{domain}}/strategy.md`

---

**15b — site-intelligence.md** (client root)

Read all SOP-1, SOP-2, and SOP-3 output files, plus `client-onboarding.md`.

```markdown
# site-intelligence.md — {{domain}}
# Created: {{snapshot_date}} | Updated: {{snapshot_date}}
# Baseline hypotheses — updated monthly as evidence accumulates.
# Read by SOP-5 every month.

## Content Velocity Hypothesis
[How long does new content likely take to rank on this site, based on DR and niche?]
[Update with observed data once content is published.]

## Keyword Cluster Performance
[Which clusters show early signal strength based on existing rankings?]
[Which are unproven? Note: update as data comes in.]

## Audience Behaviour Patterns
[From GA4 and GSC data: what pages engage, what bounce, what converts?]
[If State B thin data: note as hypotheses to confirm at 90-day mark.]

## Seasonal Patterns
[Any seasonal signals from 12-month GSC/GBP trend data?]
[If insufficient history: note industry-standard seasonal patterns for this niche.]

## Client Communication Preferences
[From onboarding form and any observed feedback so far.]

## Best-Performing Content Format (hypothesis)
[Based on what's currently ranking well — to be confirmed with Month 2+ data.]
```

**Save as:** `clients/{{domain}}/site-intelligence.md`

---

**15c — kpi-tracker.md** (client root)

Read `clients/{{domain}}/sop4-strategy/p11-kpis-tracking.md` and `clients/{{domain}}/BASELINE-SNAPSHOT.md`.

```markdown
# kpi-tracker.md — {{domain}}
# Created: {{snapshot_date}}
# Edited in place monthly — not versioned.
# Updated by SOP-7 R5 every month.

| Month | DR | ETV | Organic Traffic | Keywords Top3 | Keywords Top10 | Keywords Top20 | Ref Domains | Backlinks | Pages Indexed | GSC Clicks | GSC Impressions | CWV | Leads | AI Clicks | AI Visits | Package |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline ({{snapshot_date}}) | [from BASELINE-SNAPSHOT] | | | | | | | | | | | — | — | — | — | {{package}} |

## KPI Targets
| Metric | Baseline | 90 days | 6 months | 12 months |
|---|---|---|---|---|
[from p11-kpis-tracking.md targets table]

## Notes
CWV: leave blank until Google PageSpeed Insights manual check is done.
Leads: leave blank until GA4 conversion goals are configured.
```

**Save as:** `clients/{{domain}}/kpi-tracker.md`

---

## STEP 16 — Operator Notes (internal — NOT delivered to the client)

Throughout Steps 1–13 you collected an in-memory OPERATOR NOTES list: every internal
note, pending-data flag, manual-check item, missing-data fact, and full-crawl/decision
flag that was kept OUT of the client report. Now write them to a single operator file.

This file is for the operator (you, internally). It is never sent to the agency or the
client. It is the home for everything the CLIENT-FACING OUTPUT RULES kept out of the
strategy report.

Compile the collected notes into a Markdown file with these sections (include a
section only if it has items; if the whole list is empty, still create the file with
"No operator action items this run."):

```markdown
# Operator Notes — {{domain}} — SOP-4 — {{snapshot_date}} (Month {{month_number}})
**Internal only — do not deliver to agency or client.**

## Pending / unavailable data
- (e.g. GSC index coverage requires a manual check at GSC → Index → Pages)
- (e.g. GBP review count returned empty — verify at business.google.com)

## Manual actions required of the operator
- (e.g. confirm sitemap submission in GSC)

## Full-site crawl decision
- (e.g. technical section is based on a sample of pages. DECISION NEEDED: run a full
  site crawl before next cycle? Note the cost/credit consideration and decide.)

## Missing data in source files (for awareness / upstream fix)
- (e.g. competitor X and Y returned no DR / referring-domain values in source data)

## Capability confirmations needed
- (e.g. confirm whether the WordPress integration can edit robots.txt directly — if
  yes, that action can move from Agency to System in the action plan)

## Other internal notes
- (anything else kept out of the client document)
```

**Save as:** `clients/{{domain}}/sop4-strategy/operator-notes-{{month_year}}.md`
Write it as a plain Markdown file (it is internal and for the operator). Language:
English. This file is exempt from the white-label and vendor-concealment rules — it is
internal, so it MAY name vendors, SOPs, and filenames freely; that is the point of
separating it from the client document.

---

### 1 — Output File Check

Confirm files exist in `clients/{{domain}}/sop4-strategy/`:
- [ ] `p1-current-state.md` through `p11-kpis-tracking.md` (11 files)
- [ ] `{{domain}}-SEO-Strategy-{{snapshot_date}}.html` (client deliverable)
- [ ] `operator-notes-{{month_year}}.md` (internal — not delivered)
- [ ] No `.docx` files, and no stray test/scratch/duplicate-name files in the folder
- [ ] Validation gate printed "VALIDATION PASSED" for the `.html` report

And in `clients/{{domain}}/` (Month 1 only):
- [ ] `strategy.md`
- [ ] `site-intelligence.md`
- [ ] `kpi-tracker.md`

---

### 2 — Update MASTER-CLIENT-STATUS.xlsx

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Open `MASTER-CLIENT-STATUS.xlsx` from the top-level clients folder.
Update the row for `{{domain}}`:

| Column | Value |
|---|---|
| Current SOP | SOP-4 |
| Current Status | SOP-4 complete — strategy document ready — awaiting SOP-5 |
| Last Updated | {{snapshot_date}} |
| SOP-4 Folder | clients/{{domain}}/sop4-strategy/ |

---

### 3 — Append to system-improvement-log.md

Open `clients/system-improvement-log.md` (inside your `clients/` folder, never in the playbook's own folder; if it does not exist yet, create it there with the heading `# System Improvement Log`).
Append this entry:

```markdown
---
## {{snapshot_date}} — SOP-4 — {{domain}} — Month {{month_number}}

**Package:** {{package}}
**P7 Local SEO:** Run / Skipped (non-local)
**Secondary language in report:** {{report_l2}} (or none — English-only)
**Living memory files created (Month 1):** YES / NO

**Sections with PENDING data (best-practice used):**
[List any prompts where input files were PENDING and best-practice was substituted]
If none: "None — all input files had data."

**Strategy quality flags:**
[Anything unusual in the data that affected strategy quality — e.g. very thin backlink
profile, no GSC data, preliminary tech scan only]
If none: "None."

**Suggestions for improvement:**
[Any prompt, file structure, or living memory file changes worth considering]
If none: "None at this time."

**Overall run quality:** Clean / Minor issues / Major issues
```

---

### 4 — Operator Notification

Deliver this summary:

---

**✅ SOP-4 Complete — {{client_name}} ({{domain}}) — {{snapshot_date}}**

**Month:** {{month_number}} | **Package:** {{package}}

**Files produced:**
- 11 strategy section .md files in `sop4-strategy/`
- `{{domain}}-SEO-Strategy-{{snapshot_date}}.html` (client deliverable — white-labelled, English + optional secondary-language toggle, inline-SVG charts)
- `operator-notes-{{month_year}}.md` (INTERNAL — review this; do not send to client)
[- `strategy.md`, `site-intelligence.md`, `kpi-tracker.md` (Month 1 only)]

**Validation gate:** [quote actual printed output — file size, svg chart count, banned=none → VALIDATION PASSED]

**Operator action items:** [1-line count, e.g. "6 items in operator-notes — incl. full-crawl decision"]

**To deliver:** send the `.html` file to the agency (opens locally in any browser); for a client PDF, open it and Print → Save as PDF (once per language).

**Next step:** Run `sop5-task.md` for {{domain}}.

---

*sop4-task.md — Ranktiva SEO Playbook — Base v1.1.0*

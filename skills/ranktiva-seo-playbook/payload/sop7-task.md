# sop7-task.md
### Ranktiva SEO Playbook — Claude Task File
### SOP-7: Monthly SEO Reporting
### Version: Base v1.1.0

> Runs at the end of each month, after SOP-6 is complete.
> 15 steps: A0 → R1 → CD → R2 → R3 → DD → R4 → AT → VG → R5 → LL → MS → R6a → R6b → R6c
> Data sources: DataForSEO (R1, VG, and AT when the package has tracked AI questions); the Google-data connection in `connectors.md` (R2 GA4, R3 GSC, R4 GBP, VG); no data connection for all other steps.
> Month 1 skip logic: R2, R3, DD, R4 all skipped when {{month_number}} = 1.
> Output: one white-label HTML file (nothing loads from the web; it uses the reader's system font). No .docx output. The HTML file is the deliverable and is sent as it is (the reader opens it in a browser); print it to PDF first only when the agency file's `{{agency_report_format}}` = `pdf`.

---

**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.

## CONNECTION

MCP connections used across this task:
- **DataForSEO MCP:** `dataforseo` connection — R1 (incl. CALL 7 historical_rank_overview), VG, and CD/DD historical_serp enrichment when `{{pkg.serp_history_enrichment}}` = yes. All Labs/SERP calls go via the primary connection per the master-runner DataForSEO routing rule.
- **DataForSEO `api_request` — AT only (when `{{pkg.ai_tracked_questions}}` = yes):** `POST ai_optimization/chat_gpt/llm_responses/live`, one call per test run.
- **Google data (R2 GA4, R3 GSC, R4 GBP, VG):** the connection named in `connectors.md`. Follow its adapter file (`connectors/{{google_data_connector}}.md`), recipes R2, R3, R4 and VG. Pass exactly one client identifier per call — `{{ga4_property_id}}`, `{{gsc_site_url}}` or `{{gbp_location_id}}` — never omitted (on the v1.0 connection an omitted identifier returns all clients' data). Items under the adapter's **Known gaps** are written PENDING internally, never treated as a failure.
- **Files:** read and write the local playbook folder (kept in sync by Google Drive for desktop). Never edit files through a Google Drive connector.
- **Web search:** enabled for A0 only

Steps A0, R5, LL, MS, R6a, R6b require no MCP. CD and DD require no MCP unless `{{pkg.serp_history_enrichment}}` = yes; then they each add one Labs `historical_serp` call (primary connection).

---

## INPUTS REQUIRED BEFORE STARTING

- [ ] SOP-1 through SOP-6 complete for this client this month
- [ ] `clients/{{domain}}/sop6-execution/{{month_year}}/work-log-{{month_year}}.md` exists (every month, Month 1 included)
- [ ] `clients/{{domain}}/kpi-tracker.md` exists
- [ ] `clients/{{domain}}/BASELINE-SNAPSHOT.md` exists
- [ ] Agency logo file present at `clients/agencies/{{agency_logo}}` (the logo field in the agency file, e.g. `clients/agencies/demo-agency-logo.png`), or `{{agency_logo}}` = `none` (no logo: the report shows `{{agency_name}}` as text, and this check is skipped) — HARD STOP only if a logo file is named and that file is missing
- [ ] DataForSEO MCP available — test: `Using DataForSEO Labs, what is the organic keyword count of google.com?`
- [ ] Google-data connection available (GA4 / GSC / GBP) — test: `Using the connection in connectors.md, list the connected accounts for GA4, Search Console and Business Profile.` This client's `{{ga4_property_id}}`, `{{gsc_site_url}}` and (local clients) `{{gbp_location_id}}` must appear.

---

## DATA INTEGRITY RULES (MANDATORY — apply to every data step)

These govern every metric and every delivered-content claim. Violating any is a HARD STOP.

**M1 — Live pull only.** Every headline metric (GSC clicks/impressions/CTR/avg position; GA4
sessions/users/engagement; DR/ETV/keyword counts/backlinks; GBP actions/reviews) MUST be pulled
live from its source at generation time, for the EXACT report-month date range. Never infer,
estimate, or carry a metric from a stale file, memory, or a previous draft.

**M2 — Label each metric as exactly what it is.** Never present a derived/unrelated value as a
different metric. CTR is not "clicks growth". A ratio is not a delta.

**M3 — Both months, both live, for every delta.** Every MoM/YoY delta MUST be computed from TWO
live pulls retrieved this run. Never compute against an assumed, back-solved, or hard-coded prior
figure. If the comparison month cannot be pulled live, write "— (prior-month data unavailable —
not computed)". Never invent a baseline to make a delta.

**M4 — Verification gate is blocking.** STEP 7.5 (VG) re-pulls each headline number and asserts
the report matches source within tolerance. Any mismatch = HARD STOP.

**C1 — Delivered content comes only from the SOP-6 execution record** (see STEP 8 Part A), never
a plan, approved-plan, strategy doc, or memory.

---

## STEP 0 — Load Variables

Read `clients/{{domain}}/client-onboarding.md` and `clients/agencies/agency-{{agency_id}}.md` in full.

**From client-onboarding.md:**

| Variable | Used in |
|---|---|
| `{{domain}}` | All steps |
| `{{client_name}}` | R6a, R6b, notifications |
| `{{client_gender}}` | R6a — male/female, used where the report language has grammatical gender |
| `{{target_country}}` | R1, R6a |
| `{{location_code}}` | R1 |
| `{{language_code}}` | R1 |
| `{{ga4_property_id}}` | R2 |
| `{{gsc_site_url}}` | R3 |
| `{{gbp_location_id}}` | R4 |
| `{{local_seo}}` | R4, R6a skip logic |
| `{{package}}` → `{{pkg.report_depth}}` | R6a — report depth from packages.md (HARD STOP if the package is not found) |
| `{{provider_name}}` | From `business-profile.md` — your own business name; used only to keep it OUT of client-facing output |
| `{{report_language}}` | R6a, R6b |
| `{{paid_ads}}` | R2, R6a |
| `{{project_start_month}}` | R6a, R6b |
| `{{agency_id}}` | Agency file lookup |

**From clients/agencies/agency-{{agency_id}}.md:**

| Variable | Used in |
|---|---|
| `{{agency_name}}` | R6a, R6b |
| `{{agency_logo}}` | R6b: the logo file name, or `none` (the agency name is then shown as text) |
| `{{agency_primary_colour}}` | R6b — hex code stored WITHOUT `#` (prefix `#` in CSS), used for brand accent |
| `{{agency_secondary_colour}}` | R6b — hex code stored WITHOUT `#` (prefix `#` in CSS), used for secondary accents |

**Auto-calculate monthly variables:**
- `{{snapshot_date}}` = today's date (YYYY-MM-DD)
- **The report month is the client's open cycle, never today's date.** Read `clients/{{domain}}/cycle-log.md` and take the month-year of the open cycle: the latest `CYCLE STARTED — <month-year>` line whose month has no SOP-7 report file yet and no `CYCLE CLOSED` line (master-runner → SCHEDULING, "Open cycle"). A report written in the first days of the next month is still the report for the cycle's month. If the cycle log is missing or shows no open cycle, ask the operator which month the report is for before any data call. Never assume the current month.
- `{{report_month}}` = the open cycle's month name + year (e.g. June 2026)
- `{{month_year}}` = the open cycle's month-year slug (e.g. `june-2026`)
- `{{prev_month_year}}` = the slug of the month before `{{month_year}}`, same format (e.g. `may-2026`)
- `{{report_start_date}}` = first day of the report month (YYYY-MM-DD)
- `{{report_end_date}}` = last day of the report month (YYYY-MM-DD)
- `{{month_number}}` = months from `{{project_start_month}}` to the report month, + 1 (counted to the report month, not to today). This is the only source: if another client file shows a different number, tell the operator and don't use it

**SECOND RUN OF A MONTH (only when the operator asks for a finished month's report again).** The month is the one the
operator names, although its cycle is no longer open.
- First copy the report, the month's report folder, `kpi-tracker.md`, `execution-tracker.md` and `learnings-log.md` into
  `sop7-reports/{{month_year}}/earlier-run-{{snapshot_date}}/`. Add `SECOND RUN STARTED — {{month_year}} — {{snapshot_date}}` to the cycle log.
- In the trackers and the learnings log, update this month's row or entry. Never add a second one for the same month.
- `{{month_number}}` stays the same, and no new cycle starts. The new report takes the normal file name.
- At the end, add `SECOND RUN FINISHED — {{month_year}} — {{snapshot_date}}` to the cycle log.

**Determine skip logic — hold for entire session:**

| Condition | Steps skipped |
|---|---|
| `{{month_number}}` = 1 | R2, R3, DD, R4 |
| `{{local_seo}}` = no | R4 |
| Both apply | R2, R3, DD, R4 |

**Create report folder:**
Ensure `clients/{{domain}}/sop7-reports/{{month_year}}/` exists. Create if needed.

**Set output path:** `clients/{{domain}}/sop7-reports/{{month_year}}/`

**Update Master Excel — start of run:**

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Open `MASTER-CLIENT-STATUS.xlsx`. Update `{{domain}}` row:
- Current Status: `SOP-7 in progress — {{report_month}}`

Log in `clients/{{domain}}/cycle-log.md`: `SOP-7 started — {{domain}} — {{report_month}} — Month {{month_number}}`


**OVERLAY HOOK `H7-report` (site type — report KPIs):** if `{{site_type}}` ≠ `none`, read section `H7-report` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.

**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.

---

## STEP 1 — A0: Algorithm Update Check

**Connection:** Web search enabled. No MCP.

```
You are running a pre-reporting algorithm update check for an SEO client.
Domain: {{domain}}
Report month: {{report_month}}
Check date: {{snapshot_date}}

Task: search the web for Google algorithm updates that were confirmed or still rolling out between
{{report_start_date}} and {{snapshot_date}}.

1. Search for confirmed Google algorithm updates in that period.
2. List any confirmed updates: name, date confirmed, and reported impact areas.
3. If no confirmed updates: output exactly:
   "No confirmed algorithm updates since {{report_start_date}} — proceed to R1"
4. If updates found: output details and add:
   ALGORITHM CONTEXT — check whether ranking or traffic drops in R1–R3 data
   align with this update date. If they do, add a context note to the monthly
   report attributing the drop to the algorithm update, not to execution failure.

Output format:
## A0 — Algorithm Update Check — {{report_month}} | {{domain}}

**Updates found:** Yes / No

### Confirmed Updates (since {{report_start_date}})
| Update name | Date confirmed | Reported impact areas |
|---|---|---|
[rows, or "None confirmed"]

### Algorithm Context Note
[Either the no-updates clearance or the ALGORITHM CONTEXT flag with details]
```

**Save as:** `sop7-reports/{{month_year}}/a0-algorithm-check-{{month_year}}.md`
Note any ALGORITHM CONTEXT flag — R6a will incorporate it.

---

## STEP 2 — R1: DataForSEO Monthly Performance Pull

**Connection:** DataForSEO MCP (`dataforseo` connection — DATAFORSEO_LABS, KEYWORDS_DATA, SERP, BACKLINKS, BUSINESS_DATA)

**Read before running:**
- `clients/{{domain}}/BASELINE-SNAPSHOT.md`
- `clients/{{domain}}/sop7-reports/{{prev_month_year}}/r1-keywords-snapshot-{{prev_month_year}}.md` (Month 2+)
- `clients/{{domain}}/execution-tracker.md`

```
You are collecting monthly SEO performance data for a client report.
Domain: {{domain}}
Country: {{target_country}}
DataForSEO location_code: {{location_code}}
language_code: {{language_code}}
Report month: {{report_month}}
Date range: {{report_start_date}} to {{report_end_date}}

BASELINE-SNAPSHOT.md and sop7-reports/{{prev_month_year}}/r1-keywords-snapshot-{{prev_month_year}}.md (if available)
are attached — use for delta calculations.

Apply DATA INTEGRITY RULES M1–M3: DR/ETV/keyword-count deltas must be computed against the actual
saved prior-month r1 values (a real prior live pull), never an assumed figure; label each metric
as exactly what it is.

Using the DataForSEO MCP (dataforseo-data connection), retrieve:

SECTION 1 — DOMAIN AUTHORITY
- Domain Rank (DR): current value, delta vs last month, delta vs baseline
- Estimated organic traffic (ETV): current value, delta vs last month
- Total organic keywords: current count, delta vs last month

CALL 1 — Domain overview (DATAFORSEO_LABS):
  dataforseo_labs/google/domain_rank_overview/live
  target: {{domain}}, location_code: {{location_code}}, language_code: {{language_code}}
  retrieve: metrics.organic.etv (save as Estimated organic traffic (ETV)), metrics.organic.count (save as Total organic keywords). No DR in this endpoint — DR comes from CALL 2 rank.
  A successful reply without items means the tool lists no searches for this site: write 0 organic keywords and 0 ETV. PENDING is only for a failed call.

CALL 2 — Backlink overview (BACKLINKS):
  backlinks/summary/live (tool: backlinks_summary) — target: {{domain}}
  retrieve: referring_domains (save as Total Referring Domains), backlinks (save as Total Backlinks), rank (save as Domain Rank (DR))

SECTION 2 — KEYWORD POSITION DISTRIBUTION
CALL 3 — Ranked keywords (DATAFORSEO_LABS):
  dataforseo_labs/google/ranked_keywords/live
  target: {{domain}}, location_code: {{location_code}}, language_code: {{language_code}}
  limit: 200, order_by: ["ranked_serp_element.serp_item.etv,desc"]
  IMPORTANT: save full keyword list as sop7-reports/{{month_year}}/r1-keywords-snapshot-{{month_year}}.md for next month delta.
Count keywords in each bucket: Top 3 (1–3) | Page 1 lower (4–10) | Page 2 (11–20) | Positions 21–50

SECTION 3 — KEYWORD MOVERS
Compare CALL 3 against sop7-reports/{{prev_month_year}}/r1-keywords-snapshot-{{prev_month_year}}.md (if present).
Calculate rank_absolute delta per keyword.
Top 10 improvements | Top 5 drops
If no previous snapshot: output "No previous snapshot — MoM delta not calculable. Current rankings saved."
Show: keyword | previous position | current position | change

SECTION 4 — RANKING MILESTONES
Using CALL 3 vs execution-tracker.md keyword milestone log:
  a) New keywords entering Top 10 for the FIRST TIME ever
  b) New keywords entering Top 5 for the FIRST TIME ever
  c) New keywords reaching Position 1 for the FIRST TIME ever
If execution-tracker.md has no milestone section: flag "Month 1 — milestone baseline created"
  and treat all current Top 10 keywords as initial milestones.
Show: keyword | current position | previous position

SECTION 5 — NEW KEYWORDS ENTERING TOP 20
List all keywords entering top 20 for the first time this month. If none: "None this month."

SECTION 6 — BACKLINK PROFILE
CALL 4 — Referring domain detail (BACKLINKS):
  backlinks/referring_domains/live — target: {{domain}} (same parameters as SOP-1 STEP 4 CALL 1)
  limit: 100 (paginate with offset if total_count > 100, up to {{pkg.referring_domains_cap}} domains in total), order_by: backlinks desc. If total_count is higher than the cap, record the true total_count and label the list "top {{pkg.referring_domains_cap}} by backlinks"
  retrieve: domain, rank, backlinks, first_seen, backlinks_spam_score, referring_pages; record total_count as the true referring-domain total
  NEW LINKING WEBSITES THIS MONTH = the domains in this list with first_seen from {{report_start_date}} to {{report_end_date}}. When total_count is higher than the cap, write NO DATA instead: the list is not complete.

CALL 5 — New and lost velocity (BACKLINKS):
  backlinks/bulk_new_lost_referring_domains/live — targets: [{{domain}}]
  date_from: {{report_start_date}} (the count runs to today: always name both dates beside it)
  retrieve: new_referring_domains count, lost_referring_domains count
  A count that is missing from the reply is NO DATA, never 0.

CALL 6 — Spam check (BACKLINKS):
  backlinks/bulk_spam_score/live — targets: [referring domains from CALL 4]
  flag any domain with spam_score above 60

LARGE SWING RULE (backlinks and referring domains): compare Total Backlinks and Total Referring Domains only with
the previous data pull: last month's value, or the baseline value when this is the first report after the baseline.
If a figure moved by more than half between those two, up or down, do not compute or state a delta for it. Record
the current figure only, with the note "earlier figure not comparable: the data source changed which links it
lists". Never call the difference links lost or links gained. Growth against the baseline over several months is
normal: a figure that is far above the baseline but within half of last month's value gets its deltas as usual.

SECTION 7 — HISTORICAL RANK & TRAFFIC (momentum + skipped-month baseline)
SKIP CALL 7 when CALL 1 returned metrics.organic.count = 0 (the site has no organic keywords yet): the series would be empty, and this is one of the dearest calls in the step. Write "SECTION 7: skipped, 0 organic keywords, no history to read" and go on. STEP 10 then uses its fallback for fewer than 12 months of history, and skipped-month recovery writes its no-comparison line.
CALL 7 — Historical rank overview (DATAFORSEO_LABS, primary connection per the routing rule):
  dataforseo_labs/google/historical_rank_overview/live
  target: {{domain}}, location_code: {{location_code}}, language_code: {{language_code}}
  retrieve the monthly series of rank distribution (pos_1, pos_2_3, pos_4_10, …) + etv + is_new/is_up/is_down/is_lost for every available month; record how many months are available (verified ~6 for a thin/new site, up to 12+ for an established one). Feeds the momentum YoY/baseline check (STEP 10).
  SKIPPED-MONTH RECOVERY: if the prior month's r1-keywords-snapshot is missing because a month was skipped (per master-runner SKIPPED/MISSED MONTH handling), recover that month's rank distribution + ETV from this series for the delta rather than leaving it uncomputed — label it "recovered from historical_rank_overview," never fabricated. If the month is absent from the series too, write "— (prior month not run — no comparison)".

SECTION 8 — COMPETITOR RANKINGS
CALL 8 — for up to 3 competitors (first the ones in {{known_competitors}}, then the SOP-1 competitor list):
  dataforseo_labs/google/ranked_keywords/live, target: the competitor's domain, same location_code and language_code,
  limit: 100, order_by: ["ranked_serp_element.serp_item.etv,desc"]. Save keyword and position per competitor.
  No competitor known: write "SECTION 8: no competitors set" and tell the operator.
  STEP 3 compares this section with SECTION 8 of last month's r1-dfso-monthly.md. The first month has nothing to compare
  with: it is the starting point, and STEP 3 says so.

Return in exact markdown format as specified in SOP-7.
```

Save every figure a later step uses: the full monthly series of SECTION 7 and every breakdown of links included. A figure
from our SEO tools that is not in `r1-dfso-monthly.md` can't go in the report. Write the date of this pull at the top.

**Save two files:**
- `sop7-reports/{{month_year}}/r1-dfso-monthly.md`
- `sop7-reports/{{month_year}}/r1-keywords-snapshot-{{month_year}}.md`

---

## STEP 3 — CD: Competitor Delta

**Connection:** No MCP by default. If `{{pkg.serp_history_enrichment}}` = yes: Labs `historical_serp` (primary connection) for optional SERP-history enrichment.

**Read before running:**
- `sop7-reports/{{month_year}}/r1-dfso-monthly.md`
- `clients/{{domain}}/execution-tracker.md`

```
You are running a competitor delta analysis for an SEO client.
Domain: {{domain}} | Report month: {{report_month}}

Attached: r1-dfso-monthly.md (this month) and execution-tracker.md (previous data).

1. Compare the competitor rankings in SECTION 8 of r1-dfso-monthly.md with SECTION 8 of last month's
   r1-dfso-monthly.md. No earlier SECTION 8: write "First month of competitor data: the comparison starts next month".
2. Flag any competitor that gained 5 or more positions on a target keyword
   the client is actively pursuing.
3. Flag any competitor that appears to have published new content in the
   client's primary topic clusters (infer from ranking changes on informational keywords).
4. Output a competitor delta summary:
   RANKING GAINS — competitors moving up on the client's target keywords.
   CONTENT ACTIVITY — competitors active in the client's topic space.
5. End with a one-sentence WORK ORDER NOTE for next month's SOP-5 content plan.
ONLY IF `{{pkg.serp_history_enrichment}}` = yes — historical SERP enrichment (otherwise skip): for up to 3 of the client's top target keywords where a competitor gained, run dataforseo_labs_google_historical_serp (Labs, primary connection) for that keyword, location {{location_code}}, language {{language_code}}, to see how the SERP moved over the period — who rose or fell, and whether a featured snippet or AI Overview changed. Use it to sharpen the RANKING GAINS / CONTENT ACTIVITY narrative (a real competitor content push vs a SERP-feature shift). Provenance-or-PENDING; never infer SERP history you did not pull.

Output format:
## CD — Competitor Delta — {{report_month}} | {{domain}}
### RANKING GAINS
| Competitor | Keyword | Previous position | Current position | Change |
|---|---|---|---|---|
[rows, or "No significant ranking gains detected"]
### CONTENT ACTIVITY
[bullets, or "No new content activity detected"]
### WORK ORDER NOTE
[one sentence]
```

**Save as:** `sop7-reports/{{month_year}}/cd-competitor-delta-{{month_year}}.md`

---

## STEP 4 — R2: GA4 Monthly Traffic Pull

*(Skip if `{{month_number}}` = 1 — create placeholder: `r2-ga4-monthly.md` containing `DATA PENDING — Month 1`)*

**Connection:** GA4 source in `connectors.md` (recipes READY-GA4, R2)

**Data readiness check first:**
```
Using the GA4 source in `connectors.md` (recipe READY-GA4, organic filter), check if GA4 property {{ga4_property_id}} has organic session
data for {{report_start_date}} to {{report_end_date}}.
Return the total organic session count only.
If zero or error: stop and report the issue.
```
Only proceed with main prompt if data is confirmed.

```
You are collecting monthly GA4 traffic data for a client report.
Domain: {{domain}} | GA4 Property ID: {{ga4_property_id}}
Report month: {{report_month}} | Period: {{report_start_date}} to {{report_end_date}}
Client runs paid ads: {{paid_ads}}

Using the GA4 source in `connectors.md` (recipe R2; GA4 property {{ga4_property_id}}), retrieve (apply DATA INTEGRITY RULES M1–M3 — every comparison month is its
own live pull; never a remembered or back-solved figure):
1. Organic sessions: report month vs prior month vs same month last year
2. Organic users: report month vs prior month vs same month last year
3. Engagement rate: report month vs prior month vs same month last year
4. Average session duration: report month vs prior month vs same month last year
5. Sessions by channel, report month and prior month, with the client's main result per channel
   (the primary key event, when SOP-2 marked one):
   Always include: Organic Search, Direct, Referral, Social, AI Assistant, Other.
   If {{paid_ads}} = yes: include Paid Search.
6. The client's main result by month, the report month and the 12 months before it: from Organic Search
   and from everything else. No primary key event in ga4-conversions.md → write "NOT SET: no primary key
   event" and add to the operator notes that marking one adds the Your Results section to the report.
7. Visits from AI assistants by month (channel AI Assistant), from May 2026.
8. Organic sessions by month, the report month and the 12 months before it.

ZERO OR NO DATA: first pull the property's total sessions by month. In a month where the property has
sessions, a channel without a row had 0: write 0. This also holds for AI Assistant, in full months from
June 2026. Write NO DATA only for a month without any sessions in the property, or before its data began.
Save every month of every series, not only the latest figures: the report may use only what is in this file.

Return in exact markdown format as specified in SOP-7.
```

**Save as:** `sop7-reports/{{month_year}}/r2-ga4-monthly.md`

---

## STEP 5 — R3: GSC Monthly Search Performance Pull

*(Skip if `{{month_number}}` = 1 — create placeholder: `r3-gsc-monthly.md` containing `DATA PENDING — Month 1`)*

**Connection:** GSC source in `connectors.md` (recipes READY-GSC, R3)

**Data readiness check first:**
```
Using the GSC source in `connectors.md` (recipe READY-GSC), check if GSC property {{gsc_site_url}} has click data
for {{report_start_date}} to {{report_end_date}}.
Return the total click count only. If zero or error: stop and report the issue.
```
Only proceed if data is confirmed.

```
You are collecting monthly Google Search Console data for a client report.
Domain: {{domain}} | GSC Property URL: {{gsc_site_url}}
Report month: {{report_month}} | Period: {{report_start_date}} to {{report_end_date}}

Using the GSC source in `connectors.md` (recipe R3; property {{gsc_site_url}}), retrieve (apply DATA INTEGRITY RULES M1–M3):
1. Overall performance: total clicks, impressions, average CTR, average position.
   Pull the REPORT MONTH ({{report_start_date}} to {{report_end_date}}) and the PRIOR MONTH as
   TWO separate live queries this run; compute each MoM delta from those two live values only —
   never against an assumed or remembered prior figure. Label CTR as CTR and clicks as clicks;
   never report CTR (or any ratio) as a growth or delta figure.
   Also pull the same month last year (a third live query) and the 13-month trend (recipe R3.1b).
2. Top 10 queries by clicks:
   query | clicks | impressions | CTR | avg position | position delta vs prior month
   Leave Search Volume column blank — R6a cross-references from r1-keywords-snapshot.
   Then, from the full query list of both months:
   a) Clicks from searches with the client's name and from all others ({{brand_terms}}, as in recipe W6.5).
   b) CLOSEST TO MORE CLICKS: up to 8 searches without the client's name, average position 8 to 15, sorted
      by impressions. Never estimate the clicks they could bring. List every search that qualifies, up to the 8: none is left
      out by judgment.
3. Top 10 pages by organic clicks:
   page URL | clicks | change vs prior month | impressions | CTR | avg position | position change
   Then WHAT CHANGED, from the full page list of both months: the 4 or 5 pages with the biggest change in
   clicks, and one line "All other pages". Prior month + every line = report month, exactly. If the page
   list does not add up to the total in item 1, add a line "Not listed by page" with the difference.
4. Sitemap health (recipe R3.4): for each sitemap — submitted URLs, errors, warnings.
   List any errors or warnings flagged. Write "Indexed pages: PENDING — not available on
   this connection". Never report a connection-supplied "indexed" count (deprecated).
   The submitted figure can include pictures and videos, not only pages. Never compare it with a number of
   pages, and never make a finding or a job from that difference.
5. Google's AI answers (recipes R3.5 to R3.7): clicks and impressions by month since 18 May 2026; clicks and
   impressions by page, report month and prior month; the share of web clicks that came from AI answers.
   These clicks are already inside the total in item 1. Never add them to it. No data → write NO DATA, never 0.
SAVE: every month of every series, and clicks, impressions and average place in both months for every page and search
the report can name. The report may use only what is in this file.
EQUAL FIGURES in any list: the one with more impressions comes first, then alphabetical order.

Return in exact markdown format as specified in SOP-7.
```

**Save as:** `sop7-reports/{{month_year}}/r3-gsc-monthly.md`

---

## STEP 6 — DD: Content Decay Detection

*(Skip if `{{month_number}}` = 1 — no prior month data)*

**Connection:** No MCP by default. If `{{pkg.serp_history_enrichment}}` = yes: Labs `historical_serp` (primary connection) for optional SERP-history enrichment.

**Read before running:**
- `sop7-reports/{{month_year}}/r3-gsc-monthly.md`
- `clients/{{domain}}/execution-tracker.md`

```
You are running a content decay detection scan for an SEO client.
Domain: {{domain}} | Report month: {{report_month}}

Attached: r3-gsc-monthly.md and execution-tracker.md.

1. Read GSC performance data in r3-gsc-monthly.md.
2. Cross-reference against pages listed in execution-tracker.md.
3. Flag any page that dropped 30%+ in clicks or impressions vs previous month.
4. For each flagged page: URL, previous month clicks/impressions,
   current month clicks/impressions, percentage drop.
5. Categorise each:
   CONTENT DECAY — content outdated or outranked
   SEASONAL — likely seasonal pattern. Judge seasonality from the keyword's monthly_searches series (the keyword data / r1), NOT from Google or DataForSEO Trends (Trends is noisy/sparse for smaller markets and languages — verified 2026-09-21 — a soft cross-check only). Never invent a seasonal pattern; with no clear monthly signal, categorise DECAY or TECHNICAL, not SEASONAL.
   TECHNICAL — possible indexing issue — flag for SOP-3 check
   ONLY IF `{{pkg.serp_history_enrichment}}` = yes — historical SERP enrichment (otherwise skip): for the top flagged pages' primary keywords, run dataforseo_labs_google_historical_serp (Labs, primary connection) to see whether the drop coincides with a SERP change — a competitor rising, a new featured snippet, or an AI Overview appearing/expanding (which takes the click without a ranking loss). Note an AI-Overview-driven click loss where the historical SERP shows it. Provenance-or-PENDING.
6. End with a numbered REFRESH PRIORITY LIST for next month's SOP-5.

Output format:
## DD — Content Decay Detection — {{report_month}} | {{domain}}
### Flagged Pages
| Page URL | Prev clicks | Curr clicks | Drop % | Prev impr | Curr impr | Drop % | Category |
|---|---|---|---|---|---|---|---|
[rows, or "No pages dropped 30%+ this month"]
### REFRESH PRIORITY LIST
[numbered list, or "No refresh priorities this month"]
```

**Save as:** `sop7-reports/{{month_year}}/dd-content-decay-{{month_year}}.md`

---

## STEP 7 — R4: GBP Monthly Local Performance Pull

*(Skip if `{{local_seo}}` = no OR `{{month_number}}` = 1)*
*(If skipping: create placeholder `r4-gbp-monthly.md` with `NOT APPLICABLE — local_seo = no` or `DATA PENDING — Month 1`)*

**Connection:** GBP source in `connectors.md` (recipe R4)

```
You are collecting monthly Google Business Profile data for a client report.
Domain: {{domain}} | GBP Location ID: {{gbp_location_id}}
Report month: {{report_month}} | Period: {{report_start_date}} to {{report_end_date}}

Using the GBP source in `connectors.md` (recipe R4; location {{gbp_location_id}}), retrieve (apply DATA INTEGRITY RULES M1–M3 — pull each comparison month
live; never assume a prior figure):
1. Profile actions for the report month vs prior month:
   Profile impressions, Website clicks, Call clicks, Direction requests
2. Top 10 search terms that found the GBP listing this month.
   Include: search term | searchers (monthly unique users; a below-threshold value
   is shown as `< threshold`, never 0)
3. Reputation summary:
   Total reviews to date, New reviews this month,
   Average star rating (current), Review response rate

Return in exact markdown format as specified in SOP-7.
```

**Save as:** `sop7-reports/{{month_year}}/r4-gbp-monthly.md`

---

## STEP 7.4 — AT: Tracked AI Questions

*(Run only when `{{pkg.ai_tracked_questions}}` = yes AND `clients/{{domain}}/ai-tracked-prompts.md` exists with at least one question. Otherwise create the placeholder `at-ai-tracked-prompts-{{month_year}}.md` containing `NOT APPLICABLE — tracked AI questions are off for this package` (or `NOT APPLICABLE — no tracked-questions file`) and go to VG.)*
*(Runs in Month 1 too: the first run is the baseline.)*

**Connection:** DataForSEO `api_request`. **Cost:** each test run is one paid call (DataForSEO's task price plus what the AI model charges; the reply's `cost` field has the real figure when it is returned). Before the first call, tell the operator the number of calls (questions × `{{pkg.ai_tracked_runs}}`).

Read: `clients/{{domain}}/ai-tracked-prompts.md` (settings, questions, baseline) and, if present, `sop7-reports/{{prev_month_year}}/at-ai-tracked-prompts-{{prev_month_year}}.md`.

**Model — never hardcoded.** First call `GET ai_optimization/chat_gpt/llm_responses/models` (free) and keep only the models with `web_search_supported` = true. Then:
- `model_name` in the client's file names a model that is in that list → use it.
- `model_name` = `auto` (the default): use the model last month's AT file recorded, if it is still in the list. On the first run, or when that model is no longer listed, use the first model in the list, and tell the operator which one before the first call.
- A pinned model that is no longer listed → tell the operator, and use the `auto` rule for this run.
Use the same model for every question and every run of the month. Record the model at the top of the AT file. If it differs from last month's, add the line `MODEL CHANGED: <old> → <new>` (results before and after a model change are not directly comparable).

```
For EACH question, run it {{pkg.ai_tracked_runs}} times, each run a SEPARATE call:
POST ai_optimization/chat_gpt/llm_responses/live
  user_prompt: the question text EXACTLY as in the file
  model_name: the model chosen above
  web_search: true
  web_search_country_iso_code: from the file
  web_search_city: from the question's row, only if set
  max_output_tokens: 1200
  tag: {{domain}}-{{month_year}}-<question id>-run<n>

Per run, record: datetime, model_name, cost (if returned); MENTIONED yes/no (any client_match_terms in the
answer text OR the client's domain in the cited sources); the order in which the client is named among the
businesses in the answer (1 = first, or "not named"); other businesses named; cited source domains; any
statement about the client that is wrong or out of date versus client-onboarding.md (quote it, under 15 words).

Per question, summarise: mentioned in X of N runs; named first in Y of N runs; change vs last month and vs the
baseline (from the two files above only, never assumed); competitors named most often; client URLs cited.
```

**Data rules:** the DATA INTEGRITY RULES apply (a live pull this run, never reused). Write results as "in X of N test runs", never as a rank or a fixed position: this is a sampled signal. If a call errors, retry once; if it fails again, record PENDING for that run and count only completed runs. Every run PENDING → the file says PENDING and the report writes {{label.not_available}} for this part.

**First run:** write each question's model, X of N and Y of N into the Baseline table of `ai-tracked-prompts.md` (back the file up first, per the master-runner retention rule).

Any wrong fact found → add a one-line WORK ORDER NOTE for next month's SOP-5 (fix or clarify the source page).

**Save as:** `sop7-reports/{{month_year}}/at-ai-tracked-prompts-{{month_year}}.md`

---

## STEP 7.5 — VG: Metrics Verification Gate (BLOCKING — ASSERT AND HALT)

**Connection:** DataForSEO MCP (R1 headline) + the Google-data connection in `connectors.md`, recipe VG (R2 GA4, R3 GSC, R4 GBP headlines).
This gate is a blocking assertion, not a note. No narrative (R5/R6a/R6b) is written until it
returns PASS. On any failed assertion it HALTS the run.

**Property/account resolution (like-for-like):** Before re-pulling, resolve {{ga4_property_id}},
{{gsc_site_url}}, {{gbp_location_id}}, {{location_code}} and {{language_code}} from
client-onboarding.md — the SAME canonical IDs R1–R4 used — so the re-pull hits the identical
verified property/account. A property or account mismatch between the original pull and the
re-pull is itself a HARD STOP (a past incident showed that this mismatch is a real failure mode).

**Read before running:** r1-dfso-monthly.md, r2-ga4-monthly.md (skip if Month 1 PENDING),
r3-gsc-monthly.md (skip if Month 1 PENDING), r4-gbp-monthly.md (skip if placeholder).

Re-pull, live, for {{report_start_date}}–{{report_end_date}} (and the prior month wherever a
delta is claimed) — each an INDEPENDENT query, not a reread of the R-files:
  1. GSC clicks (report + prior month)          — GSC (connectors.md)
  2. GSC impressions (report + prior month)      — GSC (connectors.md)
  3. GSC avg CTR + avg position                  — GSC (connectors.md)
  4. GA4 organic sessions (report + prior month) — GA4 (connectors.md)
  5. DR + total organic keywords                 — DataForSEO Labs
  6. Total backlinks / referring domains         — DataForSEO Backlinks
  7. GBP profile actions (if local_seo = yes)    — GBP (connectors.md)
  8. The client's main result (report + prior month), if a primary key event is set (GA4, connectors.md)
  9. Clicks from Google's AI answers and visits from AI assistants (report + prior month), where R2 and R3 have data
 10. Every monthly series that becomes a chart (R2 items 6 to 8, R3 items 1 and 5): the report month, the prior month and
     two months from the middle of the series

**Assertions — tolerance = ±2% or ±1 whole unit, whichever is larger:**
  A1 Each headline value in R1–R4 MUST match its independent re-pull within tolerance.
  A2 Each stated delta MUST equal (report − prior) / prior from the two live values, correctly
     SIGNED. A delta whose sign disagrees with the live values (e.g. "+60.7%" when impressions
     fell) FAILS.
  A3 Every metric MUST be labelled as the exact quantity pulled (no CTR-as-growth, no
     ratio-as-delta).

**Output** (save as `sop7-reports/{{month_year}}/vg-verification-{{month_year}}.md`):
```
VG — Metrics Verification Gate — {{report_month}} | {{domain}}
Result: PASS / HARD STOP
| Metric | In report | Re-pull | Within tolerance? |   [one row per metric]
Delta sign check (A2): PASS / FAIL [details]
Label check (A3): PASS / FAIL [details]
Property/account match: PASS / FAIL [details]
```

**⛔ If ANY assertion (A1/A2/A3) or the property/account match fails → HARD STOP.** Do NOT proceed
to R5/R6a/R6b. Overwrite the offending R1–R4 file with the re-pulled values, re-run VG, and
continue only on PASS. Log the failure in system-improvement-log.md. This gate cannot be bypassed
by operator instruction.

---

## STEP 8 — R5: Work Log Preparation + KPI Tracker Update

**Connection:** No MCP.

### Part A — Prepare work-log-final.md

**Month 1 path** (`{{month_number}}` = 1):
Read `clients/{{domain}}/client-onboarding.md` and `clients/{{domain}}/sop4-strategy/p10-action-plan.md`.
Create `work-log-final.md` in two parts:
1. Setup and strategy work completed this month (onboarding, baseline, audit, strategy), from the two files above. These are setup items; never present them as changes made on the website.
2. Work delivered on the website this month, from the SOP-6 execution record ONLY: apply the Month 2+ path below in full (DATA INTEGRITY RULE C1, rules 1 to 5, and its stop rule for a missing or incomplete execution record). SOP-6 runs in Month 1 too, so the kickoff report lists what it actually delivered: only rows with State `published-live` or `live-verified`. Never list a planned item from p10-action-plan.md as delivered.
Use the three-field format: `[CATEGORY] Description | URL | Client benefit`

**Month 2+ path — CANONICAL EXECUTION RECORD ONLY (apply DATA INTEGRITY RULE C1):**

The delivered-content list is built ONLY from the SOP-6 canonical execution record for this
month, in `clients/{{domain}}/sop6-execution/{{month_year}}/`:
  - `publish-log.md` (SOP-6 delivery record — created at E0, a row appended per item at
    E1/E2/E3 with State `draft-on-live`, annotated at E8 to `published-live` and at E8.5 to
    `live-verified`) — the authoritative "what was actually delivered" list. SOP-6 works
    DIRECT-ON-LIVE (Respira); there is no staging environment. In SOP-6 manual mode, rows go
    `handed-over` → `applied-by-operator` → `live-verified`; only `live-verified` manual items count.
    Read each row's State. ONLY `published-live` and `live-verified` count as delivered this
    cycle. `draft-on-live` means built-but-not-published (E8 did not publish it) and is NOT
    delivered. A row with no State, or an item present only in a plan, is NOT delivered. This
    does not relax the HARD STOP below.
  - `work-log-{{month_year}}.md` (E9) — compiled work log (three-field format).
  - `open-items.md` — deferrals/failures. Anything OPEN here was NOT delivered.

Rules:
1. Build work-log-final.md's delivered-content entries ONLY from items confirmed in
   `publish-log.md`, cross-checked against `work-log-{{month_year}}.md`.
2. NEVER source a delivered-content claim from a content plan,
   `content-plan-{{month_year}}-approved.md`, a strategy doc, the execution-tracker's plan rows,
   or memory. "Produced" or "approved" is NOT "delivered" — only items with State `published-live` or `live-verified`
   in publish-log.md count.
3. Never list a deliverable absent from the execution record; never omit one present in it.
4. An item still OPEN in `open-items.md` is reported as pending/not-delivered, never delivered.
   A line you changed to `DEFERRED to <month> — <reason> — approved by the operator on <date>` is not OPEN. It doesn't stop
   the report, and it is never shown as delivered. Only the operator can approve a deferral.
5. Add genuine off-site work not captured by SOP-6 ONLY where you have a concrete record; label
   its source.
6. Work that can't be seen on a page (a server setting, a redirect, a sitemap) counts as `live-verified` only with a
   recorded check, such as the redirect's result. Without one it stays `published-live`: "Done by our team".
7. The check must be later than the last change to the same item. After a later change, check it again. Without a new
   check it counts as `published-live`.

**⛔ HARD STOP — missing/incomplete execution record.** If `sop6-execution/{{month_year}}/` is
absent or empty, or `publish-log.md` is missing, or `open-items.md` still has unresolved OPEN
items, do NOT fill the delivered-content list from a plan or memory. STOP and flag the operator:
"SOP-6 execution record for {{month_year}} is missing/incomplete — cannot verify delivered
content. Confirm SOP-6 E8.5/E9 completed and publish-log.md exists before SOP-7 proceeds."

Use same three-field format. Save as `work-log-final.md`.

**Save as:** `sop7-reports/{{month_year}}/work-log-final.md`

---

### Part B — Update KPI Tracker

**Read before running:**
- `clients/{{domain}}/kpi-tracker.md`
- `sop7-reports/{{month_year}}/r1-dfso-monthly.md`
- `sop7-reports/{{month_year}}/r2-ga4-monthly.md` (Month 2+ only)
- `sop7-reports/{{month_year}}/r3-gsc-monthly.md` (Month 2+ only)

```
You are updating the KPI tracker for a client.
Report month: {{report_month}}

All attached files have been read.

Add a new row for {{report_month}} using these sources:
  Sessions from r2-ga4-monthly.md (Organic Sessions — This Month)
  MoM % calculate from r2-ga4-monthly.md (This Month vs Last Month)
  GSC Clicks from r3-gsc-monthly.md (Total Clicks — This Month)
  Impressions from r3-gsc-monthly.md (Total Impressions — This Month)
  Avg Pos from r3-gsc-monthly.md (Average Position — This Month)
  DR from r1-dfso-monthly.md (Domain Rank — current value)
  Ref Domains from r1-dfso-monthly.md (Total Referring Domains — current)
  KW Top 10 from r1-dfso-monthly.md Section 2 (Top 3 + Page 1 lower)
  Pages Indexed leave blank (—) — Google's indexed-pages count is not available on the v1.0
               connection; never fill it from sitemap figures or any other source
  Ext. Links from r1-dfso-monthly.md Section 6 (Total Backlinks)
  CWV leave blank (—)
  Leads from r2-ga4-monthly.md item 6 (the client's main result, all channels, this month); blank (—) when no
               primary key event is set
  AI Clicks from r3-gsc-monthly.md item 5 (this month); blank (—) when there is no data
  AI Visits from r2-ga4-monthly.md item 7 (this month); blank (—) when there is no data
               If the table has no AI Clicks and AI Visits columns yet, add both before Package and write — in
               the earlier rows. This is the only change ever made to earlier rows.
Use the tracker's own column names. Sessions = Organic Traffic, KW Top 10 = Keywords Top10, Ext. Links =
Backlinks. Fill Keywords Top3 and Top20 and ETV from r1 as well. The tracker has no MoM column: leave the MoM out.
  Package carry forward from most recent row

Return the complete updated kpi-tracker.md table with ALL rows — Baseline,
all previous months, and the new {{report_month}} row.
Do not remove or modify any existing rows. The one exception is a second run of the same month: update that month's row.
Format as a clean markdown table.
```

**Save:** overwrite `clients/{{domain}}/kpi-tracker.md` with the updated table.

---

## STEP 9 — LL: Learnings Log Update

**Connection:** No MCP.

**Read before running:**
- `sop7-reports/{{month_year}}/r1-dfso-monthly.md`
- `sop7-reports/{{month_year}}/r2-ga4-monthly.md`
- `sop7-reports/{{month_year}}/r3-gsc-monthly.md`
- `sop7-reports/{{month_year}}/work-log-final.md`
- `sop7-reports/{{month_year}}/cd-competitor-delta-{{month_year}}.md`
- `sop7-reports/{{month_year}}/dd-content-decay-{{month_year}}.md`
- `clients/{{domain}}/learnings-log.md`

```
You are adding a dated entry to the learnings log for an SEO client.
Domain: {{domain}} | Report month: {{report_month}} | Entry date: {{snapshot_date}}

All attached files have been read.

Produce a single dated entry to append to learnings-log.md.
Use this exact structure:

---
## {{report_month}} — {{snapshot_date}}

**What moved:** [which keywords, pages, or metrics improved and what drove it]

**What underperformed:** [what didn't move as expected — one-sentence hypothesis]

**Client signals:** [what the client approved quickly vs pushed back on — infer from work-log-final.md]

**Competitor signal:** [notable competitor movement — name competitor, describe action.
If no notable movement: "No significant competitor movement this month."]

**Content decay flags:** [pages flagged by DD — page title, URL, drop %.
If none flagged: "None flagged this month."]

**One adjustment for next month:** [one specific, concrete recommendation for SOP-5. If the AT file has a wrong-fact WORK ORDER NOTE, carry it into this line.]

---

Output the new entry text only — not the full learnings-log.md file.
```

**Append** the new entry to `clients/{{domain}}/learnings-log.md`.

---

## STEP 10 — MS: Momentum Score

**Connection:** No MCP.

**Read before running:**
- `sop7-reports/{{month_year}}/r1-dfso-monthly.md`
- `sop7-reports/{{month_year}}/r2-ga4-monthly.md`
- `sop7-reports/{{month_year}}/cd-competitor-delta-{{month_year}}.md`
- `sop7-reports/{{month_year}}/dd-content-decay-{{month_year}}.md`
- `sop7-reports/{{month_year}}/work-log-final.md`
- `clients/{{domain}}/sop6-execution/{{month_year}}/open-items.md`
- `clients/{{domain}}/BASELINE-SNAPSHOT.md`

```
You are calculating the monthly momentum score for an SEO client.
Domain: {{domain}} | Report month: {{report_month}}

All attached files have been read.

Assess three inputs and calculate the momentum score.

1. Keyword ranking trend: are target keywords moving up, flat, or down?
   (from r1-dfso-monthly.md)
   If the pull date in r1 is more than 7 days after {{report_end_date}}, don't use those rankings for the status. Use
   the average place and the impressions in r3-gsc-monthly.md, report month against prior month, and say so in the line.
2. Organic traffic trend: up, flat, or down vs previous month?
   (from r2-ga4-monthly.md — if DATA PENDING Month 1, score as FLAT)
3. Content delivery: was this month's planned content delivered in full,
   partially, or not delivered? (compare work-log-final.md with this month's approved content plan and
   open-items.md; no plan on file: judge by the work log and the open items, and say so)

Scoring logic:
  ON TRACK: two or more inputs positive, none significantly negative
  WATCH: mixed — one positive, one flat, one negative — or two flat
  ACT: two or more inputs negative, or any single input shows >20% severe MoM drop —
      BUT before scoring ACT on a single >20% MoM drop, check that metric's YoY / baseline
      context using the historical_rank_overview series (r1 SECTION 7): compute a YoY comparison ONLY if
      ≥12 months of history exist; if fewer than 12 months are available (typical for a new/thin site —
      verified ~6 months), do NOT fabricate a YoY — fall back to the available-window / baseline comparison
      (r1 vs BASELINE-SNAPSHOT.md and the oldest available month) and label it "insufficient history for YoY
      (N months available)". If it is
      still up vs baseline / up YoY, the MoM fall is normalisation off a peak, not a decline:
      score WATCH (not ACT) and note "MoM -X% but +Y% vs baseline — normalising off a peak".
      Score ACT on a single-input drop only when it is also down vs baseline or YoY.

Output in this exact format:

MOMENTUM SCORE — {{domain}} — {{report_month}}
Score: [ON TRACK / WATCH / ACT]
Keywords: [UP / FLAT / DOWN] — [one sentence]
Traffic: [UP / FLAT / DOWN] — [one sentence]
Content delivery: [FULL / PARTIAL / MISSED] — [one sentence]
Recommended action: [one sentence: what the agency should do or say to the client. Internal line: it never appears in the report]
```

**Save as:** `sop7-reports/{{month_year}}/ms-momentum-score-{{month_year}}.md`

---

## STEP 11 — Update Execution Tracker

**Connection:** No MCP.

Before running R6a, update `clients/{{domain}}/execution-tracker.md` with this month's data:
- Append this month's keyword milestone log (from R1 Section 4 — new Top 10/5/1 entries)
- Append this month's competitor snapshot summary (from CD output)
- Append any content decay flags (from DD output)
- Append this month's published content list (from work-log-final.md CONTENT entries — which per
  STEP 8 Part A derive only from the SOP-6 canonical execution record, never a plan). Mark each
  row with its verified status (`published-live` / `live-verified` from publish-log.md);
  never mark a page delivered that is not `published-live` or `live-verified` in
  publish-log.md.

This step ensures milestone detection works correctly in the next month's R1.

**Append to:** `clients/{{domain}}/execution-tracker.md`

---

## STEP 12 — R6a: Report Content Draft

**Connection:** No MCP. Read all report files.

**Read before running:**
- `sop7-reports/{{month_year}}/r1-dfso-monthly.md`
- `sop7-reports/{{month_year}}/r2-ga4-monthly.md` (or PENDING placeholder)
- `sop7-reports/{{month_year}}/r3-gsc-monthly.md` (or PENDING placeholder)
- `sop7-reports/{{month_year}}/r4-gbp-monthly.md` (or placeholder)
- `clients/{{domain}}/sop2-analytics/ai-visibility.md` (AI-visibility — Google AI Overview; from SOP-2 W12)
- `sop7-reports/{{month_year}}/at-ai-tracked-prompts-{{month_year}}.md` (AT tracked AI questions, or the NOT APPLICABLE placeholder)
- `sop7-reports/{{month_year}}/work-log-final.md`
- `clients/{{domain}}/kpi-tracker.md`
- `clients/{{domain}}/BASELINE-SNAPSHOT.md`
- `clients/{{domain}}/client-onboarding.md`
- `sop7-reports/{{month_year}}/ms-momentum-score-{{month_year}}.md`
- `sop7-reports/{{month_year}}/a0-algorithm-check-{{month_year}}.md`
- `clients/{{domain}}/sop4-strategy/p10-action-plan.md` (Month 1 only)
- `clients/{{domain}}/sop4-strategy/p3-keyword-strategy.md` (Month 1 only)

```
You are drafting the written content for a monthly SEO performance report.
Output is a structured markdown file (r6-draft.md) passed to R6b for HTML building.
Do NOT write any HTML code. Do NOT include formatting instructions.
Output clean, professional written content only.

CLIENT VARIABLES
Client name: {{client_name}}
Client gender: {{client_gender}}
Domain: {{domain}}
Report month: {{report_month}}
Month number: {{month_number}}
Package: {{package}}
Report depth: {{pkg.report_depth}} (standard = core sections; extended = add deeper detail and optional sections)
Local SEO: {{local_seo}}
Language: {{report_language}}
Agency name: {{agency_name}}
Project start: {{project_start_month}}
Paid ads: {{paid_ads}}

All data files are attached. Read every file carefully before writing.

GENDER AGREEMENT RULE (only if the {{report_language}} pack has grammatical_gender: yes):
Read {{client_gender}} from the variable above.
If male: use masculine verb forms and adjectives throughout all narrative.
If female: use feminine verb forms and adjectives throughout all narrative.
Never mix forms within the same report.

LANGUAGE STANDARDS (every report):
Apply `language-packs/en/writing-standards.md` (universal rules; dash rule per {{dash_ban}}) to all
narrative. If {{report_language}} is not `en`, also apply `language-packs/{{report_language}}/writing-standards.md`
(native register, never translated from an English draft; phone and range formats from that pack's
locale.md; keep established English SEO terms in English rather than calquing them). Keep client name,
domain, URLs, and tool names in their original form.

== REPORT MODE ==========================================================
If {{month_number}} = 1: write every section in the KICKOFF REPORT list below.
If {{month_number}} > 1: write every section in the STANDARD MONTHLY REPORT list below (Section 11 only when {{local_seo}} = yes).
The two lists below are the authority for which sections exist and how many. No section count is fixed anywhere else.

Output each section using this exact format:
  ## SECTION N — [Section Title]
  [All written content for this section]
  The long dash in this heading format is draft structure, not client-facing text: the dash rule ({{dash_ban}}) applies to client-facing text only, so the draft keeps these headings exactly as shown and R6b never copies the dash into the report.

Write fully — every narrative sentence, every table row, every bullet —
populated with real data from attached files. No placeholder brackets. No meta-commentary.

== KICKOFF REPORT (month_number = 1) ====================================
## SECTION 1 — Cover: write only: COVER — auto-generated by R6b
## SECTION 2 — {{label.exec_summary_heading}} (4 sentences: start + setup + strategy + expectations)
## SECTION 3 — Your SEO Starting Point (baseline metrics table + top 5 keywords + AI-Visibility baseline)
   AI-Visibility baseline — from ai-visibility.md, same three parts as the standard report (mention footprint; top cited source domains, client + competitors; AIO citation presence), labelled "baseline" so later months read as growth against it. Plus part (4) {{label.ai_tracked_heading}}, labelled baseline — from the AT file, per question: the question, mentioned in X of N test runs, named first in Y of N; then the line {{label.ai_tracked_varies_note}} Omit part (4) entirely if the AT file is NOT APPLICABLE. Parts (1) to (3) are Google AI Overview only. ChatGPT appears ONLY as part (4), from the AT file; the chat_gpt LLM Mentions data in ai-visibility.md stays internal and is never reported. Label as AI-answer visibility, not traffic. If PENDING, write {{label.not_available}}
## SECTION 4 — Keyword Opportunity Overview (clusters + top 10 target keywords table)
## SECTION 5 — Work Completed (from work-log-final.md, grouped by category)
## SECTION 6 — Your 90-Day Roadmap (from p10-action-plan.md — 3 sprint tables. Before writing them, compare every roadmap task with work-log-final.md: a task that Section 5 lists as delivered is marked done, in the report language, and is never shown as upcoming)
## SECTION 7 — What to Expect Next Month (4–5 bullets, package-aware, local if applicable)
## SECTION 8 — Cumulative KPI Tracker (the kpi-tracker.md table, with the columns CLIENT-FACING TABLES below allows; note Month 1 = baseline only)

== STANDARD MONTHLY REPORT (month_number > 1) ===========================
## SECTION 1 — Cover: write only: COVER — auto-generated by R6b
## SECTION 2 — {{label.exec_summary_heading}} (4 sentences: result or traffic + keyword highlight + work item + next focus; then three cards: what went well, what needs attention, what we do next; then the numbers strip)
## SECTION 3 — Your Results (the client's main result by month, from search and from everything else; table by source: visits, change, results, share of visits that led to one. Leave the section out when r2 says NOT SET)
## SECTION 4 — Organic Traffic (sessions, users, engagement rate and average session duration with MoM + YoY; organic sessions by month; channel breakdown)
   If a standing rule in client-onboarding.md excludes a part of the report for this client, follow it, leave out that part only, and name it in the operator notes.
## SECTION 5 — Search Performance (clicks/impressions/CTR/pos table with MoM + YoY, and a trend for each)
   Include algorithm context note from a0 file if ALGORITHM CONTEXT flag is present.
## SECTION 6 — What Changed, and Why (the WHAT CHANGED lines from r3 as a step chart from last month to this month; then a reason for each big step, with its evidence, and how sure we are: clear, likely or not known yet)
   A reason needs evidence from this month's files: a page we changed (work-log-final.md), a place gained or lost, more or fewer impressions, a new link, a competitor's new page, a confirmed algorithm update. "Clear" only when nothing else explains it. Never invent a reason: "not known yet" is a good answer.
   Credit a page only with the clicks Search Console lists for that same address. An average place with fewer than 100 impressions in either month can't support "clear" or "likely".
## SECTION 7 — Pages and Searches (top 10 queries + top 10 pages, each with its change; searches with the client's name counted apart)
   Cross-reference Search Volume from r1-keywords-snapshot; where it is not found, write {{label.not_available_short}} in the cell (never a dash).
## SECTION 8 — Keyword Rankings (distribution as bars, this month against last month, + milestones + movers + new in top 20 + closest to more clicks)
   The closest-to-more-clicks table uses Search Console averages. Say so under it, because the other tables use rankings from our SEO tools.
   Rankings and link figures from our SEO tools are a snapshot: name the date once in Sections 8 and 10 ("as of 2 December").
## SECTION 9 — AI Search
   Two figures first, always apart, never added together: (A) clicks from Google's AI answers, from r3 item 5: by month, by page, and as a share of Google clicks. They are already part of the clicks in Section 5: say so. (B) visits from AI assistants, from r2 item 7: by month, with the results they brought. Say that some visits arrive without a source and are not counted. No comparison with a month before the data began (Google's AI answers: 18 May 2026; AI assistants: 13 May 2026).
   AI VISIBILITY (Google AI Overview) — from ai-visibility.md: report the client's AI-Overview presence as its own sub-block, each part labelled as AI-answer visibility, NOT website traffic: (1) mention footprint (domain mentions + AI-search-volume); (2) top cited source domains in AI Overviews (client + competitors); (3) AI-Overview citation presence (how many ranking terms trigger an AI Overview, and on how many the client is cited); (4) {{label.ai_tracked_heading}} — from the AT file, per question: the question, mentioned in X of N test runs, named first in Y of N, change vs last month and vs the baseline, the competitors named most often; then the line {{label.ai_tracked_varies_note}} If the AT file has a MODEL CHANGED line, say in one plain sentence that the AI model behind these answers changed this month, so this month is not directly comparable with earlier months (do not name model versions). Omit part (4) entirely if the AT file is NOT APPLICABLE. Report per-surface — do NOT roll it into one composite score. Parts (1) to (3) report ONLY the Google AI Overview surface. ChatGPT appears ONLY as part (4), from the AT file; the chat_gpt LLM Mentions data in ai-visibility.md stays internal and is never reported. If ai-visibility.md is PENDING or empty, write {{label.not_available}} for parts (1) to (3).
## SECTION 10 — Domain Authority and Backlinks (DR + ETV tables + referring domains)
   DR and ETV are always shown as tables. Tiles can be added, but never replace a table.
## SECTION 11 — Local SEO (INCLUDE only if {{local_seo}} = yes — GBP actions + search terms + reviews)
## SECTION 12 — Index & Sitemap Health (sitemap submitted / errors / warnings table + 1 paragraph summary; indexed pages shown only as {{label.not_available}})
## SECTION 13 — Competitor Snapshot (from cd-competitor-delta — ranking gains + content activity)
## SECTION 14 — Work Completed (from work-log-final.md ONLY — execution-record-verified per
   STEP 8 Part A; do not add, infer, or re-caption any delivered item not present there). Each item carries a label: "Checked on the site" for `live-verified`, "Done by our team" for `published-live`. Anything we need from the client goes in its own box, with a date. When no date was agreed, ask the operator; without an answer, leave the date out and say so in the operator notes. Say what a job is meant to do; state an outcome only when this month's data shows it.
## SECTION 15 — Priorities for Next Month (5–7 items, category labels, package-aware; each with its reason from this report)
## SECTION 16 — Cumulative KPI Tracker (the kpi-tracker.md table, with the columns CLIENT-FACING TABLES below allows; the current month is the last row and R6b highlights it; write no marker text in the row)
   Every row of the tracker is shown, the Baseline row included, also when all its cells are empty: an empty cell reads {{label.not_available_short}}.

== HEADINGS THAT SAY SOMETHING ==========================================
Under each section title, write one finding line: a short sentence with a fact from this month, such as
"Search brought 38 of your 56 quote requests". It must be true, and clear without reading the section.
Recalculate every figure in a sentence from the data files, above all sums of a few rows, and count items in
the data, not in the draft.

== SMALL NUMBERS ========================================================
Give a percentage change only when the earlier figure is 100 or more. Below that, give the two counts
("34, from 17 in October"). From 0, never a percentage. Words such as "doubled" or "tripled" follow the same rule. When impressions were below 100 in either month,
the average place may stand in a table, but not in a finding line and not as a success.

== LANGUAGE =============================================================
If {{report_language}} = en: all narrative in English.
If {{report_language}} is another pack code: ALL narrative natively in that language.
  Data values (numbers, URLs, dates, keywords) unchanged.
  Section labels also in that language.
  Section 2 heading must be exactly {{label.exec_summary_heading}} from that pack.

== MISSING DATA =========================================================
If any file, section or single item is missing or PENDING, write for it only the neutral line
  {{label.not_available}}
(from the {{report_language}} pack; in English: "Not available this month."). Never explain why, never
promise when, and never name a data connection, vendor, tool, API or MCP. The reason goes in
the operator notes and system-improvement-log only.
Write that line at most once per section: name the missing parts together in it. A section where everything is
missing holds only its finding line and that one line.
A missing value is never shown as a dash of any kind. In running text it reads {{label.not_available}}. In a
table cell, a card or a tile it reads the short label {{label.not_available_short}} (in English: "N/A").
Internal markers from the data files (a dash, PENDING, "not computed") are never copied into the draft.

== CLIENT-FACING TABLES =================================================
A table cell holds the value and nothing else. Never put a working note in a table or next to a figure:
no bracketed remark after a number (for example "43 (41 main domains)": a second figure gets its own
column or is left out), no internal marker, no sentence about how or when the data was pulled, no file name or step
name. What you need to remember goes in the operator notes, not in the draft.
Columns: a table shows only the columns that hold at least one value in the rows shown. A column that is
empty in every row is left out (usually Pages Indexed and CWV, Leads when no main result is set, and the AI
columns when there is no data).
Width: every table must fit a printed portrait page. If more than 8 columns remain, split the table into
two tables that each repeat the first column (for the KPI tracker: the month).

== LARGE BACKLINK SWINGS (kickoff and standard reports) =================
The report compares backlinks and referring domains only with the previous data pull: last month's figure, or the
baseline when this is the first report after it. If the figure moved by more than half between those two, up or
down, the report shows the current figure only, with no change figure: no delta, arrow or pill for it, and
{{label.not_available_short}} in a change cell of a table. It says in one plain sentence that the earlier figure is
not comparable, because the data source changed which links it lists. It never says "links lost" or "links gained".
Growth against the baseline over several months is normal and is reported as usual.

== MOMENTUM SCORE PLACEMENT ============================================
Include the Momentum Score card from ms-momentum-score-{{month_year}}.md
at the very top of the report content, ABOVE Section 2, as a standalone block.
The card shows the status word (ON TRACK / WATCH / ACT) and its three reasons (the Keywords, Traffic and
Content delivery lines) as text. It has no gauge: the gauge appears once, on the cover.

Save as: r6-draft.md
```

**Save as:** `sop7-reports/{{month_year}}/r6-draft.md`

---

## STEP 13 — R6b: HTML Report Builder

**Connection:** No MCP. Reads r6-draft.md only.

**Output format:** One `.html` file. Nothing is loaded from outside the file: no web fonts, no scripts. So it shows complete in an email preview, on a phone and offline. Opens in any browser. Printable to PDF via browser print dialog.

**Read before running:**
- `sop7-reports/{{month_year}}/r6-draft.md`
- `clients/{{domain}}/client-onboarding.md` (for `{{report_language}}` and `{{local_seo}}`)
- `clients/agencies/{{agency_logo}}` (the logo file to embed; skip when `{{agency_logo}}` = `none`)
- `report-design.md` (the stylesheet, the building blocks and the chart rules)

---

### R6b DESIGN SPECIFICATION

**`report-design.md` is the design.** Copy its stylesheet unchanged into the report's `<style>` element, never by
retyping it. Then set only the brand colors at its top:
- `--brand` = `#{{agency_primary_colour}}` and `--accent` = `#{{agency_secondary_colour}}` (stored without `#`).
- `--on-brand` = `#ffffff`, or `#0d1526` when white text on the brand color has a contrast below 4.5 to 1 (light brand colors such as yellow, orange or light green). Calculate it, don't judge it by eye. For such a light color also set `--brand-ink` to `color-mix(in srgb,var(--brand) 40%,#0b1220)` and `--tile` to `var(--brand)`.

**Text direction:** `<html lang="{{lang.html_lang}}" dir="{{lang.text_direction}}">` from the {{report_language}} pack (en: `lang="en" dir="ltr"`). For a pack that needs its own font, put `{{lang.report_font_stack}}` first in `--head` and `--text`. Charts always run left to right (the stylesheet sets it).

**White-label:** No {{provider_name}} branding anywhere in the output. Agency name = `{{agency_name}}`.

**White-label data-source rule:** the report never names DataForSEO, Windsor.ai, any data connection, API or MCP, and never shows a raw GA4 property ID, Search Console property string or Business Profile location ID. Data is attributed only to the client's own Google products (Google Analytics, Search Console, Business Profile) or "our SEO tools". Unavailable items read {{label.not_available}} (R6c scans the saved file). Before saving, scan the finished HTML (case-insensitive) for `dataforseo`, `windsor`, `connectors.md`, `mcp`, `not available on this connection`, this client's actual ID values, and "pending" used as a marker for unavailable data, as check 3 of R6c defines it (PENDING in capitals; "data pending"; a cell, card or tile that says only "pending"; a normal sentence that uses the word is fine) — any hit → fix and re-scan.

---

### R6b LAYOUT CONSISTENCY LOCK

Goal: reports look the same month-to-month and client-to-client — layout only.

- IF a prior report exists for this client
  (`clients/{{domain}}/sop7-reports/{{prev_month_year}}/{{domain}}-seo-report-{{prev_month_year}}.html`; Month 2: the prior file is the kickoff — different format — treat as no prior report), match its
  section ORDER and component structure (same section sequence; same card/table/chart component
  types per section). Deviate only where this month's data legitimately requires it (a section
  with no data becomes the neutral {{label.not_available}} note).
- IF no prior report exists (Month 1, or a client's first standard report), build from the DESIGN
  SPECIFICATION below as-is. Do NOT hard-stop or block looking for a prior report that does not
  exist.
- A later month with nothing to compare a figure with (no prior report or snapshot for it, for example after a
  skipped month): the comparison for that figure shows {{label.not_available_short}} in a table cell, card or tile
  ({{label.not_available}} in running text) and no trend arrow, delta pill or percentage. Never an empty arrow, a
  zero or a dash. The current value is still shown.
- Layout-consistency check only. It never overrides DATA INTEGRITY RULES and never copies data
  values from a prior report — structure only.

---

### R6b BUILD ARCHITECTURE — MULTI-PASS (MANDATORY)

**This file is large. Build it in sequential passes. Do not attempt to generate the entire file in one pass — this causes truncation and broken output.**
One script that puts the same passes together in this order is fine too. The full validation below stays.

**Pass structure:**

| Pass | Content | Approx lines |
|---|---|---|
| Pass 1 | `<!DOCTYPE html>` → end of `<style>` block | ~300 |
| Pass 2 | Cover section + sticky nav bar | ~80 |
| Pass 3 | Momentum Score card (above Section 2: the status word and its three reasons, no gauge) + Section 2 ({{label.exec_summary_heading}}) with its numbers strip | ~80 |
| Pass 4 | Section 3 (Your Results) + Section 4 (Traffic / GA4) | ~120 |
| Pass 5 | Section 5 (Search performance: four trend charts) + Section 6 (What changed: step chart and reasons) | ~150 |
| Pass 6 | Section 7 (Pages and searches: both tables) + Section 8 (Keyword rankings: distribution bars, milestones, movers, closest to more clicks) | ~160 |
| Pass 7 | Section 9 (AI Search): the two AI figures with their charts and pages | ~80 |
| Pass 7 — AI Visibility | The Google AI Overview AI-Visibility sub-block inside the AI Search section renders here IN FULL under Rules F2/F3 (no truncation, no condensation): all three parts (mention footprint; top cited source domains; AIO citation presence), plus part (4) tracked AI questions from the AT file when present (every question row), and every table row must appear. This is a headline feature — never drop it. | — |
| Pass 8 | Section 10 (Domain authority: DR and ETV tables, backlink health bars; a DR trend chart only from the DR column of `kpi-tracker.md`, when it holds at least three months) | ~100 |
| Pass 9 | Section 11 (Local SEO / GBP — only if `{{local_seo}}` = yes) | ~80 |
| Pass 10 | Section 12 (Index & Sitemap Health) + Section 13 (Competitor snapshot) | ~80 |
| Pass 11 | Section 14 (Work completed) | ~80 |
| Pass 12 | Section 15 (Priorities) + Section 16 (KPI tracker + growth chart) | ~120 |
| Pass 13 | Footer + closing `</body></html>` | ~40 |

**Section numbers and names in this table are STEP 12's (the cover is Section 1).** If the two ever differ, STEP 12's list wins.

**Assembly rule:** Each pass appends to a running file. After all 13 passes, run a final validation check (see POST-BUILD VALIDATION below).

**If `{{local_seo}}` = no:** skip Pass 9, renumber remaining passes accordingly.

**If `{{month_number}}` = 1 (Kickoff report):** replace standard section passes with kickoff sections as defined in R6a. Pass count may differ.

---

### R6b SVG CHART RULES (MANDATORY — prevents overlapping text)

Follow the CHARTS part of `report-design.md` for every chart: scales, sizes, label places, and the step chart.
Look at every chart once before saving: no label may touch another label, a line or the edge. A scale starts at
zero, except the step chart, which says so under it.

---

### R6b COMPONENT SPECIFICATIONS

Use the building blocks in `report-design.md`. These rules stay as they were:

- **Cover:** agency logo top-left. When `{{agency_logo}}` names a file, embed `clients/agencies/{{agency_logo}}` in the report as a base64 data URI, with the agency name as alt text and a height of no more than 46px. When it is `none`, the name as text is the only mark. Never an empty image box or a broken image. A small "Confidential" mark top-right beside the month. Client name, domain, business and location.
- **Momentum gauge:** the only gauge in the report. Its needle has one fixed position per STEP 10 status, on a scale of 0 to 100 from the red end: ACT = 17, WATCH = 50, ON TRACK = 83. No number on it. Beside it, the Keywords, Traffic and Content delivery reasons. Never the Recommended action line: it is internal.
- **Five cover figures**, each with its change and a small trend line: the client's main result, clicks from Google, impressions, clicks from Google's AI answers, visits from AI assistants. Fill a place without data from this list, in order: organic sessions, organic keywords, DR, average CTR.
- **Numbers strip:** six tiles in Section 2, in `<div class="figs six">`: top 3 keywords, top 10 keywords, new linking websites this month, content pieces published, Google reviews, average ranking. Content pieces published = new pages and articles only. Improved pages stay in the work list and are not counted here.
- **Highlight of the month:** one banner with the trophy in Section 2, only for a real result of this month and never when the status is ACT.
- **Medals** for milestones in the first ten (gold 1 to 3, silver 4 and 5, bronze 6 to 10), **icons** for sections and jobs, **rings** for the AI shares, **stars** for the real average rating. All of them are drawings in `report-design.md`: no emoji, no picture files.
- **Milestones, movers, competitor bars (client in the brand color), work items with category and address, priorities with category and owner (System, Agency or Client)** as before.
- **KPI tracker:** the current month's row highlighted, and one growth chart above the table.
- **Tables:** every table fits a printed portrait page and a phone 390 px wide without sideways scroll. No word, number or label breaks in the middle; a page address may wrap at a slash or a hyphen. Table text on a phone is never smaller than 12px. Text columns stay on the left, figures on the right. The client's own row is highlighted in every comparison. A table with more than four columns gets the class `hide` on the least important ones, so a phone shows at most four. That is allowed. The step chart is the one part that may slide sideways on a phone.
- **Movement** comes from the stylesheet only and is switched off in print. The page is complete without it.

---

### R6b CONTENT FIDELITY RULES (MANDATORY)

Before writing each section's HTML, re-read the corresponding section in r6-draft.md.

**Rule F1 — No invention:** Every data value in the HTML must come from r6-draft.md. Do not invent, estimate, or substitute values.

**Rule F2 — No truncation:** Every table row in r6-draft.md must appear in the HTML. Count rows before and after. If r6-draft.md has 10 query rows, the HTML must have 10 query rows.

**Rule F3 — No condensation:** Every work item in the work completed section must appear. Do not merge or summarise items.

**Rule F4 — Language lock:** If `{{report_language}}` is not `en`, every narrative sentence in the HTML must be in that language. English section headings from r6-draft.md must be translated. Data values (numbers, URLs, English keywords, dates) stay unchanged.

**Rule F5 — Gender agreement:** If the `{{report_language}}` pack has `grammatical_gender: yes`, all gendered forms must match `{{client_gender}}`. Read it from the variable before writing any narrative. Do not assume gender from the client name.

**Rule F6 — Writing standards:** The built HTML must comply with `language-packs/en/writing-standards.md` and, for a non-English report, the `{{report_language}}` pack's writing-standards.md. While `{{dash_ban}}` = on (default): no em dash (U+2014) or en dash (U+2013) anywhere, including headings, labels, and chart chrome. Do not introduce any en/em dash while building the HTML. See the LANGUAGE STANDARDS block in R6a (STEP 12).

---

### R6b POST-BUILD VALIDATION

After all passes are complete, run this checklist:

```
POST-BUILD VALIDATION — {{domain}} — {{report_month}}

[ ] File opens in browser without errors
[ ] Cover renders: client name, agency name, momentum gauge, KPI band all visible
[ ] Gauge: one gauge only, on the cover; its needle is at the fixed position for the status (ACT 17, WATCH 50, ON TRACK 83), checked by computing the position from the needle's end point in the SVG, not by eye
[ ] Agency logo: shown top-left on the cover and embedded in the file (a data URI, not a link); with `{{agency_logo}}` = `none`, the name alone. No empty image box, no broken image
[ ] Sticky nav present and all section links work
[ ] Numbers strip: 6 tiles, all values populated
[ ] No percentage change on an earlier figure below 100
[ ] Section count matches the STEP 12 list for this report mode: one section in the HTML for every `## SECTION` heading in r6-draft.md, in the same order (count them; there is no fixed number)
[ ] All SVG charts render without text overlap (inspect each chart)
[ ] Every chart uses the `chart` class, which keeps it left to right
[ ] Step chart: last month plus every step equals this month
[ ] AI Search: the two AI figures are never added together, and the text says that Google's AI clicks are already in the total
[ ] Every field in Sections 2 to 16 that has data is on the page
[ ] All data tables present — row counts match r6-draft.md
[ ] KPI tracker: current month row highlighted
[ ] Every table fits a printed portrait page (check the print preview): no column cut off, no always-empty column, no working note in any cell
[ ] Every table fits a phone 390 px wide (the step chart is the only part that may slide): no sideways scroll inside its card, no word, number or label broken in the middle, text at or above the phone minimum size (Data tables)
[ ] Work completed: all items from work-log-final.md present
[ ] Delta pills: green for positive, red for negative, grey for flat — no mismatches
[ ] Every figure in the text, on the charts and in their aria-labels was compared with the data files by a script. Counts were counted in the data, not in a table
[ ] Tables on a phone: at most four columns visible
[ ] Every finished job has its page address, or says where the work was done
[ ] One minus sign (−) everywhere, never a hyphen before a figure
[ ] No {{provider_name}} branding anywhere
[ ] R6c white-label string scan run on the saved file — printed SCAN PASSED
[ ] Language: all narrative in {{report_language}} — no mixed-language sections
[ ] Grammatical gender (if the report language has it): no feminine/masculine mixing
[ ] Section 2 heading = {{label.exec_summary_heading}} from the {{report_language}} pack
[ ] No scripts: the file holds no `<script>` element, and the page is complete without movement
[ ] One file: nothing is loaded from outside it
[ ] No emoji. The trophy banner stands for a real result, with its figure and comparison, or it is left out
[ ] Print to PDF from browser produces clean output
```

If any check fails: fix before saving the final file.

**Exception check (blocking, before the final file is saved).** Go through STEP 1 to STEP 13 and compare what you did with
what the instructions say. Write one line for every step in the client's cycle log: `STEP n: as written`, or what was different. An
instruction that was skipped, shortened, replaced, done in another order or done differently is an exception, layout
included. Then show the operator every exception not approved yet, one line each: the instruction, what you did, why.
Wait for a yes or no to each line. After a yes, record the exception in the cycle log at once. After a no, follow the
instruction, then go on. Nothing to list: write "No unapproved exceptions" in the operator notification. With nobody to
ask, point 7 of NO SILENT DEVIATION in `master-runner.md` applies. This check never replaces asking before a deviation.

**Output filename:**
- If `{{month_number}}` = 1: `{{domain}}-seo-kickoff-{{month_year}}.html`
- If `{{month_number}}` > 1: `{{domain}}-seo-report-{{month_year}}.html`
(Lowercase. Keep the domain as it is, dots included: the scan in STEP 13.5 looks for exactly this name)

**Save as:** `sop7-reports/{{month_year}}/{{domain}}-seo-[kickoff/report]-{{month_year}}.html`

---

## STEP 13.5 — R6c: White-label String Scan (BLOCKING)

**Connection:** No MCP. Reads the saved report `.html` only.

The R6b checklist is a read-through; this step is a literal string scan of the SAVED file, the same way
SOP-4 Step 13.5 verifies the strategy report. Run it after R6b saves the file and before the closing steps.

```bash
python3 - <<'PY'
import os, re, sys
# {{report_kind}} = "kickoff" when {{month_number}} = 1, otherwise "report" (same name R6b saved)
f = "clients/{{domain}}/sop7-reports/{{month_year}}/{{domain}}-seo-{{report_kind}}-{{month_year}}.html"
html = open(f, encoding="utf-8").read()
low = re.sub(r'data:[^"\')\s]+', '', html.lower())
fails = []
# 1. Vendor / tool / connection names (case-insensitive)
VENDORS = ["dataforseo", "windsor", "instawp", "search console api", "ga4 api", "analytics api",
           "business profile api", "data api", "connectors.md", "not available on this connection"]
_prov = "{{provider_name}}".strip().lower(); _agency = "{{agency_name}}".strip().lower()
if _prov and not _prov.startswith("{") and _prov != _agency: VENDORS.append(_prov)   # skipped when empty, unfilled, or the same as the agency named on the report
hits = [v for v in VENDORS if v in low]
for w in ["respira", "mcp"]:
    if re.search(r'\b' + w + r'\b', low): hits.append(w)
if hits: fails.append(f"vendor / connection names: {hits}")
# 2. Internal process markers
internal = [i for i in ["r6-draft", "kpi-tracker.md", "work-log-final", "operator notes", "system-improvement-log"] if i in low]
if re.search(r'\bsop-\d', low):              internal.append("SOP-n")
if re.search(r'\bState [ABC]\b', html):      internal.append("State A/B/C")
if internal: fails.append(f"internal markers: {internal}")
# 3. "Pending" as a marker for unavailable data: such items must read {{label.not_available}} (in a cell, card or tile: {{label.not_available_short}})
#    Fails on: PENDING in capitals anywhere; "data pending" or "pending data" in any case; a cell, card, tile or pill
#    whose own text is only the word "pending", in any case. A normal sentence that uses the word passes.
_pend = []
if re.search(r'\bPENDING\b', html):                           _pend.append("PENDING in capitals")
if re.search(r'\bdata\s+pending\b|\bpending\s+data\b', low):  _pend.append("'data pending'")
if re.search(r'>\s*pending\s*[.:]?\s*<', low):                _pend.append("'pending' alone in a cell, card or tile")
if _pend: fails.append(f"'pending' used as a marker for unavailable data: {_pend}")
# 4. Raw source identifiers
if "sc-domain:" in low:                      fails.append("raw Search Console property string (sc-domain:)")
if re.search(r'\bproperties/\d{6,}', low):  fails.append("raw GA4 property path")
if re.search(r'\blocations/\d{6,}', low):   fails.append("raw Business Profile location ID")
_ga4 = "{{ga4_property_id}}".strip()
if _ga4.isdigit() and re.search(r'(?<!\d)' + _ga4 + r'(?!\d)', html): fails.append("raw GA4 property ID")
# 5. Unfilled template tokens: two opening braces, a name, two closing braces (code or styles that only end in braces pass)
if re.search(r'\{\{\s*[A-Za-z_][\w. +-]*\}\}', html): fails.append("unfilled {{ }} tokens present")
# 6. Working notes left in client-facing tables or text
notes = [n for n in ["data pull", "re-pull", "live pull", "pulled live", "working note", "internal note"] if n in low]
for cell in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', low, flags=re.S):
    txt = re.sub(r'<[^>]+>', ' ', cell).strip()
    if re.search(r'\[[^\]]*[^\W\d_]{3,}[^\]]*\]', txt):                       notes.append("bracketed marker in a table cell: " + txt[:40])
    elif re.search(r'^[-+]?[\d.,]+\s*%?\s*\([^)]*[^\W\d_]{3,}[^)]*\)', txt): notes.append("number with a bracketed remark in a table cell: " + txt[:40])
    elif txt == "current month":                                              notes.append("'current month' marker in a table cell")
if notes: fails.append(f"working notes in client-facing content: {notes[:8]}")
print(f"{os.path.basename(f)}: size={os.path.getsize(f)}")
if fails:
    print("SCAN FAILED:"); [print("  -", x) for x in fails]; sys.exit(1)
print("SCAN PASSED")
PY
```

**Gate rule — do NOT report SOP-7 success unless this prints "SCAN PASSED".** On failure: fix the
cause in the HTML (replace any PENDING or unavailable item with {{label.not_available}}; remove vendor
and connection names and raw IDs, attributing data only to the client's own Google products or
{{label.our_seo_tools}}; fill any token; delete any working note the scan lists from its table cell or sentence, keeping the figure; move a real second figure, such as a review count, to its own column; where a status cell says only "Pending", say what the item waits for, such as "Pending client approval", or write "Not delivered yet"), re-save, and re-run R6c. Report the scan's ACTUAL printed
output in the notification. If a hit is a genuine client fact (for example, a client located in a town
called Windsor), do not drop the word from the scan yourself. Tell the operator which word it is and why it is a
client fact, and wait for a clear yes. After the yes, drop that one word from VENDORS for this run only and record it
as an exception in the client's cycle log (master-runner → NO SILENT DEVIATION, point 6). With nobody to ask,
point 7 of that section applies, and SOP-7 is not reported as a success.

---

## CLOSING STEPS

### 1 — Output File Check

Confirm all files exist in `sop7-reports/{{month_year}}/`:
- [ ] `a0-algorithm-check-{{month_year}}.md`
- [ ] `r1-dfso-monthly.md`
- [ ] `r1-keywords-snapshot-{{month_year}}.md`
- [ ] `cd-competitor-delta-{{month_year}}.md`
- [ ] `r2-ga4-monthly.md` — data or PENDING placeholder
- [ ] `r3-gsc-monthly.md` — data or PENDING placeholder
- [ ] `dd-content-decay-{{month_year}}.md` — data or SKIPPED placeholder
- [ ] `r4-gbp-monthly.md` — data, PENDING, or NOT APPLICABLE placeholder
- [ ] `at-ai-tracked-prompts-{{month_year}}.md` — data, PENDING, or NOT APPLICABLE placeholder
- [ ] `vg-verification-{{month_year}}.md` — Result: PASS (HARD STOP recorded if any assertion failed)
- [ ] `work-log-final.md`
- [ ] `ms-momentum-score-{{month_year}}.md`
- [ ] `r6-draft.md`
- [ ] `{{domain}}-seo-[kickoff/report]-{{month_year}}.html`

And confirm these were updated:
- [ ] `clients/{{domain}}/kpi-tracker.md` — new month row added
- [ ] `clients/{{domain}}/learnings-log.md` — new dated entry appended
- [ ] `clients/{{domain}}/execution-tracker.md` — milestone log, competitor snapshot, published content updated

---

### 2 — Update MASTER-CLIENT-STATUS.xlsx

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

**Lock check (MANDATORY):** if the workbook is locked/open — a lock file `clients/~$MASTER-CLIENT-STATUS.xlsx` exists, or the open/write fails — do NOT overwrite it. Write the intended row update to `clients/MASTER-CLIENT-STATUS.pending-{{snapshot_date}}-{{domain}}.md` (row + target sheet, plain text) and flag it in the operator notification: "tracker locked — update queued in <side-file>; apply when the workbook is closed." Never block the run on a locked tracker. (Full rule: master-runner Backup & retention manifest.)

Open `MASTER-CLIENT-STATUS.xlsx` from the top-level clients folder.
Update the row for `{{domain}}`:

| Column | Value |
|---|---|
| Current SOP | SOP-7 |
| Current Status | Month {{month_number}} report delivered — {{report_month}} |
| Last Updated | {{snapshot_date}} |
| Last Report Date | {{snapshot_date}} |
| SOP-7 Folder | clients/{{domain}}/sop7-reports/{{month_year}}/ |
| Momentum Score | [ON TRACK / WATCH / ACT from MS output] |

---

### 3 — Append to system-improvement-log.md

Open `clients/system-improvement-log.md` (inside your `clients/` folder, never in the playbook's own folder; if it does not exist yet, create it there with the heading `# System Improvement Log`).
Append this entry:

**Before appending — correction propagation:** if this run found any prior claim false (a wrong metric, a page reported delivered/live that is not, a mis-recorded figure), apply CORRECTION PROPAGATION from master-runner.md now — patch every derived file (including a delivered report), don't just note it here.

```markdown
---
## {{snapshot_date}} — SOP-7 — {{domain}} — Month {{month_number}} — {{report_month}}

**Report type:** Kickoff / Standard
**Momentum score:** [ON TRACK / WATCH / ACT]
**Steps skipped:** [list R2/R3/DD/R4 if skipped, with reason — or "None"]

**DataForSEO R1:**
[Any endpoint failures, fallbacks triggered, snapshot saved correctly?]
If clean: "R1 ran cleanly — all 6 calls returned data."

**Data sources R2/R3/R4 (Google-data connection — GA4 / GSC / GBP):**
[Any data gaps, readiness check failures, property/location ID issues, Known-gaps items written PENDING?]
If clean: "R2/R3/R4 data complete."

**Content quality:**
[Was the R6a report content accurate and complete? Any sections that needed manual correction?]

**R6b HTML build:**
[Any SVG overlap issues? Text direction correct? All passes completed without truncation?]

**Suggestions for improvement:**
[Any prompt, data structure, or reporting logic worth changing]
If none: "None at this time."

**Overall run quality:** Clean / Minor issues / Major issues
```

---

### 4 — Operator Notification

Deliver this summary:

---

**✅ SOP-7 Complete — {{client_name}} ({{domain}}) — {{report_month}}**

**Month:** {{month_number}} | **Momentum:** [ON TRACK / WATCH / ACT]

**Report file:**
`sop7-reports/{{month_year}}/{{domain}}-seo-[kickoff/report]-{{month_year}}.html`

**Action required:**
1. Open the HTML file once on desktop (Chrome or Firefox) and once on a phone, and check that it looks right
2. Check agency branding (name, colors) and all data values are populated
3. Delivery format — read `{{agency_report_format}}` in the agency file: `html` (the default; also when the field is blank or still holds the old value `docx`) → send the HTML file as it is; `pdf` → print it to PDF first (File → Print → Save as PDF)
4. Send it with your cover message: to **{{agency_name}}** for delivery to their client (`agency-white-label`), to your client (`direct`), or keep it / share it with your team (`in-house`)

**Living files updated:**
- `kpi-tracker.md` — new row added
- `learnings-log.md` — new entry appended
- `execution-tracker.md` — milestone log, competitor snapshot, published content updated

**DataForSEO spend (visibility):** follow DATAFORSEO SPEND VISIBILITY in `master-runner.md`: a reply can come without its `cost` field, and then the list price is used and the total is labelled as estimated. Note the dashboard balance before the first paid call. Add up this SOP's calls (R1, AT test runs, VG re-pulls, historical SERPs when {{pkg.serp_history_enrichment}} = yes) and add the totals SOP-1 and SOP-2 recorded in their operator notifications this cycle. Do NOT present a partial figure as the run total — say which SOPs it covers; the DataForSEO dashboard is the source of truth for the account total. If the cycle spend exceeds the operator-set threshold (client-onboarding.md or system config), flag it.

**Next month:**
SOP-3 and SOP-5 run at the start of next month.
SOP-7 starts again at end of next month — Month {{month_number + 1}}.

---

*sop7-task.md — Ranktiva SEO Playbook — Base v1.1.0*

# sop1-task.md
### Ranktiva SEO Playbook — Claude Task File
### SOP-1: DataForSEO SEO Data Collection
### Version: Base v1.0

> Run once per client per month as part of the end-of-month data collection cycle. On Month 1 and on
> quarter-boundary months, master-runner runs it at the start of the cycle instead (full audit, Phase 1 Step 1.0).
> On Month 1, also produces the permanent BASELINE-SNAPSHOT.md.
> Work through all steps in order. Do not skip ahead unless a step explicitly permits it.
> Do not re-run individual steps in isolation unless the operator explicitly instructs it.

---

**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.

## CONNECTION

MCP connections active for this task:
- **DataForSEO:** use the `dataforseo` connection
  Modules required: DATAFORSEO_LABS, KEYWORDS_DATA, SERP, BACKLINKS, ONPAGE, BUSINESS_DATA
- **Files:** read and write the local playbook folder (kept in sync by Google Drive for desktop). Never edit files through a Google Drive connector.

If the `dataforseo` connection is unavailable at task start: stop immediately and notify the operator. Do not attempt to substitute another connection or proceed without it.

**Credit stop.** If DataForSEO refuses a call for lack of credit, stop SOP-1 cleanly: keep every file written so far and
mark each unfinished output file `PARTIAL`, listing the calls that finished and the calls still to run. Tell the
operator. On restart, reuse the finished calls and run only the missing ones; never buy again data already saved.

---

## DATA PROVENANCE RULE (MANDATORY — every step, every output)

Every metric, count, and table cell in any output file MUST trace to a value returned by an API call this run, or to bytes fetched from the live page this run. Nothing else may appear as data.

- P1 — Traceable or PENDING. If a value did not come back from a returned API field or a fetched page this run, do not write a number. Write PENDING or NO DATA plus a short reason (endpoint failed / field absent / module not loaded / not fetched). An empty return is NO DATA — never 0, never an estimate.
- P2 — Never infer, carry, or back-fill. Do not copy a figure from a prior month, from memory, or from a previous draft. Do not compute a value the API did not return.
- P3 — Best-practice stays labelled. Any benchmark or typical-range value used in place of missing data must be labelled [BENCHMARK — not client data]. Never present a substituted value as a measured metric.
- P4 — A summary is not a fetch. A model paraphrase of a page is not a fetched byte; ground page-level facts in the structured fetch, not a recap.

This is the floor under every PENDING/fallback instruction below — it relaxes none of them.

## INPUTS REQUIRED BEFORE STARTING

Confirm the following file exists and is fully populated:

- [ ] `clients/{{domain}}/client-onboarding.md` — all required fields complete, no blanks

If missing or incomplete: stop and notify the operator. Do not proceed.

---

## STEP 0 — Load Client Variables

Read `clients/{{domain}}/client-onboarding.md` in full. Extract and hold all variables in memory for the entire session. Do not re-read the file mid-task.

**Variables to extract:**

| Variable | Used in |
|---|---|
| `{{domain}}` | All steps — output paths and DFSO targets |
| `{{client_name}}` | Baseline snapshot, improvement log |
| `{{package}}` | Package name — load its `{{pkg.*}}` values from packages.md (HARD STOP if not found); sets the crawl cap and link-prospecting scope |
| `{{project_start_month}}` | Baseline snapshot identity block |
| `{{target_country}}` | Strategy context |
| `{{location_code}}` | Every DFSO call with location parameters (Section 2) — stop if blank |
| `{{language_code}}` | Every DFSO call with language parameters (Section 2; Google Ads exception below) — stop if blank |
| `{{language}}` | Content language reference |
| `{{business_type}}` | local service / eCommerce / SaaS / blog |
| `{{industry}}` | Context for analysis |
| `{{local_seo}}` | yes or no — controls Step 7 |
| `{{main_services}}` | Seed keywords if Step 2B |
| `{{city}}` | Target city for local clients |
| `{{known_competitors}}` | Merged with DFSO auto-detected in Step 3 |
| `{{gbp_place_id}}` | Step 7 GBP calls. Not a client-onboarding field: derive it from `{{google_maps_url}}` (Section 2) as `cid:<number>` from the URL's `cid=` parameter (or `place_id:<id>` if the URL carries a place ID). Use NONE if `{{google_maps_url}}` is blank / N/A or carries neither. (`{{gbp_location_id}}` in Section 4 is the Business Profile location ID used by SOP-2 through the Google-data connection; DataForSEO business_data does not accept it.) |
| `{{site_state}}` | Context note for baseline |
| `{{agency_id}}` | Master Excel update |
| `{{month_number}}` | Auto-calculated from project_start_month |

**DataForSEO location parameters:** read `{{location_code}}` and `{{language_code}}` directly from `client-onboarding.md` Section 2 (listed in the table above). Use them in every DFSO call that requires location parameters. If either is blank: stop and ask the operator to fill it in client-onboarding.md before proceeding.

**Google Ads volume language-code setting (verified 2026-09-19):** DataForSEO **Labs** calls use `{{language_code}}` (the pack's `labs_language_code`). The Google Ads `keywords_data/google_ads/search_volume` endpoint uses its own code, `{{lang.ads_language_code}}` from the content language pack (`language-packs/{{language_pack}}/locale.md`): for some languages Google Ads still expects a legacy code and rejects the Labs code with "Invalid Field: language_code (40501)". For every Google Ads search_volume call in this task (STEP 2B CALL 1, CALL 5, and any volume-fill), pass `language_code: {{lang.ads_language_code}}`. Never pass the Labs code to a Google Ads volume call when the two differ. (For `en` and `es` they are the same.)

**Market keyword patterns:** apply `{{lang.keyword_patterns}}` (content language pack) and §6 of `language-packs/en/writing-standards.md`. Universal rule: thin or null search_volume is a data-coverage gap, NOT absent demand — never drop a relevant keyword on thin volume alone; label it "volume thin/unavailable — demand not disproven".

**Determine keyword step variant:**

Make this determination now and hold it — it may be adjusted after Step 1:
- If `{{site_state}}` = B or C: preliminary flag = **2B (prospecting)**
- Otherwise: preliminary flag = **2A (established)**
- This will be confirmed or overridden based on the organic keyword count returned in Step 1.

**Determine local SEO step:**
- `{{local_seo}}` = yes → run Step 7
- `{{local_seo}}` = no → skip Step 7 entirely

**Set output path:** `clients/{{domain}}/sop1-dfso/`

**Auto-calculate monthly variables:**
- `{{snapshot_date}}` = today's date (YYYY-MM-DD)
- `{{month_number}}` = months elapsed since `{{project_start_month}}` + 1 (Month 1 = first delivery month)
- `{{report_month}}` = current month name + year (e.g. June 2026)

Log: `SOP-1 started — {{domain}} — {{snapshot_date}} — Month {{month_number}} — Package: {{package}}`


**OVERLAY HOOK `H1-research` (site type — research seeds, SERP features):** if `{{site_type}}` ≠ `none`, read section `H1-research` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.

**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.

---

## STEP 1 — Domain Health

**Purpose:** Establish current authority, traffic, and technical baseline for the client domain.

**DataForSEO calls:**

CALL 1 — Domain rank overview (DATAFORSEO_LABS):
```
Endpoint: dataforseo_labs/google/domain_rank_overview/live
Target: {{domain}}
location_code: {{location_code}}, language_code: {{language_code}}
Retrieve: metrics.organic.etv (save as Estimated Organic Traffic (ETV)), metrics.organic.count (save as Total Organic Keywords; this is the organic_count used for the Step 2 variant). This endpoint returns no domain rank — DR comes from CALL 2 (backlinks_summary rank).
```

CALL 2 — Backlink overview (BACKLINKS):
```
Endpoint: backlinks/summary/live (tool: backlinks_summary)
Target: {{domain}}
Retrieve: rank (save as Domain Rank (DR), 0–1000 scale), referring_domains (save as Total Referring Domains), backlinks (save as Total Backlinks)
```

CALL 3 — Historical DR trend (BACKLINKS):
```
Endpoint: backlinks/timeseries_summary/live
Target: {{domain}}
date_from: 6 months ago, date_to: {{snapshot_date}}
group_range: month. Retrieve items[].rank per month (save as the DR column of DR Trend — same 0–1000 scale as CALL 2 rank). Flag any single-month delta > 20 points.
```

CALL 4 — Index coverage (SERP):
```
Endpoint: serp/google/organic/live/regular
Keyword: site:{{domain}}
location_code: {{location_code}}
Retrieve: estimated_results count (total indexed pages)
```
> **Redirect links:** before reading any position or result URL from this call, apply master-runner "LIVE SERP — GOOGLE REDIRECT ("GOTO") LINKS".

**Keyword variant confirmation after CALL 1:**
- organic_count < 500 → switch to **2B (prospecting)** for Step 2
- organic_count ≥ 500 → confirm **2A (established)** for Step 2
- Log which variant was selected and the organic_count that triggered it.

**Output:**

```markdown
# Domain Health — {{domain}} — {{snapshot_date}}

## Authority Snapshot
- Domain Rank (DR): [value] (scale 0–1000)
- Total Referring Domains: [value]
- Total Backlinks: [value]
- Estimated Organic Traffic (ETV): [value]
- Total Organic Keywords: [value]
- Indexed Pages: [value]

## DR Trend — Last 6 Months
| Month | DR | Delta |
|---|---|---|
[monthly table]
Notable movement: [flag any month with >20 point change — state direction and magnitude]

## Step 2 Variant Selected
Variant: 2A (established) / 2B (prospecting)
Reason: organic_count = [value]
```

**Save as:** `clients/{{domain}}/sop1-dfso/domain-health.md`
*(Overwrite if file exists — this is the current month's data pull.)*

---

## STEP 2A — Established Keyword Research
*(Run if Step 1 confirmed 2A. Skip to Step 2B if 2B was confirmed.)*

**Purpose:** Map the current keyword universe, identify ranking clusters, surface gaps and quick wins.

**DataForSEO calls:**

CALL 1 — Ranked keywords (DATAFORSEO_LABS):
```
Endpoint: dataforseo_labs/google/ranked_keywords/live
Target: {{domain}}
location_code: {{location_code}}, language_code: {{language_code}}
limit: 100, order_by: ["ranked_serp_element.serp_item.etv,desc"]
include_serp_info: true
Retrieve: keyword, rank_absolute, search_volume, ranked_serp_element.serp_item.etv (save as ETV), url, serp_features
```

CALL 2 — Search intent (DATAFORSEO_LABS):
```
Endpoint: dataforseo_labs/google/search_intent/live
Input: top 50 keywords from CALL 1
location_code: {{location_code}}, language_code: {{language_code}}
Retrieve: intent classification per keyword (informational / navigational / commercial / transactional)
```

CALL 3 — Supplemental keywords — run ONLY if CALL 1 returns fewer than 50 keywords:
```
Endpoint: dataforseo_labs/google/related_keywords/live
Seeds: top 5 ranking keywords from CALL 1 (by ranked_serp_element.serp_item.etv)
location_code: {{location_code}}, language_code: {{language_code}}
limit: 30 per seed, filters: search_volume > 30, order_by: search_volume desc
```
Merge CALL 3 results with CALL 1. Deduplicate on keyword string.
Add note in output: "Supplemental keywords added via related_keywords — CALL 1 returned [n] results."
Skip CALL 3 entirely if CALL 1 returned 50 or more keywords.

CALL 4 — Keyword ideas / query fan-out (DATAFORSEO_LABS) — topic-map seed for SOP-4:
```
Endpoint: dataforseo_labs/google/keyword_ideas/live
Seeds: {{main_services}} + the top 10 cluster keywords from CALL 1
location_code: {{location_code}}, language_code: {{language_code}}
limit: 100, filters: search_volume > 30, order_by: search_volume desc
Retrieve: keyword, search_volume, monthly_searches (array), keyword_difficulty, search_intent, cpc
```
This is the query fan-out and the topic-map seed SOP-4 P3/P6 read. Note: keyword_ideas can be noisy in smaller-language markets — keyword_suggestions (terms containing the seed) is a cleaner supplement; keep relevant terms even on thin volume (STEP 0 patterns). PERSIST the keyword_ideas output (incl. the monthly_searches array per keyword) in the output — do not summarise it away.

CALL 5 — Keyword overview — volume + seasonality (DATAFORSEO_LABS) — the seasonality source:
```
Endpoint: dataforseo_labs/google/keyword_overview/live
Keywords: the top 50 keywords (CALL 1 + CALL 4)
location_code: {{location_code}}, language_code: {{language_code}}
Retrieve: search_volume, monthly_searches (array), keyword_difficulty, search_intent
```
Labs volume here is the PRIMARY figure (identical to Google Ads — verified 2026-09-21); where a term returns no volume, write PENDING, never 0. PERSIST the monthly_searches array per keyword — this is the seasonality source SOP-4 reads.

CALL 6 — Historical keyword data (DATAFORSEO_LABS) — deeper seasonality history:
```
Endpoint: dataforseo_labs/google/historical_keyword_data/live
Keywords: the top 20 keywords by ETV / volume, in batches of 5 per call (keep only year, month and search_volume per keyword)
location_code: {{location_code}}, language_code: {{language_code}}
Retrieve: the historical monthly search-volume series per keyword
```
PERSIST it — SOP-4 reads it for seasonality where the 12-month monthly_searches series is thin.

**Output:**

```markdown
# Keyword Research (Established) — {{domain}} — {{snapshot_date}}

## Position Distribution
- Top 3 (positions 1–3): [count] keywords
- Page 1 lower (4–10): [count] keywords
- Page 2 (11–20): [count] keywords
- Positions 21–50: [count] keywords
- Positions 51–100: [count] keywords

## Top 50 Ranking Keywords
| Keyword | Position | Search Volume | ETV | Intent | URL |
|---|---|---|---|---|---|
[table — ordered by ETV desc]

## SERP Feature Gaps
Keywords ranking 4–20 where a SERP feature is present but not won by the client:
| Keyword | Position | Feature Type | Opportunity Level |
|---|---|---|---|

## Keyword Clusters
Group keywords into 4–6 topic clusters by theme and intent.
| Cluster Name | Keywords | Primary Page | Total ETV |
|---|---|---|---|

## Topic-Map Seed — Keyword Ideas (for SOP-4 P3/P6; query fan-out)
| Keyword | Search Volume | KD | Intent | Cluster |
|---|---|---|---|---|
[from CALL 4 — the keyword_ideas fan-out, grouped to clusters]

## Seasonality — monthly_searches (for SOP-4 content calendar; NOT Trends)
Per top keyword, the 12-month monthly_searches array (CALL 5) and, where thin, the historical series (CALL 6). This is the seasonality source SOP-4 reads; leave PENDING where the source returns none — never fabricate.
| Keyword | monthly_searches (12-mo) | Historical series (if pulled) |
|---|---|---|
[top keywords]

## Quick Wins
Keywords in positions 4–15 with search_volume > 100 — low effort, high likelihood of Top 3 movement with on-page improvements:
[list]
```

**Save as:** `clients/{{domain}}/sop1-dfso/keywords-established.md`

---

## STEP 2B — New Site Keyword Prospecting
*(Run if Step 1 confirmed 2B. Skip Step 2A.)*

**Purpose:** Build a target keyword set for a site with thin or no ranking history.

**DataForSEO calls:**

CALL 1 — Seed keyword volumes (KEYWORDS_DATA):
```
Endpoint: keywords_data/google_ads/search_volume/live
Keywords: build minimum 20 seeds from {{main_services}} and {{city}} (if {{local_seo}} = yes)
location_code: {{location_code}}, language_code: {{lang.ads_language_code}}  (Google Ads volume code from the language pack — see STEP 0 setting)
Retrieve: search_volume, competition, cpc per keyword
```

CALL 2 — Keyword suggestions (DATAFORSEO_LABS):
```
Endpoint: dataforseo_labs/google/keyword_suggestions/live
Seeds: top 3 keywords by search_volume from CALL 1
location_code: {{location_code}}, language_code: {{language_code}}
limit: 50 per seed, filters: search_volume > 50 AND keyword_difficulty < 40
Retrieve: keyword, search_volume, keyword_difficulty, cpc
```

CALL 3 — Search intent (DATAFORSEO_LABS):
```
Endpoint: dataforseo_labs/google/search_intent/live
Input: top 50 keywords from CALLS 1+2 combined
location_code: {{location_code}}, language_code: {{language_code}}
```

CALL 4 — SERP feature check (SERP):
```
Endpoint: serp/google/organic/live/advanced
Keywords: top 5 target keywords by opportunity score
location_code: {{location_code}}, language_code: {{language_code}}
Retrieve: serp_features present, featured_snippet, local_pack presence
```
> **Redirect links:** before reading any position or result URL from this call, apply master-runner "LIVE SERP — GOOGLE REDIRECT ("GOTO") LINKS".

CALL 5 — Volume fill — run ONLY for any keyword from CALLS 2–3 with null search_volume:
```
Endpoint: keywords_data/google_ads/search_volume/live
Input: keywords with missing volume
location_code: {{location_code}}, language_code: {{lang.ads_language_code}}  (Google Ads volume code from the language pack — see STEP 0 setting)
```

CALL 6 — Keyword ideas / query fan-out (DATAFORSEO_LABS) — topic-map seed for SOP-4:
```
Endpoint: dataforseo_labs/google/keyword_ideas/live
Seeds: {{main_services}} (+ {{city}} if local) + top 3 seeds by volume from CALL 1
location_code: {{location_code}}, language_code: {{language_code}}
limit: 100, filters: search_volume > 30, order_by: search_volume desc
Retrieve: keyword, search_volume, monthly_searches (array), keyword_difficulty, intent, cpc
Relevance filter (before persisting): keep only ideas that contain a word from {{main_services}}, a seed, or {{city}} (if
local), or that clearly match one of the client's services; drop generic queries. Record how many were dropped.
```
PERSIST it (topic-map seed for SOP-4).

CALL 7 — Historical keyword data (DATAFORSEO_LABS) — deeper seasonality:
```
Endpoint: dataforseo_labs/google/historical_keyword_data/live
Keywords: the top 20 target keywords, in batches of 5 per call to keep each reply small (the endpoint accepts up to 700; a 20-keyword reply is about 1 MB and gets cut off)
location_code: {{location_code}}, language_code: {{language_code}}
Retrieve: only the historical monthly series per keyword (year, month, search_volume); don't keep the rest of each record
```
PERSIST it. Note: monthly_searches from CALL 1 (google_ads, language_code {{lang.ads_language_code}}) is the primary 12-month seasonality series — PERSIST it per keyword. SOP-4 reads keyword_ideas + monthly_searches + historical from this file.

**Output:**

```markdown
# Keyword Research (Prospecting) — {{domain}} — {{snapshot_date}}

## Target Keyword Set
| Keyword | Search Volume | KD | Intent | SERP Features | Priority |
|---|---|---|---|---|---|
[30–50 keywords, ordered by opportunity: high volume + low KD first]

## Keyword Clusters
| Cluster Name | Keywords | Suggested Target Page | Combined Volume |
|---|---|---|---|

## Topic-Map Seed — Keyword Ideas + Seasonality (for SOP-4)
| Keyword | Search Volume | monthly_searches (12-mo) | KD | Intent |
|---|---|---|---|---|
[keyword_ideas fan-out + the monthly_searches array per keyword; historical series where pulled]

## Quick Win Targets
Keywords with KD < 25 and search_volume > 100:
[list]

## SERP Feature Opportunities
| Keyword | Feature Type | Presence |
|---|---|---|
```

**Save as:** `clients/{{domain}}/sop1-dfso/keywords-prospecting.md`

---

## STEP 3 — Competitor Research

**Purpose:** Identify real search competitors, map keyword gaps, benchmark authority.

**Read before starting:** `clients/{{domain}}/sop1-dfso/keywords-established.md` or `keywords-prospecting.md`

**DataForSEO calls:**

CALL 1 — Auto-detected competitors (DATAFORSEO_LABS):
```
Endpoint: dataforseo_labs/google/competitors_domain/live
Target: {{domain}}
location_code: {{location_code}}, language_code: {{language_code}}
limit: 10
Retrieve: domain, avg_position, intersections, se_keywords (competing keyword count)
```

CALL 1b — SERP competitors (DATAFORSEO_LABS) — sharpen the competitor set:
```
Endpoint: dataforseo_labs/google/serp_competitors/live
Keywords: the top 20 client keywords (from Step 2)
location_code: {{location_code}}, language_code: {{language_code}}
Retrieve the domains that most often share the client's SERPs; merge with CALL 1 to confirm the real search competitors.
```

CALL 1c — Bulk traffic estimation (DATAFORSEO_LABS) — competitor traffic benchmark:
```
Endpoint: dataforseo_labs/google/bulk_traffic_estimation/live
Targets: {{domain}} + the merged competitor set
location_code: {{location_code}}, language_code: {{language_code}}
Retrieve estimated organic traffic per domain — the traffic benchmark for the competitive table.
```

CALL 2 — Keyword gap via domain intersection (DATAFORSEO_LABS) — (keyword_gap/live is NOT exposed; domain_intersection is the working mechanism, verified 2026-09-21):
```
Endpoint: dataforseo_labs/google/domain_intersection/live
target1: each of the top 3 competitors from CALL 1 (run once per competitor) · target2: {{domain}}
intersections: false (returns keywords target1/competitor ranks for that the client does not)
location_code: {{location_code}}, language_code: {{language_code}}
limit: 50, order_by: search_volume desc
Relevance filter: add `filters: ["keyword_data.keyword", "regex", "(term1|term2|…)"]` built from the words in {{main_services}}
(and {{city}}, if local), or `["keyword_data.keyword", "like", "%term%"]` for a single term; a large competitor otherwise
returns its whole keyword list. If the filtered call returns fewer than 10, keep the
filtered results and note it; don't drop the filter.
Retrieve per keyword: keyword, search_volume, monthly_searches, keyword_difficulty, intent, and the competitor's SERP position (first_domain_serp_element). Merge across competitors; dedupe on keyword. Note: the language detector may flag real local-market terms that are English loanwords or acronyms (e.g. ADHD, OCD) as is_another_language — do NOT drop a relevant term on that flag alone (STEP 0 patterns).
```

CALL 3 — Competitor authority (BACKLINKS):
```
Endpoint: backlinks/summary/live (tool: backlinks_summary)
Run for each of the top 5 competitors from CALL 1
Retrieve: rank (→ DR column), referring_domains (→ Referring Domains column), backlinks
```

CALL 4 — Competitor traffic benchmark (DATAFORSEO_LABS):
```
Endpoint: dataforseo_labs/google/domain_rank_overview/live
Run for each of the top 5 competitors
location_code: {{location_code}}, language_code: {{language_code}}
Retrieve: metrics.organic.count (→ Organic Keywords column), metrics.organic.etv (→ ETV column)
```

CALL 5 — Resolve null KD values (DATAFORSEO_LABS):
```
Endpoint: dataforseo_labs/google/bulk_keyword_difficulty/live
Input: any keyword from CALL 2 with null keyword_difficulty
location_code: {{location_code}}, language_code: {{language_code}}
```

STEP 6 — Thin-market fallback — run ONLY if CALL 2 returns fewer than 10 results:
Run `dataforseo_labs/google/ranked_keywords/live` for each of the top 3 competitors (limit: 30, order_by: ["ranked_serp_element.serp_item.etv,desc"]). Identify keywords where the competitor ranks 1–20 and the client has no ranking. Add these to the keyword gap table with source: "STEP 6 fallback — gap via ranked comparison." Skip if CALL 2 returned 10 or more results.

**Competitor list merge:**
Combine CALL 1 auto-detected competitors with `{{known_competitors}}` from client-onboarding.md.
Maximum 8 total. Priority order if over 8: (1) client-provided, (2) highest intersections from CALL 1.

**Output:**

```markdown
# Competitor Research — {{domain}} — {{snapshot_date}}

## Competitor List
| Domain | Source | DR | Referring Domains | Organic Keywords | ETV |
|---|---|---|---|---|---|
[max 8 — source = auto-detected or client-provided]

## Competitive Benchmark
| Metric | {{domain}} | Competitor Average | Gap |
|---|---|---|---|
| Domain Rank (DR) | | | |
| Referring Domains | | | |
| Organic Keywords | | | |
| ETV | | | |

## Keyword Gap — Top Opportunities
| Keyword | Search Volume | KD | C1 Position | C2 Position | C3 Position |
|---|---|---|---|---|---|
[top 30 gaps by search_volume desc]

## Competitor Content Themes
[Note the primary topic clusters each top competitor dominates that the client does not yet target.]
```

**Save as:** `clients/{{domain}}/sop1-dfso/competitors.md`

---

## STEP 4 — Backlink Profile

**Purpose:** Establish the backlink baseline and identify quality referring domains.

**DataForSEO calls:**

CALL 1 — Referring domains, full list (BACKLINKS) — (backlinks/referring_domains returns the FULL referring-domain list, not the cap-30 domain_intersection fallback; verified callable 2026-09-22):
```
Endpoint: backlinks/referring_domains/live
Target: {{domain}}
limit: 100 (paginate with offset if total_count > 100, up to {{pkg.referring_domains_cap}} domains in total), order_by: backlinks desc. If total_count is higher than the cap, record the true total_count and label the list "top {{pkg.referring_domains_cap}} by backlinks".
Retrieve per domain: domain, rank, backlinks, first_seen, backlinks_spam_score, referring_pages. Record total_count as the TRUE referring-domain total (the cap-30 undercounted — e.g. the reference client has 76). backlinks_spam_score is inline here, so CALL 3 is a cross-check, not the source.
```

CALL 2 — New and lost velocity (BACKLINKS):
```
Endpoint: backlinks/bulk_new_lost_referring_domains/live
targets: [{{domain}}]
Retrieve: new_referring_domains count, lost_referring_domains count
```

CALL 3 — Spam score check (BACKLINKS):
```
Endpoint: backlinks/bulk_spam_score/live
targets: [all referring domains from CALL 1]
Flag: any domain with spam_score > 60
```

ONLY IF `{{pkg.link_prospecting}}` = yes — link-prospecting set (otherwise skip):

CALL 4 — Backlink competitors (BACKLINKS):
```
Endpoint: backlinks/competitors/live — target: {{domain}}, limit: 20, order_by: intersections desc
Retrieve the domains sharing the client's backlink profile (link-intersection competitors) — the real link-gap peer set.
```

CALL 5 — Link gap (BACKLINKS):
```
Endpoint: backlinks/domain_intersection/live — targets: [{{domain}}, top 3–5 backlink competitors from CALL 4]; filter for domains linking to the competitors but NOT to {{domain}}
Retrieve the referring domains linking to competitors that do not link to the client — the outreach target list. (Page-level variant: backlinks/page_intersection/live.)
```

CALL 6 — Backlink list (BACKLINKS):
```
Endpoint: backlinks/backlinks/live — target: {{domain}}, limit: 100, mode: one_per_domain, order_by: rank desc
Retrieve the actual backlinks (source URL, anchor, dofollow, rank) — the concrete link inventory.
```

CALL 7 — Anchor profile (BACKLINKS):
```
Endpoint: backlinks/anchors/live — target: {{domain}}, limit: 50, order_by: backlinks desc
Retrieve the anchor-text distribution — flag over-optimised or spammy anchor patterns.
```

FALLBACK — if CALL 1 returns fewer than 5 domains:
Do not skip the output. Produce the table with available data.
Add note: "Backlink profile is nascent — fewer than 5 referring domains detected. Baseline recorded. Building referring domain count is a Month 1–3 priority."

**Toxic-backlink disavow screen (every run — maintains the cumulative disavow file):**
From CALL 1's referring-domain list (spam scores inline), classify each domain as a DISAVOW CANDIDATE when EITHER (a) backlinks_spam_score ≥ 50, OR (b) it matches a clearly-toxic pattern — link-generator / "buy backlinks" / auto-directory, gambling, adult, malware/redirect, or wholly-irrelevant foreign spam. EXCLUDE any domain on `clients/{{domain}}/disavow-allowlist.txt` (known-good, one host per line — create it empty-with-header if absent), and EXCLUDE any legitimate, relevant domain even at a high score (prefer a false-negative over disavowing a good link). This candidate net is deliberately broader than the spam_score > 60 display flag above; both coexist.
Maintain `clients/{{domain}}/disavow-candidates-{{domain}}.txt` (Google Disavow format), CUMULATIVE and ADDITIVE: create it if absent; add any newly-detected candidate not already listed; NEVER remove or silently drop an existing entry (Google's upload replaces the prior file, so this must always be the complete current list). One `domain:<referring_domain>` per line, each preceded by a comment `# <spam_score> | first_seen <date> | <reason> | added {{snapshot_date}}`; top-of-file header comment marking it manual-upload-only (no API). Record: total candidates, count newly added this run, and the newly-added domains.
This file is a RECOMMENDATION for manual operator upload to the GSC Disavow tool — never auto-submitted, and no MCP submits it. Surface it in CLOSING STEP 4 only when the set is MATERIAL: ≥ 5 total candidates OR ≥ 3 newly added this run; below that, maintain the file silently.

**Output:**

```markdown
# Backlink Profile — {{domain}} — {{snapshot_date}}

## Overview
- Total Referring Domains: [value]
- Total Backlinks: [value]
- Domain Rank (DR): [value]
- New Referring Domains this period: [value]
- Lost Referring Domains this period: [value]

## Referring Domains — Top 30
| Domain | DR | Backlinks | First Seen | Spam Score | Flag |
|---|---|---|---|---|---|
[flag any spam_score > 60 in the Flag column as ⚠️]

## Quality Assessment
- High-quality domains (DR > 40): [count]
- Spam-flagged domains (spam_score > 60): [count — list them]
- Link velocity: Gaining / Stable / Losing — [new vs lost count basis]

## Disavow Candidates (toxic-link screen)
- Cumulative candidates in `disavow-candidates-{{domain}}.txt`: [total]
- Newly added this run: [count] — [list domains, or "none"]
- Surfaced to operator this cycle: YES (≥5 total or ≥3 new) / NO (below threshold — file maintained silently)

## Notes
[Any observations about profile quality, disavow candidates, or anomalies]
```

**Save as:** `clients/{{domain}}/sop1-dfso/backlinks.md`

---

## STEP 5 — Technical SEO Audit

**Purpose:** Identify on-page technical issues across the site via async crawl.

**Module check:** This step requires the ONPAGE module. If it is not available in the active connection, follow the FALLBACK at STEP A immediately — do not try alternative endpoints.

**Full-site crawl through `api_request`:**
The async OnPage crawl (`on_page/task_post` → `task_get` / `pages` / `summary`) runs through DataForSEO `api_request`, per the master-runner routing rule. Therefore:
- The full-site crawl (STEP A/B/C) is the DEFAULT; the instant_pages spot-check (FALLBACK) is used only if the crawl errors or times out.
- Package caps: max_crawl_pages = `{{pkg.crawl_pages}}` (from packages.md). Second guardrail: the DataForSEO per-endpoint DAILY SPEND LIMIT for OnPage must be ON before a crawl.
- Cap-hit honesty: if the crawl reaches the page cap and crawl_progress is not "finished", the crawl is PARTIAL — site-wide counts (broken links, duplicate titles/descriptions, error totals) cover only the crawled subset and are labelled "partial — first N of ~M pages", never "complete". A true site-wide total the partial crawl cannot give → PENDING (DATA PROVENANCE RULE); never fabricate.
- Downstream files (BASELINE-SNAPSHOT.md, SOP-3 S0) carry the same partial/complete label the crawl earned.

**DataForSEO calls:**

STEP A — Post crawl task (ONPAGE):
```
Endpoint: on_page/task_post
Target: {{domain}}
max_crawl_pages: the site's page count + 20, never above {{pkg.crawl_pages}}. Page count = the number of URLs in the site's XML sitemap(s) (try /sitemap.xml, /sitemap_index.xml, /wp-sitemap.xml and any `Sitemap:` line in robots.txt), else the indexed estimate from STEP 1 CALL 4; if neither is available, use {{pkg.crawl_pages}}. Record the page count and its source. DataForSEO reserves credit up front for every page allowed.
load_resources: true, enable_javascript: true
Precondition: the DataForSEO per-endpoint DAILY SPEND LIMIT for OnPage must be ON (spend guardrail).
Store task_id from response ("Task Created" = accepted).
```
FALLBACK — if task_post errors or returns null task_id:
 Wait 30 seconds. Retry once with identical parameters.
 If retry also fails and the operator is there: say that the crawl failed twice, and ask whether to use the six-page spot check now or to try the crawl again later. Then wait. In Month 1, say in the same message that the permanent baseline would rest on the spot check. If the answer is "try again later": mark technical-seo.md `PARTIAL (crawl not run)`, carry on with the steps that do not need the crawl, and name the open crawl and the restart phrase in the closing message.
 If retry also fails in a run with nobody to ask (scheduled or unattended): use the spot check, and name it in the closing message. In Month 1 that message says: "the permanent baseline rests on a six-page spot check, not a full crawl".
 The spot check: `on_page_instant_pages/live` for homepage + top 5 traffic pages, label the output "Preliminary Technical Scan — Full Crawl Pending", source the top 5 from content-analysis.md (or homepage + 4 from the keyword file), list the substituted steps, and continue — do not stop the task.

STEP B — Poll and retrieve pages (ONPAGE):
```
Poll on_page/summary (or task_get) until crawl_progress = "finished" OR crawled_pages ≈ max_crawl_pages. Record crawl_progress and crawled_pages vs max_crawl_pages.
Then Endpoint on_page/pages — task_id from STEP A, limit: 100, order_by: checks_count desc
Retrieve: url, status_code, page_timing, meta_title, meta_description, h1, word_count, canonical, is_redirect, checks (this is the S5 on-page data).
CAP-HIT HONESTY: if crawl_progress ≠ "finished" at the cap, the crawl is PARTIAL — every site-wide count in STEP C is labelled "partial — first [crawled_pages] of ~[total] pages", never a completed full crawl.
```
FALLBACK — if pages is empty: wait 60 seconds and retry once.

STEP C — Summary metrics (ONPAGE):
```
Endpoint: on_page/summary — task_id from STEP A
Retrieve: pages_count, broken_links, broken_resources, duplicate_titles, duplicate_descriptions, missing_titles, missing_descriptions, missing_h1.
Apply the CAP-HIT HONESTY label from STEP B: if the crawl was partial, these are subset counts labelled "partial — first N of ~M pages", not site-wide totals; a true site-wide total the partial crawl cannot give → PENDING (DATA PROVENANCE RULE).
```

STEP D — Technology detection (DOMAIN_ANALYTICS) — native detection replaces HTML inference (verified 2026-09-22):
```
Endpoint: domain_analytics/technologies/domain_technologies/live
Target: {{domain}}
Retrieve: content.cms (CMS), add_ons.wordpress_plugins (incl. the SEO plugin), servers (web server / CDN / caching / database), analytics (Google Analytics / GTM), web_development.page_builders + javascript_libraries + programming_languages. This native detection is the PRIMARY — structured and richer than HTML inference (reference client resolved to WordPress + Elementor + LiteSpeed + Cloudflare + GA/GTM). The SEO plugin appears in wordpress_plugins, or is genuinely absent (a real finding, not a gap). Record every SEO plugin listed; more than one → flag TWO SEO PLUGINS for SOP-3.
```
FALLBACK — only if STEP D errors or returns empty:
 Fetch `https://{{domain}}` and inspect HTML for wp-content/wp-includes (WordPress), the generator meta (version — disclosure risk), yoast-seo/rank-math (SEO plugin), _next/__nuxt/ng- (JS framework). Label CMS section: "Inferred from HTML source — domain_analytics unavailable."

**Output:**

```markdown
# Technical SEO Audit — {{domain}} — {{snapshot_date}}
[Add label: "Preliminary Technical Scan — Full Crawl Pending" if fallback was used]

## Technology Stack
- CMS: [value] [source: domain_analytics / inferred from HTML]
- SEO Plugin: [value]
- JS Framework: [value or None detected]
- Analytics Tools: [value]
- Version disclosure risk: YES / NO — [note if generator tag exposes a version number]

## Crawl Summary
- Pages crawled: [value]
- Pages with errors: [value]
- Broken links: [value]
- Missing meta titles: [value]
- Missing meta descriptions: [value]
- Missing H1: [value]
- Duplicate titles: [value]
- Duplicate descriptions: [value]

## Critical Issues — Fix in Month 1
| Issue | Affected URL(s) | Impact |
|---|---|---|
[status code errors, missing H1, missing title, broken links to key pages]

## Warnings — Fix in Months 1–2
| Issue | Affected URL(s) | Impact |
|---|---|---|
[missing descriptions, slow pages, missing canonical, redirect chains]

## Page-Level Data
| URL | Status | Title Present | Description Present | H1 | Word Count | Issue Count |
|---|---|---|---|---|---|---|
[top 20 pages by issue count]

## Substituted Steps
[If fallback was used — list what was skipped and what replaced it]
```

**Save as:** `clients/{{domain}}/sop1-dfso/technical-seo.md`

---

## STEP 6 — Content Analysis

**Purpose:** Map the current content inventory and identify gaps, thin pages, and keyword cannibalization.

**Read before starting:** `clients/{{domain}}/sop1-dfso/keywords-established.md` or `keywords-prospecting.md`

**DataForSEO calls:**

CALL 1 — Ranked pages (DATAFORSEO_LABS):
```
Endpoint: dataforseo_labs/google/ranked_keywords/live
Target: {{domain}}
location_code: {{location_code}}, language_code: {{language_code}}
limit: 100, order_by: ["ranked_serp_element.serp_item.etv,desc"]
Group results by URL (not by keyword).
Per URL: count total ranking keywords, sum ETV, note best position.
```

CALL 2 — Top pages SERP check (SERP):
```
Endpoint: serp/google/organic/live/advanced
Keywords: primary target keyword for each of the top 5 pages from CALL 1
location_code: {{location_code}}, language_code: {{language_code}}
Retrieve: client's current position, SERP features present, top 3 competitor URLs for that keyword
```
> **Redirect links:** before reading any position or result URL from this call, apply master-runner "LIVE SERP — GOOGLE REDIRECT ("GOTO") LINKS".

**Analysis (no additional DFSO calls):**
- Cross-reference CALL 1 pages with technical-seo.md — flag any high-ETV page with a critical technical issue
- Identify keyword cannibalization: 2+ pages ranking for the same primary keyword
- Identify content gaps: keyword clusters from Step 2 with no matching page on the site
- Identify thin content: pages ranking on important keywords but likely under 300 words or lacking a dedicated page

**Output:**

```markdown
# Content Analysis — {{domain}} — {{snapshot_date}}

## Content Inventory
| URL | Ranking Keywords | Total ETV | Best Position | Content Type |
|---|---|---|---|---|
[all pages with at least 1 ranking keyword]

## Content Gaps
Topic clusters from keyword research with no matching page on the site:
| Topic / Cluster | Search Volume | Recommended Content Type | Priority |
|---|---|---|---|

## Cannibalization Issues
| Keyword | Page 1 | Page 2 | Recommended Action |
|---|---|---|---|

## Thin Content Flags
| URL | Keyword | Current Position | Issue |
|---|---|---|---|

## Technical + Content Overlap
Pages with high ETV that also have a critical technical issue from Step 5:
| URL | ETV | Technical Issue | Combined Priority |
|---|---|---|---|

## Content Priority for SOP-5
Ranked list of content to create or update in Month 1 — based on gaps, cannibalization, quick wins, and technical overlap.
1. [highest priority]
2. ...
```

**Save as:** `clients/{{domain}}/sop1-dfso/content-analysis.md`

---

## STEP 7 — Local SEO Data
*(Skip this step entirely if `{{local_seo}}` = no)*

**Purpose:** Map local search visibility, local pack presence, and GBP status.

**MODULE CHECK — before any call:**
Confirm BUSINESS_DATA module is available in the active `dataforseo` connection.
If NOT available:
  Skip CALL 1 (maps endpoint), CALL 3, and CALL 4.
  Run CALL 1b instead.
  Note in output: "BUSINESS_DATA module not loaded — organic SERP fallback (CALL 1b) used for local pack."
  CALL 2 runs normally regardless.

**Build local keyword list:**
If `{{local_keywords}}` is set in client-onboarding.md: use that list.
If not set: derive 5 local keywords from `{{main_services}}` + `{{city}}` (e.g. "[service] [city]", "[practitioner type] [city]").

**DataForSEO calls:**

CALL 1 — Local pack rankings (BUSINESS_DATA):
```
Endpoint: serp/google/maps/live/advanced
Keywords: up to 5 local keywords (derived above)
location_code: {{location_code}}, language_code: {{language_code}}
Retrieve: local pack results — business name, position, rating, review_count, place_id
```

CALL 1b — Organic SERP fallback (if BUSINESS_DATA not loaded):
```
Endpoint: serp/google/organic/live/advanced
Keywords: same as CALL 1
location_code: {{location_code}}, language_code: {{language_code}}
Parse se_results for local_pack items — extract business names, positions, domains from each pack.
```
> **Redirect links:** before reading any position or result URL from this call, apply master-runner "LIVE SERP — GOOGLE REDIRECT ("GOTO") LINKS".

CALL 2 — Local keyword rankings (DATAFORSEO_LABS):
```
Endpoint: dataforseo_labs/google/ranked_keywords/live
Target: {{domain}}
location_code: {{location_code}}, language_code: {{language_code}}
limit: 50, order_by: ["ranked_serp_element.serp_item.etv,desc"]
Filter for: keywords containing {{city}} or other location modifiers
Retrieve: keyword, rank_absolute, search_volume, ranked_serp_element.serp_item.etv (save as ETV)
```

CALL 2b — Business listings landscape (BUSINESS_DATA) — competitor/GBP local view (verified live; NOT local-pack rank tracking):
```
Endpoint: business_data/business_listings/search/live
Search the client's category + {{city}} to map the local business landscape — competing listings, ratings, review counts, categories.
Use this as a COMPETITIVE / GBP-completeness view (who's in the local market, review benchmarks) — do NOT present it as the client's local-pack rank (that is CALL 1 / 1b). Provenance-or-PENDING.
```

CALL 3 — GBP business info (BUSINESS_DATA) — skip if `{{gbp_place_id}}` = NONE:
```
Endpoint: business_data/google/my_business_info/live
Input: the cid / place_id held in {{gbp_place_id}}, passed exactly as held including its prefix (`cid:…` or `place_id:…`)
Retrieve: rating, review_count, categories, address, hours, website URL, verified status
```
FALLBACK — if CALL 3 fails or returns empty:
  Do not skip the GBP section. Mark all GBP fields as PENDING.
  Note in output: "GBP structured data unavailable — endpoint may be down or Place ID incorrect."
  Operator action: verify Place ID at `maps.googleapis.com/maps/api/place/findplacefromtext`

CALL 4 — GBP recent reviews (BUSINESS_DATA) — skip if `{{gbp_place_id}}` = NONE:
```
Endpoint: business_data/google/reviews/task_post, then business_data/google/reviews/task_get/{task_id}
Input: the cid / place_id held in {{gbp_place_id}}, location_code: {{location_code}}, language_code: {{language_code}}
depth: 10, sort_by: newest
Poll task_get up to 2 times. If there is no result after 2 polls: mark every review field PENDING ("reviews task queued, no result after 2 polls") and continue. Never report a missing result as zero reviews.
Retrieve: rating, text snippet, date for last 10 reviews
```

**Output:**

```markdown
# Local SEO Data — {{domain}} — {{snapshot_date}}

## Local Pack Visibility
| Keyword | Client in Pack? | Client Position | Top Pack Business |
|---|---|---|---|
[one row per local keyword checked]

## Local Keyword Rankings
| Keyword | Position | Search Volume | ETV |
|---|---|---|---|

## GBP Profile Status
- Place ID: {{gbp_place_id}}
- Verified: YES / NO / PENDING
- Rating: [value] ([review_count] reviews)
- Primary Category: [value]
- Address: [value]
- Hours listed: YES / NO
- Website linked: YES / NO

## Recent Reviews — Last 10
| Date | Rating | Summary |
|---|---|---|

## Local SEO Observations
[Local pack gaps, GBP completeness issues, review velocity notes, anything flagged for local SOP-5 content priorities]
```

**Save as:** `clients/{{domain}}/sop1-dfso/local-seo.md`

---

## STEP 8 — Baseline Snapshot

**Purpose:** Compile a permanent reference snapshot from all Step 1–7 outputs. Created on Month 1 only. Never overwritten.

**Check first:**
- If `clients/{{domain}}/BASELINE-SNAPSHOT.md` already exists: skip this step entirely.
  Log: "BASELINE-SNAPSHOT.md already exists — skipped (Month {{month_number}})."
  Proceed to Closing Steps.
- If it does not exist (Month 1): produce it now.

**Read before starting:** all output files produced in Steps 1–7 this session.

**Output:**

```markdown
# BASELINE SNAPSHOT — {{domain}}
# Created: {{snapshot_date}}
# Playbook version: <copy the version line from the top of sop1-task.md>
# ⛔ DO NOT OVERWRITE — this is the permanent engagement baseline

## Identity
- Domain: {{domain}}
- Client: {{client_name}}
- Package: {{package}}
- Engagement start: {{project_start_month}}
- Baseline date: {{snapshot_date}}
- Site state at baseline: {{site_state}}

## Authority Baseline
- Domain Rank (DR): [from domain-health.md]
- Total Referring Domains: [from domain-health.md]
- Total Backlinks: [from domain-health.md]
- Estimated Organic Traffic (ETV): [from domain-health.md]
- Total Organic Keywords: [from domain-health.md]
- Indexed Pages: [from domain-health.md]

## Keyword Baseline
- Keyword variant used: 2A (established) / 2B (prospecting)
- Keywords in Top 3: [count]
- Keywords in Top 10: [count]
- Keywords in Top 20: [count]
- Primary keyword clusters: [list cluster names from Step 2]

## Competitor Baseline
| Competitor | DR | Organic Keywords | ETV |
|---|---|---|---|
[top 5 from competitors.md]
Client DR gap to competitor average: [calculate — positive = client ahead]

## Technical Baseline
- CMS: [value]
- SEO Plugin: [value]
- Critical issues at baseline: [count]
- Warnings at baseline: [count]
- Pages crawled: [value]

## Content Baseline
- Ranking pages: [count]
- Content gaps identified: [count]
- Cannibalization issues: [count]

## Local SEO Baseline
*(Include only if {{local_seo}} = yes)*
- Local keywords checked: [count]
- Client appearing in local pack: [count] / [total checked]
- GBP verified: YES / NO / PENDING
- Review count at baseline: [value]
- Average rating at baseline: [value]

## Notes
[Any anomalies, data gaps, or context that future monthly comparisons should account for]
```

**Save as:** `clients/{{domain}}/BASELINE-SNAPSHOT.md`
*(Root client folder — not sop1-dfso/. CAPS filename.)*

---

## CLOSING STEPS

### 1 — Output File Check

Confirm these files exist in `clients/{{domain}}/sop1-dfso/`:
- [ ] `domain-health.md`
- [ ] `keywords-established.md` OR `keywords-prospecting.md` (not both)
- [ ] `competitors.md`
- [ ] `backlinks.md`
- [ ] `technical-seo.md`
- [ ] `content-analysis.md`
- [ ] `local-seo.md` — required only if `{{local_seo}}` = yes

And in `clients/{{domain}}/`:
- [ ] `BASELINE-SNAPSHOT.md` — required only on Month 1

For any missing file: log it as incomplete and include it in the operator notification. Do not silently skip.

---

### 2 — Update MASTER-CLIENT-STATUS.xlsx

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Open `MASTER-CLIENT-STATUS.xlsx` from the top-level clients folder.
Update the row for `{{domain}}` on the **All Clients** sheet:

| Column | Value |
|---|---|
| Domain | {{domain}} |
| Client Name | {{client_name}} |
| Agency | {{agency_id}} |
| Package | {{package}} |
| Month Number | {{month_number}} |
| Current SOP | SOP-1 |
| Current Status | SOP-1 complete — awaiting SOP-2 |
| Last Updated | {{snapshot_date}} |
| SOP-1 Folder | clients/{{domain}}/sop1-dfso/ |

If the file does not exist yet: copy `TEMPLATE-MASTER-CLIENT-STATUS.xlsx` from the playbook folder to `clients/MASTER-CLIENT-STATUS.xlsx` (never overwrite an existing tracker), then add this row.

---

### 3 — Append to system-improvement-log.md

Open `clients/system-improvement-log.md` (inside your `clients/` folder, never in the playbook's own folder; if it does not exist yet, create it there with the heading `# System Improvement Log`).
If it does not exist: create it with a header line: `# System Improvement Log` and today's date.

Append this entry:

```markdown
---
## {{snapshot_date}} — SOP-1 — {{domain}} — Month {{month_number}}

**Keyword variant used:** 2A / 2B — [reason]
**Local SEO step:** Run / Skipped

**Steps that ran cleanly:**
[list each step that executed without fallback]

**Fallbacks triggered:**
[For each: step name, endpoint that failed, fallback used, output impact]
If none: "None — all endpoints returned expected data."

**Endpoint or data behaviour to flag:**
[Anything unusual: unexpected null returns, format changes, timeout behaviour, empty results on a site with known content]
If none: "None."

**Suggestions for improvement:**
[Any prompt logic, output format, fallback design, or step ordering that could be improved based on this run]
If none: "None at this time."

**Overall run quality:** Clean / Minor issues / Major issues
```

---

### 4 — Operator Notification

Deliver this summary:

---

**✅ SOP-1 Complete — {{client_name}} ({{domain}}) — {{snapshot_date}}**

**Month:** {{month_number}} | **Package:** {{package}}

**Files produced:**
- [list each file saved, with path]

**Keyword variant:** 2A / 2B

**Fallbacks triggered:**
- [list any, or "None"]

**Disavow screen:** [if surfaced: "⚠️ [N] toxic referring domains flagged ([M] new this run). Disavow file ready: `clients/{{domain}}/disavow-candidates-{{domain}}.txt` — review and upload manually to Google Search Console → Disavow Links (not auto-submitted)." | else: "No material toxic-link influx; disavow file maintained, nothing to action."]

**Operator actions required before SOP-2:**
- [list any PENDING fields, failed endpoints needing re-run, or missing data]
- If none: "None — ready to proceed to SOP-2."

**Next step:** Run `sop2-task.md` for {{domain}}.

---

*sop1-task.md — Ranktiva SEO Playbook — Base v1.0*

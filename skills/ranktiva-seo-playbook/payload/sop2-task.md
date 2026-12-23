# sop2-task.md
### Ranktiva SEO Playbook — Claude Task File
### SOP-2: Analytics & Search Console Data Collection
### Version: Base v1.1.0

> Run once per client per month as part of the end-of-month data collection cycle. On Month 1 and on
> quarter-boundary months, master-runner runs it at the start of the cycle instead (Phase 1 Step 1.0).
> Always runs after SOP-1 for the same client in the same month.
> Work through all steps in order. Skip logic is explicit — follow it exactly.
> Do not re-run individual steps in isolation unless the operator explicitly instructs it.

---

**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.

## CONNECTION

MCP connections active for this task:
- **Google data (W1–W11):** GA4 (W1–W4), GSC (W5–W8 sitemap health) and GBP (W9–W11) come from the connection named in `connectors.md`. Read `connectors.md` and its adapter file (`connectors/{{google_data_connector}}.md`) at task start. Every step below names its **recipe ID** in that adapter — use exactly the fields, date ranges and identifier rules the recipe gives.
- **DataForSEO (W8 on-page signals):** verification-only checks of the priority pages (max 15) — see W8.
- **Files:** read and write the local playbook folder (kept in sync by Google Drive for desktop). Never edit files through a Google Drive connector.
- **DataForSEO (W12 only):** the AI-visibility step uses DataForSEO — AI Optimization (LLM Mentions) and Labs signals — through `api_request`, per the master-runner DataForSEO connection routing rule.

GA4 data (W1–W4), GSC data (W5–W7, W8 Part C) and GBP data (W9–W11) come from the Google-data connection in `connectors.md`. Stop only if the source for the step being run is unavailable at task start: if GA4 is unreachable, W1–W4 cannot run; if GSC is unreachable, W5–W7 and W8 Part C cannot run; if GBP is unreachable, W9–W11 cannot run — notify the operator in each case and run whichever steps' source is available. Items the connection does not supply at all are listed under **Known gaps** in the adapter file: write them PENDING (`not available on this connection`) — they are expected, not a failure. If DataForSEO is unavailable, W1–W11 still run, W8 Part B is PENDING, and W12 (AI-visibility) outputs PENDING per the DATA PROVENANCE RULE.

---

## DATA PROVENANCE RULE (MANDATORY — every step, every output)

Every metric, count, and table cell in any output file MUST trace to a value returned by its source this run — GA4, GSC and GBP data from the Google-data connection in `connectors.md`; W8 Part B and W12 from DataForSEO. Nothing else may appear as data.

- P1 — Traceable or PENDING. If a value did not come back from a returned field of its source (the Google-data connection, or DataForSEO for W8 Part B / W12) this run, do not write a number. Write PENDING or NO DATA plus a short reason (readiness failed / field absent / account not connected / not available on this connection). An empty return is NO DATA — never 0, never an estimate.
- P2 — Never infer, carry, or back-fill. Do not copy a figure from a prior month, from memory, or from a previous draft. Do not compute a value the query did not return.
- P3 — Best-practice stays labelled. Any benchmark or typical-range value used in place of missing data must be labelled [BENCHMARK — not client data]. Never present a substituted value as a measured metric.

This is the floor under every PENDING/skip instruction below — it relaxes none of them.

## INPUTS REQUIRED BEFORE STARTING

Confirm the following before proceeding:

- [ ] `clients/{{domain}}/client-onboarding.md` — fully populated
- [ ] SOP-1 complete for this client this month — `clients/{{domain}}/sop1-dfso/` contains output files

If either condition is not met: stop and notify the operator.

---

## STEP 0 — Load Client Variables

Read `clients/{{domain}}/client-onboarding.md` in full. Extract and hold in memory:

| Variable | Used in |
|---|---|
| `{{domain}}` | All steps — output paths and query identifiers |
| `{{client_name}}` | Improvement log |
| `{{ga4_property_id}}` | W1–W4 |
| `{{gsc_site_url}}` | W5–W7, W8 Part C |
| `{{brand_terms}}` | W6 and W10 brand-term classification |
| `{{google_data_connector}}` | Adapter file for W1–W11 (from `business-profile.md`) |
| `{{priority_pages}}` | W8 priority-page set, max 15 (from client-onboarding.md SECTION 9) |
| `{{gbp_location_id}}` | W9–W11 |
| `{{site_state}}` | Skip logic for W4 |
| `{{local_seo}}` | Skip logic for W9–W11 |
| `{{target_country}}` | W1 context |
| `{{project_start_month}}` | {{month_number}} calc; W1 State B note |
| `{{language}}` | W12 market language |
| `{{agency_id}}` | Master Excel update |
| `{{month_number}}` | Auto-calculated |

**Auto-calculate:**
- `{{snapshot_date}}` = today's date (YYYY-MM-DD)
- `{{month_number}}` = months elapsed since `{{project_start_month}}` + 1
- `{{rerun_date}}` = today + 90 days (YYYY-MM-DD) — used in State B note

**Determine skip conditions and hold for entire session:**

| Condition | Effect |
|---|---|
| `{{site_state}}` = B or C | W4 skipped — create PENDING placeholder |
| `{{local_seo}}` = no | W9, W10, W11 skipped entirely |
| W1 readiness returns NO DATA | W2, W3, W4 all skipped |
| W5 readiness returns NO DATA | W6, W7 skipped; W8 runs Parts A–B, Part C PENDING |
| W9 readiness returns NO DATA | W10, W11 both skipped |

**MULTI-CLIENT WARNING:** One Google-data connection serves every client. Every call MUST carry this client's exact identifier, as the adapter file specifies: every GA4 call passes `{{ga4_property_id}}`, every GSC call passes `{{gsc_site_url}}`, every GBP call passes `{{gbp_location_id}}` — exactly one identifier per call. Never run a query without its identifier: on the v1.0 connection an omitted identifier returns **all clients' data**, silently. If returned rows carry a different account/property than the one requested → HARD STOP.

**Set output path:** `clients/{{domain}}/sop2-analytics/`

Log: `SOP-2 started — {{domain}} — {{snapshot_date}} — Month {{month_number}} — Site state: {{site_state}}`


**OVERLAY HOOK `H2-analytics` (site type — analytics and KPI pulls):** if `{{site_type}}` ≠ `none`, read section `H2-analytics` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.

**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.

---

## STEP 1 — W1: GA4 Traffic Overview

**Purpose:** Baseline picture of how people arrive at the site — channel split, organic share, device breakdown, 12-month trend.

**Readiness check — run this first:**
```
Using the GA4 source in `connectors.md` (recipe READY-GA4), check what data is available.
GA4 Property ID: {{ga4_property_id}}
Query GA4 for this property only.
Return total sessions for the last 90 days as a single number.
If no data is available, say exactly: NO DATA AVAILABLE.
```

If response = NO DATA AVAILABLE:
- Create `ga4-traffic-overview.md` containing: `PENDING — No GA4 data available as of {{snapshot_date}}. Re-run after {{rerun_date}}.`
- Skip W2, W3, and W4 entirely.
- Log: "W1 readiness failed — GA4 data unavailable — W2/W3/W4 skipped."
- Proceed to Step 5 (W5 GSC).

If data is available — run main query:
```
You are collecting GA4 traffic overview data for a client.
Use the GA4 source in `connectors.md` only (recipe W1). Query ONLY this GA4 property: {{ga4_property_id}}
Domain: {{domain}}
Primary country: {{target_country}}
Snapshot date: {{snapshot_date}}

Retrieve the following. Use last 90 days as the primary date range unless specified otherwise.

1. Traffic summary — total sessions, total users, new users, returning users
2. Channel breakdown — sessions by default channel group:
   Organic Search, Direct, Referral, Paid Search, Social, Email, AI Assistant, Other
   Include % of total for each channel
3. Organic search sessions — last 12 months, monthly breakdown
4. Device category split — sessions by Mobile / Desktop / Tablet
   Include % of total for each device
5. Top 5 countries by sessions

Return in this exact markdown format. Data only — no commentary.

## GA4 Traffic Overview — {{domain}} — {{snapshot_date}}
Date range: last 90 days (organic trend is 12 months)

### Traffic Summary (last 90 days)
| Metric | Value |
|---|---|
| Total Sessions | |
| Total Users | |
| New Users | |
| Returning Users | |

### Channel Breakdown
| Channel | Sessions | % of Total |
|---|---|---|

### Organic Search Trend (last 12 months)
| Month | Organic Sessions |
|---|---|

### Device Split
| Device | Sessions | % of Total |
|---|---|---|

### Top 5 Countries
| Country | Sessions |
|---|---|
```

**State B note:** If `{{site_state}}` = B, append to the file:
`NOTE: State B client — GA4 connected {{project_start_month}}. Data covers weeks since connection only. Schedule full re-run after {{rerun_date}}.`

**Save as:** `clients/{{domain}}/sop2-analytics/ga4-traffic-overview.md`

---

## STEP 2 — W2: GA4 Landing Page Performance

*(Skip if W1 readiness returned NO DATA AVAILABLE)*

**Purpose:** Identifies which pages organic visitors land on — engagement rate and bounce rate per landing page.

```
You are collecting GA4 landing page performance data for a client.
Use the GA4 source in `connectors.md` only (recipe W2). Query ONLY this GA4 property: {{ga4_property_id}}
Domain: {{domain}}
Snapshot date: {{snapshot_date}}
Date range: last 90 days

Retrieve the following:

1. Top 20 landing pages by organic sessions —
   include: page path, organic sessions, engagement rate,
   average session duration, bounce rate
2. Top 10 landing pages with highest bounce rate
   (minimum 50 organic sessions to qualify) —
   include: page path, organic sessions, bounce rate
3. Top 10 landing pages with highest engagement rate —
   include: page path, organic sessions, engagement rate,
   average engagement time

Return in this exact markdown format. Data only — no commentary.

## GA4 Landing Page Performance — {{domain}} — {{snapshot_date}}
Date range: last 90 days

### Top 20 Landing Pages by Organic Sessions
| Page Path | Organic Sessions | Engagement Rate | Avg. Session Duration | Bounce Rate |
|---|---|---|---|---|

### Highest Bounce Rate Pages (min. 50 organic sessions)
| Page Path | Organic Sessions | Bounce Rate |
|---|---|---|

### Highest Engagement Rate Pages
| Page Path | Organic Sessions | Engagement Rate | Avg. Engagement Time |
|---|---|---|---|
```

**Save as:** `clients/{{domain}}/sop2-analytics/ga4-landing-pages.md`

---

## STEP 3 — W3: GA4 User Behaviour & Engagement

*(Skip if W1 readiness returned NO DATA AVAILABLE)*

**Purpose:** What visitors do once they arrive — top pages, engagement depth, events, device split.

```
You are collecting GA4 user behaviour and engagement data for a client.
Use the GA4 source in `connectors.md` only (recipe W3). Query ONLY this GA4 property: {{ga4_property_id}}
Domain: {{domain}}
Snapshot date: {{snapshot_date}}
Date range: last 90 days

Retrieve the following:

1. Top 20 pages by total page views (all traffic, not just organic) —
   include: page path, page views, users, average engagement time
2. Overall site engagement summary —
   average session duration, average pages per session,
   overall engagement rate, overall bounce rate
3. Top 10 events by event count —
   include: event name, event count, users who triggered it
4. Device engagement comparison —
   for Mobile and Desktop: sessions, engagement rate, avg. session duration

Return in this exact markdown format. Data only — no commentary.

## GA4 User Behaviour — {{domain}} — {{snapshot_date}}
Date range: last 90 days

### Top 20 Pages by Page Views
| Page Path | Page Views | Users | Avg. Engagement Time |
|---|---|---|---|

### Site Engagement Summary
| Metric | Value |
|---|---|
| Avg. Session Duration | |
| Avg. Pages per Session | |
| Overall Engagement Rate | |
| Overall Bounce Rate | |

### Top 10 Events
| Event Name | Event Count | Users |
|---|---|---|

### Device Engagement Comparison
| Device | Sessions | Engagement Rate | Avg. Session Duration |
|---|---|---|---|
```

**Save as:** `clients/{{domain}}/sop2-analytics/ga4-user-behaviour.md`

---

## STEP 4 — W4: GA4 Conversions & Goals

**Skip logic:**
- If `{{site_state}}` = B or C: do not run the query. Create the file with: `PENDING — Conversion goals not yet configured or insufficient data. Set up GA4 conversion events and re-run once 30+ days of conversion data is collected.` Save as `ga4-conversions.md` and proceed to Step 5.
- If W1 readiness returned NO DATA AVAILABLE: file already marked PENDING — skip entirely.
- If `{{site_state}}` = A: run the query below.

**Pre-check for State A:** Before the main query, ask:
`Using the GA4 source in connectors.md (recipe W4 pre-check), list all key events (conversion events) recorded in GA4 property {{ga4_property_id}} in the last 90 days.`
If empty list or error: treat as State C — create PENDING file, do not run main query.
If `clients/{{domain}}/client-inputs/form-1.md` answers Q24a (what counts as a result), mark the matching key event as the
primary one in the output; if no key event matches, say so in the file instead of picking one.
If several actions count as a result (for example calls and forms), ask the operator which ones, and write one line at the
top of the output: `MAIN RESULT: <event> + <event>, chosen by the operator on <date>`. Their sum is the main result, every
month. If the choice changes later, recalculate the earlier months and tell the operator that older reports used another
definition. A key event that is not in this line is listed in the operator notes and not counted.

**Main query (State A only):**
```
You are collecting GA4 conversion and goal data for a client.
Use the GA4 source in `connectors.md` only (recipe W4). Query ONLY this GA4 property: {{ga4_property_id}}
Domain: {{domain}}
Snapshot date: {{snapshot_date}}
Date range: last 90 days

Retrieve the following:

1. Conversion summary — list all configured conversion events,
   total conversions per event in last 90 days
2. Conversions by channel — for each conversion event,
   break down by traffic channel (Organic, Direct, Paid, Referral, Social)
3. Top 10 converting pages — page path, sessions, conversions,
   conversion rate — for all conversion events combined
4. Conversion rate by device — Mobile vs Desktop vs Tablet
5. Monthly conversion trend — last 12 months, total conversions per month

Return in this exact markdown format. Data only — no commentary.

## GA4 Conversions & Goals — {{domain}} — {{snapshot_date}}
Date range: last 90 days (trend is 12 months)

### Conversion Events Summary
| Conversion Event | Total Conversions (90 days) |
|---|---|

### Conversions by Channel
| Channel | Conversions | % of Total |
|---|---|---|

### Top 10 Converting Pages
| Page Path | Sessions | Conversions | Conversion Rate |
|---|---|---|---|

### Conversion Rate by Device
| Device | Sessions | Conversions | Conversion Rate |
|---|---|---|---|

### Monthly Conversion Trend (12 months)
| Month | Total Conversions |
|---|---|
```

**Save as:** `clients/{{domain}}/sop2-analytics/ga4-conversions.md`

---

## STEP 5 — W5: GSC Search Performance Overview

**Purpose:** Clicks, impressions, CTR, and position from Google directly — the most reliable organic SEO health signal.

**Readiness check — run this first:**
```
Using the GSC source in `connectors.md` (recipe READY-GSC), check what GSC data is available.
GSC Site: {{gsc_site_url}}
Query Google Search Console for this property only.
Return total clicks and total impressions for the last 90 days as two single numbers.
If no data is available, say exactly: NO DATA AVAILABLE.
```

If response = NO DATA AVAILABLE:
- Create `gsc-performance-overview.md` containing: `PENDING — No GSC data available as of {{snapshot_date}}.`
- Also create PENDING files for W6 and W7 with the same note.
- Skip W6 and W7 entirely. W8 still runs Parts A–B (on-page signals); write W8 Part C (sitemap health) as PENDING.
- Log: "W5 readiness failed — GSC data unavailable — W6/W7 skipped, W8 Part C PENDING."
- Proceed to Step 8 (W8).

Note: GSC can have up to 16 months of historical data even for newly connected properties. Do not assume State B clients have thin GSC data without checking.

If data is available — run main query:
```
You are collecting Google Search Console performance overview data.
Use the GSC source in `connectors.md` only (recipe W5). Query ONLY this GSC property: {{gsc_site_url}}
Domain: {{domain}}
Snapshot date: {{snapshot_date}}

Retrieve the following:

1. Performance summary — last 90 days:
   total clicks, total impressions, average CTR, average position
2. Monthly performance trend — last 12 months:
   clicks, impressions, CTR, average position per month
3. Performance by device — last 90 days:
   Mobile vs Desktop: clicks, impressions, CTR, average position
4. Performance by country — top 10 countries:
   clicks, impressions, CTR per country

Return in this exact markdown format. Data only — no commentary.

## GSC Search Performance Overview — {{domain}} — {{snapshot_date}}

### Performance Summary (last 90 days)
| Metric | Value |
|---|---|
| Total Clicks | |
| Total Impressions | |
| Average CTR | |
| Average Position | |

### Monthly Trend (last 12 months)
| Month | Clicks | Impressions | CTR | Avg. Position |
|---|---|---|---|---|

### Performance by Device
| Device | Clicks | Impressions | CTR | Avg. Position |
|---|---|---|---|---|

### Performance by Country (top 10)
| Country | Clicks | Impressions | CTR |
|---|---|---|---|
```

**Save as:** `clients/{{domain}}/sop2-analytics/gsc-performance-overview.md`

---

## STEP 6 — W6: GSC Keyword Performance

*(Skip if W5 readiness returned NO DATA AVAILABLE)*

**Purpose:** The actual search queries driving clicks and impressions — real Google data validating SOP-1 keyword findings. Row volume depends on the connection (adapter file, Known gaps G-7): if a list returns exactly 1,000 rows, note "result may be capped at 1,000 rows" in the operator notes.

```
You are collecting Google Search Console keyword performance data.
Use the GSC source in `connectors.md` only (recipe W6). Query ONLY this GSC property: {{gsc_site_url}}
Domain: {{domain}}
Snapshot date: {{snapshot_date}}
Date range: last 90 days

Retrieve the following:

1. Top 50 queries by clicks —
   include: query, clicks, impressions, CTR, average position
2. Top 50 queries by impressions (regardless of clicks) —
   include: query, impressions, clicks, CTR, average position
3. Quick-win opportunities — queries where:
   average position is between 5 and 20 AND impressions > 100 —
   sorted by impressions descending, top 30
4. High-impression low-CTR queries — impressions > 200 AND CTR < 3% —
   sorted by impressions descending, top 20
5. Brand vs non-brand split — classify every query by brand-term match against
   {{brand_terms}} (adapter file B5); % of total clicks per group.
   Do not use any connection-supplied branded flag.

Return in this exact markdown format. Data only — no commentary.

## GSC Keyword Performance — {{domain}} — {{snapshot_date}}
Date range: last 90 days

### Top 50 Queries by Clicks
| Query | Clicks | Impressions | CTR | Avg. Position |
|---|---|---|---|---|

### Top 50 Queries by Impressions
| Query | Impressions | Clicks | CTR | Avg. Position |
|---|---|---|---|---|

### Quick-Win Opportunities (position 5–20, impressions >100)
| Query | Impressions | Clicks | CTR | Avg. Position |
|---|---|---|---|---|

### High-Impression Low-CTR (impressions >200, CTR <3%)
| Query | Impressions | Clicks | CTR | Avg. Position |
|---|---|---|---|---|

### Brand vs Non-Brand Split
| Type (classified by brand-term match) | % of Clicks |
|---|---|
| Branded queries | |
| Non-branded queries | |
```

**Save as:** `clients/{{domain}}/sop2-analytics/gsc-keyword-performance.md`

---

## STEP 7 — W7: GSC Page Performance in Search

*(Skip if W5 readiness returned NO DATA AVAILABLE)*

**Purpose:** Which URLs are getting visibility and clicks — and which pages Google is showing but users are not clicking.

```
You are collecting Google Search Console page-level performance data.
Use the GSC source in `connectors.md` only (recipe W7). Query ONLY this GSC property: {{gsc_site_url}}
Domain: {{domain}}
Snapshot date: {{snapshot_date}}
Date range: last 90 days unless stated otherwise

Retrieve the following:

1. Top 20 pages by clicks —
   include: URL, clicks, impressions, CTR, average position
2. Top 20 pages by impressions —
   include: URL, impressions, clicks, CTR, average position
3. Pages with high impressions but near-zero clicks —
   impressions > 100 AND clicks < 5 —
   sorted by impressions descending, top 15
4. Pages that have lost position — compare average position
   last 30 days vs previous 30 days —
   top 10 pages with the biggest position drop
   include: URL, position last 30 days, position previous 30 days, change

Return in this exact markdown format. Data only — no commentary.

## GSC Page Performance — {{domain}} — {{snapshot_date}}

### Top 20 Pages by Clicks (last 90 days)
| URL | Clicks | Impressions | CTR | Avg. Position |
|---|---|---|---|---|

### Top 20 Pages by Impressions (last 90 days)
| URL | Impressions | Clicks | CTR | Avg. Position |
|---|---|---|---|---|

### High Impression / Near-Zero Click Pages
| URL | Impressions | Clicks | CTR | Avg. Position |
|---|---|---|---|---|

### Pages Losing Position (last 30 days vs previous 30 days)
| URL | Position Now | Position Prior | Change |
|---|---|---|---|
```

**Save as:** `clients/{{domain}}/sop2-analytics/gsc-page-performance.md`

---

## STEP 8 — W8: Indexability Check (on-page signals + sitemap health)

*(Parts A and B always run. Part C is PENDING if W5 readiness returned NO DATA AVAILABLE.)*

**Purpose:** Catch indexation blockers on the pages that matter. Google's own index verdict (URL Inspection / index coverage) is **not available on the v1.0 Google-data connection** (adapter file, Known gaps G-1), so this step records **Indexed: PENDING** and instead checks the on-page signals that most often block indexing. The failure this step exists to catch is a stray `noindex` on a live page; a silent gap here once let exactly that go unnoticed.

**Part A — Google index status:** write `PENDING — not available on this connection` as the Indexed value for every priority page. Never infer index status from other data, and never request or show a deprecated "indexed" count.

**Part B — On-page indexability signals (DataForSEO, verification only):**

**Priority pages:** the pages in `{{priority_pages}}` (the agency-confirmed list from `client-onboarding.md` SECTION 9, loaded in STEP 0 — the same list SOP-7 tracks), plus the homepage if the list does not already contain it. If `{{priority_pages}}` is blank for this client, use the homepage plus every URL in this run's `gsc-page-performance.md` (W7, "Top 20 Pages by Clicks"); if W7 is PENDING, use the homepage only. **Cap: 15 pages.** If the set is larger, keep the homepage and the first 14 in list order, and list the rest under "Pages Not Checked".

**For each priority page, run:**
```
Using DataForSEO OnPage `on_page_instant_pages` (verification only), fetch this exact URL: <page URL>
Return exactly as returned:
- HTTP status code (and the redirect target, if any)
- Meta robots / X-Robots-Tag value (flag any noindex)
- Declared canonical URL (flag it if it points to a different URL)
Then fetch https://{{domain}}/robots.txt once (direct fetch) and report whether any rule disallows each page.
Do not infer or grade beyond the returned values.
```

**Part C — Sitemap health (Google-data connection, recipe W8-SITEMAPS):** for each sitemap Search Console holds: path, submitted URLs, errors, warnings, last downloaded. Do not request or report any "indexed" figure.

**TIGHTENED GATE (MANDATORY):** If the on-page check returns nothing real for a page — an empty response, an error, or no status code — mark THAT page **PENDING** and flag it in both the output file and the operator notification. A silent empty MUST NOT pass as "no issues." Any page with `noindex`, a robots.txt disallow, a non-200 final status, or a canonical pointing elsewhere is listed under Blockers Found and flagged to the operator. Per the DATA PROVENANCE RULE: an empty return is NO DATA — never "indexable," never "0 errors."

Return in this exact markdown format. Data only — no commentary.

## Indexability Check — {{domain}} — {{snapshot_date}}
Indexed (Google's index verdict): PENDING — not available on this connection
Per-page results: on-page indexability signals — not Google's index verdict (DataForSEO, live)

### Per-Page On-Page Indexability Signals
| URL | HTTP Status | Meta Robots / X-Robots-Tag | Declared Canonical | robots.txt | Indexed |
|---|---|---|---|---|---|

### Sitemap Health
| Sitemap | Submitted | Errors | Warnings | Last Downloaded |
|---|---|---|---|---|

### Pages Flagged PENDING (empty or error on check — MUST follow up)
| URL | Reason (empty / error / no status) |
|---|---|

### Blockers Found (indexation risks)
| URL | Blocker (noindex / robots / canonical / status) | Detail |
|---|---|---|

### Pages Not Checked (over the 15-page cap)
| URL |
|---|

**Save as:** `clients/{{domain}}/sop2-analytics/gsc-index-coverage.md`

---

## STEP 9 — W9: GBP Visibility, Discovery & Actions

*(Skip entirely if `{{local_seo}}` = no)*

**Purpose:** GBP impressions, discovery vs direct split, customer actions. Discovery impressions are the core local SEO health metric.

**Readiness check — run this first:**
```
Using the GBP source in `connectors.md` (recipe READY-GBP), check what GBP data is available.
GBP Location ID: {{gbp_location_id}}
Query Google Business Profile for this account only.
Return total impressions for the last 90 days as a single number.
If no data is available, say exactly: NO DATA AVAILABLE.
```

Note: GBP typically has richer historical data than GA4/GSC for new clients — do not assume thin data without checking.

If response = NO DATA AVAILABLE:
- Create `gbp-visibility-actions.md` containing: `PENDING — No GBP data available as of {{snapshot_date}}. Verify location ID {{gbp_location_id}} is correct and connected (see connectors.md).`
- Also create PENDING files for W10 and W11.
- Skip W10 and W11 entirely.
- Log: "W9 readiness failed — GBP data unavailable — W10/W11 skipped."
- Proceed to Step 12 (W12 — runs every month).

If data is available — run main query:
```
You are collecting Google Business Profile visibility and action data.
Use the GBP source in `connectors.md` only (recipe W9). Query ONLY this GBP location: {{gbp_location_id}}
Domain: {{domain}}
Snapshot date: {{snapshot_date}}

Retrieve the following:

1. Visibility summary — last 90 days:
   total impressions, breakdown by platform:
   desktop_maps, desktop_search, mobile_maps, mobile_search
2. Discovery vs direct search split — not available on the v1.0 connection
   (adapter file, Known gaps G-3): write both rows as
   `PENDING — not available on this connection`
3. Impressions trend — last 12 months, monthly total impressions
4. Customer actions — last 90 days:
   website_clicks, call_clicks, direction_requests,
   business_bookings (if available)
5. Actions trend — last 12 months:
   monthly website clicks and call clicks
6. Actions-to-impressions ratio —
   total actions divided by total impressions (listing conversion rate)

Return in this exact markdown format. Data only — no commentary.

## GBP Visibility & Actions — {{domain}} — {{snapshot_date}}

### Visibility Summary (last 90 days)
| Platform | Impressions |
|---|---|
| Desktop Maps | |
| Desktop Search | |
| Mobile Maps | |
| Mobile Search | |
| TOTAL | |

### Discovery vs Direct Split
| Search Type | Impressions | % of Total |
|---|---|---|
| Discovery (category/keyword) | | |
| Direct (brand name) | | |

### Impressions Trend (last 12 months)
| Month | Total Impressions |
|---|---|

### Customer Actions (last 90 days)
| Action | Count |
|---|---|
| Website Clicks | |
| Call Clicks | |
| Direction Requests | |
| Bookings | |
| TOTAL ACTIONS | |

### Actions Trend (last 12 months)
| Month | Website Clicks | Call Clicks |
|---|---|---|

### Listing Conversion Rate
| Metric | Value |
|---|---|
| Total Impressions (90 days) | |
| Total Actions (90 days) | |
| Actions-to-Impressions Ratio | |
```

**Save as:** `clients/{{domain}}/sop2-analytics/gbp-visibility-actions.md`

---

## STEP 10 — W10: GBP Search Terms

*(Skip entirely if `{{local_seo}}` = no)*
*(Skip if W9 readiness returned NO DATA AVAILABLE)*

**Purpose:** Exact search terms people typed before clicking the GBP listing. Distinct from GSC keywords — high-intent local searches that may not appear in GSC if users clicked the listing rather than the website.

```
You are collecting Google Business Profile search term data.
Use the GBP source in `connectors.md` only (recipe W10). Query ONLY this GBP location: {{gbp_location_id}}
Domain: {{domain}}
Snapshot date: {{snapshot_date}}
Date range: last 90 days

Retrieve the following:

1. Top 30 search terms by searchers —
   include: search term, searchers (monthly unique users; a below-threshold
   value is shown as `< threshold`, never 0)
2. Top 20 search terms by actions — not available on the v1.0 connection
   (adapter file, Known gaps G-4): write `PENDING — not available on this connection`
3. Branded vs non-branded split — classify each term by brand-term match against
   {{brand_terms}} (adapter file B5); % of searchers per group
4. Identify any seasonal patterns or trending terms if visible

Return in this exact markdown format. Data only — no commentary.

## GBP Search Terms — {{domain}} — {{snapshot_date}}
Date range: last 90 days

### Top 30 Search Terms by Searchers
| Search Term | Searchers (monthly unique users) |
|---|---|

### Top 20 Search Terms by Actions
| Search Term | Actions |
|---|---|

### Branded vs Non-Branded Split
| Type (classified by brand-term match) | % of Searchers |
|---|---|
| Branded (matches a brand term) | |
| Non-branded (category/service terms) | |

### Seasonal or Trending Notes
(Any patterns noted based on available data)
```

**Save as:** `clients/{{domain}}/sop2-analytics/gbp-search-terms.md`

---

## STEP 11 — W11: GBP Reputation & Reviews

*(Skip entirely if `{{local_seo}}` = no)*
*(Skip if W9 readiness returned NO DATA AVAILABLE)*

**Purpose:** Review count and average rating affect local pack rankings. Captures reputation health — total reviews, rating trend, and negative review signals.

Note: the adapter file (recipe W11) lists the review fields. Rating distribution, negative-review counts and the response rate are counted from the returned review rows — label each as derived. If individual review rows are not returned, report the summary counts only and mark the rest PENDING. Never copy reviewer names into any file.

```
You are collecting Google Business Profile reputation and review data.
Use the GBP source in `connectors.md` only (recipe W11). Query ONLY this GBP location: {{gbp_location_id}}
Domain: {{domain}}
Snapshot date: {{snapshot_date}}

Retrieve the following:

1. Reputation summary —
   total review count, current average star rating
2. Rating distribution — count of reviews for each star level:
   5 stars, 4 stars, 3 stars, 2 stars, 1 star
3. Review trend — monthly review count for last 12 months
4. Average rating trend — monthly average rating for last 12 months
5. Negative review flag — count of 1-star and 2-star reviews
   received in the last 90 days (reputation risk signal)
6. Review response rate — if available:
   % of reviews that received a response from the business

Return in this exact markdown format. Data only — no commentary.

## GBP Reputation & Reviews — {{domain}} — {{snapshot_date}}

### Reputation Summary
| Metric | Value |
|---|---|
| Total Reviews | |
| Average Star Rating | |
| Review Response Rate | |

### Rating Distribution
| Stars | Review Count | % of Total |
|---|---|---|
| 5 stars | | |
| 4 stars | | |
| 3 stars | | |
| 2 stars | | |
| 1 star | | |

### Monthly Review Count (last 12 months)
| Month | New Reviews |
|---|---|

### Monthly Average Rating (last 12 months)
| Month | Average Rating |
|---|---|

### Negative Reviews — Last 90 Days
| Rating | Count (last 90 days) |
|---|---|
| 1 star | |
| 2 stars | |
```

**Save as:** `clients/{{domain}}/sop2-analytics/gbp-reputation-reviews.md`

---

## STEP 12 — W12: AI Visibility Collection (Google AI Overview)

*(Runs every month — always included. Uses DataForSEO, not the Google-data connection. If DataForSEO is unavailable, create the output file as PENDING and continue.)*

**Purpose:** Captures the client's visibility in AI answers — how often the client's domain is mentioned/cited in Google's AI Overviews, the AI-search-volume behind those mentions, and which competitor/source domains are cited alongside. This is the AI-visibility signal SOP-7 reports.

**Two sources, two questions:** DataForSEO (CALL 1 and CALL 2) shows how often AI Overviews mention or cite the client and who else is cited. Search Console (CALL 3) shows Google's own count of clicks and impressions the client got from AI answers, from 18 May 2026. Report them side by side and never mix or add them.

**Market scope (read carefully):** LLM Mentions `platform=google` (AI Overview) is in-market for this client's country/language and is the ONLY LLM-Mentions surface run for local-market clients (any market other than US/English — see `{{lang.ai_platforms}}`). LLM Mentions `platform=chat_gpt` is **US/English only** (DataForSEO limitation, verified 2026-09-21) and is therefore OFF for local-market clients — never run it for a client whose market is not US/English; if ever run for a US/English-targeting client, hard-label it "US/English only — not the local market." It does not appear in local-market client reports.

**CALL 1 — LLM Mentions, Google AI Overview (`api_request`):**
```
Using DataForSEO `api_request` (per the master-runner routing rule), POST:
path: /v3/ai_optimization/llm_mentions/target_metrics/live
body: [{"platform": "google", "location_name": "{{target_country}}", "language_name": "{{language}}", "target": [{"domain": "{{domain}}"}]}]

Parse aggregated_metrics:
- total.mentions and total.ai_search_volume — the client's own AI-Overview mention footprint.
- the platform / location / language grouping keys — confirm they match the requested market (provenance).
- aggregated_metrics.sources_domain[] — the domains cited as sources in AI Overviews for the client's topic (client + competitors). THIS array populates the "Top Cited Source Domains" table below (verified 2026-09-21 that target_metrics returns it, with the client's own row and competitor rows). If sources_domain[] is empty, that table is PENDING.
Empty or error → write PENDING with the reason. An empty return is NO DATA — never 0.
```

**CALL 2 — Google AI-Overview citation signal via Labs (`api_request`):**
```
Labs is PRIMARY per the routing rule. Run dataforseo_labs_google_ranked_keywords for target {{domain}}, location {{target_country}}, the client's market language ({{language}}), with item_types: ["organic","ai_overview_reference"] (organic FIRST), limit: 1000, order_by: ["keyword_data.keyword_info.search_volume,desc"].
Record:
- Cited count = metrics.ai_overview_reference.count (domain aggregate — not capped by limit).
- AIO-triggering count = items whose keyword_data.serp_info.serp_item_types contains "ai_overview". If total_count > items_count, label it "of top {{items_count}} ranking terms by volume (total: {{total_count}})" — never present it as the full-domain figure.
- Cross-reference organic SERP position for those terms.
Thin site returns nothing → PENDING/NO DATA — do not fabricate AIO presence.
```

**CALL 3: Google's own AI figures (Search Console):**
```
Use the GSC source in `connectors.md` (recipe W12-GENAI; property {{gsc_site_url}}).
Record clicks and impressions from Google's AI answers by month since 18 May 2026, and by page for the last 90 days.
Empty or error → NO DATA with the reason, never 0. If W5 found no Search Console data, skip this call and write NO DATA.
```

**Output rules:** report each surface separately (AIO mentions; AIO citation presence) — NO single composite AI-visibility score. mentions and ai_search_volume are AI-answer visibility, NOT website traffic — label them so; citations/impressions ≠ clicks. Every value traces to a returned field this run; missing → PENDING with reason. **Cost:** CALL 1 and CALL 2 each return a per-call `cost` field — record both below; their sum is this step's AI-visibility spend.

Return in this exact markdown format. Data only — no commentary.
```
## AI Visibility (Google AI Overview) — {{domain}} — {{snapshot_date}}
Source: DataForSEO LLM Mentions (Google AI Overview surface) + Labs AI-Overview references. Not website traffic.

### AI-Overview Mention Footprint ({{target_country}} / market language)
| Metric | Value |
|---|---|
| Domain mentions | |
| AI search volume | |
| Platform / location / language (provenance) | |

### Top Cited Source Domains in AI Overviews (client + competitors)
| Domain | Mentions | AI Search Volume |
|---|---|---|

### AI-Overview Citation Presence (Labs)
| Metric | Value |
|---|---|
| Client ranking terms triggering an AI Overview | |
| Terms where the client is cited (ai_overview_reference) | |

### ChatGPT LLM Mentions
| Status | Value |
|---|---|
| Run? | NO. W12 covers Google AI Overview only (CALL 1 and CALL 2) and makes no ChatGPT call for any client, whatever the market. ChatGPT is reported only through the tracked AI questions in SOP-7 (STEP 7.4), when the package includes them |

### Google's AI answers (Search Console: AI Overviews and AI Mode together)
| Month | Clicks | Impressions |
|---|---|---|

| Page (last 90 days) | Clicks | Impressions |
|---|---|---|

### DataForSEO Cost (this step)
| Call | Cost |
|---|---|
| CALL 1 (LLM Mentions) | [cost field] |
| CALL 2 (Labs) | [cost field] |
```

**Save as:** `clients/{{domain}}/sop2-analytics/ai-visibility.md`

## CLOSING STEPS

### 1 — Output File Check

Confirm these files exist in `clients/{{domain}}/sop2-analytics/`:

**GA4 (always):**
- [ ] `ga4-traffic-overview.md` — data or PENDING with reason
- [ ] `ga4-landing-pages.md` — data or PENDING with reason
- [ ] `ga4-user-behaviour.md` — data or PENDING with reason
- [ ] `ga4-conversions.md` — data (State A) or PENDING (State B/C)

**GSC (always):**
- [ ] `gsc-performance-overview.md` — data or PENDING with reason
- [ ] `gsc-keyword-performance.md` — data or PENDING with reason
- [ ] `gsc-page-performance.md` — data or PENDING with reason
- [ ] `gsc-index-coverage.md` — on-page signals + sitemap health (Indexed: PENDING), or PENDING with reason

**AI Visibility (always):**
- [ ] `ai-visibility.md` — data or PENDING with reason

**GBP (local clients only — `{{local_seo}}` = yes):**
- [ ] `gbp-visibility-actions.md`
- [ ] `gbp-search-terms.md`
- [ ] `gbp-reputation-reviews.md`

For any missing file: log it and include in operator notification.
Also confirm: no `{{variables}}` remain unfilled in any saved file — search each file for `{{`.

---

### 2 — Update MASTER-CLIENT-STATUS.xlsx

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Open `MASTER-CLIENT-STATUS.xlsx` from the top-level clients folder.
Update the row for `{{domain}}` on the **All Clients** sheet:

| Column | Value |
|---|---|
| Current SOP | SOP-2 |
| Current Status | SOP-2 complete — awaiting SOP-3 |
| Last Updated | {{snapshot_date}} |
| SOP-2 Folder | clients/{{domain}}/sop2-analytics/ |

---

### 3 — Append to system-improvement-log.md

Open `clients/system-improvement-log.md` (inside your `clients/` folder, never in the playbook's own folder; if it does not exist yet, create it there with the heading `# System Improvement Log`).
Append this entry:

```markdown
---
## {{snapshot_date}} — SOP-2 — {{domain}} — Month {{month_number}}

**Site state:** {{site_state}}
**Local SEO steps:** Run / Skipped

**Steps completed with data:**
[list each W step that returned actual data]

**Steps skipped or PENDING:**
[For each: step name and reason — readiness failure / State B / non-local]
If none: "None — all applicable steps returned data."

**Data-source behaviour to flag (Google-data connection GA4 / GSC / GBP, and DataForSEO for W8):**
[Any unexpected empty returns, API errors, data format issues, or property/site/account ID problems]
If none: "None."

**90-day re-run required:** YES — schedule for {{rerun_date}} / NO

**Suggestions for improvement:**
[Any query, output format, or skip logic changes worth considering]
If none: "None at this time."

**Overall run quality:** Clean / Minor issues / Major issues
```

---

### 4 — Operator Notification

Deliver this summary:

---

**✅ SOP-2 Complete — {{client_name}} ({{domain}}) — {{snapshot_date}}**

**Month:** {{month_number}} | **Site State:** {{site_state}}

**Files produced:**
- [list each file saved, noting PENDING where applicable]

**Steps skipped:**
- [list any skipped steps and the reason, or "None"]

**Operator actions required before SOP-3:**
- [List any PENDING files, failed readiness checks needing follow-up, or missing account IDs]
- If `{{site_state}}` = B: "90-day re-run scheduled for {{rerun_date}} — add to calendar."
- If none: "None — ready to proceed to SOP-3."

**Next step:** Run `sop3-task.md` for {{domain}}.

---

*sop2-task.md — Ranktiva SEO Playbook — Base v1.1.0*

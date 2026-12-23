# Update pack 1.1.0
### Ranktiva SEO Playbook — AI traffic and the new monthly report

pack: 1.1.0
min_base_version: 1.0.1
source: official
summary: AI traffic in every client month, and a new monthly report design with three new parts. No approval gate changes.
released: 2026-12-23

## CHANGE uc-1.1.0-01
layer: core
op: replace
file: connectors/windsor.md
protected: no
new_keys: none
reason: Warns you about what happens when the Windsor trial ends, and stops Claude from using such a reply as data.
BEFORE:
~~~~~~text
> Google Ads or Meta) needs a plan with more data sources. Windsor also offers a 30-day free trial with full features.
~~~~~~
AFTER:
~~~~~~text
> Google Ads or Meta) needs a plan with more data sources. Windsor also offers a 30-day free trial with full features.
> **After the trial:** Windsor's Free plan includes 1 account (seen on 22 December 2026). With more accounts connected,
> Windsor pauses all reads until you choose a paid plan or disconnect accounts. If a reply says that reads are paused or
> that the numbers are not real, nothing in it is data: stop, tell the operator, and write PENDING.
~~~~~~

## CHANGE uc-1.1.0-02
layer: core
op: replace
file: connectors/windsor.md
protected: no
new_keys: none
reason: The data recipes for Windsor. New: the client's own results, visits from AI assistants, clicks from Google's AI answers, and a comparison with last year. Monthly charts are pulled one month at a time, so no day lands in the wrong month. A Search Console name without its sc-domain prefix no longer stops the run, and very short brand names count only as whole words.
BEFORE:
~~~~~~text
| **R2.5** Channels | `session_default_channel_group`, `sessions` | report month |
| **VG (GA4)** | `sessions` | organic filter; report month and prior month, fresh calls |
| **PULSE-C2** | `sessions` | organic filter; last 7 complete days, then the 7 days before (two calls) |

Notes:
- In Windsor, `conversions` = GA4 **key events**. Per-event fields also exist in the form `conversions_<event_name>`; they are property-specific, so discover them with `get_fields` per client rather than hardcoding.
- `engagement_rate`, `bounce_rate` and `session_conversion_rate` return as fractions (0.53 = 53%).
- Durations are in seconds.

### B3. GSC recipes (`searchconsole`)

| Recipe / item | Fields | Filter / range |
|---|---|---|
| **READY-GSC** | `clicks`, `impressions` | step's range |
| **W5.1** Summary | `clicks`, `impressions`, `ctr`, `position` | last 90 days |
| **W5.2** Trend | `year_month`, `clicks`, `impressions`, `ctr`, `position` | 12 full months |
| **W5.3** Devices | `device`, `clicks`, `impressions`, `ctr`, `position` | last 90 days |
| **W5.4** Countries | `country`, `clicks`, `impressions`, `ctr` | last 90 days |
| **W6.1/6.2** Queries | `query`, `clicks`, `impressions`, `ctr`, `position` | last 90 days; sort client-side |
| **W6.3** Quick wins | same | `[["position","gte",5],"and",["position","lte",20],"and",["impressions","gt",100]]` |
| **W6.4** Low CTR | same | `[["impressions","gt",200],"and",["ctr","lt",0.03]]` |
| **W6.5** Brand split input | `query`, `clicks` (all rows) | last 90 days. Classify by `{{brand_terms}}` (see B5). Do NOT use Windsor's `branded_vs_nonbranded` field |
| **W7.1/7.2** Pages | `page`, `clicks`, `impressions`, `ctr`, `position` | last 90 days |
| **W7.3** Near-zero clicks | same | `[["impressions","gt",100],"and",["clicks","lt",5]]` |
| **W7.4** Position change | `page`, `position`, `impressions` | two calls: last 30 days; the 30 days before |
| **W8-SITEMAPS** | `path`, `submitted`, `errors`, `warnings`, `last_downloaded`, `is_sitemaps_index` | Sitemaps table. **Never request or show `indexed`** (deprecated, unreliable) |
| **R3.1** Overall | `clicks`, `impressions`, `ctr`, `position` | two calls: report month, prior month |
| **R3.2** Top queries | `query`, `clicks`, `impressions`, `ctr`, `position` | report month; prior-month call for position delta |
| **R3.3** Top pages | `page`, `clicks`, `impressions`, `ctr`, `position` | report month |
| **R3.4** Sitemap health | as W8-SITEMAPS | current state |
| **VG (GSC)** | `clicks`, `impressions`, `ctr`, `position` | report + prior month, fresh calls |

Notes:
- `ctr` returns as a fraction (0.031 = 3.1%).
- Row volume: Windsor's maximum query/page rows per pull is not yet verified against the 1,000-row Search Console UI limit (see Known gaps G-7). If a result has exactly 1,000 rows, note "result may be capped at 1,000 rows" in operator notes.

### B4. GBP recipes (`google_my_business`)

| Recipe / item | Fields | Filter / range |
|---|---|---|
| **READY-GBP** | `impressions` | last 90 days |
| **W9.1** By surface | `impressions_desktop_maps`, `impressions_desktop_search`, `impressions_mobile_maps`, `impressions_mobile_search`, `impressions` | last 90 days |
| **W9.3** Trend | `year_month`, `impressions` | 12 full months |
| **W9.4** Actions | `website_clicks`, `call_clicks`, `direction_requests`, `business_bookings` | last 90 days |
| **W9.5** Actions trend | `year_month`, `website_clicks`, `call_clicks` | 12 full months |
| **W9.6** Listing conversion | from W9.1 `impressions` and W9.4 totals: (website + call + directions + bookings) ÷ impressions | label "Derived: actions ÷ impressions" |
| **W10.1** Search keywords | `search_keyword`, `search_keyword_value`, `search_keyword_threshold` | last 3 full months |
| **W10.3** Brand split | classify W10.1 keywords by `{{brand_terms}}` (B5) | — |
| **W11.1** Summary | `review_total_count`, `review_average_rating_total` | current |
| **W11.2/11.5** Distribution, negatives | `review_id`, `review_star_rating`, `review_create_time` | count rows per star; negatives = ONE/TWO in last 90 days |
| **W11.3/11.4** Trend | `year_month`, `review_count`, `review_average_rating` | 12 full months |
| **W11.6** Response rate | `review_id`, `review_reply_comment` | share of reviews with a reply. Label "Derived: replied ÷ total reviews returned" |
| **R4.1** Actions | `impressions`, `website_clicks`, `call_clicks`, `direction_requests` | two calls: report month, prior month |
| **R4.2** Search keywords | as W10.1 | report month |
| **R4.3** Reputation | as W11.1 + new reviews in report month (`review_count` for the month) + response rate as W11.6 | report month |
| **VG (GBP)** | `website_clicks`, `call_clicks`, `direction_requests` | report + prior month, fresh calls |

Notes:
- **Search keywords are monthly unique searchers, not impressions.** Label the column "Searchers (monthly unique users)". When `search_keyword_value` is 0 and `search_keyword_threshold` is set, the true value is below the threshold: show `< {threshold}`, never 0.
- `review_star_rating` returns words (`FIVE`, `FOUR`, …). Map to 5…1.
- `review_comment` and `review_reviewer` are personal data: do not copy reviewer names into any file; quote review text only in internal files and only when a step requires it.

### B5. Brand-term classification (W6.5, W10.3)

- Use `{{brand_terms}}` from `client-onboarding.md`: a comma-separated list of the business name, short names, the domain name without its extension, owner/practitioner name, and common misspellings.
- A query is **branded** if it contains any brand term (case-insensitive, ignore spaces and hyphens). Everything else is **non-branded**.
- Sum clicks (W6) or searchers (W10) for each group; label the result **"classified by brand-term match"**.
- If `{{brand_terms}}` is blank: use `{{client_name}}` and the domain name without its extension, and note in operator notes "brand terms not set — default terms used".

---

## PART C — Known gaps (Windsor vs. what the playbook asks for)

These are expected, not errors. Handle each per `connectors.md` §4: internal file shows `PENDING — not available on this connection`; client documents show {{label.not_available}} ("Not available this month." in English) or omit it; nothing names Windsor.

| # | Gap | Affects | Handling |
|---|---|---|---|
| **G-1** | **No index coverage / URL Inspection.** Windsor cannot say whether Google has indexed a page or why not. Without it, a client `noindex` could stay hidden, so treat this gap seriously. | SOP-2 W8, SOP-7 R3 item 4 and report Section 8 | "Indexed: PENDING". W8 adds DataForSEO on-page indexability signals for priority pages (max 15) and Windsor sitemap health, both clearly labelled. Never show Windsor's deprecated `indexed` count |
~~~~~~
AFTER:
~~~~~~text
| **R2.5** Channels | `session_default_channel_group`, `sessions`, `conversions` | two calls: report month, prior month. For `conversions`, a separate call with the filter `[["event_name","eq","<primary key event>"]]` |
| **R2.6** The client's result by month | `year_month`, `session_default_channel_group`, `conversions` | filter `[["event_name","eq","<primary key event>"]]`; the report month and the 12 months before it |
| **R2.7** AI assistants by month | `year_month`, `sessions` | `[["session_default_channel_group","eq","AI Assistant"]]`; from May 2026 to the report month |
| **R2.8** Organic sessions by month | `year_month`, `sessions` | organic filter; the report month and the 12 months before it |
| **VG (GA4)** | `sessions` | organic filter; report month and prior month, fresh calls |
| **PULSE-C2** | `sessions` | organic filter; last 7 complete days, then the 7 days before (two calls) |

Notes:
- In Windsor, `conversions` = GA4 **key events**. Per-event fields also exist in the form `conversions_<event_name>`; they are property-specific, so discover them with `get_fields` per client rather than hardcoding.
- `engagement_rate`, `bounce_rate` and `session_conversion_rate` return as fractions (0.53 = 53%).
- **Monthly series (`year_month`):** compare the report month in the series with the single-month total of the same field.
  If they differ, pull the whole series again with one call per month (first and last day), as in the GSC notes.
- Durations are in seconds.
- `<primary key event>` = the event SOP-2 W4 marked as the client's main result in `ga4-conversions.md`. If none is marked, skip R2.6 and the `conversions` part of R2.5.
  With several events in its `MAIN RESULT` line, make the pull for each event and add them up. A key event is counted only
  from the day it was marked: an earlier month is NO DATA, not 0, and a month that is only partly covered is not compared.
- **AI Assistant** is a default channel in GA4 since 13 May 2026. It holds visits from tools such as ChatGPT and Gemini. Earlier visits stay in their old channels, so there is no comparison with a month before June 2026. Some assistant visits arrive without a source and are not counted.
- R2.6 to R2.8 were not yet run through Windsor when this version was written (December 2026). If one of them returns an error or an unknown field, write PENDING for that part and tell the operator. Never estimate.

### B3. GSC recipes (`searchconsole`)

| Recipe / item | Fields | Filter / range |
|---|---|---|
| **READY-GSC** | `clicks`, `impressions` | step's range |
| **W5.1** Summary | `clicks`, `impressions`, `ctr`, `position` | last 90 days |
| **W5.2** Trend | `year_month`, `clicks`, `impressions`, `ctr`, `position` | 12 full months |
| **W5.3** Devices | `device`, `clicks`, `impressions`, `ctr`, `position` | last 90 days |
| **W5.4** Countries | `country`, `clicks`, `impressions`, `ctr` | last 90 days |
| **W6.1/6.2** Queries | `query`, `clicks`, `impressions`, `ctr`, `position` | last 90 days; sort client-side |
| **W6.3** Quick wins | same | `[["position","gte",5],"and",["position","lte",20],"and",["impressions","gt",100]]` |
| **W6.4** Low CTR | same | `[["impressions","gt",200],"and",["ctr","lt",0.03]]` |
| **W6.5** Brand split input | `query`, `clicks` (all rows) | last 90 days. Classify by `{{brand_terms}}` (see B5). Do NOT use Windsor's `branded_vs_nonbranded` field |
| **W7.1/7.2** Pages | `page`, `clicks`, `impressions`, `ctr`, `position` | last 90 days |
| **W7.3** Near-zero clicks | same | `[["impressions","gt",100],"and",["clicks","lt",5]]` |
| **W7.4** Position change | `page`, `position`, `impressions` | two calls: last 30 days; the 30 days before |
| **W8-SITEMAPS** | `path`, `submitted`, `errors`, `warnings`, `last_downloaded`, `is_sitemaps_index` | Sitemaps table. **Never request or show `indexed`** (deprecated, unreliable) |
| **R3.1** Overall | `clicks`, `impressions`, `ctr`, `position` | three calls: report month, prior month, same month last year |
| **R3.1b** Trend | `year_month`, `clicks`, `impressions`, `ctr`, `position` | the report month and the 12 months before it |
| **R3.2** Top queries | `query`, `clicks`, `impressions`, `ctr`, `position` | report month; prior-month call for position delta |
| **R3.3** Pages | `page`, `clicks`, `impressions`, `ctr`, `position` | two calls, all pages: report month, prior month |
| **R3.5** Google's AI answers by month | `year_month`, `gen_ai_clicks`, `gen_ai_impressions` | `[["search_type","eq","web"]]`; from 18 May 2026 to the end of the report month |
| **R3.6** Google's AI answers by page | `page`, `gen_ai_clicks`, `gen_ai_impressions` | same filter; two calls: report month, prior month |
| **R3.7** Web clicks for the share | `clicks` | same filter; report month and prior month |
| **W12-GENAI** AI answers, SOP-2 | as R3.5, and R3.6 for the last 90 days | same filter |
| **R3.4** Sitemap health | as W8-SITEMAPS | current state |
| **VG (GSC)** | `clicks`, `impressions`, `ctr`, `position` | report + prior month, fresh calls |

Notes:
- `ctr` returns as a fraction (0.031 = 3.1%).
- **Monthly series: one call per month.** For W5.2, R3.1b and R3.5, leave out `year_month` and make one call for each
  month, with that month's first and last day as `date_from` and `date_to`. The month grouping can count the first day of
  a month in the month before (seen in December 2026), so its figures can differ from Google's own monthly totals.
- **`gen_ai_*` fields** cover AI Overviews and AI Mode together, from 18 May 2026. Google gives no search terms and no position for them. Request them only with date, page, country, device or search type, never in one call with `clicks` or `impressions`. Without the search type filter they also hold Discover. These clicks are **already part of** the normal web clicks: never add them to the total.
- **Account check (rule W-2):** for a domain property, Windsor returns the name without `sc-domain:`. `example.com` for
  `sc-domain:example.com` is the same property. Any other difference is a mismatch, and the HARD STOP applies.
- Row volume: Windsor's maximum query/page rows per pull is not yet verified against the 1,000-row Search Console UI limit (see Known gaps G-7). If a result has exactly 1,000 rows, note "result may be capped at 1,000 rows" in operator notes.

### B4. GBP recipes (`google_my_business`)

| Recipe / item | Fields | Filter / range |
|---|---|---|
| **READY-GBP** | `impressions` | last 90 days |
| **W9.1** By surface | `impressions_desktop_maps`, `impressions_desktop_search`, `impressions_mobile_maps`, `impressions_mobile_search`, `impressions` | last 90 days |
| **W9.3** Trend | `year_month`, `impressions` | 12 full months |
| **W9.4** Actions | `website_clicks`, `call_clicks`, `direction_requests`, `business_bookings` | last 90 days |
| **W9.5** Actions trend | `year_month`, `website_clicks`, `call_clicks` | 12 full months |
| **W9.6** Listing conversion | from W9.1 `impressions` and W9.4 totals: (website + call + directions + bookings) ÷ impressions | label "Derived: actions ÷ impressions" |
| **W10.1** Search keywords | `search_keyword`, `search_keyword_value`, `search_keyword_threshold` | last 3 full months |
| **W10.3** Brand split | classify W10.1 keywords by `{{brand_terms}}` (B5) | — |
| **W11.1** Summary | `review_total_count`, `review_average_rating_total` | current |
| **W11.2/11.5** Distribution, negatives | `review_id`, `review_star_rating`, `review_create_time` | count rows per star; negatives = ONE/TWO in last 90 days |
| **W11.3/11.4** Trend | `year_month`, `review_count`, `review_average_rating` | 12 full months |
| **W11.6** Response rate | `review_id`, `review_reply_comment` | share of reviews with a reply. Label "Derived: replied ÷ total reviews returned" |
| **R4.1** Actions | `impressions`, `website_clicks`, `call_clicks`, `direction_requests` | two calls: report month, prior month |
| **R4.2** Search keywords | as W10.1 | report month |
| **R4.3** Reputation | as W11.1 + new reviews in report month (`review_count` for the month) + response rate as W11.6 | report month |
| **VG (GBP)** | `website_clicks`, `call_clicks`, `direction_requests` | report + prior month, fresh calls |

Notes:
- **Search keywords are monthly unique searchers, not impressions.** Label the column "Searchers (monthly unique users)". When `search_keyword_value` is 0 and `search_keyword_threshold` is set, the true value is below the threshold: show `< {threshold}`, never 0.
- `review_star_rating` returns words (`FIVE`, `FOUR`, …). Map to 5…1.
- `review_comment` and `review_reviewer` are personal data: do not copy reviewer names into any file; quote review text only in internal files and only when a step requires it.

### B5. Brand-term classification (W6.5, W10.3)

- Use `{{brand_terms}}` from `client-onboarding.md`: a comma-separated list of the business name, short names, the domain name without its extension, owner/practitioner name, and common misspellings.
- A query is **branded** if it contains any brand term (case-insensitive, ignore spaces and hyphens). Everything else is **non-branded**.
  When the client is known by a person's name, people also search for the surname alone. If it isn't in `{{brand_terms}}`,
  ask the operator once whether to add it. It counts only as a whole word.
  A brand term of three characters or fewer counts only as a whole word, never as part of a longer word.
- Sum clicks (W6) or searchers (W10) for each group; label the result **"classified by brand-term match"**.
- If `{{brand_terms}}` is blank: use `{{client_name}}` and the domain name without its extension, and note in operator notes "brand terms not set — default terms used".

---

## PART C — Known gaps (Windsor vs. what the playbook asks for)

These are expected, not errors. Handle each per `connectors.md` §4: internal file shows `PENDING — not available on this connection`; client documents show {{label.not_available}} ("Not available this month." in English) or omit it; nothing names Windsor.

| # | Gap | Affects | Handling |
|---|---|---|---|
| **G-1** | **No index coverage / URL Inspection.** Windsor cannot say whether Google has indexed a page or why not. Without it, a client `noindex` could stay hidden, so treat this gap seriously. | SOP-2 W8, SOP-7 R3 item 4 and report Section 12 | "Indexed: PENDING". W8 adds DataForSEO on-page indexability signals for priority pages (max 15) and Windsor sitemap health, both clearly labelled. Never show Windsor's deprecated `indexed` count |
~~~~~~

## CHANGE uc-1.1.0-03
layer: core
op: replace
file: connectors.md
protected: no
new_keys: none
reason: Lists the new data in the recipe index.
BEFORE:
~~~~~~text
| `R2` | SOP-7 | GA4 | Monthly organic traffic + channels |
| `R3` | SOP-7 | GSC | Monthly performance, top queries, top pages |
~~~~~~
AFTER:
~~~~~~text
| `W12-GENAI` | SOP-2 W12 | GSC | Clicks and impressions in Google's AI answers |
| `R2` | SOP-7 | GA4 | Monthly organic traffic + channels, the client's result, AI assistant visits |
| `R3` | SOP-7 | GSC | Monthly performance, queries, pages, Google's AI answers |
~~~~~~

## CHANGE uc-1.1.0-04
layer: core
op: replace
file: sop2-task.md
protected: no
new_keys: none
reason: The analytics overview now shows AI assistants as their own source.
BEFORE:
~~~~~~text
   Organic Search, Direct, Referral, Paid Search, Social, Email, Other
~~~~~~
AFTER:
~~~~~~text
   Organic Search, Direct, Referral, Paid Search, Social, Email, AI Assistant, Other
~~~~~~

## CHANGE uc-1.1.0-05
layer: core
op: replace
file: sop2-task.md
protected: no
new_keys: none
reason: A client can have more than one kind of lead, such as calls and forms. The report can now add them up.
BEFORE:
~~~~~~text
primary one in the output; if no key event matches, say so in the file instead of picking one.
~~~~~~
AFTER:
~~~~~~text
primary one in the output; if no key event matches, say so in the file instead of picking one.
If several actions count as a result (for example calls and forms), ask the operator which ones, and write one line at the
top of the output: `MAIN RESULT: <event> + <event>, chosen by the operator on <date>`. Their sum is the main result, every
month. If the choice changes later, recalculate the earlier months and tell the operator that older reports used another
definition. A key event that is not in this line is listed in the operator notes and not counted.
~~~~~~

## CHANGE uc-1.1.0-06
layer: core
op: replace
file: sop2-task.md
protected: no
new_keys: none
reason: AI visibility now also reads Google's own count of clicks from its AI answers, from Search Console, and has a place to save it.
BEFORE:
~~~~~~text
**Why DataForSEO, not GSC:** Google Search Console *does* publish a Generative AI performance report, but it is not exposed through our GSC data connection — so AI-visibility is collected here from DataForSEO LLM Mentions (Google AI Overview surface), not from GSC. This is a connector-reach limit, not an absence of the GSC report.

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

### DataForSEO Cost (this step)
~~~~~~
AFTER:
~~~~~~text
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
~~~~~~

## CHANGE uc-1.1.0-07
layer: core
op: replace
file: sop4-task.md
protected: no
new_keys: none
reason: ETV is estimated organic traffic, in visits. The old name made it look like money.
BEFORE:
~~~~~~text
   Domain Rank (DR), Estimated Traffic Value (ETV), total referring domains,
~~~~~~
AFTER:
~~~~~~text
   Domain Rank (DR), Estimated organic traffic (ETV), total referring domains,
~~~~~~

## CHANGE uc-1.1.0-08
layer: core
op: replace
file: sop4-task.md
protected: no
new_keys: none
reason: New clients get two extra columns in the KPI tracker: AI Clicks and AI Visits.
BEFORE:
~~~~~~text
| Month | DR | ETV | Organic Traffic | Keywords Top3 | Keywords Top10 | Keywords Top20 | Ref Domains | Backlinks | Pages Indexed | GSC Clicks | GSC Impressions | CWV | Leads | Package |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline ({{snapshot_date}}) | [from BASELINE-SNAPSHOT] | | | | | | | | | | | — | — | {{package}} |
~~~~~~
AFTER:
~~~~~~text
| Month | DR | ETV | Organic Traffic | Keywords Top3 | Keywords Top10 | Keywords Top20 | Ref Domains | Backlinks | Pages Indexed | GSC Clicks | GSC Impressions | CWV | Leads | AI Clicks | AI Visits | Package |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline ({{snapshot_date}}) | [from BASELINE-SNAPSHOT] | | | | | | | | | | | — | — | — | — | {{package}} |
~~~~~~

## CHANGE uc-1.1.0-09
layer: core
op: replace
file: sop7-task.md
protected: no
new_keys: none
reason: The report no longer loads a font from the web.
BEFORE:
~~~~~~text
> Output: one white-label HTML file (the font loads from the web with a system fallback). No .docx output. The HTML file is the deliverable and is sent as it is (the reader opens it in a browser); print it to PDF first only when the agency file's `{{agency_report_format}}` = `pdf`.
~~~~~~
AFTER:
~~~~~~text
> Output: one white-label HTML file (nothing loads from the web; it uses the reader's system font). No .docx output. The HTML file is the deliverable and is sent as it is (the reader opens it in a browser); print it to PDF first only when the agency file's `{{agency_report_format}}` = `pdf`.
~~~~~~

## CHANGE uc-1.1.0-10
layer: core
op: replace
file: sop7-task.md
protected: no
new_keys: none
reason: The start of the monthly report step. The month number comes from one place only, the search update check covers the whole month, and there are steps for making a finished month's report again.
BEFORE:
~~~~~~text
- `{{month_number}}` = months from `{{project_start_month}}` to the report month, + 1 (counted to the report month, not to today)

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

Log: `SOP-7 started — {{domain}} — {{report_month}} — Month {{month_number}}`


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

Task: search the web for confirmed Google algorithm updates in the past 30 days.

1. Search for confirmed Google algorithm updates in the past 30 days.
2. List any confirmed updates: name, date confirmed, and reported impact areas.
3. If no confirmed updates: output exactly:
   "No confirmed algorithm updates in the past 30 days — proceed to R1"
4. If updates found: output details and add:
   ALGORITHM CONTEXT — check whether ranking or traffic drops in R1–R3 data
   align with this update date. If they do, add a context note to the monthly
   report attributing the drop to the algorithm update, not to execution failure.

Output format:
## A0 — Algorithm Update Check — {{report_month}} | {{domain}}

**Updates found:** Yes / No

### Confirmed Updates (past 30 days)
~~~~~~
AFTER:
~~~~~~text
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
~~~~~~

## CHANGE uc-1.1.0-11
layer: core
op: replace
file: sop7-task.md
protected: no
new_keys: none
reason: The data behind the new report: the client's own results, AI traffic, last year's figures, what changed on each page, and the rankings of up to three competitors. The competitor rankings are a new paid pull, about $0.07 per client per month at DataForSEO. A figure the tool did not return is shown as missing, never as 0.
BEFORE:
~~~~~~text
  retrieve: metrics.organic.etv (save as Estimated organic traffic (ETV)), metrics.organic.count (save as Total organic keywords). No DR in this endpoint — DR comes from CALL 2 rank.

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

CALL 5 — New and lost velocity (BACKLINKS):
  backlinks/bulk_new_lost_referring_domains/live — targets: [{{domain}}]
  retrieve: new_referring_domains count, lost_referring_domains count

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

Return in exact markdown format as specified in SOP-7.
```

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

1. Compare current competitor keyword rankings in r1-dfso-monthly.md against
   last month's competitor data stored in execution-tracker.md.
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
2. Organic users: report month vs prior month
3. Engagement rate: report month vs prior month
4. Average session duration: report month vs prior month
5. Sessions by channel for report month:
   Always include: Organic Search, Direct, Referral, Social, Other.
   If {{paid_ads}} = yes: include Paid Search.
   If GA4 reports an AI Overviews channel with data: include it.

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
2. Top 10 queries by clicks:
   query | clicks | impressions | CTR | avg position | position delta vs prior month
   Leave Search Volume column blank — R6a cross-references from r1-keywords-snapshot.
3. Top 10 pages by organic clicks:
   page URL | clicks | impressions | CTR | avg position
4. Sitemap health (recipe R3.4): for each sitemap — submitted URLs, errors, warnings.
   List any errors or warnings flagged. Write "Indexed pages: PENDING — not available on
   this connection". Never report a connection-supplied "indexed" count (deprecated).
~~~~~~
AFTER:
~~~~~~text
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
~~~~~~

## CHANGE uc-1.1.0-12
layer: core
op: replace
file: sop7-task.md
protected: no
new_keys: none
reason: Checks, tracker and status. The new headline figures are checked twice, the tracker fills Leads, AI Clicks and AI Visits, and work you postponed on purpose with your approval no longer blocks the report. The month's status rests on Google's figures when rankings were pulled late.
BEFORE:
~~~~~~text
  7. GBP profile actions (if local_seo = yes)    — GBP (connectors.md)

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
5. Add genuine off-site work not captured by SOP-6 ONLY where you have a concrete record; label
   its source.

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
  Leads leave blank (—) unless GA4 conversion data present
  Package carry forward from most recent row

Return the complete updated kpi-tracker.md table with ALL rows — Baseline,
all previous months, and the new {{report_month}} row.
Do not remove or modify any existing rows.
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
- `clients/{{domain}}/BASELINE-SNAPSHOT.md`

```
You are calculating the monthly momentum score for an SEO client.
Domain: {{domain}} | Report month: {{report_month}}

All attached files have been read.

Assess three inputs and calculate the momentum score.

1. Keyword ranking trend: are target keywords moving up, flat, or down?
   (from r1-dfso-monthly.md)
2. Organic traffic trend: up, flat, or down vs previous month?
   (from r2-ga4-monthly.md — if DATA PENDING Month 1, score as FLAT)
3. Content delivery: was this month's planned content delivered in full,
   partially, or not delivered? (infer from CD and DD files)
~~~~~~
AFTER:
~~~~~~text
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
~~~~~~

## CHANGE uc-1.1.0-13
layer: core
op: replace
file: sop7-task.md
protected: no
new_keys: none
reason: The content of the new report. Every old section is still there, and three are new: Your Results, What Changed and Why, and AI Search. Each section opens with its finding, and small numbers get no percentages.
BEFORE:
~~~~~~text
If {{month_number}} > 1: write every section in the STANDARD MONTHLY REPORT list below (Section 7 only when {{local_seo}} = yes).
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
## SECTION 2 — {{label.exec_summary_heading}} (4 sentences: traffic + keyword highlight + work item + next focus)
## SECTION 3 — Organic Traffic (sessions/users table with MoM + YoY, channel breakdown)
## SECTION 4 — Search Performance (clicks/impressions/CTR/pos table, top 10 queries + pages)
   Cross-reference Search Volume from r1-keywords-snapshot; where it is not found, write {{label.not_available_short}} in the cell (never a dash).
   Include algorithm context note from a0 file if ALGORITHM CONTEXT flag is present.
   AI VISIBILITY (Google AI Overview) — from ai-visibility.md: report the client's AI-Overview presence as its own sub-block, each part labelled as AI-answer visibility, NOT website traffic: (1) mention footprint (domain mentions + AI-search-volume); (2) top cited source domains in AI Overviews (client + competitors); (3) AI-Overview citation presence (how many ranking terms trigger an AI Overview, and on how many the client is cited); (4) {{label.ai_tracked_heading}} — from the AT file, per question: the question, mentioned in X of N test runs, named first in Y of N, change vs last month and vs the baseline, the competitors named most often; then the line {{label.ai_tracked_varies_note}} If the AT file has a MODEL CHANGED line, say in one plain sentence that the AI model behind these answers changed this month, so this month is not directly comparable with earlier months (do not name model versions). Omit part (4) entirely if the AT file is NOT APPLICABLE. Report per-surface — do NOT roll it into one composite score. Parts (1) to (3) report ONLY the Google AI Overview surface. ChatGPT appears ONLY as part (4), from the AT file; the chat_gpt LLM Mentions data in ai-visibility.md stays internal and is never reported. If ai-visibility.md is PENDING or empty, write {{label.not_available}} for parts (1) to (3).
## SECTION 5 — Keyword Rankings (distribution table + milestones + movers + new in top 20)
## SECTION 6 — Domain Authority and Backlinks (DR + ETV tables + referring domains)
## SECTION 7 — Local SEO (INCLUDE only if {{local_seo}} = yes — GBP actions + search terms + reviews)
## SECTION 8 — Index & Sitemap Health (sitemap submitted / errors / warnings table + 1 paragraph summary; indexed pages shown only as {{label.not_available}})
## SECTION 9 — Competitor Snapshot (from cd-competitor-delta — ranking gains + content activity)
## SECTION 10 — Work Completed (from work-log-final.md ONLY — execution-record-verified per
   STEP 8 Part A; do not add, infer, or re-caption any delivered item not present there)
## SECTION 11 — Priorities for Next Month (5–7 items, category labels, package-aware)
## SECTION 12 — Cumulative KPI Tracker (the kpi-tracker.md table, with the columns CLIENT-FACING TABLES below allows; the current month is the last row and R6b highlights it; write no marker text in the row)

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
A missing value is never shown as a dash of any kind. In running text it reads {{label.not_available}}. In a
table cell, a card or a tile it reads the short label {{label.not_available_short}} (in English: "N/A").
Internal markers from the data files (a dash, PENDING, "not computed") are never copied into the draft.

== CLIENT-FACING TABLES =================================================
A table cell holds the value and nothing else. Never put a working note in a table or next to a figure:
no bracketed remark after a number (for example "43 (41 main domains)": a second figure gets its own
column or is left out), no internal marker, no sentence about how or when the data was pulled, no file name or step
name. What you need to remember goes in the operator notes, not in the draft.
Columns: a table shows only the columns that hold at least one value in the rows shown. A column that is
empty in every row is left out (in v1.0 that is usually Pages Indexed and CWV, and Leads when there is no
conversion data).
~~~~~~
AFTER:
~~~~~~text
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
~~~~~~

## CHANGE uc-1.1.0-14
layer: core
op: replace
file: sop7-task.md
protected: no
new_keys: none
reason: How the report is built and checked. The design moves into its own file, without scripts. Before the report is saved, Claude checks every figure against the data, lists every exception from the instructions and waits for your yes or no.
BEFORE:
~~~~~~text
**Output format:** One `.html` file. The fonts load from the web (the @import in the DESIGN SPECIFICATION) with a system fallback, so the report still reads and prints correctly offline. Nothing else is loaded from outside the file. Opens in any browser. Printable to PDF via browser print dialog.

**Read before running:**
- `sop7-reports/{{month_year}}/r6-draft.md`
- `clients/{{domain}}/client-onboarding.md` (for `{{report_language}}` and `{{local_seo}}`)
- `clients/agencies/{{agency_logo}}` (the logo file to embed; skip when `{{agency_logo}}` = `none`)

---

### R6b DESIGN SPECIFICATION

**Theme:** Light. White card backgrounds (#ffffff), light grey page background (#f7f9fc), dark navy text (#1a2640).

**Typography:**
- Google Fonts (loaded via @import): {{lang.report_body_font}} (body, from the {{report_language}} pack), Plus Jakarta Sans (headings + numbers), DM Mono (labels + monospace values)
- Every font-family declaration ends with a system fallback stack, so the report still renders and prints to PDF offline: body `font-family: {{lang.report_font_stack}}`; headings `'Plus Jakarta Sans', Arial, Helvetica, sans-serif`; mono `'DM Mono', 'Courier New', monospace`.
- {{lang.report_body_font}}: body text, narrative, tables
- Plus Jakarta Sans: section titles, KPI values, cover headline
- DM Mono: metric labels, tag pills, axis labels, monospaced values

**Brand colors (use CSS variables):**
```css
--brand: #{{agency_primary_colour}};    /* agency primary — from agency file, no # */
--accent: #{{agency_secondary_colour}}; /* agency secondary — from agency file, no # */
--green: #00a878;    /* positive delta */
--red: #e8304a;      /* negative delta */
--amber: #f5a623;    /* warning / neutral */
--navy: #0a1628;     /* cover background — neutral dark, NOT a brand colour (brand colours stay on --brand/--accent) */
```

**Text direction:**
- `<html lang="{{lang.html_lang}}" dir="{{lang.text_direction}}">` from the {{report_language}} pack (en: `lang="en" dir="ltr"`).
- Every `<svg>` tag must have `style="direction:ltr;unicode-bidi:embed"` so a right-to-left page can never flip chart axes (Rule 5).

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

**Pass structure:**

| Pass | Content | Approx lines |
|---|---|---|
| Pass 1 | `<!DOCTYPE html>` → end of `<style>` block | ~300 |
| Pass 2 | Cover section + sticky nav bar | ~80 |
| Pass 3 | Numbers strip + Momentum Score card (above Section 2: the status word and its three reasons, no gauge) + Section 2 ({{label.exec_summary_heading}}) | ~80 |
| Pass 4 | Section 3 (Traffic / GA4) including channel bar chart SVG | ~100 |
| Pass 5 | Section 4 (GSC: clicks line chart, impressions chart, CTR chart, top queries table, top pages table) | ~150 |
| Pass 5 — AI Visibility | The Google AI Overview AI-Visibility sub-block inside the Search Performance section renders here IN FULL under Rules F2/F3 (no truncation, no condensation): all three parts (mention footprint; top cited source domains; AIO citation presence), plus part (4) tracked AI questions from the AT file when present (every question row), and every table row must appear. This is a headline feature — never drop it. | — |
| Pass 6 | Section 5 (Keyword rankings: distribution bars, movers table) | ~100 |
| Pass 7 | Section 5, continued (Ranking milestones: trophy cards + table) | ~60 |
| Pass 8 | Section 6 (Domain authority: DR trend chart, backlink health bars) | ~100 |
| Pass 9 | Section 7 (Local SEO / GBP — only if `{{local_seo}}` = yes) | ~80 |
| Pass 10 | Section 8 (Index & Sitemap Health) + Section 9 (Competitor snapshot) | ~80 |
| Pass 11 | Section 10 (Work completed) | ~80 |
| Pass 12 | Section 11 (Priorities) + Section 12 (KPI tracker + growth chart) | ~120 |
| Pass 13 | Footer + `<script>` block + closing `</body></html>` | ~80 |

**Section numbers and names in this table are STEP 12's (the cover is Section 1).** If the two ever differ, STEP 12's list wins.

**Assembly rule:** Each pass appends to a running file. After all 13 passes, run a final validation check (see POST-BUILD VALIDATION below).

**If `{{local_seo}}` = no:** skip Pass 9, renumber remaining passes accordingly.

**If `{{month_number}}` = 1 (Kickoff report):** replace standard section passes with kickoff sections as defined in R6a. Pass count may differ.

---

### R6b SVG CHART RULES (MANDATORY — prevents overlapping text)

Every SVG chart must follow these rules without exception:

**Rule 1 — Safe zone buffer:** Every SVG viewBox must have a minimum 35px top buffer between the top edge and the highest data point. This ensures floating labels never clip.

**Rule 2 — Label pills, never bare text:** Every floating value label (data point annotation, bar value, line endpoint) must be rendered as a colored pill:
```svg
<rect x="..." y="..." width="..." height="18" rx="5" fill="[color]"/>
<text x="..." y="..." font-size="9" fill="#fff" text-anchor="middle" font-family="DM Mono, monospace" font-weight="600">[value]</text>
```
Never place bare text directly adjacent to a chart element. The pill provides a guaranteed non-overlapping background.

**Rule 3 — Connector lines:** When a label pill is offset from its data point, connect them with a dashed line:
```svg
<line x1="..." y1="[bottom of pill]" x2="..." y2="[data point y]" stroke="[color]" stroke-width="1" stroke-dasharray="3,2" opacity="0.5"/>
```

**Rule 4 — Horizontal bar labels:** For horizontal bar charts, place the value pill AFTER the bar end (right side for LTR, consistent positioning for all bars). Never place text at a dynamic position calculated from bar width — always use a fixed x offset from the bar's right edge with minimum spacing of 8px.

**Rule 5 — LTR override on every SVG:** Every `<svg>` tag must include `style="direction:ltr;unicode-bidi:embed"` regardless of page direction.

**Rule 6 — viewBox height calculation:** Before writing an SVG, calculate:
- Chart area height (pixels)
- Top buffer: minimum 35px
- Bottom buffer for x-axis labels: minimum 25px
- Total viewBox height = top buffer + chart area + bottom buffer
Never use a viewBox that was copied from a template without recalculating for the actual data range.

---

### R6b COMPONENT SPECIFICATIONS

**Progress bar (reading progress):**
Fixed at top of page, 3px height, gradient from `--brand` to `--accent`. Fills as user scrolls.

**Cover section:**
- Full-viewport dark navy background (`--navy`) with subtle grid overlay and radial gradient accents
- Agency branding top-left. When `{{agency_logo}}` names a file: the logo, with the agency name beside or under it (Plus Jakarta Sans, bold, white). The logo is read from `clients/agencies/{{agency_logo}}` and embedded in the report file itself as a base64 data URI, so the report stays one file; never a link to the file. Give it the agency name as alt text and a height of no more than 48px. When `{{agency_logo}}` = `none`: the name as text is the only mark. Never an empty image box or a broken image
- Confidential badge top-right (DM Mono, pill style)
- Client name: large display text (Plus Jakarta Sans 800, white, clamp 3rem–5.5rem)
- Domain below client name (DM Mono, brand color). If --brand has less than 4.5:1 contrast against --navy (#0a1628), render the domain line in white (#ffffff) instead.
- Business niche / location below domain (light opacity white)
- Momentum gauge: SVG semicircle gauge (red→amber→green gradient), needle pointing to current score. The needle has one fixed position for each STEP 10 status, on a scale of 0 to 100 read from the red end: ACT = 17, WATCH = 50, ON TRACK = 83 (the middle of the red, amber and green thirds). Never any other position, and no number is printed on the gauge. This is the only gauge in the report
- Momentum narrative: 2 to 3 sentences built from the Keywords, Traffic and Content delivery lines of the ms-momentum-score file. Never its Recommended action line: that line is internal and appears nowhere in the report
- KPI band: 5-tile grid at bottom of cover, dark background, showing: DR, organic keywords, GSC clicks, GSC impressions, avg CTR — each with delta pill

**Sticky navigation bar:**
- White background, blur backdrop, bottom border
- Links to each section (DM Mono, uppercase, small)
- Active section highlighted in brand color
- Agency name right-aligned
- Reading progress bar sits above nav

**Numbers strip (below nav, above first section):**
6-tile grid. Each tile: label (DM Mono), large number (Plus Jakarta Sans 800), delta text.
Tiles: Top 3 keywords / Top 10 keywords / New backlinks this month / Content pieces published / Google reviews / Avg ranking.
Top accent bar color alternates between brand colors.

**Section headers:**
Eyebrow label (DM Mono, small, brand color, pill background) + section title (Plus Jakarta Sans 800) + horizontal rule extending to right edge.

**Metric cards:**
White background, 1px border, subtle shadow, 3px top accent bar (gradient). Label (DM Mono), large value (Plus Jakarta Sans 800), delta pill (green/red/amber), sub-label (small muted text).

**Delta pills:** Always inline-flex, DM Mono, 0.68rem; inside a table cell at phone width (390 px wide), at least 11px, the phone minimum for table text. Green background + text for positive, red for negative, grey for flat.

**Data tables:**
White background, light border, subtle alternating row shading. Header row: brand color background, white text, DM Mono 0.6rem uppercase. Current month row in KPI tracker: brand-light background, bold text. Print fit: body cells wrap their text (no `nowrap`, no sideways scrolling in print), and no table is wider than a printed portrait page; a table R6a split in two stays split. Phone fit (390 px wide): no table scrolls sideways, on the page or inside its own card; no word, number or label breaks in the middle (a URL or page path may wrap at a slash or a hyphen), so never `overflow-wrap: anywhere` or `word-break: break-all` on table cells; table headers may wrap onto two lines (three at most); on phones, table text is never smaller than 11px in body cells and 9px in header cells. If a table still does not fit, tighten the cell padding first, then shorten the header labels; never go below the minimum size.

**Work completed list:**
Each item: colored icon tile (emoji in brand-tinted box) + title + description + URL. Hover effect: slight left translate.

**Priority list:**
Numbered items with priority number (Plus Jakarta Sans, large, brand color), icon tile, title + category label, owner tag (System / Agency / Client).

**Milestone cards:**
Trophy/star emoji, keyword text, position badge in green. Subtle gold radial glow on hover.

**Competitor comparison bars:**
Horizontal bars showing DR comparison. Client bar in brand color, competitors in grey. Bars animate width from 0 to target on scroll entry.

**Scroll animations:**
All `.section` elements start at `opacity:0; transform:translateY(28px)` and transition to visible when entering viewport (IntersectionObserver, threshold 0.08). SVG line charts draw themselves via `stroke-dasharray/stroke-dashoffset` animation on scroll entry. Count-up animation on all `[data-count]` elements.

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
[ ] Section count matches the STEP 12 list for this report mode: one section in the HTML for every `## SECTION` heading in r6-draft.md, in the same order (count them; there is no fixed number)
[ ] All SVG charts render without text overlap (inspect each chart)
[ ] Every SVG has direction:ltr style attribute
[ ] All data tables present — row counts match r6-draft.md
[ ] KPI tracker: current month row highlighted
[ ] Every table fits a printed portrait page (check the print preview): no column cut off, no always-empty column, no working note in any cell
[ ] Every table fits a phone 390 px wide: no sideways scroll inside its card, no word, number or label broken in the middle, text at or above the phone minimum size (Data tables)
[ ] Work completed: all items from work-log-final.md present
[ ] Delta pills: green for positive, red for negative, grey for flat — no mismatches
[ ] No {{provider_name}} branding anywhere
[ ] R6c white-label string scan run on the saved file — printed SCAN PASSED
[ ] Language: all narrative in {{report_language}} — no mixed-language sections
[ ] Grammatical gender (if the report language has it): no feminine/masculine mixing
[ ] Section 2 heading = {{label.exec_summary_heading}} from the {{report_language}} pack
[ ] Scroll animations functional
[ ] Count-up animations on KPI tiles functional
[ ] One file: nothing is loaded from outside it except the web-font import, which has a system fallback
[ ] Print to PDF from browser produces clean output
```

If any check fails: fix before saving the final file.

**Output filename:**
- If `{{month_number}}` = 1: `{{domain}}-seo-kickoff-{{month_year}}.html`
- If `{{month_number}}` > 1: `{{domain}}-seo-report-{{month_year}}.html`
(Replace dots and spaces with hyphens, lowercase)
~~~~~~
AFTER:
~~~~~~text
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
~~~~~~

## CHANGE uc-1.1.0-15
layer: core
op: replace
file: sop7-task.md
protected: no
new_keys: none
reason: The run follows one rule for showing what DataForSEO cost.
BEFORE:
~~~~~~text
**DataForSEO spend (visibility):** every DataForSEO `api_request` response carries a `cost` field. Add up this SOP's calls (R1, AT test runs, VG re-pulls, historical SERPs when {{pkg.serp_history_enrichment}} = yes) and add the totals SOP-1 and SOP-2 recorded in their operator notifications this cycle. Do NOT present a partial figure as the run total — say which SOPs it covers; the DataForSEO dashboard is the source of truth for the account total. If the cycle spend exceeds the operator-set threshold (client-onboarding.md or system config), flag it.
~~~~~~
AFTER:
~~~~~~text
**DataForSEO spend (visibility):** follow DATAFORSEO SPEND VISIBILITY in `master-runner.md`: a reply can come without its `cost` field, and then the list price is used and the total is labelled as estimated. Note the dashboard balance before the first paid call. Add up this SOP's calls (R1, AT test runs, VG re-pulls, historical SERPs when {{pkg.serp_history_enrichment}} = yes) and add the totals SOP-1 and SOP-2 recorded in their operator notifications this cycle. Do NOT present a partial figure as the run total — say which SOPs it covers; the DataForSEO dashboard is the source of truth for the account total. If the cycle spend exceeds the operator-set threshold (client-onboarding.md or system config), flag it.
~~~~~~

## CHANGE uc-1.1.0-16
layer: core
op: create
file: report-design.md
protected: no
new_keys: none
reason: The new report design in one file: the stylesheet, the building blocks and the chart rules.
AFTER:
~~~~~~text
# report-design.md: the monthly report's design
### Ranktiva SEO Playbook — Report design
### Version: Base v1.1.0

> **Who this is for.** Claude reads this in SOP-7 STEP 13 when it builds the client report. It holds the
> stylesheet, the building blocks and the chart rules. Your agency's colors, logo and name come from the agency file.

Text in [square brackets] is an example or a note: replace it, and leave no bracket in the finished report.
Every section title from STEP 12 goes in the small line (`topic`), and its finding line is the big heading.
Put every search term, page title and business name inside `<bdi>`. When it holds Hebrew or Arabic letters and the report
runs left to right, write `<bdi dir="rtl">`. Put a phone number in `<span class="nb" dir="ltr">`.

## Stylesheet

Copy this block unchanged, then set `--brand` and `--accent`.

```css
:root{
  --brand:#1d4ed8;            /* agency main color */
  --accent:#14b8a6;           /* agency second color, or the same as --brand */
  --on-brand:#ffffff;         /* text on the brand color: white or #0d1526 */
  --brand-ink:color-mix(in srgb,var(--brand) 82%,#0b1220);
  --deep:color-mix(in srgb,var(--brand) 24%,#070b14);
  --wash:color-mix(in srgb,var(--brand) 7%,#ffffff);
  --page:#f4f6f9;--card:#ffffff;--ink:#141c2b;--soft:#566176;--line:#e0e5ec;
  --good:#0b7a55;--good-bg:#e3f5ee;--bad:#b4232f;--bad-bg:#fcebec;--warn:#8a5a00;--warn-bg:#fdf3dd;
  --head:"Segoe UI Variable Display","SF Pro Display",-apple-system,"Segoe UI",Inter,Roboto,Helvetica,Arial,sans-serif;
  --text:"Segoe UI Variable Text","SF Pro Text",-apple-system,"Segoe UI",Inter,Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font:16px/1.6 var(--text);color:var(--ink);background:var(--page);font-variant-numeric:tabular-nums}
h1,h2,h3,.big{font-family:var(--head);text-wrap:balance}
.wrap{max-width:1120px;margin:0 auto;padding:0 32px}
.progress{position:fixed;inset:0 0 auto 0;height:4px;background:var(--accent);transform-origin:left;transform:scaleX(0);z-index:9}
/* cover */
.cover{background:radial-gradient(900px 620px at 88% 8%,color-mix(in srgb,var(--accent) 42%,transparent),transparent 70%),radial-gradient(1000px 760px at 0% 100%,color-mix(in srgb,var(--brand) 62%,transparent),transparent 72%),var(--deep);color:#fff}
.cover .wrap{min-height:min(100vh,900px);display:flex;flex-direction:column}
.ctop{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:30px 0;font-weight:600}
.agency{font:700 20px/1.2 var(--head)}.agency img{display:block;max-height:46px;width:auto}
.cmain{flex:1;display:grid;grid-template-columns:1.35fr 1fr;gap:56px;align-items:center;padding:36px 0 52px}
.cover h1{font-size:clamp(46px,7.2vw,92px);line-height:.98;letter-spacing:-.035em;font-weight:700}
.cover .what{font-size:20px;margin-bottom:20px;color:rgba(255,255,255,.82)}
.cover .meta{margin-top:26px;font-size:18px;color:rgba(255,255,255,.82)}
.verdict{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);border-radius:22px;padding:26px 28px}
.verdict svg{display:block;width:100%;max-width:300px;margin:0 auto}
.verdict .state{font:700 26px/1.2 var(--head);text-align:center;margin:2px 0 14px}
.verdict dl{display:grid;gap:10px}.verdict dl div{display:grid;grid-template-columns:74px 1fr;gap:12px;font-size:15px;line-height:1.45}
.verdict dt{font-weight:700}.verdict dd{color:rgba(255,255,255,.88)}
.band{display:grid;grid-template-columns:repeat(5,1fr);border-top:1px solid rgba(255,255,255,.2)}
.band>div{padding:20px 18px 24px;border-inline-start:1px solid rgba(255,255,255,.14)}
.band>div:first-child{border:0;padding-inline-start:0}
.band .name{font-size:14px;color:rgba(255,255,255,.8);min-height:2.8em;line-height:1.4}
.band .big{font-size:34px;font-weight:700;line-height:1.15;letter-spacing:-.02em}
.band .chg{font-size:14px;margin-top:2px;color:rgba(255,255,255,.88)}
.band svg{display:block;width:100%;height:36px;margin-top:10px}
/* navigation */
.nav{position:sticky;top:0;z-index:5;background:rgba(255,255,255,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.nav .wrap{max-width:1280px;display:flex;justify-content:safe center;gap:2px;overflow-x:auto;scrollbar-width:none}
.nav a{padding:15px 10px;font-size:14px;font-weight:600;color:var(--soft);text-decoration:none;white-space:nowrap}
.nav a:hover,.nav a:focus-visible{color:var(--brand-ink);box-shadow:inset 0 -3px var(--brand)}
/* sections: the heading carries the finding */
.sec{padding:68px 0 8px;scroll-margin-top:44px}
.topic{color:var(--brand-ink);font-weight:700;font-size:15px;margin-bottom:8px}
.sec h2{font-size:clamp(27px,3.4vw,40px);line-height:1.12;letter-spacing:-.022em;max-width:24em;margin-bottom:14px}
.sec h3{font-size:19px;line-height:1.3;margin:30px 0 12px}
.lead{font-size:18px;max-width:44em;margin-bottom:22px}
.sec p{max-width:46em}.small{font-size:14px;color:var(--soft)}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px 26px;margin:16px 0}
.card>h3:first-child{margin-top:0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:16px 0}
.three .hb{grid-template-columns:1fr 1fr 44px;gap:10px}.two>.card{margin:0;min-width:0}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:16px 0}.three>.card{margin:0}
/* summary */
.sum.g h3{color:var(--good)}.sum.b h3{color:var(--bad)}.sum.n h3{color:var(--brand-ink)}
.sum h3{margin:0 0 8px}th.r+th:not(.r),td.r+td:not(.r){padding-inline-start:28px}
.sum .big{font-size:38px;font-weight:700;line-height:1.1;letter-spacing:-.02em;margin-bottom:8px}
/* figures */
.figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:20px;margin:16px 0}
.fig{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 22px}
.fig .name{font-size:15px;color:var(--soft)}.fig .big{font-size:38px;font-weight:700;line-height:1.2;letter-spacing:-.02em}
.fig .from{font-size:14px;color:var(--soft);margin-top:4px}
.chg.up,.chg.down,.chg.flat{display:inline-block;font-weight:700;font-size:14px;border-radius:6px;padding:1px 7px;white-space:nowrap}
.chg.up{color:var(--good);background:var(--good-bg)}.chg.down{color:var(--bad);background:var(--bad-bg)}.chg.flat{color:var(--soft);background:#edf0f4}
/* tables */
.tw{overflow-x:auto}.phone{display:none}
table{width:100%;border-collapse:collapse;font-size:15px}
th{font-size:14px;font-weight:600;color:var(--soft);text-align:start;padding:10px 14px 10px 0;border-bottom:2px solid var(--line);vertical-align:bottom}
td{padding:11px 14px 11px 0;border-bottom:1px solid var(--line);vertical-align:top}
tr:last-child td{border-bottom:0}.r{text-align:end}th.r,td.r{padding:11px 0 11px 14px}
tr.now td{background:var(--wash);font-weight:700}tr.now td:first-child{padding-inline-start:10px;border-radius:8px 0 0 8px}tr.now td:last-child{padding-inline-end:10px;border-radius:0 8px 8px 0}
.path{overflow-wrap:break-word}
/* charts */
.chart{display:block;width:100%;height:auto;direction:ltr;font-family:var(--text)}
.chart text{font-size:13px;fill:var(--soft)}.chart .val{font-weight:700;fill:var(--ink)}
.grid{stroke:var(--line)}
.legend{font-size:14px;color:var(--soft);margin:2px 0 10px}.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-inline:0 6px;vertical-align:-1px}.legend span{margin-inline-end:18px}
.hb{display:grid;grid-template-columns:minmax(120px,1.1fr) 2.4fr 64px;gap:14px;align-items:center;padding:7px 0;font-size:15px}
.hb .track{display:grid;gap:3px}.hb .track i{display:block;height:13px;border-radius:3px;min-width:3px}
.hb b{text-align:end}
/* milestones and tags */
.mil{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px;margin:0 0 20px}
.mil>div{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 20px;display:grid;grid-template-columns:auto 1fr;gap:0 16px;align-items:center;break-inside:avoid}
.mil .place{grid-row:1/3;font:700 30px/1 var(--head);color:var(--good);background:var(--good-bg);border-radius:12px;min-width:58px;padding:14px 8px;text-align:center}
.mil b{line-height:1.3;align-self:end}.mil p{align-self:start}
.tag{display:inline-block;font-weight:700;color:var(--brand-ink);background:var(--wash);border-radius:6px;padding:1px 8px;margin-inline-end:8px}
/* reasons */
.why{display:grid;grid-template-columns:120px 1fr;gap:8px 24px;padding:20px 0;border-bottom:1px solid var(--line)}
.why:last-child{border-bottom:0}.why .big{font-size:32px;font-weight:700;line-height:1.1;letter-spacing:-.02em}
.why .up{color:var(--good)}.why .down{color:var(--bad)}.why h3{margin:0 0 4px}.why .sure{font-size:14px;color:var(--soft);margin-top:4px}
/* work and plan */
.items{list-style:none}.items>li{display:grid;grid-template-columns:1fr auto;gap:4px 24px;padding:20px 0;border-bottom:1px solid var(--line)}
.items>li:last-child{border-bottom:0}.items h3{margin:0}.items p{grid-column:1}
.seal{align-self:start;font-size:14px;font-weight:700;border-radius:8px;padding:4px 11px;white-space:nowrap;color:var(--good);background:var(--good-bg)}
.seal.wait{color:var(--warn);background:var(--warn-bg)}.seal.word{color:var(--soft);background:#edf0f4}
.need{background:var(--warn-bg);border-color:#ecd9a8}
.plan{list-style:none;counter-reset:p}.plan li{counter-increment:p;display:grid;grid-template-columns:60px 1fr;padding:20px 0;border-bottom:1px solid var(--line)}
.plan li:last-child{border-bottom:0}.plan li::before{content:counter(p);font:700 40px/1 var(--head);color:var(--brand-ink)}.plan h3{margin:0 0 4px}.plan div{min-width:0}
footer{background:var(--deep);color:rgba(255,255,255,.84);margin-top:72px;padding:40px 0;font-size:14px}
footer .agency{color:#fff;margin-bottom:12px}footer p{max-width:70em;margin-bottom:8px}
@media (max-width:900px){.cmain{grid-template-columns:1fr;gap:34px}.band{grid-template-columns:1fr 1fr}.band>div,.band>div:first-child{padding:16px 12px;border:0;border-top:1px solid rgba(255,255,255,.14)}.two,.three{grid-template-columns:1fr}}
@media (max-width:600px){.figs{grid-template-columns:1fr 1fr;gap:12px}.fig{padding:14px}.fig .big{font-size:30px}.path{overflow-wrap:anywhere;display:inline-block;min-width:7em}.wrap{padding:0 18px}.sec{padding-top:48px}.card{padding:18px 16px}.verdict{padding:20px 18px}table{font-size:14px}th{font-size:12.5px}td,th{padding-inline-end:8px}td.r,th.r{padding-inline-start:6px}.hide{display:none}.hb{grid-template-columns:104px 1fr 46px;gap:10px;font-size:14px}.why{grid-template-columns:1fr}.items>li{grid-template-columns:1fr}.items p{grid-row:auto}.seal{justify-self:start;margin-top:6px}.chart text{font-size:16px}.chart.cols text{font-size:21px}.phone{display:block!important}.chart.big-m{min-width:620px}.chart.big-m text{font-size:14px}.plan li{grid-template-columns:44px 1fr}}
/* movement: only where the browser can do it, never in print, and the page is complete without it */
@media screen and (prefers-reduced-motion:no-preference){
  .needle{animation:sweep 1.5s cubic-bezier(.2,.8,.2,1) both;transform-origin:150px 150px}
  @supports (animation-timeline:view()){
    .progress{animation:fill linear both;animation-timeline:scroll(root)}
    .grow{animation:grow linear both;animation-timeline:view();animation-range:entry 0% cover 28%;transform-origin:left}
    .rise{animation:rise linear both;animation-timeline:view();animation-range:entry 0% cover 26%;transform-box:fill-box;transform-origin:bottom}
  }
}
@keyframes sweep{from{transform:rotate(var(--back))}}
@keyframes fill{to{transform:scaleX(1)}}
@keyframes grow{from{transform:scaleX(0)}}
@keyframes rise{from{transform:scaleY(0)}}
@media print{
  @page{size:A4;margin:12mm}
  body{background:#fff;font-size:10.5pt;-webkit-print-color-adjust:exact;print-color-adjust:exact}
  .nav,.progress{display:none}.wrap{max-width:none;padding:0}.mil{grid-template-columns:repeat(3,1fr);gap:10px}
  .cover{border-radius:0;break-after:page}.cover .wrap{min-height:262mm;padding:0 12mm}.cmain{grid-template-columns:1fr;gap:26px;padding:20px 0}.band{grid-template-columns:repeat(5,1fr)}.band>div,.band>div:first-child{border:0;padding:14px 8px 14px 0}.band .big{font-size:24px}.band .name{font-size:11px}.band .chg{font-size:10.5px}
  .cover h1{font-size:60px}
  .sec{padding:26px 0 0}.sec h2{font-size:24px}.lead{font-size:12.5pt}.card,.fig{padding:14px 16px}.fig .big,.sum .big{font-size:27px}
  .two{grid-template-columns:1fr 1fr}.three{grid-template-columns:repeat(3,1fr)}.two,.three,.figs{gap:12px}table{font-size:9.5pt}th{font-size:9pt}
  h2,h3,.topic,.lead,.legend{break-after:avoid}.fig,tr,.why,.items>li,.plan li,.chart,.hb,.keep,h2,.lead,.figs,.three,.two{break-inside:avoid}
  .figs{grid-template-columns:repeat(auto-fit,minmax(118px,1fr))}.nav+main{padding:0}
  footer{margin-top:26px;padding:20px 12mm}
}
:root{--tile:linear-gradient(140deg,var(--accent),var(--brand) 70%)}

/* the rich layer: icons, medals, gradients. No scripts, nothing loaded from outside */
.ic{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;flex:none}
.topic{display:flex;align-items:center;gap:12px;font-size:16px;margin-bottom:12px}
.topic .tile{display:grid;place-items:center;width:44px;height:44px;border-radius:13px;color:#fff;background:var(--tile);box-shadow:0 8px 18px color-mix(in srgb,var(--brand) 32%,transparent)}
.cover{position:relative;overflow:hidden}.cover:before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.055) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.055) 1px,transparent 1px);background-size:56px 56px;-webkit-mask-image:radial-gradient(90% 90% at 70% 20%,#000,transparent);mask-image:radial-gradient(90% 90% at 70% 20%,#000,transparent)}
.cover .rings{position:absolute;right:-190px;top:-190px;width:760px;height:760px;opacity:.5}.cover .wrap{position:relative}
.verdict{background:linear-gradient(160deg,rgba(255,255,255,.17),rgba(255,255,255,.05));box-shadow:0 30px 60px rgba(0,0,0,.35)}
.verdict svg{filter:drop-shadow(0 0 12px rgba(62,207,154,.35))}
.band .big{background:linear-gradient(180deg,#fff,color-mix(in srgb,var(--accent) 45%,#fff));-webkit-background-clip:text;background-clip:text;color:transparent}
.hero{position:relative;overflow:hidden;display:grid;grid-template-columns:auto 1fr;gap:34px;align-items:center;color:#fff;border-radius:24px;padding:34px 42px;margin:22px 0;background:radial-gradient(520px 300px at 92% 0%,color-mix(in srgb,var(--accent) 70%,transparent),transparent 70%),linear-gradient(120deg,var(--deep),var(--brand));box-shadow:0 22px 44px color-mix(in srgb,var(--brand) 28%,transparent)}
.hero .trophy{width:128px;filter:drop-shadow(0 12px 20px rgba(0,0,0,.35))}.hero p{max-width:34em;font-size:18px;color:rgba(255,255,255,.9)}.hero .k{font-weight:700;color:#ffe08a;font-size:16px}.hero p.n{color:#fff;font:800 clamp(34px,4.600vw,54px)/1.08 var(--head);letter-spacing:-.025em;margin:4px 0 8px}
.card,.fig,.mil>div{box-shadow:0 1px 2px rgba(20,28,43,.04),0 12px 28px rgba(20,28,43,.05)}
.fig{position:relative;overflow:hidden}.fig:before,.sum:before{content:"";position:absolute;inset:0 0 auto 0;height:5px;background:linear-gradient(90deg,var(--brand),var(--accent))}
.sum{position:relative;overflow:hidden}.sum h3{display:flex;gap:10px;align-items:center}.sum.g:before{background:var(--good)}.sum.b:before{background:var(--bad)}
.sum.g{background:linear-gradient(180deg,var(--good-bg),#fff 60%)}.sum.b{background:linear-gradient(180deg,var(--bad-bg),#fff 60%)}.sum.n{background:linear-gradient(180deg,var(--wash),#fff 60%)}
thead th{background:linear-gradient(180deg,color-mix(in srgb,var(--brand) 92%,#fff),var(--brand));color:var(--on-brand);border:0;padding-top:12px;padding-bottom:12px}
thead th:first-child{border-radius:10px 0 0 10px;padding-inline-start:14px}thead th:last-child{border-radius:0 10px 10px 0;padding-inline-end:14px}tbody td:first-child{padding-inline-start:14px}tbody td:last-child{padding-inline-end:14px}tbody tr:nth-child(even) td{background:#f8fafc}tr.now td{background:var(--wash)!important}
.mil>div{gap:0 14px;background:linear-gradient(160deg,#fffaf0,#fff 55%)}.mil .medal{grid-row:1/3;width:58px;filter:drop-shadow(0 6px 8px rgba(20,28,43,.18))}
.hb .track i{border-radius:8px}.card>p+.tw,.card>.stars+.tw{margin-top:12px}.tw+.small{margin-top:12px}
.items>li{grid-template-columns:52px 1fr auto}.items>li>.tile{grid-row:1/4;display:grid;place-items:center;width:46px;height:46px;border-radius:13px;color:var(--brand-ink);background:var(--wash)}.items p,.items h3{grid-column:2}.items .seal{grid-column:3;grid-row:1}
.plan li::before{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;font-size:21px;color:#fff;background:var(--tile)}
.rings3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:16px 0}.ring{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;display:grid;grid-template-columns:112px 1fr;gap:18px;align-items:center;box-shadow:0 12px 28px rgba(20,28,43,.05)}.ring svg{width:112px}.ring text{font:800 24px var(--head);fill:var(--ink)}.ring p{font-size:16px;line-height:1.45}
.stars{display:flex;gap:4px;margin:2px 0 6px}.stars svg{width:26px}
.figs.six{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}.plan li{column-gap:16px}thead th,.topic .tile,.plan li::before{color:var(--on-brand)}
.sec>.card>.chart:not(.cols):not(.big-m){max-width:660px;margin-inline:auto}
.chart .val{paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round}.nb{white-space:nowrap}
@media (max-width:600px){thead th.r,tbody td.r{padding-inline-end:6px}}
@media print{.card:has(table){break-inside:avoid}footer{break-before:avoid}}
td.r{white-space:nowrap}tr.now td:first-child{padding-inline-start:14px}tr.now td:last-child{padding-inline-end:14px}
@media (max-width:600px){tr.now td:first-child{padding-inline-start:6px}tr.now td:last-child{padding-inline-end:6px}}
@media print{main.wrap{padding-inline:1px}.card:not(:has(.items,.plan)){break-inside:avoid}}
thead th{background:var(--brand)}thead th+th{box-shadow:-1px 0 0 var(--brand)}
@media (max-width:900px){.rings3{grid-template-columns:1fr}}
@media (max-width:600px){.figs.six{grid-template-columns:1fr 1fr}.plan li{column-gap:14px}.hero{grid-template-columns:1fr;padding:26px 22px;gap:14px}.hero .trophy{width:88px}.items>li{grid-template-columns:46px 1fr}.items>li>.tile{width:40px;height:40px}.items .seal{grid-column:2;grid-row:auto}.cover .rings{width:480px;height:480px;right:-200px;top:-140px}thead th:first-child,tbody td:first-child{padding-inline-start:6px}thead th:last-child,tbody td:last-child{padding-inline-end:6px}.card:has(.tw){padding-inline:10px}.card:has(.tw)>h3,.card:has(.tw)>p{padding-inline:6px}table{font-size:13.5px}th{font-size:12px}td.r,th.r{padding-inline-start:4px}.chg.up,.chg.down,.chg.flat{font-size:13px;padding:1px 5px}}
@media print{.figs.six{grid-template-columns:repeat(3,1fr)}.band .big{background:none;color:#fff}thead th{background:var(--brand)}footer{break-inside:avoid}.rings3{grid-template-columns:repeat(3,1fr);gap:12px;break-inside:avoid}.ring p{font-size:9.5pt}.hero{padding:20px 24px;break-inside:avoid}.hero .trophy{width:80px}.card,.fig,.mil>div,.ring,.hero{box-shadow:none}.ring{grid-template-columns:84px 1fr;padding:12px;break-inside:avoid}.ring svg{width:84px}.topic .tile{width:34px;height:34px}}
@media screen and (prefers-reduced-motion:no-preference){
 .hero .trophy{animation:pop 1s cubic-bezier(.2,1.5,.4,1) both}
 @supports (animation-timeline:view()){
  .draw{stroke-dasharray:1;animation:draw linear both;animation-timeline:view();animation-range:entry 10% cover 40%}
  .arc{animation:arc linear both;animation-timeline:view();animation-range:entry 10% cover 40%}
  .mil .medal,.topic .tile{animation:pop linear both;animation-timeline:view();animation-range:entry 0% cover 18%}
 }
}
@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes arc{from{stroke-dasharray:0 100}}
@keyframes pop{from{transform:scale(.4) rotate(-14deg)}}
```

## Skeleton

```html
<!DOCTYPE html>
<html lang="en" dir="ltr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>[Client]: SEO report, [Month Year]</title><style>[stylesheet]</style></head>
<body>[shared colors]<div class="progress"></div>
<header class="cover">[cover rings]<div class="wrap">
  <div class="ctop"><div class="agency">{{agency_name}}[or <img src="data:..." alt="{{agency_name}}">]</div><div>[Month Year]</div></div>
  <div class="cmain">
    <div><p class="what">SEO report</p><h1>[Client]</h1><p class="meta">[website]<br>[What the business is and where. Month number together, if known.]</p></div>
    <div class="verdict">[dial]<p class="state">[On track]</p><dl>
      <div><dt>Results</dt><dd>[Up. 56 quote requests, from 45 in October.]</dd></div>
      <div><dt>Search</dt><dd>[...]</dd></div><div><dt>Work</dt><dd>[...]</dd></div></dl></div>
  </div>
  <div class="band"><!-- exactly five, or change the column count -->
    <div><div class="name">[Quote requests]</div><div class="big">[56]</div><div class="chg">[+24% on October]</div>[small trend line]</div>
  </div>
</div></header>
<nav class="nav" aria-label="Report sections"><div class="wrap"><a href="#summary">Summary</a>[one link per section]</div></nav>
<main class="wrap">[sections]</main>
<footer><div class="wrap"><div class="agency">[agency]</div><p>[sources and exact dates]</p><p>[what cannot be compared, and why]</p></div></footer>
</body></html>
```

**Shared colors** (once, right after `<body>`; the medals, the trophy, the rings and the chart areas use them):

```html
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset=".5" stop-color="#f3b52f"/><stop offset="1" stop-color="#c98309"/></linearGradient>
<linearGradient id="silver" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f7fb"/><stop offset=".5" stop-color="#bcc7d6"/><stop offset="1" stop-color="#8693a7"/></linearGradient>
<linearGradient id="bronze" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3c39a"/><stop offset=".5" stop-color="#cd8a52"/><stop offset="1" stop-color="#96592a"/></linearGradient>
<linearGradient id="fb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--brand)" stop-opacity=".38"/><stop offset="1" stop-color="var(--brand)" stop-opacity=".02"/></linearGradient>
<linearGradient id="fa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--accent)" stop-opacity=".42"/><stop offset="1" stop-color="var(--accent)" stop-opacity=".02"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--accent)"/><stop offset="1" stop-color="var(--brand)"/></linearGradient>
</defs></svg>
```

**Cover rings:**

```html
<svg class="rings" viewBox="0 0 760 760" aria-hidden="true"><g fill="none" stroke="rgba(255,255,255,.16)"><circle cx="380" cy="380" r="150"/><circle cx="380" cy="380" r="230"/><circle cx="380" cy="380" r="310"/><circle cx="380" cy="380" r="378"/></g></svg>
```

## Section, figures and summary cards

```html
<section class="sec" id="[id]"><p class="topic"><span class="tile">[icon]</span>[Topic]</p><h2>[The finding]</h2><p class="lead">[One to three sentences]</p>[evidence]</section>

<div class="three">
  <div class="card sum g"><h3>[icon]What went well</h3><div class="big">[+73]</div><p>[...]</p></div>
  <div class="card sum b"><h3>[icon]What needs attention</h3><div class="big">[-155]</div><p>[...]</p></div>
  <div class="card sum n"><h3>[icon]What we do next</h3><div class="big">[Costs guide]</div><p>[...]</p></div>
</div>

<div class="figs"><div class="fig"><div class="name">[Clicks from Google]</div><div class="big">[1,174]</div><span class="chg down">[-7%]</span><div class="from">[1,262 in October, 1,048 a year ago]</div></div></div>
```

Change labels: `chg up` for good news, `chg down` for bad news, `chg flat` for no change. Use a real minus
sign. For the average place write words, "3.3 better" or "1.2 worse", because a lower place is better and a
plus or minus sign confuses people.

`<div class="two">` puts two cards side by side. Add `keep` to a card that must not be split in print.

## Highlight of the month

One banner in the Summary, above the three cards. It names the best real result of the month, with the figure
and what it is compared with: a record in the client's main result, a clear gain in clicks from Google (at least 50 clicks this month, and at least 20% more than last month), or a search that reached
the top 3. "What went well" then shows a different fact, so nothing is said twice.

**Leave the banner out when there is no such result, and always when the status is Needs action (ACT).** A trophy in a
bad month costs trust. Never call something a record without the months in the report to prove it.

```html
<div class="hero"><svg class="trophy" viewBox="0 0 120 120" aria-hidden="true"><path d="M30 24H14c0 20 8 31 24 33M90 24h16c0 20-8 31-24 33" fill="none" stroke="url(#gold)" stroke-width="7" stroke-linecap="round"/><path d="M30 14h60v26c0 20-12 34-30 34S30 60 30 40z" fill="url(#gold)"/><path d="M41 22v18c0 10 4 18 10 23" fill="none" stroke="#fff" stroke-opacity=".65" stroke-width="5" stroke-linecap="round"/><path d="M54 73h12v14H54z" fill="#c98309"/><path d="M40 87h40l5 17H35z" fill="url(#gold)"/></svg><div><p class="k">Highlight of the month</p><p class="n">[56 quote requests]</p><p>[The best of the 13 months in this report, and almost twice as many as a year ago (29).]</p></div></div>
```

## Icons

Every section title, the three summary cards and every finished job have one icon. Put the drawing between these tags:
`<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">[drawing]</svg>`. Never use emoji: they look different on every device.

| For | Drawing |
|---|---|
| Summary | `<path d="M5 4h14v16H5zM8.5 9h7M8.5 12.5h7M8.5 16h4"/>` |
| Your results | `<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r=".6"/>` |
| Traffic | `<circle cx="9" cy="8.5" r="3"/><path d="M3.5 19c.4-3.4 2.6-5.2 5.5-5.2s5.1 1.8 5.5 5.200M15.5 6a3 3 0 0 1 0 5.200M17 14.200c2 .6 3.2 2.2 3.5 4.8"/>` |
| Search performance | `<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/>` |
| What changed | `<path d="M4 19h4v-6h4V9h4V5h4"/>` |
| Pages and searches, and On-page jobs | `<path d="M7 3.500h7l4 4V20H7zM14 3.500v4h4M10 12h5M10 15.500h5"/>` |
| Rankings | `<path d="M4 20V13h5v7M9.5 20V6h5v14M15 20v-9.500h5V20"/>` |
| AI search | `<path d="M12 3.5 13.9 9l5.6 2-5.6 2L12 18.5 10.1 13 4.5 11l5.6-2zM18.5 16l.8 2.2 2.2.8-2.2.8-.8 2.2"/>` |
| Links | `<path d="M10 14a4 4 0 0 0 6 .4l2.5-2.500a4 4 0 0 0-5.7-5.700L11.5 7.500M14 10a4 4 0 0 0-6-.4l-2.5 2.500a4 4 0 0 0 5.7 5.700l1.3-1.3"/>` |
| Competitors | `<path d="M6 21V4M6 5h12l-2.5 3.500L18 12H6"/>` |
| Local | `<path d="M12 21c4.3-4.6 6.5-8 6.5-11a6.5 6.5 0 0 0-13 0c0 3 2.2 6.4 6.5 11z"/><circle cx="12" cy="10" r="2.3"/>` |
| Site health | `<path d="M12 3.5 19 6v5.500c0 4.3-2.8 7.3-7 9-4.2-1.7-7-4.7-7-9V6zM8.8 12l2.3 2.3 4.2-4.3"/>` |
| Work completed, and What went well | `<circle cx="12" cy="12" r="8.5"/><path d="m8 12.3 2.7 2.700L16 9.5"/>` |
| Next month | `<path d="M4 6h1.500M9 6h11M4 12h1.500M9 12h11M4 18h1.500M9 18h11"/>` |
| KPI tracker | `<path d="M4.5 6h15v14h-15zM4.5 10.500h15M8.5 3.500v4M15.5 3.500v4"/>` |
| What needs attention | `<path d="M12 4 21 19.500H3zM12 10v4.500M12 17v.2"/>` |
| What we do next | `<path d="M13 5h6v6M19 5l-8 8M10 7H5v12h12v-5"/>` |
| Content jobs | `<path d="M5 19l1-4L16.5 4.500l3 3L9 18z"/>` |
| Technical jobs | `<path d="m8.5 8-4 4 4 4M15.5 8l4 4-4 4"/>` |

## Table

`r` aligns figures, and only figures: names, page addresses, types and sentences stay on the left, without
`r`. `hide` drops a less important column on phones: keep at most four visible there. `now`
marks the current month or the client's own row.

```html
<div class="card keep"><h3>[Title]</h3><div class="tw"><table>
<thead><tr><th>Page</th><th class="r">Clicks</th><th class="r">Change</th><th class="r hide">Times shown</th></tr></thead>
<tbody><tr><td><span class="path">[/shaker-kitchens/]</span></td><td class="r">[241]</td><td class="r"><span class="chg up">[+73]</span></td><td class="r hide">[11,890]</td></tr></tbody>
</table></div></div>
```

## Reasons, work and plan

```html
<div class="card"><div class="why"><div class="big up">[+73]</div><div><h3>[Shaker kitchens]</h3><p>[Reason with its evidence]</p><p class="sure">How sure we are: [clear, likely or not known yet].</p></div></div></div>

<div class="card"><ul class="items"><li><span class="tile">[icon of the category]</span><h3>[Job]</h3><span class="seal">Checked on the site</span><p>[Why it helps]</p><p class="small path">[page address]</p></li></ul></div>
<div class="card need"><h3>We need one thing from you</h3><p>[What, by when, and what it makes possible]</p></div>

<div class="card"><ol class="plan"><li><div><h3>[Job]</h3><p>[Reason from this report]</p></div></li></ol></div>
```

Category and owner go in a small line: `<p class="small"><span class="tag">Content</span>Our job</p>`. In the
work list the tag stands before the page address. Categories: Content, On-page, Technical, Local, Links.

Milestones:

```html
<div class="mil"><div>[medal]<b>[shaker kitchens leeds]</b><p class="small">[Entered the top 5. Was 8.]</p></div></div>
```

**Medal.** The number is the place now. Change `url(#gold)`: gold for places 1 to 3, silver for 4 and 5, bronze for
6 to 10. For 10, use `font-size="18"`. A milestone outside the first ten gets `<span class="place">[14]</span>` instead.

```html
<svg class="medal" viewBox="0 0 64 76" aria-hidden="true"><path d="M17 40 10 73l13-6 7 9 5-31zM47 40l7 33-13-6-7 9-5-31z" fill="var(--brand)"/><path d="M32 2l7 5 8-1 4 8 7 4-1 9 4 8-6 6-1 9-9 1-6 6-7-4-7 4-6-6-9-1-1-9-6-6 4-8-1-9 7-4 4-8 8 1z" transform="translate(3.2 1) scale(.9)" fill="url(#gold)"/><circle cx="32" cy="29" r="17.5" fill="#fff" fill-opacity=".9"/><text x="32" y="36.5" text-anchor="middle" font-size="21" font-weight="800" fill="#1b2333" font-family="Inter,Segoe UI,Arial,sans-serif">3</text></svg>
```

**Rating stars** (above the reviews table, only with a real average rating). Four full stars and a part of the
fifth for 4.8: cut the last one with `style="clip-path:inset(0 [cut]% 0 0)"`, where cut = 8 + 85 x (1 - the part after the
point), so 25 for 4.8. Never round up to five full stars.

```html
<div class="stars" role="img" aria-label="Average rating [4.8] of 5"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2 3 6.6 7.2.8-5.400 4.900 1.500 7.100L12 17.800l-6.300 3.600 1.500-7.100L1.800 9.400 9 8.600z" fill="url(#gold)"/></svg>[the other stars]</div>
```

`<div class="three">` puts three small cards side by side, for example the three link breakdowns.

The label is `seal` for "Checked on the site", `seal word` for "Done by our team" and `seal wait` for "In
progress".

## Charts

General rules: every scale starts at zero, except the step chart, which says so. A trend chart needs at least three
months with data. With fewer, show the latest figure in its place and write "The trend starts when there are three months
of data." Never put a different chart in its place. The top of the scale is a
round number just above the highest value. Colors come from the stylesheet variables. Give each chart an
`aria-label` that says what it shows. Percentages keep their sign on the scale (2%).
On tables, last month's figure goes in its own column or a change label, never in brackets after the figure,
because that breaks over two lines on a phone. Scale labels have at most five
characters, so write 80k and not 80,000, and 1.5% and not 1.50%. When two trend charts stand side by side,
draw the first in the brand color and the second in the accent color. Look at every chart once before handing
over. A scale label is the exact value of its grid line: if rounding would change it, choose another top value.

**Trend line** (half width, `viewBox="0 0 480 262"`). Drawing area x 54 to 464, y 34 (top) to 230 (zero).
Point i of N: x = 80 + i x 358 / (N - 1), y = 230 - 196 x value / top. Five grid lines. With more than
eight months, write every second month name, counting back from the last. Label the values of the first and
last point only, plus the one before last when there are six points or fewer. Put the last label below its
point (26 lower) when the line falls into it, otherwise 13 above.

```html
<svg class="chart" viewBox="0 0 480 262" role="img" aria-label="[...]">
  <line class="grid" x1="54" x2="464" y1="230" y2="230"/><text x="46" y="234" text-anchor="end">0</text><!-- five of these -->
  <polygon fill="url(#fb)" points="[first x],230 [points] [last x],230"/>
  <polyline class="draw" pathLength="1" fill="none" stroke="var(--brand)" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" points="[points]"/>
  <text x="[x]" y="251" text-anchor="middle">Nov</text>
  <circle cx="[x]" cy="[y]" r="5.5" fill="#fff" stroke="var(--brand)" stroke-width="3"/><text class="val" x="[x]" y="[y - 13]" text-anchor="end">1,174</text>
</svg>
```

For a chart in the accent color use `url(#fa)` for the area and `var(--accent)` for the line and points.

**Results by month** (full width, `class="chart cols"`, `viewBox="0 0 760 262"`). Drawing area x 54 to 744,
same heights. Each month has a slot of 690 / N; the column is 64% of the slot, centered. The lower part is
search in the brand color, the upper part is everything else in the lighter tint that the legend below uses.
Write every month name, because the
columns are wide enough. The total stands 7 above the column. Put both parts of a column in `<g class="rise">`. Above the chart:

```html
<p class="legend"><span><i style="background:var(--brand)"></i>From search</span><span><i style="background:color-mix(in srgb,var(--brand) 32%,#fff)"></i>From everywhere else</span></p>
```

**Step chart** (`class="chart big-m"`, `viewBox="0 0 760 312"`, inside `<div class="tw">`). First column: last
month. Last column: this month, both in the brand color. Between them the steps, gains first and losses after,
each starting where the one before it ended: the good color up, the bad color down, with a dashed line joining
each column to the next. Base line y 266, highest point y 40. The scale starts at a round number well below
the lowest step. Columns are 76% of a slot of 740 / N, starting at x 10. Values stand 9 above each column,
names at y 286 and 303 on two lines. Under it: `<p class="small phone">Slide the chart sideways to see
[month].</p>` and `<p class="small">The columns do not start at zero, so that the changes are easy to
see.</p>`

**Bars that compare two months.** One bar instead of two for shares or for competitors, where the client's bar
is in the brand color and the others are `#aab4c3`:

```html
<div class="hb"><span>Places 1 to 3</span><span class="track"><i class="grow" style="width:[36]%;background:var(--brand)"></i><i class="grow" style="width:[21]%;background:color-mix(in srgb,var(--brand) 30%,#fff)"></i></span><b>[10]</b></div>
```

**Rings for shares** (three in a row in AI search, from figures in this report only). The first number of `stroke-dasharray` is
the share in percent; the scale is 0 to 100. The text in the ring is the share or the count, such as 8/15.
The row stands on its own, not inside a card. Leave out a ring without data, and set the grid to the number that is left.

```html
<div class="rings3"><div class="ring"><svg viewBox="0 0 120 120" role="img" aria-label="[the same words]"><circle cx="60" cy="60" r="50" fill="none" stroke="var(--line)" stroke-width="13"/><circle class="arc" pathLength="100" cx="60" cy="60" r="50" fill="none" stroke="url(#bar)" stroke-width="13" stroke-linecap="round" stroke-dasharray="[12] 100" transform="rotate(-90 60 60)"/><text x="60" y="68" text-anchor="middle">[12%]</text></svg><p>[of your Google clicks now come from AI answers. It was 8% in October.]</p></div>[two more]</div>
```

**Small trend line on the cover:** `viewBox="0 0 204 36"`. Lowest value at y 32, highest at y 5, x from 2 to
198. It shows the shape only.

```html
<svg viewBox="0 0 204 36" preserveAspectRatio="none" aria-hidden="true"><polyline fill="none" stroke="rgba(255,255,255,.9)" stroke-width="2" vector-effect="non-scaling-stroke" points="[points]"/></svg>
```

**Status dial.** Only the needle changes. The drawing below shows On track. For the other two, change the
end point of the needle and the starting angle of its movement:

| Status | End point, x2 and y2 | Starting angle |
|---|---|---|
| On track | 229.3 and 103.2 | -149deg |
| Keep an eye on it | 150 and 58 | -90deg |
| Needs action | 70.7 and 103.2 | -31deg |

```html
<svg viewBox="0 0 300 172" role="img" aria-label="Status: on track"><path d="M40.0,150.0 A110,110 0 0 1 92.5,56.2" fill="none" stroke="#ef5a68" stroke-width="18"/>
  <path d="M97.0,53.6 A110,110 0 0 1 203.0,53.6" fill="none" stroke="#f0b13c" stroke-width="18"/>
  <path d="M207.5,56.2 A110,110 0 0 1 260.0,150.0" fill="none" stroke="#3ecf9a" stroke-width="18"/>
  <g class="needle" style="--back:-149deg"><line x1="150" y1="150" x2="229.2" y2="103.2" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
  </g><circle cx="150" cy="150" r="10" fill="#fff"/>
  </svg>
```

*report-design.md — Ranktiva SEO Playbook — Base v1.1.0*
~~~~~~

## CHANGE uc-1.1.0-17
layer: overlay:local-service
op: replace
file: overlays/local-service/overlay.md
protected: no
new_keys: none
reason: Section number after the new report order.
BEFORE:
~~~~~~text
**Core coverage (stays in core, v1.0):** R4 GBP monthly pull; report Section 7 Local SEO (GBP actions, search terms, reviews), included only when `{{local_seo}}` = yes.
~~~~~~
AFTER:
~~~~~~text
**Core coverage (stays in core, v1.0):** R4 GBP monthly pull; report Section 11 Local SEO (GBP actions, search terms, reviews), included only when `{{local_seo}}` = yes.
~~~~~~

## CHANGE uc-1.1.0-18
layer: core
op: replace
file: README.md
protected: no
new_keys: none
reason: Lists the new file.
BEFORE:
~~~~~~text
| `sop1-task.md` … `sop7-task.md` | The seven SOPs: data collection, analytics, audit, strategy, content, execution, reporting. |
~~~~~~
AFTER:
~~~~~~text
| `sop1-task.md` … `sop7-task.md` | The seven SOPs: data collection, analytics, audit, strategy, content, execution, reporting. |
| `report-design.md` | The design of the monthly client report: stylesheet, building blocks and chart rules. SOP-7 reads it. |
~~~~~~

## CHANGE uc-1.1.0-19
layer: core
op: replace
file: sop6-task.md
protected: no
new_keys: none
reason: Work you postponed on purpose, with your approval, no longer blocks the report. Unfinished work still does.
BEFORE:
~~~~~~text
STEP 0 — Read open-items.md
Read clients/{{domain}}/sop6-execution/{{month_year}}/open-items.md.
If the file contains any entries:
~~~~~~
AFTER:
~~~~~~text
STEP 0 — Read open-items.md
Read clients/{{domain}}/sop6-execution/{{month_year}}/open-items.md.
If the file contains any entries other than `DEFERRED to <month>` lines approved by the operator:
~~~~~~

## CHANGE uc-1.1.0-20
layer: core
op: replace
file: CHANGELOG.md
protected: no
new_keys: none
reason: Release notes.
BEFORE:
~~~~~~text
## 1.0.1 — December 2026
~~~~~~
AFTER:
~~~~~~text
## 1.1.0 — December 2026

- **New monthly report design,** and three new parts: the client's own results by month, what changed and why (with a
  step chart), and AI search as its own section. Every section of the old report is still there.
- **AI traffic:** clicks from Google's AI answers (Search Console) and visits from AI assistants such as ChatGPT (Google
  Analytics), collected every month, shown apart and never counted twice.
- The report has no scripts and loads nothing from the web, so it shows complete in email and phone previews.
- The KPI tracker fills Leads and has two new columns, AI Clicks and AI Visits.
- One new paid step: the rankings of up to three competitors, about $0.07 per client per month.
- Before a report is saved, Claude lists every exception from the instructions and waits for your yes or no.
- No approval gate changed.

## 1.0.1 — December 2026
~~~~~~

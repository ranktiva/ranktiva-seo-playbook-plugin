# connectors/windsor.md — Windsor.ai Adapter

> Ranktiva SEO Playbook — Base v1.1.0
> Adapter for `{{google_data_connector}}` = `windsor`. Read with `connectors.md`.
> Field IDs below were taken from Windsor's live field lists (`get_fields`) on 2026-10-04. Field IDs must always come from `get_fields`; if a field below is rejected, re-run `get_fields` for that connector and flag the change to the operator. Never guess a field name.

---

## PART A — For you (the operator): setting up Windsor

### A1. What Windsor does here

Windsor.ai connects to Google on your behalf and lets Claude read GA4, Search Console and Business Profile data for **all your clients through one connection**. You connect each client's Google properties once; after that, every monthly run pulls the data automatically.

### A2. Choosing a plan (sizing)

Windsor limits two things: **data sources** (platforms, e.g. GA4) and **accounts** (individual properties/locations across all data sources).

| What you connect for one client | Data source | Counts as (per Windsor's pricing page, checked November 2026) |
|---|---|---|
| The client's GA4 property | Google Analytics 4 | 1 account (assumed — confirm with Windsor) |
| The client's Search Console property | Google Search Console | 1 account (assumed — confirm with Windsor) |
| The client's Business Profile location (local clients only) | Google Business Profile (listed in Windsor as "Google My Business") | **1 account per 10 locations** |

- Windsor's pricing page counts Google Business Profile as 1 account per 10 locations. It does not say outright how GA4
  properties and Search Console properties are counted. **Before buying, ask Windsor (hello@windsor.ai) to confirm** that
  each GA4 property and each Search Console property counts as 1 account.
- If they do: a non-local client uses 2 accounts, and a local client uses 2 accounts plus one tenth of a Business Profile
  account (10 local clients share 1).
- The playbook needs exactly **3 data sources** (GA4, Search Console, Business Profile).
- Published plans as checked in November 2026 (windsor.ai/price-and-plans; confirm current figures before buying):

| Plan | Price | Data sources | Accounts | Rough capacity for this playbook (if GA4 and Search Console = 1 account each) |
|---|---|---|---|---|
| Basic | ~$19/mo annual, ~$23/mo monthly | 3 | 75 | ~35 local clients, or ~37 non-local clients |
| Standard | ~$99/mo annual | 7 | 75 | Same account cap; only needed if you add more platforms (e.g. Google Ads) |
| Plus | ~$249/mo annual | 10 | 200 | ~95 local clients |

> Windsor defines an account as "one account ID inside a data source". Connecting a 4th platform (e.g.
> Google Ads or Meta) needs a plan with more data sources. Windsor also offers a 30-day free trial with full features.
> **After the trial:** Windsor's Free plan includes 1 account (seen on 22 December 2026). With more accounts connected,
> Windsor pauses all reads until you choose a paid plan or disconnect accounts. If a reply says that reads are paused or
> that the numbers are not real, nothing in it is data: stop, tell the operator, and write PENDING.

### A3. Before you connect: get access from the client

Ask the client (or their web person) to add **your Google account** to each property. You never need their password.

| Property | Where the client grants access | Role to give you |
|---|---|---|
| GA4 | GA4 → Admin → Property → **Property access management** → + → Add users | **Viewer** (enough to read data) |
| Search Console | Search Console → select the property → **Settings → Users and permissions** → Add user | **Full** or **Restricted** |
| Business Profile | Google Business Profile (search the business name on Google while signed in, or business.google.com) → **More** menu → **Business Profile settings** → **People and access** → **Add** | **Manager** |

Use the same Google account for every client if you can; that keeps everything under one Windsor connection.

### A4. Connect each source in Windsor

Do this once per data source; new client properties appear automatically once your Google account has access (re-check the account selection after adding a client).

1. Create a Windsor.ai account through ranktiva.com/go/windsor (30-day free trial).
2. In Windsor, open the connectors / data sources area and choose **Google Analytics 4** → sign in with the Google account that has client access → allow access → select the client properties to include.
3. Repeat for **Google Search Console** and **Google Business Profile** (Windsor may still list it as "Google My Business").
4. In Claude, connect the **Windsor.ai** connector (**Plugins** in the sidebar, called **Customize** in older versions; search for Windsor.ai, open it and connect it; *screen names checked November 2026*) and sign in with your Windsor account.
5. Test in Claude: *"Using Windsor.ai, list my connected accounts for googleanalytics4, searchconsole and google_my_business."* Each client property should appear.

> Screens change over time. If a button name differs, look for the equivalent "add data source / connect" option. The test in step 5 is what matters.

### A5. Finding each client's IDs

The easiest way: during onboarding, Claude runs the step-5 test and shows you the list. Pick this client's entry for each source and copy it exactly into `client-onboarding.md` SECTION 4.

| Variable | What it looks like in Windsor's list | Manual check in Google |
|---|---|---|
| `{{ga4_property_id}}` | A number, e.g. `123456789` | GA4 → Admin → Property details → **Property ID** |
| `{{gsc_site_url}}` | `sc-domain:example.com` or `https://example.com/` | The property name in Search Console's property selector. Copy it exactly, including `https://` and the trailing `/` for URL-prefix properties |
| `{{gbp_location_id}}` | `locations/` followed by a long number | Use Windsor's list. This is the format the playbook needs |

If a client does not appear: their access grant hasn't arrived, or the property wasn't selected in step 2/3. Fix the access, then re-select accounts in Windsor.

### A6. Credentials

Your Windsor and Google logins stay in Windsor and Claude's connector settings. Never paste a password, token or API key into any playbook file or client folder.

---

## PART B — For Claude: how to pull data

### B1. Call pattern (every recipe)

```
get_data(
  connector = "<slug>",
  accounts  = ["<this client's identifier>"],     ← MANDATORY, exactly one
  fields    = [<field IDs from the recipe>],
  date_from = "YYYY-MM-DD", date_to = "YYYY-MM-DD",   (or date_preset, e.g. "last_90d")
  filters   = [<optional>]
)
```

| Source | Connector slug | `accounts` value |
|---|---|---|
| GA4 | `googleanalytics4` | `{{ga4_property_id}}` |
| GSC | `searchconsole` | `{{gsc_site_url}}` |
| GBP | `google_my_business` | `{{gbp_location_id}}` |

**Rules:**
- **W-1 — Never omit `accounts`.** Windsor's default is *all connected accounts*: an omitted or empty `accounts` returns every client's data, summed or mixed. That is a wrong-client pull. Always pass exactly one ID.
- **W-2 — Check the returned account.** Where rows carry `account_id` / `account_name`, confirm they match the requested ID. Mismatch → HARD STOP.
- **W-3 — Explicit dates.** Use `date_from`/`date_to` for any comparison (month vs month, week vs week). Each comparison period is its own call. Without a date, Windsor returns only the last 3 days.
- **W-4 — Totals without a date field.** For a period total, request the metric fields without `date`/`year_month`. For a trend, add `year_month` (monthly) or `date` (daily).
- **W-5 — Slow pulls.** If `get_data` returns `status: pending`, repeat the identical call until rows return. Do not change parameters mid-pull.
- **W-6 — Freshness.** Search Console's most recent ~2–3 days are incomplete. Leave the `include_fresh_data` option off for monthly reports. Do not set `force_refresh` unless the operator asks.
- **W-7 — Empty is NO DATA.** An empty result is NO DATA, never 0.

Common filter: organic traffic in GA4 = `[["session_default_channel_group", "eq", "Organic Search"]]`.

### B2. GA4 recipes (`googleanalytics4`)

| Recipe / item | Fields | Filter / range |
|---|---|---|
| **READY-GA4** | `sessions` | step's range (SOP-2: `last_90d`; SOP-7 R2: report month, organic filter) |
| **W1.1** Traffic summary | `sessions`, `totalusers`, `newusers` | last 90 days |
| **W1.1** Returning users | `new_vs_returning`, `totalusers` → use the `returning` row | last 90 days |
| **W1.2** Channels | `session_default_channel_group`, `sessions` | last 90 days |
| **W1.3** Organic trend | `year_month`, `sessions` | organic filter; 12 full months |
| **W1.4** Devices | `devicecategory`, `sessions` | last 90 days |
| **W1.5** Countries | `country`, `sessions` | last 90 days |
| **W2** Landing pages | `landing_page`, `sessions`, `engagement_rate`, `average_session_duration`, `bounce_rate`, `average_engagement_time` | organic filter; last 90 days |
| **W3.1** Top pages | `page_path`, `screen_page_views`, `totalusers`, `average_engagement_time` | last 90 days, all traffic |
| **W3.2** Site engagement | `average_session_duration`, `screen_page_views_per_session`, `engagement_rate`, `bounce_rate` | last 90 days |
| **W3.3** Events | `event_name`, `event_count`, `totalusers` | last 90 days |
| **W3.4** Device engagement | `devicecategory`, `sessions`, `engagement_rate`, `average_session_duration` | last 90 days |
| **W4 pre-check** Key events | `event_name`, `is_conversion_event`, `conversions` | `[["is_conversion_event","eq","true"]]`; last 90 days |
| **W4.1** Per event | `event_name`, `conversions` | same filter |
| **W4.2** By channel | `session_default_channel_group`, `conversions` | last 90 days |
| **W4.3** Converting pages | `landing_page`, `sessions`, `conversions`, `session_conversion_rate` | last 90 days |
| **W4.4** By device | `devicecategory`, `sessions`, `conversions`, `session_conversion_rate` | last 90 days |
| **W4.5** Trend | `year_month`, `conversions` | 12 full months |
| **R2.1–R2.4** | `sessions`, `totalusers`, `engagement_rate`, `average_session_duration` | organic filter; one call each for report month, prior month, same month last year |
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
| **G-2** | Generally thinner data than direct Google access (fewer GA4 and GSC dimensions/combinations; some cross-dimension pulls not available) | All GA4/GSC steps | Pull what the recipe lists; any field rejected → PENDING for that item, flag to operator |
| **G-3** | GBP **discovery vs direct** search split not available | SOP-2 W9.2 | PENDING |
| **G-4** | GBP **search terms by actions** not available (keywords carry searcher counts only) | SOP-2 W10.2 | PENDING |
| **G-5** | GBP **messages** retired by Google | SOP-2 W9.4 | Row removed |
| **G-6** | GBP keyword counts below Google's threshold are hidden | SOP-2 W10, SOP-7 R4 | Show `< threshold`, never 0 |
| **G-7** | Maximum GSC rows per pull unverified (possible 1,000-row cap) | SOP-2 W6/W7 | The cap is not confirmed. If exactly 1,000 rows return, treat the list as cut off and say so in the operator notes. |
| **G-8** | Windsor's GSC `branded_vs_nonbranded` only matches the domain name | SOP-2 W6.5 | Not used; brand-term classification (B5) instead |
| **G-9** | GA4 has no "unique page views" or "time on page" metric | SOP-2 W3.1 | Replaced by Users and Avg. engagement time |

**Upgrade path:** G-1 to G-4 are what a fuller Google connection (planned: Ranktiva Connect) would close.

---

*connectors/windsor.md — Ranktiva SEO Playbook — Base v1.1.0*

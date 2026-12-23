# connectors.md — Google Data Sources

> Ranktiva SEO Playbook — Base v1.1.0
> Read by: master-runner, onboarding-task, SOP-2, SOP-7, pulse-check-task.
> The SOPs never name a data tool. They name a **source** (GA4, GSC, GBP) and a **recipe ID** (e.g. `W1`). This file says which connection provides each source; the adapter file says exactly how to pull each recipe.

---

## 1. Active connection

| Source | What it is | Connection | Adapter file |
|---|---|---|---|
| **GA4** | Google Analytics 4: traffic, engagement, key events | `{{google_data_connector}}` | `connectors/{{google_data_connector}}.md` |
| **GSC** | Google Search Console: clicks, impressions, CTR, position, sitemaps | `{{google_data_connector}}` | `connectors/{{google_data_connector}}.md` |
| **GBP** | Google Business Profile: profile impressions, actions, search keywords, reviews | `{{google_data_connector}}` | `connectors/{{google_data_connector}}.md` |

`{{google_data_connector}}` is set in `business-profile.md`. **Version 1.0 ships one adapter: `windsor`** (`connectors/windsor.md`). If the value names an adapter file that does not exist → **HARD STOP** and tell the operator.

---

## 2. Client identifiers (from `client-onboarding.md` SECTION 4)

| Source | Variable | Format |
|---|---|---|
| GA4 | `{{ga4_property_id}}` | Numeric GA4 property ID, e.g. `123456789` |
| GSC | `{{gsc_site_url}}` | Exact Search Console property string: `sc-domain:example.com` (domain property) or `https://example.com/` (URL-prefix property, trailing slash included) |
| GBP | `{{gbp_location_id}}` | Business Profile location, e.g. `locations/1234567890123456789`. Local clients only; `N/A` when `{{local_seo}}` = no |

**One connection serves every client.** Every data call MUST pass this client's identifier for that source. A call without it can silently return another client's data, or all clients' data summed together. A call whose returned rows carry a different account/property than the one requested is a **HARD STOP**.

---

## 3. Recipe index — what each step needs

Each recipe below is defined field-by-field in the adapter file.

| Recipe | Step | Source | Pulls |
|---|---|---|---|
| `READY-GA4` | SOP-2 W1, SOP-7 R2 | GA4 | Readiness: sessions for the range |
| `W1` | SOP-2 | GA4 | Traffic summary, channels, 12-month organic trend, devices, countries |
| `W2` | SOP-2 | GA4 | Organic landing-page performance |
| `W3` | SOP-2 | GA4 | Pages, site engagement, events, device engagement |
| `W4` | SOP-2 | GA4 | Key events (conversions) |
| `READY-GSC` | SOP-2 W5, SOP-7 R3 | GSC | Readiness: clicks + impressions for the range |
| `W5` | SOP-2 | GSC | Performance summary, 12-month trend, devices, countries |
| `W6` | SOP-2 | GSC | Queries, quick wins, low-CTR, brand split input |
| `W7` | SOP-2 | GSC | Pages, near-zero-click pages, position drops |
| `W8-SITEMAPS` | SOP-2 W8, SOP-7 R3 | GSC | Sitemap health (submitted / errors / warnings) |
| `READY-GBP` | SOP-2 W9 | GBP | Readiness: profile impressions for the range |
| `W9` | SOP-2 | GBP | Impressions by surface, actions, trends |
| `W10` | SOP-2 | GBP | Search keywords |
| `W11` | SOP-2 | GBP | Reviews and ratings |
| `W12-GENAI` | SOP-2 W12 | GSC | Clicks and impressions in Google's AI answers |
| `R2` | SOP-7 | GA4 | Monthly organic traffic + channels, the client's result, AI assistant visits |
| `R3` | SOP-7 | GSC | Monthly performance, queries, pages, Google's AI answers |
| `R4` | SOP-7 | GBP | Monthly actions, search keywords, reviews |
| `VG` | SOP-7 | GA4 / GSC / GBP | Independent headline re-pulls |
| `PULSE-C2` | pulse-check | GA4 | Organic sessions, last 7 days vs prior 7 days |

---

## 4. When a connection cannot supply something

Some steps ask for data a connection does not expose. The adapter file lists these under **Known gaps**. For every listed gap:

1. **Do not fail the run.** Write the cell or section as `PENDING — not available on this connection` in the internal SOP output file, and list it in that step's operator notes.
2. **Never substitute** an estimate, a deprecated field, or a value from another source presented as the same metric (DATA PROVENANCE RULE / DATA INTEGRITY RULES still apply).
3. **Client-facing documents** (SOP-4 strategy, SOP-5 client sheets, SOP-7 report) show an unavailable item only as the neutral line **{{label.not_available}}** (English: "Not available this month."), or omit it. They NEVER name the connection, a vendor, an API, or the reason (white-label gates in SOP-4 and SOP-7).

---

## 5. Changing or adding a connection

Adding an adapter (e.g. a future direct-Google or Ranktiva Connect adapter) means: create `connectors/<name>.md` with the same recipe IDs, then set `{{google_data_connector}}` in `business-profile.md`. The SOPs do not change. Edits go through `playbook-change-task.md` and target **core**.

---

*connectors.md — Ranktiva SEO Playbook — Base v1.1.0*

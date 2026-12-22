# client-onboarding.md
## Ranktiva SEO Playbook — Client Master Variable File

> Template: `TEMPLATE-client-onboarding.md`. Onboarding fills in a copy as `clients/<domain>/client-onboarding.md`; the template itself is never filled in.

> **This is the single source of truth for all SOP automation.**
> Claude reads this file once and injects the correct variable into every prompt across SOP-1 through SOP-7.
> Fill in every section before the first run. Do not leave any field blank — write `N/A` if not applicable.

---

> ⚠️ **IMPORTANT — ONE TYPE OF VARIABLE REQUIRES OPERATOR ATTENTION:**
>
> **Per-session variables** — flagged `[PER-SESSION — DO NOT PRE-FILL]` — are generated or determined during a specific SOP run. Leave these blank here. They are filled in at runtime.
>
> **Monthly variables (Section 7)** are auto-filled by Claude at the start of each scheduled run. You do not update these manually. Override only in edge cases — see Section 7 for details.

---

## ✅ ONE-TIME SETUP CHECKLIST

Complete this before the first run for any new client. Do not begin SOP-1 until all items are checked.

**Connections**
- [ ] DataForSEO MCP connected to Claude — test: *"Using DataForSEO Labs, what is the organic keyword count of google.com?"*
- [ ] Google-data connection (`connectors.md`) connected to Claude for GA4, Search Console and Business Profile — test: the account-list test in `connectors/{{google_data_connector}}.md` (Part A4, step 5). This client's properties must appear in the list. Setup steps: same file, Part A.
- [ ] `{{cms}}` recorded below. WordPress with automated execution only: Respira MCP connected and pointed at the live {{domain}} install (any other site: SOP-6 runs in manual mode)
- [ ] Google Drive Desktop sync active — client folder visible in local file system

**Client folder — confirm these files exist before SOP-1**
- [ ] Client onboarding form received (PDF or equivalent)
- [ ] `client-onboarding.md` created from onboarding form (this file)
- [ ] Agency file confirmed at `clients/agencies/agency-{{agency_id}}.md` — logo file present in `clients/agencies/` folder (unless the agency file's logo is `none`)
- [ ] Client folder created at `clients/{{domain}}/` with all subdirectory structure in place

**To be created during Month 1 (confirm after each SOP)**
- [ ] `BASELINE-SNAPSHOT.md` saved after SOP-1 — never overwrite
- [ ] `strategy.md` created after SOP-4
- [ ] `kpi-tracker.md` created after SOP-4 P11
- [ ] `execution-tracker.md` created after SOP-7 Month 1
- [ ] `learnings-log.md` created after SOP-7 Month 1
- [ ] `site-intelligence.md` created after SOP-4 Month 1

---

## SECTION 1 — Client Identity

### CANONICAL NAP — COPY VERBATIM, NEVER RE-TYPE

> Populated and reconciled against the live site by `onboarding-task.md` (STEP 2). These
> values are authoritative — SOP-3/4/5/7 copy them character-for-character. Never infer,
> reformat, or "correct" them. Leave blank in the template; onboarding fills and verifies
> them, hard-stopping on any mismatch with the live site.

| Field | Value |
|---|---|
| Business name | |
| Contact name | |
| Address | |
| City | |
| Phone (local display) | |
| Phone (international) | |
| Email | |
| Hours | |
| Last reconciled | |

> These fields below come directly from the onboarding form. Keep them as-is. They are reference data for context prompts across all SOPs.

| Variable | Description | Example | Your Value |
|---|---|---|---|
| `{{client_name}}` | Client's full legal or trading business name | Brightside Dental | |
| `{{domain}}` | Root domain — no `https://`, no trailing slash | brightsidedental.example | |
| `{{contact_name}}` | Primary contact person at the client | Maya Collins | |
| `{{contact_email}}` | Client email address | hello@brightsidedental.example | |
| `{{contact_phone}}` | Client phone number | +1-512-555-0142 | |
| `{{address}}` | Full business address | 1200 Example Ave, Austin, TX 78701 | |
| `{{city}}` | City of primary business location | Austin | |
| `{{in_business_since}}` | Year or date the business was established | 2016 | |
| `{{business_hours}}` | Operating hours (freeform) | Mon–Fri 8:00–17:00 | |
| `{{client_gender}}` | grammatical gender of the person the content speaks as (owner/practitioner) — male / female — used in languages with grammatical gender (pack setting `grammatical_gender: yes`, e.g. Spanish) to ensure correct forms | female | |
| `{{practitioner_name}}` | Full name of the practitioner/author as shown on the site's About page | [name as on About page] | |
| `{{practitioner_title}}` | Professional title / role | [e.g. professional title as shown on the site] | |
| `{{practitioner_experience}}` | Years / scope of practice | [e.g. 12 years in private practice] | |
| `{{practitioner_credentials}}` | Degrees, licences, certifications + certifying body | [e.g. M.A. Clinical Psychology; licence no. as published] | |
| `{{practitioner_profiles}}` | Public professional profile URLs (directory listings, association pages, LinkedIn) — comma-separated | [URLs] | |

---

## SECTION 2 — Business Context

> Descriptive fields used to personalise strategy and content prompts. SOP-3, SOP-4, and SOP-5 reference these heavily.

| Variable | Description | Example | Your Value |
|---|---|---|---|
| `{{business_type}}` | Type of business — one of: local service / eCommerce / SaaS / blog | local service | |
| `{{industry}}` | Industry or niche in plain English | Family & cosmetic dentistry | |
| `{{target_country}}` | Country name in English — used in DataForSEO location lookups and strategy prompts | United States | |
| `{{location_code}}` | DataForSEO numeric location code for the target country — US: 2840 / UK: 2826 / CA: 2124 / AU: 2036 / MX: 2484 (see the language pack's `market_table`; confirm with DataForSEO serp_locations) | 2840 | |
| `{{language_code}}` | DataForSEO Labs language code — filled from the content pack's `labs_language_code` (en / es) | en | |
| `{{language_pack}}` | Content language pack — `en`, or the business's `{{secondary_language}}`. All SOP-5 content is written in it | en | |
| `{{language}}` | Content language name — filled from the pack's `language_name` | English | |
| `{{report_language}}` | Language-pack code for client reports (SOP-7; the SOP-4 report also opens in it) — `en` or `{{secondary_language}}`; may differ from the content language | en | |
| `{{local_seo}}` | Does this client have a local physical presence requiring GBP and local SEO? `yes` or `no` | yes | |
| `{{site_type}}` | Site-type overlay — `none`, `local-service`, or the name of any folder in `overlays/` (never `_template`). Default: a `local service` business → `local-service`, otherwise `none` | local-service | |
| `{{service_delivery}}` | How services are delivered — in-person / online / both | in-person | |
| `{{service_area}}` | Geographic service coverage — local / national / international | local | |
| `{{main_services}}` | Comma-separated list of primary services or products | General dentistry, teeth whitening, dental implants, clear aligners | |
| `{{usp}}` | Unique selling proposition — what makes this client different | Same-week appointments, evening hours, sedation options | |
| `{{target_audience}}` | Primary audience description | Families and working adults in the Austin metro area | |
| `{{known_competitors}}` | Competitor domains or business names (from onboarding form) | competitor1.example, competitor2.example | |
| `{{future_plans}}` | Client's stated plans for growth or expansion | Second location in Round Rock | |
| `{{google_maps_url}}` | Google Maps listing URL (if provided) | https://maps.google.com/?cid=... | |

---

## SECTION 3 — SEO Package and Engagement

> Controls package-aware prompts in SOP-4 (P3, P6, P10) and SOP-5 (word count targets).

| Variable | Description | Example | Your Value |
|---|---|---|---|
| `{{package}}` | The client's package — must exactly match a package name (column header) in `packages.md`; its limits load automatically as `{{pkg.*}}` | Starter | |
| `{{project_start_month}}` | Month the first monthly run starts (the first `CYCLE STARTED` line in `cycle-log.md`) — written out in full | January 2026 | |
| `{{seo_plugin}}` | WordPress SEO plugin in use — RankMath / Yoast / SEOPress (confirmed in SOP-6 E0) | RankMath | |
| `{{cms}}` | Website platform — `wordpress` or `other`. Decides the SOP-6 mode: WordPress with Respira connected = automated; anything else = manual change list | wordpress | |
| `{{cms_name}}` | Optional — the platform's name when it is not WordPress (e.g. Shopify, Wix, Squarespace). Used only to word the SOP-6 change list | — | |

---

## SECTION 4 — Analytics Connections (GA4 / GSC / GBP)

> Required for SOP-2. These IDs are fixed — they do not change month to month. Confirm them once at onboarding and leave them.

| Variable | Description | Example | Your Value |
|---|---|---|---|
| `{{ga4_property_id}}` | Numeric GA4 property ID — copy it from the Google-data connection's account list (`connectors/{{google_data_connector}}.md` Part A5), or GA4 → Admin → Property details → Property ID | 123456789 | |
| `{{gsc_site_url}}` | Exact Search Console property string, copied from the connection's account list — either format: `sc-domain:example.com` (domain property) OR `https://example.com/` (URL-prefix property, trailing slash included) | https://brightsidedental.example/ | |
| `{{gbp_location_id}}` | Business Profile location ID, copied from the connection's account list — format `locations/<number>`. Local clients only; leave `N/A` if `{{local_seo}}` is `no` | locations/0000000000000000000 | |
| `{{brand_terms}}` | Comma-separated brand terms for branded vs non-branded classification (SOP-2 W6/W10): business name, short names, domain name without its extension, owner/practitioner name, common misspellings. If left blank, `{{client_name}}` + the domain name without extension are used | Brightside Dental, Brightside, brightsidedental | |
| `{{paid_ads}}` | Does this client run paid advertising campaigns (Google Ads, Meta, etc.)? `yes` or `no` | no | |

---

## SECTION 5 — Data Maturity State

> Controls conditional logic in SOP-2 prompts (the {{site_state}} A/B/C branch) and affects how data gaps are handled. Applies whichever Google-data connection is used.

| Variable | Description | Example | Your Value |
|---|---|---|---|
| `{{site_state}}` | Client data maturity state — `A` (mature with goals), `B` (new setup, under 4 weeks data), or `C` (no conversion goals configured) | B | |

**State reference:**
- **State A** — GA4 has 6+ months of data, goals configured, GSC verified, GBP active → run all prompts normally
- **State B** — GA4/GSC/GBP just connected, thin data → run all prompts, note thin data in output, re-run at 90-day mark
- **State C** — GA4 has traffic but no conversion events → skip W4 (goals prompt), flag goal setup required

---

## SECTION 6 — Agency Reference

> Instead of storing agency branding directly in this file, enter only the agency ID below.
> At the start of every session, Claude reads `clients/agencies/agency-{{agency_id}}.md` and makes all fields from that file available as variables — including `{{agency_name}}`, `{{agency_display_name}}`, `{{agency_logo}}`, `{{agency_primary_colour}}`, `{{agency_secondary_colour}}`, `{{agency_font}}`, `{{agency_tagline}}`, `{{agency_contact_name}}`, `{{agency_contact_email}}`, `{{agency_report_format}}`, and `{{agency_report_language}}`.
>
> **How to find the correct ID:** The agency file is named `agency-[id].md`. The ID is everything after `agency-` and before `.md`.
> For example: if the file is `agency-demo-agency.md`, the agency ID is `demo-agency`.
>
> If no agency file exists yet for this partner, create one from `clients/agencies/agency-template.md` before proceeding.

| Variable | Description | Example | Your Value |
|---|---|---|---|
| `{{agency_id}}` | ID slug matching the agency's filename in the `clients/agencies/` folder — lowercase, hyphens, no spaces | `demo-agency` | |
| `{{provider_name}}` | YOUR own business name as the SEO provider — read automatically from `business-profile.md`. Do not fill it here. | *(from business-profile.md)* | — |

---

## SECTION 7 — Monthly Variables

> 🤖 **Claude fills these automatically at the start of every scheduled monthly run.**
> `{{report_month}}`, `{{report_start_date}}`, `{{report_end_date}}`, and `{{snapshot_date}}` are derived from the current date. `{{month_number}}` is calculated from `{{project_start_month}}` in Section 3.
> **Do not pre-fill these fields.** Leave them blank — Claude populates them at runtime.
>
> **Override only in edge cases:** if an engagement was paused, a month was skipped, or dates need to be corrected, fill in the correct values manually before starting the run. Claude will use your values instead of auto-calculating.

| Variable | Auto-calculated from | Description | Override value (edge cases only) |
|---|---|---|---|
| `{{report_month}}` | Current date | Month name and full year for the report header — e.g. `May 2026` | |
| `{{report_start_date}}` | Current date | First day of the report month — YYYY-MM-DD | |
| `{{report_end_date}}` | Current date | Last day of the report month — YYYY-MM-DD | |
| `{{snapshot_date}}` | Current date | Today's date at run start — YYYY-MM-DD. Used as the timestamp across all SOP outputs this session. | |
| `{{month_number}}` | `{{project_start_month}}` in Section 3 | Which month of the engagement — integer. Month 1 = first delivery month. | |

---

## SECTION 8 — Per-Session Variables

> ⛔ **DO NOT PRE-FILL THESE.**
> These variables are determined or generated during a specific SOP run, not at onboarding. They are documented here so Claude knows they exist and where they come from. Fill them in at runtime only.

| Variable | Generated by | Description | Runtime Value |
|---|---|---|---|
| `{{audit_pages}}` | SOP-3 S0 | List of page URLs selected for the on-page audit. S0 auto-selects these from SOP-1 and SOP-2 outputs. One URL per line. | *(filled during SOP-3 S0)* |
| `{{target_keyword}}` | SOP-3 S3 / SOP-5 / SOP-6 | Primary keyword for the specific page being audited or the content piece being created/pushed. Filled once per S3 run, per SOP-5 content piece, and per SOP-6 execution step. | *(filled per page/piece)* |
| `{{secondary_keywords}}` | SOP-5 | Secondary keywords for a specific content piece — comma-separated. Sourced from content-plan file for that piece. | *(filled per SOP-5 piece)* |
| `{{page_url}}` | SOP-5 / SOP-6 | Full URL slug for the specific page being written or pushed. | *(filled per page)* |
| `{{page_title}}` | SOP-6 E1/E2 | Page or post title as it will appear in WordPress. | *(filled per SOP-6 step)* |
| `{{page_slug}}` | SOP-6 E1/E2 | URL slug — lowercase, hyphens, no special characters. | *(filled per SOP-6 step)* |
| `{{page_type}}` | SOP-6 E1 | `service page` or `local landing page` | *(filled per SOP-6 E1)* |
| `{{page_template}}` | SOP-6 E1 | WordPress template name — or `default` | *(filled per SOP-6 E1)* |
| `{{post_title}}` | SOP-6 E2 | Blog post title as it will appear in WordPress. | *(filled per SOP-6 E2)* |
| `{{post_slug}}` | SOP-6 E2 | Blog post URL slug. | *(filled per SOP-6 E2)* |
| `{{category}}` | SOP-6 E2 | WordPress category name — must match a cluster created in E0 Part C. | *(filled per SOP-6 E2)* |
| `{{tags}}` | SOP-6 E2 | Comma-separated tags — 3–5 relevant tags for the post. | *(filled per SOP-6 E2)* |
| `{{related_pages}}` | SOP-6 E1 | Comma-separated slugs of 3–4 existing pages topically related to the new page (for internal linking). | *(filled per SOP-6 E1)* |
| `{{related_posts_and_pages}}` | SOP-6 E2 | Slugs of 3–4 existing published posts/pages related to the new blog post (for internal linking). | *(filled per SOP-6 E2)* |
| `{{search_intent}}` | SOP-5 | Primary search intent for the content piece — `transactional` / `local` / `informational` | *(filled per SOP-5 piece)* |
| `{{word_count}}` | SOP-5 | Target word count for the specific content piece, from the content plan. | *(filled per SOP-5 piece)* |
| `{{content_brief}}` | SOP-5 | Full brief for the specific content piece, pasted from the content-plan file. | *(filled per SOP-5 piece)* |
| `{{month_year}}` | SOP-6 | Current month-year formatted for folder naming and post labels — e.g. `june-2026` | *(filled at start of SOP-6 session)* |

---

## SECTION 9 — SOP-7 Priority Pages

> Pages selected for individual tracking in the monthly performance report.
> Leave blank at onboarding — populate once the agency contact provides the client's page list.
> SOP-7 tracks per page: impressions, clicks, average position, and top ranking keywords.
> The system may add up to 5 additional pages it identifies as having significant SEO value.
> Maximum 15 pages total.

| Variable | Description | Your Value |
|---|---|---|
| `{{priority_pages}}` | Structured list of pages to track in every SOP-7 report. Populate using the format below once the agency provides the list. | *(leave blank at onboarding — add after agency confirms page list)* |

**Format to use when populating `{{priority_pages}}`:**

```
OPERATOR-DEFINED PAGES ([n] — from client via [agency_name]):
| # | Page Name | URL |
|---|---|---|
| 1 | [page name in client language] | [full URL] |
| 2 | [page name] | [full URL] |
...

SYSTEM INSTRUCTION FOR SOP-7:
Track all operator-defined pages above in every monthly report: impressions, clicks, average position, and top ranking keywords per page.
Additionally, review the site's current GSC and DataForSEO data and identify up to 5 more pages that show meaningful SEO activity (traffic, rankings, or growth potential). Add them only if they add genuine value. Maximum 15 pages total. Do not add pages just to fill the quota.
```

---

## QUICK REFERENCE — Variable-to-SOP Map

Use this to check which variables are needed before running each SOP.

| SOP | Key Variables Required |
|---|---|
| **SOP-1** | `{{domain}}` `{{location_code}}` `{{language_code}}` `{{target_country}}` `{{snapshot_date}}` `{{local_seo}}` `{{business_type}}` |
| **SOP-2** | `{{domain}}` `{{ga4_property_id}}` `{{gsc_site_url}}` `{{gbp_location_id}}` `{{brand_terms}}` `{{site_state}}` `{{snapshot_date}}` `{{local_seo}}` `{{paid_ads}}` |
| **SOP-3** | `{{domain}}` `{{snapshot_date}}` `{{audit_pages}}` *(per-session)* `{{target_keyword}}` *(per-session)* |
| **SOP-4** | `{{domain}}` `{{client_name}}` `{{business_type}}` `{{target_country}}` `{{snapshot_date}}` `{{package}}` `{{language}}` `{{local_seo}}` |
| **SOP-5** | `{{domain}}` `{{client_name}}` `{{package}}` `{{language}}` `{{client_gender}}` `{{practitioner_name}}` `{{practitioner_title}}` `{{practitioner_experience}}` `{{practitioner_credentials}}` `{{practitioner_profiles}}` `{{target_keyword}}` *(per-session)* `{{secondary_keywords}}` *(per-session)* `{{word_count}}` *(per-session)* `{{content_brief}}` *(per-session)* |
| **SOP-6** | `{{domain}}` `{{cms}}` `{{seo_plugin}}` `{{target_keyword}}` *(per-session)* `{{page_slug}}` *(per-session)* `{{snapshot_date}}` `{{month_year}}` *(per-session)* |
| **SOP-7** | `{{domain}}` `{{client_name}}` `{{agency_id}}` → *(agency fields loaded from `clients/agencies/agency-{{agency_id}}.md` at runtime)* `{{report_month}}` `{{report_start_date}}` `{{report_end_date}}` `{{site_state}}` `{{local_seo}}` `{{package}}` `{{month_number}}` `{{priority_pages}}` |

---

## REFERENCE CLIENT — Brightside Dental (brightsidedental.example) — FICTIONAL DEMO CLIENT

> This section shows a completed example using the demo client. Use it as a formatting reference when filling in a new client.

```
client_name: Brightside Dental
domain: brightsidedental.example
contact_name: Maya Collins
client_gender: female
target_country: United States
location_code: 2840
language_code: en
language_pack: en
language: English
report_language: en
business_type: local service
site_type: local-service
industry: Family & cosmetic dentistry
local_seo: yes
service_delivery: in-person
service_area: local
package: Starter
project_start_month: January 2026
site_state: B
ga4_property_id: 000000000
gsc_site_url: sc-domain:brightsidedental.example
gbp_location_id: locations/0000000000000000000
brand_terms: Brightside Dental, Brightside, brightsidedental
paid_ads: no
agency_id: demo-agency
```

---

*TEMPLATE-client-onboarding.md — Ranktiva SEO Playbook — Base v1.0*

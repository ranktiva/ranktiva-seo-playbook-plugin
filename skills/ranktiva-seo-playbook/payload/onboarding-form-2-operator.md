# Operator Intake Form — Form 2
### Ranktiva SEO Playbook — Internal Use Only

> **Complete this form before running the onboarding task.**
> Every field here maps directly to a variable in `client-onboarding.md`.
> Form 1 (client) covers Sections 1–2 and Brand Voice. This form covers everything else.
> **Before you send Form 1:** send it at the start of the engagement, before any SEO work, as it is (it holds nothing meant for you). If the client works in your secondary language, translate Form 1 into that language first; the client can answer in that language. It takes about 15–20 minutes. When it comes back, save it as `clients/<domain>/client-inputs/form-1.md` (START-HERE Stage 9; Claude can do this for you), then fill in this form.
> Save this form as `clients/<domain>/client-inputs/form-2.md`, next to the client's `form-1.md`, then type `Run onboarding-task.md for <domain>`.

---

## SECTION A — Client Identity
*(Cross-check these against Form 1 — client fills these in but you may need to confirm spelling/formatting.)*

| Field | Value |
|---|---|
| Client full business name | |
| Root domain — no `https://`, no trailing slash | |
| Primary contact name | |
| Contact email | |
| Contact phone (the client's direct line; the public number customers call is Form 1 Q6a. If the website shows a placeholder number, ask the client for the real one before onboarding) | |
| Full business address | |
| City | |
| Year in business since | |
| Business hours | |
| Grammatical gender of the person the content speaks as (client_gender) — male / female | |
| Practitioner name (as on About page) | |
| Practitioner title / role | |
| Experience (years / scope) | |
| Credentials + certifying body (only what is published or confirmed by the client) | |
| Professional profile URLs (comma-separated) | |

> Practitioner fields: fill from the client's About page or the client's confirmation. Leave blank if unknown — never guess. Blank fields do not block onboarding; SOP-5 S5D will hold as PENDING until filled.

---

## SECTION B — Business Context
*(Most of this comes from Form 1 — confirm and standardise the values before entering.)*

| Variable | Options / Format | Your Value |
|---|---|---|
| `{{business_type}}` | `local service` / `eCommerce` / `SaaS` / `blog` | |
| `{{industry}}` | Plain English description | |
| `{{target_country}}` | Country name in English | |
| `{{location_code}}` | DataForSEO numeric location code — USA: `2840` / UK: `2826` / Canada: `2124` / AU: `2036` / Mexico: `2484` (language pack `market_table`) | |
| `{{language_code}}` | Filled automatically from the language pack (`labs_language_code`) — `en` / `es` | |
| `{{language_pack}}` | Content language pack — `en`, or your secondary language code (e.g. `es`). All SOP-5 content is written in it | |
| `{{language}}` | Filled automatically from the pack (`language_name`) | |
| `{{report_language}}` | Report language-pack code — `en` or your secondary language code; may differ from the content language | |
| `{{local_seo}}` | `yes` or `no` — does this client have a physical local presence requiring GBP and local SEO? | |
| `{{site_type}}` | `none`, `local-service`, or the name of any folder in `overlays/` (never `_template`) — default `local-service` for a local service business | |
| `{{service_delivery}}` | `in-person` / `online` / `both` | |
| `{{service_area}}` | `local` / `national` / `international` / combination e.g. `local + national (Zoom)` | |
| `{{main_services}}` | Comma-separated list from Form 1 | |
| `{{usp}}` | What makes this client different — from Form 1 answers | |
| `{{target_audience}}` | Primary audience description — from Form 1 | |
| `{{known_competitors}}` | Competitor domains or names from Form 1 — comma-separated | |
| `{{future_plans}}` | Client's stated growth or expansion plans — from Form 1 | |
| `{{google_maps_url}}` | Full Google Maps listing URL — or `N/A` | |

---

## SECTION C — SEO Package and Engagement

| Variable | Options | Your Value |
|---|---|---|
| `{{package}}` | Package name exactly as listed in `packages.md` (e.g. `Starter`) | |
| `{{project_start_month}}` | The month the first monthly run starts (normally the month you onboard), written in full — e.g. `January 2026` | |
| `{{seo_plugin}}` | `RankMath` / `Yoast` / `SEOPress` / `unknown` — **do not ask the client**; check WP-admin → Plugins once you have login access. Enter `unknown` if access isn't granted yet — confirm before SOP-6. | |

---

## SECTION D — Analytics Connections

> These IDs are fixed — they do not change month to month. Confirm once at onboarding.
> **Do not ask the client for these IDs** — the vast majority won't know where to find them. Ask the client to grant your Google account access (GA4 Viewer, Search Console user, Business Profile Manager — see `connectors/{{google_data_connector}}.md` Part A3), then copy each ID from the Google-data connection's account list (Part A5). One connection covers all clients.
> If an ID is not yet available, enter `[PENDING — add before SOP-2]` and resolve before the first SOP-2 run.

| Variable | Where to find it | Your Value |
|---|---|---|
| `{{ga4_property_id}}` | Numeric GA4 property ID — copy it from the Google-data connection's account list (`connectors/{{google_data_connector}}.md` Part A5), or GA4 → Admin → Property details → Property ID | |
| `{{gsc_site_url}}` | Exact Search Console property string, copied from the connection's account list — either format: `sc-domain:example.com` (domain property) OR `https://example.com/` (URL-prefix property, trailing slash included) | |
| `{{gbp_location_id}}` | **Copy from the connection's account list** — format `locations/<number>`. Local clients only. Enter `N/A` if `{{local_seo}}` is `no`. | |
| `{{brand_terms}}` | Comma-separated brand terms for branded vs non-branded classification (SOP-2 W6/W10): business name, short names, domain name without its extension, owner/practitioner name, common misspellings. If left blank, `{{client_name}}` + the domain name without extension are used | |
| `{{paid_ads}}` | Does this client run paid advertising (Google Ads, Meta, etc.)? `yes` or `no` | |

---

## SECTION E — Data Maturity State

> `{{site_state}}` controls conditional logic in all SOP-2 prompts.

| Variable | Your Value |
|---|---|
| `{{site_state}}` | `A`, `B`, or `C` — see reference below |

**State reference:**

| State | Meaning |
|---|---|
| **A** | GA4 has 6+ months of data, goals configured, GSC verified, GBP active → run all SOP-2 prompts normally |
| **B** | GA4/GSC/GBP just connected, thin data (under 4 weeks) → run all prompts, note thin data in output, re-run at 90-day mark |
| **C** | GA4 has traffic data but no conversion goals configured → skip W4 (goals prompt), flag goal setup required |

---

## SECTION F — Agency Reference

> Do not enter agency branding here — it lives in the agency file.
> Enter only the ID slug that matches the filename in the `clients/agencies/` folder.

| Variable | Format | Your Value |
|---|---|---|
| `{{agency_id}}` | Lowercase, hyphens, no spaces — e.g. `demo-agency` | |

> **Confirm:** Does `clients/agencies/agency-{{agency_id}}.md` already exist?
> - [ ] Yes — confirmed file exists, no unfilled `[CONFIRM]` fields
> - [ ] No — I will create it from `clients/agencies/agency-template.md` before running the onboarding task

---

## SECTION G — Website platform and Respira

| Field | Your Value |
|---|---|
| `{{cms}}` — website platform: `wordpress` / `other` | |
| `{{cms_name}}` — if `other`: the platform's name (e.g. Shopify, Wix, Squarespace), optional | |
| *WordPress only:* WordPress site URL (e.g. `https://example.com`) | |
| *WordPress only:* WordPress admin URL (e.g. `https://example.com/wp-admin`) | |
| *WordPress only:* Respira plugin installed on the live site? `yes` / `no` | |
| *WordPress only:* Respira MCP connected to the live install? `yes` / `not yet — SOP-6 will offer manual mode` | |
| Cache purge method (`Nginx Helper` / `host CDN` / `other` / `none` / `don't know`) | |

> Not on WordPress, or no Respira? That's fine: SOP-6 runs in **manual mode**. It gives you a change list with the
> exact approved text to apply on the website, and Claude then checks the live pages.

---

## SECTION H — Operator Notes

> Free text. Capture anything unusual about this client, their setup, their expectations, or any flags that SOP prompts should be aware of.

```
(enter notes here)
```

---

## PRE-FLIGHT CHECKLIST — Complete before running the onboarding task

- [ ] Form 1 (client) received and complete — all 26 questions answered
- [ ] All fields in Sections A–G above filled in or marked `N/A` / `[PENDING]`
- [ ] No `[PENDING]` fields in Sections C or E — these block SOP-1 and SOP-2
- [ ] Agency file confirmed at `clients/agencies/agency-{{agency_id}}.md`
- [ ] Website platform (`{{cms}}`) noted; WordPress only: URL confirmed and Respira connection status noted
- [ ] `{{location_code}}` double-checked — an incorrect code silently returns wrong DataForSEO data (USA: 2840, UK: 2826, Mexico: 2484)
- [ ] `{{language_pack}}` / `{{report_language}}` set to `en` or your secondary language, and the matching `language-packs/<code>/` folder exists

---

*onboarding-form-2-operator.md — Ranktiva SEO Playbook — Base v1.0*

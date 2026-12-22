# packages.md
### Ranktiva SEO Playbook — Package Definitions
### Version: Base v1.0

> **What this file is.** Your SEO packages: how many you offer, what they are called, and exactly what each one includes.
> The SOPs never use package names. They read the *capability values* below for the client's package.
> A client's `{{package}}` (in `clients/{{domain}}/client-onboarding.md`) must match one column header in the table below **exactly** (same spelling and case).
>
> **You can have one package or ten.** To add a package: add a column. To rename one: change the column header (and update any client files that use the old name). To change what a package includes: change its values.
> Easiest way: ask Claude — "Update my packages" — and it will walk you through it and apply the change safely (backup first).
>
> **Doing SEO only for your own site(s)?** Keep just the `In-house` column and ignore pricing.
>
> The three columns below are **examples**. Replace them with your own during setup (START-HERE).

---

## HOW CLAUDE USES THIS FILE (read by every SOP at STEP 0)

1. Read `{{package}}` from the client's `client-onboarding.md`.
2. Find the column in the table below whose header matches `{{package}}` exactly.
   - **No match → HARD STOP.** Report: "Package '{{package}}' is not defined in packages.md. Add it there, or correct the client's package name." Do not guess and do not fall back to another package.
3. Load every row of that column as a variable named `{{pkg.<key>}}` (for example `{{pkg.crawl_pages}}`).
4. A blank cell is not allowed for a row marked **required**. Blank optional rows read as `no` / `0`.
5. Package values set the *ceiling* for a month. They are never a quota — never pad work to reach a number.

---

## PACKAGE TABLE

| Key (`{{pkg.<key>}}`) | Required | What it controls | Used by | Starter | Growth | In-house |
|---|---|---|---|---|---|---|
| `price` | no | Display only — your price for this package. Never used in any client document unless you put it there. | — | $500/mo (example) | $1,000/mo (example) | — |
| `monthly_word_budget` | yes | New/rewritten content words per month (meta descriptions, GBP text, llms.txt, author schema and case studies do not count) | SOP-4 P3/P6/P10, SOP-5 S0C | 5000 | 10000 | 5000 |
| `pieces_per_month` | yes | Typical number of content pieces per month (a range is fine) | SOP-4 P3/P6/P10, SOP-5 S0C | 3–5 | 6–10 | 3–5 |
| `service_pages_per_month` | yes | Maximum new/rebuilt service pages per month | SOP-5 S1A | 1 | 2 | 1 |
| `blog_posts_per_month` | yes | Maximum blog posts per month | SOP-5 S2A | 2 | 3 | 2 |
| `meta_descriptions_per_month` | yes | Maximum meta descriptions rewritten per month | SOP-5 S0C / S5A | 8 | 8 | 8 |
| `local_landing_pages` | yes | `yes` / `no` — local (city / area) landing pages are in scope (also needs the client's `{{local_seo}}` = yes) | SOP-5 S3A | no | yes | no |
| `case_studies` | yes | `no` / `optional` / `recommended` — client outcome case studies (only ever with real source material and consent) | SOP-5 S6A | optional | recommended | optional |
| `new_referring_domains_per_month` | yes | Link-building target (new referring domains per month) | SOP-4 P8/P10 | 1–2 | 2+ | 1–2 |
| `link_prospecting` | yes | `yes` / `no` — run the extra backlink-prospecting data set (competitor backlinks, intersections, anchors) | SOP-1 STEP 4 | no | yes | no |
| `referring_domains_cap` | yes | Most referring domains SOP-1 and SOP-7 list each month (bought 100 at a time — cost control). The true total is always recorded | SOP-1 STEP 4, SOP-7 R1 CALL 4 | 300 | 1000 | 300 |
| `crawl_pages` | yes | Maximum pages in the monthly technical crawl (cost control). SOP-1 crawls the site's page count + 20 when that is lower | SOP-1 STEP 5 | 500 | 2500 | 500 |
| `advanced_aeo_checks` | yes | `yes` / `no` — deeper GEO/AEO work: [ADVANCED] audit checks, deeper query fan-out in content, priority restructuring of mid-ranked pages | SOP-3, SOP-4 P9, SOP-5 | no | yes | no |
| `serp_history_enrichment` | yes | `yes` / `no` — extra historical-SERP calls in the competitor-delta and content-decay steps | SOP-7 CD / DD | no | yes | no |
| `ai_tracked_questions` | yes | `yes` / `no` — ask ChatGPT the client's tracked questions each month and report how often the client is named (needs the client's `ai-tracked-prompts.md`; each test run is a paid DataForSEO call) | SOP-7 AT | no | yes | no |
| `ai_tracked_runs` | yes | Test runs per tracked question per month (cost control; 3 is the shipped example). Used only when `ai_tracked_questions` = yes | SOP-7 AT | 3 | 3 | 3 |
| `report_depth` | yes | `standard` / `extended` — how much detail the monthly report includes | SOP-7 R6a, SOP-4 P10 | standard | extended | standard |
| `strategy_call` | yes | `yes` / `no` — a monthly strategy call is part of the package (a manual task for you) | SOP-4 P10 | no | yes | no |
| `deliverables_summary` | yes | One plain-English line describing the package (used for scope wording in the strategy's action plan) | SOP-4 P10 | On-page fixes, content, citations, monthly report | Everything in Starter plus local pages, deeper AI-search work, custom report and a strategy call | On-page fixes, content and a monthly progress report for your own site |

---

## RULES FOR EDITING THIS FILE

- Keep the first four columns exactly as they are. Only add, rename or edit **package columns** (Starter, Growth, In-house…).
- Every package column needs a value in every **required** row.
- `yes` / `no` rows accept only `yes` or `no`.
- Renaming a package does not rename it inside client files — update each affected `client-onboarding.md` too (Claude can do this for you).
- Adding a new capability row means the SOPs must also be taught to read it — that is a playbook change, done through `playbook-change-task.md`, never by hand.

*packages.md — Ranktiva SEO Playbook — Base v1.0*

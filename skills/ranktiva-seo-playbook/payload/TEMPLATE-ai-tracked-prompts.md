# TEMPLATE-ai-tracked-prompts.md
### Ranktiva SEO Playbook — Tracked AI Questions Template
### Copy to: `clients/{{domain}}/ai-tracked-prompts.md` (onboarding STEP 4C does this when the package has `ai_tracked_questions` = yes)

> **What this file is.** The questions a real customer might ask ChatGPT where this client should be named.
> Each month SOP-7 (step AT) asks every question several times and reports how often the client is mentioned.
> AI answers change from run to run, so the report shows a trend ("mentioned in 2 of 3 test runs"), never a rank.
> Keep it short: up to 5 questions. Every question × every run is one paid DataForSEO call.
> The example below is the fictional demo client. Replace it.

## Settings

| Setting | Value | Notes |
|---|---|---|
| `model_name` | auto | `auto` = SOP-7 reads DataForSEO's current ChatGPT models list each month and keeps last month's model while it is still listed (see SOP-7 STEP 7.4). Write a model name here only to pin one |
| `web_search_country_iso_code` | US | The client's market, as an ISO country code |
| `client_match_terms` | Brightside Dental; brightsidedental.example | Names and the domain that count as a mention, separated by `;` |

## Questions

| ID | Question (exactly as a customer would type it; up to 500 characters) | City for web search (optional) |
|---|---|---|
| q1 | Who is a good emergency dentist in Austin? | Austin |
| q2 | Which dental practices in Austin offer teeth whitening? | Austin |

## Baseline (filled in by SOP-7 after the first run; never edited by hand)

| ID | First run month | Model used | Mentioned (X of N) | Named first (Y of N) |
|---|---|---|---|---|

*Copy to `clients/{{domain}}/ai-tracked-prompts.md`.*
*TEMPLATE-ai-tracked-prompts.md — Ranktiva SEO Playbook — Base v1.0*

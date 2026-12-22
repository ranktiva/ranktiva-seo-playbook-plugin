# capability-map.md
### Ranktiva SEO Playbook — Capability Map
### Version: Base v1.0

> **What this file is.** A plain-English map of what the playbook does for you automatically, what it prepares for you to finish, and what stays a manual task.
> It is a reference for you (the operator). No task file reads it.
> How much of each deliverable a client gets is set by their package in `packages.md` — this map never uses package names.

## How to read this map

| Label | Meaning |
|---|---|
| **SYSTEM** | Claude does it end to end inside a run. You only review the output. |
| **HYBRID** | Claude produces it; a person approves, routes or finishes it (a gate, a send, a click). |
| **MANUAL** | Outside the system. You do it; the playbook reminds you and records it. |

## The tools behind the playbook

| Tool | What it is used for |
|---|---|
| Claude desktop app | Runs every task file on your local playbook folder; schedules the monthly run, weekly pulse check and weekly intel scan |
| Google Drive for desktop | Keeps your local playbook folder synced to Drive so you can share files with clients and agencies |
| DataForSEO | Keyword, competitor, backlink, SERP, on-page crawl and AI-visibility data |
| Windsor.ai | Google Analytics 4, Google Search Console and Google Business Profile data (see `connectors.md`) |
| Respira (WordPress) | Builds drafts and applies approved changes on the live WordPress site, with a snapshot before every write. Other websites: SOP-6 manual mode (no Respira needed) |
| Word documents (.docx) | Client approval documents (data validation, content plan, content review) |
| Self-contained HTML | The strategy report and the monthly report (sent as HTML; print to PDF if you prefer) |

## 1 · Data and audits

| Deliverable | When | Label | Where | Notes |
|---|---|---|---|---|
| Domain health, keywords, competitors, backlinks | Month 1 + quarter months; targeted re-pull monthly | SYSTEM | SOP-1 | Month 1 also writes the permanent `BASELINE-SNAPSHOT.md` |
| Technical crawl | Month 1 + quarter months | SYSTEM | SOP-1 STEP 5 | Page cap = `{{pkg.crawl_pages}}` |
| Backlink prospecting set | Month 1 + quarter months | SYSTEM | SOP-1 STEP 4 | Only when `{{pkg.link_prospecting}}` = yes |
| Toxic-backlink screen + disavow candidates | Each SOP-1 run | HYBRID | SOP-1 STEP 4 | Claude builds the file; **you** upload it in Search Console |
| Local visibility (Maps, listings, reviews) | Each SOP-1 run | SYSTEM | SOP-1 STEP 7 | Local clients only |
| GA4 / Search Console / Business Profile data | Monthly | SYSTEM | SOP-2 | Via the Google data connector; anything the connector can't supply is marked PENDING, never guessed |
| AI-visibility snapshot (Google AI Overviews, LLM mentions) | Monthly | SYSTEM | SOP-2 W12 | Shown per surface — no single "AI score" |
| On-page, schema and AI-readiness audit | Monthly (light) / Month 1 + quarter months (full) | SYSTEM | SOP-3 | [ADVANCED] checks only when `{{pkg.advanced_aeo_checks}}` = yes |
| Data-validation document + Gate 1 | Month 1 + quarter months | HYBRID | SOP-3 S5A/S5B | Your client or partner agency confirms keywords, competitors and priorities (in-house: you do); strategy runs only after this |

## 2 · Strategy

| Deliverable | When | Label | Where | Notes |
|---|---|---|---|---|
| 11-section strategy + HTML strategy report | Month 1 | SYSTEM | SOP-4 | Scoped to the client's package values |
| Quarterly re-strategy | Months 4, 7, 10… | HYBRID | SOP-4 STEP 14 | Stops at the Strategy Approval Gate |
| Living memory files (strategy, site intelligence, KPI tracker) | Month 1, then updated | SYSTEM | SOP-4 / SOP-7 | |

## 3 · Content

| Deliverable | When | Label | Where | Notes |
|---|---|---|---|---|
| Brand voice card | Onboarding | HYBRID | onboarding-task STEP 4 | Approved by you at onboarding (the client doesn't review it separately); SOP-5 Gate S0 runs only as a fallback if the card is missing |
| Monthly content plan | Monthly | HYBRID | SOP-5 S0C | Content Plan Gate before any writing: your client or partner agency marks up the .docx (in-house: you); Claude converts the returned file |
| Service pages, blog posts | Monthly | HYBRID | SOP-5 S1A / S2A | Up to `{{pkg.service_pages_per_month}}` / `{{pkg.blog_posts_per_month}}` |
| Local landing pages | Monthly | HYBRID | SOP-5 S3A | Only when `{{pkg.local_landing_pages}}` = yes and the client is local |
| Homepage rewrite | Exception only | HYBRID | SOP-5 S4A | Only when a trigger fires (T1–T3) |
| Meta descriptions, Business Profile description, llms.txt, author schema | Monthly / one-time | SYSTEM | SOP-5 S5A–S5E | Meta descriptions up to `{{pkg.meta_descriptions_per_month}}` |
| Case studies | When source material exists | HYBRID | SOP-5 S6A | Per `{{pkg.case_studies}}`; real material and consent only |
| Content review document + Gate 2 | Monthly | HYBRID | SOP-5 STEP 6–7 | **The client approves here** |

## 4 · Execution on the website

| Deliverable | When | Label | Where | Notes |
|---|---|---|---|---|
| New pages and posts as drafts on the live site | Monthly | SYSTEM | SOP-6 E1–E2 | Snapshot before every write |
| Edits to existing pages (incl. homepage) | Monthly | SYSTEM | SOP-6 E3–E4 | On a copy that goes live by your approval, or a change-list |
| Schema (JSON-LD in the page body) | Monthly | SYSTEM | SOP-6 E5 | |
| llms.txt and AI-crawler access | Month 1 / as needed | HYBRID | SOP-6 E6 | Claude hands over the exact approved file; whoever has hosting access uploads it to the site root; Claude checks it word for word |
| Draft review — Gate 3 | Monthly | HYBRID | SOP-6 E7 | Internal: you approve in chat before anything is published |
| Publish + live checks | Monthly | SYSTEM | SOP-6 E8–E8.5 | Indexability, robots, schema domain, llms.txt, live text against the approved text, the sitemap entry and the cache state, all verified on the live domain |
| Work log | Monthly | SYSTEM | SOP-6 E9 | Feeds the monthly report |
| Any website (not WordPress, or no Respira) | Monthly | HYBRID | SOP-6 manual mode | Claude writes a change list with the exact approved text; you or the site's web person apply it; Claude verifies the live pages (E8.5) |

## 5 · Reporting and monitoring

| Deliverable | When | Label | Where | Notes |
|---|---|---|---|---|
| Monthly white-label report (HTML; PDF optional) | Monthly | HYBRID | SOP-7 | Depth = `{{pkg.report_depth}}`; every figure re-verified (±2%) before it is written |
| Tracked AI questions (ChatGPT) in the monthly report | Monthly, when `{{pkg.ai_tracked_questions}}` = yes | SYSTEM | SOP-7 AT | Up to 5 questions per client, `{{pkg.ai_tracked_runs}}` test runs each; reported as a trend, never a rank |
| Weekly pulse check | Weekly | SYSTEM | pulse-check-task | Green / Amber / Red note; alerts you on Amber/Red |
| Client status tracker | Each step | SYSTEM | every SOP, pulse-check-task, onboarding-task | `clients/MASTER-CLIENT-STATUS.xlsx`, one row per client; copied once from `TEMPLATE-MASTER-CLIENT-STATUS.xlsx`, never overwritten |
| Weekly SEO / GEO / AEO intel scan | Weekly | SYSTEM | `weekly-intel-scan-task.md` → `intel-review-task.md` | Finds what changed in search and grades the evidence; you accept, reject or defer each finding, and approve every playbook edit |
| New site-type overlay (e.g. SaaS, e-commerce) | When needed | HYBRID | `create-overlay-task.md` | Claude interviews you and drafts the additions; you approve the files through the change task |
| New language pack | When needed | HYBRID | `create-language-pack-task.md` | Claude drafts all three files and checks market codes live; a native speaker reviews before client use |
| Answers to your questions | Any time | SYSTEM | `help-task.md` | Type **Ask for help: …**; it answers from the playbook files, gives the exact phrase to type and the lesson of the Setup and user guide, and never changes a file or starts a run |

## 6 · Manual tasks (yours)

| Task | When |
|---|---|
| Send Gate 1, the content plan and Gate 2 to your client or partner agency and save what comes back (in-house: review them yourself); approve the quarterly strategy and Gate 3 / 3M yourself | Each cycle |
| Link building and outreach — target `{{pkg.new_referring_domains_per_month}}` | Monthly |
| Citations / NAP listings | As needed |
| Upload the disavow file in Search Console | When a new candidate list is produced |
| Business Profile posts and photos | Monthly (if offered) |
| Strategy call | Monthly, when `{{pkg.strategy_call}}` = yes |
| Check the monthly report on desktop and phone, then send it (HTML, or PDF if you prefer) | Monthly |

## 7 · What the playbook cannot do

- Write to Google Business Profile. v1.0 doesn't write to Business Profile: posts, photos and profile edits stay your manual tasks (section 6).
- Write to Google Analytics (conversion / goal setup is manual).
- Upload a disavow file to Search Console (Google offers no API for it).
- Edit files at the server root or the site `<head>` directly (schema goes in the page body instead).
- Install WordPress plugins on its own, configure caching or hosting.
- Do link outreach or manage citations.
- Guarantee data a connector does not return — those items are marked PENDING.

*capability-map.md — Ranktiva SEO Playbook — Base v1.0*

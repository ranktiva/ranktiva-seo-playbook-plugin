# business-profile.md
### Ranktiva SEO Playbook — Your Business Profile
### Version: Base v1.0

> **What this file is.** Settings that are about YOU (the person or company running this playbook), not about any one client.
> Every SOP can read these values. They are the same for all clients.
> This file is created and filled in by the guided setup (START-HERE). The values below are **demo values** — setup replaces them.
> To change a value later, ask Claude ("Update my business profile") — it backs the file up first.

| Variable | What it means | Allowed values | Value |
|---|---|---|---|
| `{{provider_name}}` | Your own business name as the SEO provider. The white-label rules keep this name OUT of every client-facing document when you deliver on behalf of an agency. | Any text | Northwind SEO |
| `{{business_mode}}` | How you deliver SEO. `agency-white-label` = you deliver for partner agencies under their brand; `direct` = you sell to your own clients under your own brand; `in-house` = you only work on your own website(s). | `agency-white-label` / `direct` / `in-house` | agency-white-label |
| `{{primary_language}}` | The language you run the playbook in | `en` | en |
| `{{secondary_language}}` | Optional second language for client content and reports (needs a matching language pack) | `none` or a language-pack code, e.g. `es` | none |
| `{{default_market}}` | Country you mostly work in — used as the default when onboarding a new client | Country name in English | United States |
| `{{google_data_connector}}` | How GA4, Search Console and Business Profile data reach Claude (see `connectors.md`) | `windsor` | windsor |
| `{{operator_name}}` | Your name, for internal notes and notifications only (never in client documents) | Any text | Demo Operator |
| `{{operator_email}}` | Where Claude tells you a gate is waiting, if notifications are set up | Email | operator@northwindseo.example |
| `{{news_check}}` | The monthly Ranktiva news line (a free update, a new version, a premium add-on), shown at the start of a monthly run at most once a month. Read-only; sends nothing about you or your clients (`news-check-task.md`). No setup question: it is `on` until you ask Claude to switch it off. | `on` / `off` | on |
| `{{approval_window_days}}` | Content approval window. `off` = a reply is always needed at Gate 2. A number = the business days a client has to answer the content review; after that, with no reply at all, you may approve the package by the silent-approval route (SOP-5 STEP 7). It applies only to a client you told in advance (an active row in that client's `client-commitments.md`), and never in `in-house` mode. A piece with an open client question is never approved by silence. | `off`, or a whole number from 3 to 15 | off |

**Notes**
- `business_mode` = `direct`: your own brand appears on reports — the agency file you use is your own (create `clients/agencies/agency-{{your-id}}.md` for yourself).
- `business_mode` = `in-house`: packages collapse to the `In-house` tier, white-label rules still run (they simply find nothing to hide), and client-approval gates are approved by you.
- `Northwind SEO` (with `operator@northwindseo.example`) is the fictional demo operator brand that ships as the demo value. Setup Stage 3 replaces it with your own business name; it never appears in client documents.

*business-profile.md — Ranktiva SEO Playbook — Base v1.0*

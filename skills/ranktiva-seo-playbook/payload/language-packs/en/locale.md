# locale.md — English (base pack)
### Ranktiva SEO Playbook — Language Pack `en`
### Version: Base v1.0

> **What this file is.** Format and market settings for writing in English. The SOPs never hard-code a
> language: they read these values as `{{lang.<key>}}` (see master-runner → LANGUAGE PACKS & OVERLAYS).
> `en` is the base pack: it is always present, and its `writing-standards.md` holds the universal rules
> every other pack builds on. To change a value, ask Claude — it goes through the playbook-change task.

| Key | Value | Notes |
|---|---|---|
| `code` | en | Folder name; ISO 639-1 |
| `language_name` | English | Written into `{{language}}`; DataForSEO `language_name` |
| `html_lang` | en | `lang=` attribute in HTML reports |
| `text_direction` | ltr | `ltr` or `rtl` — drives document/report direction |
| `labs_language_code` | en | DataForSEO **Labs** calls (written into `{{language_code}}`) |
| `ads_language_code` | en | DataForSEO **Google Ads** search_volume calls. Some languages need a different (legacy) code here than in Labs; Google Ads rejects a wrong code with "Invalid Field: language_code (40501)". For English it is the same. |
| `toggle_label` | EN | Button text in the SOP-4 language toggle |
| `default_market` | United States | Used when a new client's market is not stated |
| `default_location_code` | 2840 | DataForSEO location code for the default market |
| `market_table` | United States 2840 · United Kingdom 2826 · Canada 2124 · Australia 2036 · Ireland 2372 · New Zealand 2554 | Confirm a code with DataForSEO `serp_locations` before a client's first run |
| `country_calling_code` | 1 | Default market; UK 44 · Canada 1 · Australia 61 · Ireland 353 · New Zealand 64 |
| `phone_local_format` | (XXX) XXX-XXXX | US/Canada client-facing format; international format (+1 …) only in schema/technical fields |
| `date_format` | Month D, YYYY (e.g. October 4, 2026) | UK/IE/AU/NZ clients: D Month YYYY |
| `date_format_month_year` | Month YYYY (e.g. October 2026) | Cover pages, report headers |
| `month_names` | January, February, March, April, May, June, July, August, September, October, November, December | |
| `number_format` | 1,234.5 | Thousands comma, decimal point |
| `business_week` | Monday to Friday | Working days used to count an approval window (SOP-5 GATE 2) |
| `public_holidays` | The national public holidays of the client's market, taken from a calendar source and computed in code, never from memory | Skipped when counting an approval window |
| `slugs_contact` | /contact, /contact-us | Tried in order when fetching a client site |
| `slugs_about` | /about, /about-us, /our-story | |
| `slugs_services` | /services, /what-we-do | |
| `range_style` | "3 to 6" in prose; "3-6" (hyphen) in tables | See writing-standards §4 |
| `grammatical_gender` | no | `yes` = verb/adjective forms follow `{{client_gender}}` |
| `ai_platforms` | Google AI Overview: yes. ChatGPT (LLM Mentions `chat_gpt`): US/English only — run only for clients targeting the US in English, labelled accordingly | Read by SOP-2 W12 |
| `report_body_font` | Inter | SOP-7 report body text |
| `report_font_stack` | Inter, Arial, Helvetica, sans-serif | Fallback stack so printing to PDF offline still renders cleanly |
| `keyword_patterns` | None beyond the universal rules in writing-standards §6 | Read by SOP-1 |

*locale.md — language-packs/en — Ranktiva SEO Playbook — Base v1.0*

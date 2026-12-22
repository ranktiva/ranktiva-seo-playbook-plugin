# locale.md — TEMPLATE
### Ranktiva SEO Playbook — Language Pack template
### Version: Base v1.0

> **How to make a new language pack.**
> 1. Ask Claude to "create a language pack" (it copies this folder through the playbook-change task), or
>    copy `language-packs/_template/` to `language-packs/<code>/`, where `<code>` is the ISO 639-1 code (e.g. `fr`).
> 2. Fill in EVERY key. Use `language-packs/en/` as the reference for meaning and format.
> 3. Set `{{secondary_language}}` in business-profile.md to the new code.
> 4. Run the key-coverage check (master-runner → LANGUAGE PACKS & OVERLAYS): every key in `en` must exist here.
> 5. Have a native speaker review the pack before using it with a client.

| Key | Value | What goes here (see the `en` pack for an example) |
|---|---|---|
| `code` |  | Folder name; ISO 639-1 |
| `language_name` |  | Written into `{{language}}`; DataForSEO `language_name` |
| `html_lang` |  | `lang=` attribute in HTML reports |
| `text_direction` |  | `ltr` or `rtl` — drives document/report direction |
| `labs_language_code` |  | DataForSEO **Labs** calls (written into `{{language_code}}`) |
| `ads_language_code` |  | DataForSEO **Google Ads** search_volume calls. Some languages need a different (legacy) code here than in Labs; Google Ads rejects a wrong code with "Invalid Field: language_code (40501)". For English it is the same. |
| `toggle_label` |  | Button text in the SOP-4 language toggle |
| `default_market` |  | Used when a new client's market is not stated |
| `default_location_code` |  | DataForSEO location code for the default market |
| `market_table` |  | Confirm a code with DataForSEO `serp_locations` before a client's first run |
| `country_calling_code` |  | Default market; UK 44 · Canada 1 · Australia 61 · Ireland 353 · New Zealand 64 |
| `phone_local_format` |  | US/Canada client-facing format; international format (+1 …) only in schema/technical fields |
| `date_format` |  | UK/IE/AU/NZ clients: D Month YYYY |
| `date_format_month_year` |  | Cover pages, report headers |
| `month_names` |  | See en/locale.md |
| `number_format` |  | Thousands comma, decimal point |
| `business_week` |  | Working days used to count an approval window (SOP-5 GATE 2), e.g. Monday to Friday |
| `public_holidays` |  | Which public holidays are skipped when counting an approval window (name the country and a calendar source) |
| `slugs_contact` |  | Tried in order when fetching a client site |
| `slugs_about` |  | See en/locale.md |
| `slugs_services` |  | See en/locale.md |
| `range_style` |  | See writing-standards §4 |
| `grammatical_gender` |  | `yes` = verb/adjective forms follow `{{client_gender}}` |
| `ai_platforms` |  | Read by SOP-2 W12 |
| `report_body_font` |  | SOP-7 report body text |
| `report_font_stack` |  | Fallback stack so printing to PDF offline still renders cleanly |
| `keyword_patterns` |  | Read by SOP-1 |

*locale.md — language-packs/_template — Ranktiva SEO Playbook — Base v1.0*

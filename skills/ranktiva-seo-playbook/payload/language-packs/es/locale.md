# locale.md — Spanish (neutral Latin American)
### Ranktiva SEO Playbook — Language Pack `es`
### Version: Base v1.0

> ⚠️ **Example, not native-reviewed.** **DRAFT — needs native-speaker review before client use.** Drafted by Claude as the worked example of a
> secondary-language pack. A native Spanish-speaking SEO professional must review every value in this
> pack (locale.md, labels.md, writing-standards.md) before this pack is used for client work.
>
> **Variant:** neutral Latin-American Spanish, **Mexico as the default market**. It also serves other
> Latin-American markets (change the market settings below per client). **Spain** (vosotros, Spain-only
> vocabulary, different number and phone formats) and **Argentina / Uruguay** (voseo) differ in ways a
> setting can't cover: a Spain variant would be a separate pack later (e.g. `es-ES`).
>
> SOPs read these values as `{{lang.<key>}}` (see master-runner → LANGUAGE PACKS & OVERLAYS).

| Key | Value | Notes |
|---|---|---|
| `code` | es | Folder name; ISO 639-1 |
| `language_name` | Spanish | Written into `{{language}}`; DataForSEO `language_name` expects the English name |
| `html_lang` | es | `lang=` attribute in HTML reports (use `es-MX` etc. only if a client asks) |
| `text_direction` | ltr | |
| `labs_language_code` | es | DataForSEO **Labs** calls (written into `{{language_code}}`) |
| `ads_language_code` | es | DataForSEO **Google Ads** search_volume calls (same as Labs for Spanish) |
| `toggle_label` | ES | Button text in the SOP-4 language toggle |
| `default_market` | Mexico | |
| `default_location_code` | 2484 | DataForSEO location code for Mexico |
| `market_table` | Mexico 2484 · Colombia 2170 · Argentina 2032 · Chile 2152 · Peru 2604 · (Spain 2724 — use a Spain pack when one exists) | Confirm a code with DataForSEO `serp_locations` before a client's first run |
| `country_calling_code` | 52 | Mexico. Colombia 57 · Argentina 54 · Chile 56 · Peru 51 |
| `phone_local_format` | XX XXXX XXXX (Mexico, 10 digits, e.g. 55 1234 5678) | Other markets: use the format the client's own site uses. International format (+52 …) only in schema/technical fields |
| `date_format` | D de mes de YYYY (e.g. 4 de octubre de 2026) | Month names lower case |
| `date_format_month_year` | mes de YYYY (e.g. octubre de 2026) | Capitalise only at the start of a line |
| `month_names` | enero, febrero, marzo, abril, mayo, junio, julio, agosto, septiembre, octubre, noviembre, diciembre | |
| `number_format` | 1,234.5 (Mexico) | Colombia, Argentina, Chile: 1.234,5 — follow the client's market |
| `business_week` | Monday to Friday (lunes a viernes) | Working days used to count an approval window (SOP-5 GATE 2) |
| `public_holidays` | The national public holidays of the client's market (Mexico by default), taken from a calendar source and computed in code, never from memory | Skipped when counting an approval window |
| `slugs_contact` | /contacto, /contactanos, /contact | Tried in order when fetching a client site |
| `slugs_about` | /nosotros, /sobre-nosotros, /quienes-somos, /about | |
| `slugs_services` | /servicios, /services | |
| `range_style` | "de 3 a 6" in prose; "3-6" (hyphen) in tables | See writing-standards §4 |
| `grammatical_gender` | yes | Adjectives, participles and some nouns referring to the owner/practitioner follow `{{client_gender}}` |
| `ai_platforms` | Google AI Overview: yes where Google shows AI Overviews in the client's market (check per market). ChatGPT (LLM Mentions `chat_gpt`): OFF — US/English only | Read by SOP-2 W12 |
| `report_body_font` | Inter | SOP-7 report body text (full Spanish accent coverage) |
| `report_font_stack` | Inter, Arial, Helvetica, sans-serif | Fallback stack so printing to PDF offline still renders cleanly |
| `keyword_patterns` | (a) Accent variants: people often search without accents ("dentista cerca de mi", "como") — keep both forms when both have volume, and write the accented form on the page. (b) Regional vocabulary: the same service has different names across markets (e.g. "carro"/"auto"/"coche"; "celular"/"móvil") — seed with the client market's term first. (c) "cerca de mí" / "cerca de mi" local-intent modifiers are common — treat as local intent. | Read by SOP-1. Draft — native review |

*locale.md — language-packs/es — Ranktiva SEO Playbook — Base v1.0 — DRAFT, needs native-speaker review*

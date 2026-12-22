# labels.md — TEMPLATE
### Ranktiva SEO Playbook — Language Pack template
### Version: Base v1.0

> **How to make a new language pack.**
> 1. Ask Claude to "create a language pack" (it copies this folder through the playbook-change task), or
>    copy `language-packs/_template/` to `language-packs/<code>/`, where `<code>` is the ISO 639-1 code (e.g. `fr`).
> 2. Fill in EVERY key. Use `language-packs/en/` as the reference for meaning and format.
> 3. Set `{{secondary_language}}` in business-profile.md to the new code.
> 4. Run the key-coverage check (master-runner → LANGUAGE PACKS & OVERLAYS): every key in `en` must exist here.
> 5. Have a native speaker review the pack before using it with a client.
> Translate the English value naturally (don't translate word for word). Follow the pack's writing-standards.md.
> `gate_banned_phrases` is a Python list of lower-case phrases, e.g. ["phrase one", "phrase two"], or [] if none.

| Key | Used in | English reference | Value |
|---|---|---|---|
| `not_available` | SOP-4, SOP-5, SOP-7, connectors.md — any unavailable item | Not available this month. |  |
| `not_available_short` | SOP-7 report: an unavailable value in a table cell, a card or a tile | N/A |  |
| `our_seo_tools` | SOP-5 review package, client documents — neutral data attribution | our SEO tools |  |
| `not_ranked` | SOP-3 S5A keyword table | Not ranked |  |
| `gate_banned_phrases` | SOP-4 13.5 gate (Python list, lower case) — disowning phrases in this language. English ones are already in the gate's BANNED list. | [] |  |
| `exec_summary_heading` | SOP-7 Section 2 | Executive Summary |  |
| `sop4_doc_title` | SOP-4 report cover | SEO Strategy Document |  |
| `s5a_doc_title` | SOP-3 S5A cover + header | Data Validation Document |  |
| `s5a_sec_intro` | SOP-3 S5A section 1 | Introduction |  |
| `s5a_sec_keywords` | SOP-3 S5A section 2 + approval block | Target Keywords |  |
| `s5a_sec_competitors` | SOP-3 S5A section 3 + approval block | Competitors |  |
| `s5a_sec_technical` | SOP-3 S5A section 4 + approval block | Technical Priorities |  |
| `s5a_sec_content` | SOP-3 S5A section 5 + approval block | Content Opportunities |  |
| `s5a_sec_approval` | SOP-3 S5A section 6 | Approval and Feedback |  |
| `s5a_kw_col_keyword` | SOP-3 S5A keyword table | Keyword |  |
| `s5a_kw_col_volume` | SOP-3 S5A keyword table | Monthly searches |  |
| `s5a_kw_col_difficulty` | SOP-3 S5A keyword table | Difficulty (0 to 100) |  |
| `s5a_kw_col_position` | SOP-3 S5A keyword table | Current position |  |
| `s5a_kw_col_reason` | SOP-3 S5A keyword table | Why we chose it |  |
| `s5a_comp_col_name` | SOP-3 S5A competitor table | Business name |  |
| `s5a_comp_col_site` | SOP-3 S5A competitor table | Website |  |
| `s5a_comp_col_why` | SOP-3 S5A competitor table | Why it's relevant |  |
| `s5a_approval_intro` | SOP-3 S5A section 6 opening line | Please review each section and approve it, or write notes on anything you'd like changed. Then return the document to {{agency_display_name}}. |  |
| `s5a_approved_line` | SOP-3 S5A approval blocks | Approved: the data looks right |  |
| `notes_label` | SOP-3 S5A approval blocks | Notes and changes: |  |
| `thanks_line` | SOP-3 S5A closing line | Thank you for working with us. |  |
| `created_label` | SOP-3 S5A footer | Created: |  |
| `review_title` | SOP-5 STEP 6 cover | Content for Approval |  |
| `review_intro_example` | SOP-5 STEP 6 intro line (adapt naturally) | Here is the content we'd like to publish this month, page by page. |  |
| `review_contents` | SOP-5 STEP 6 contents list heading | What's in this document |  |
| `review_page_box` | SOP-5 STEP 6 per-page corrections box | Notes and corrections for this page: |  |
| `review_approval_list` | SOP-5 STEP 6 end section | Approval list |  |
| `review_col_item` | SOP-5 STEP 6 approval table | Item |  |
| `review_col_approved` | SOP-5 STEP 6 approval table | Approved |  |
| `review_col_notes` | SOP-5 STEP 6 approval table | Notes |  |
| `review_confirm_item` | SOP-5 STEP 6 client-confirmation items | Item to confirm |  |
| `review_approval_window` | SOP-5 STEP 6 intro, only when the approval window applies (`{n}` = the number of business days) | If we don't hear from you within {n} business days, the content will go live as sent. You can always ask for changes after it is live. |  |
| `review_checkback_phrases` | SOP-5 STEP 6 go-live wording scan: phrases that must not appear, separated by `;` | before it goes live; before publishing; before we publish; we'll come back to you; we will get back to you before |  |
| `ai_tracked_heading` | SOP-7 R6a, AI visibility part (4) | Tracked AI questions (ChatGPT) |  |
| `ai_tracked_varies_note` | SOP-7 R6a, AI visibility part (4) | AI answers vary from one run to the next, so we report this as a trend, not a ranking. |  |
| `brief_goal` | SOP-5 brief block | Goal |  |
| `brief_type` | SOP-5 brief block | Type |  |
| `brief_primary_kw` | SOP-5 brief block | Primary keyword |  |
| `brief_secondary_kws` | SOP-5 brief block | Secondary keywords |  |
| `brief_lsi` | SOP-5 brief block | LSI terms |  |
| `brief_word_count` | SOP-5 brief block | Word count |  |
| `brief_url` | SOP-5 brief block | URL |  |
| `brief_category` | SOP-5 brief block | Category or parent page |  |
| `brief_meta_title` | SOP-5 brief block | Meta title |  |
| `brief_meta_description` | SOP-5 brief block | Meta description |  |
| `brief_h1` | SOP-5 brief block | H1 |  |
| `brief_outline` | SOP-5 brief block | Heading outline |  |
| `brief_paragraphs` | SOP-5 brief block | Paragraph plan |  |
| `brief_faq` | SOP-5 brief block | FAQ questions |  |

*labels.md — language-packs/_template — Ranktiva SEO Playbook — Base v1.0*

# clients/agencies/agency-{{agency_id}}.md
## Ranktiva SEO Playbook — Agency Partner File

> **This file defines all white-label branding and delivery settings for a single agency partner.**
> It is read by Claude at runtime whenever `{{agency_id}}` appears in a client's `client-onboarding.md`.
> One file per agency. If an agency rebrands, update this file — all clients under this agency update automatically.
> Store all agency files in the `clients/agencies/` folder. Filename must match the pattern: `agency-{{agency_id}}.md`.

---

## SECTION A — Agency Identity

| Variable | Description | Your Value |
|---|---|---|
| `{{agency_id}}` | Unique slug used in client files and as the filename suffix — lowercase, hyphens, no spaces | |
| `{{agency_name}}` | Full legal or trading name of the agency | |
| `{{agency_display_name}}` | Name as it should appear in report headers and client-facing documents — may differ from legal name | |
| `{{agency_website}}` | Agency website URL including `https://` | |

---

## SECTION B — White-Label Branding

> These values are injected into SOP-7 report templates and any other white-label deliverables.
> All colours as 6-character hex codes. Type them with or without `#` (for example `1A2B4C` or `#1A2B4C`); Claude saves them without it, because the reports add the `#` themselves. Logo file stored locally in the `clients/agencies/` folder alongside this file.

| Variable | Description | Example | Your Value |
|---|---|---|---|
| `{{agency_logo}}` | Logo filename — PNG or SVG, stored in `clients/agencies/` folder. No logo: write `none`, and documents show the agency name as text | agency-digital-growth-partners-logo.png | |
| `{{agency_primary_colour}}` | Primary brand colour — hex code, with or without `#` (saved without) | 1A2B4C | |
| `{{agency_secondary_colour}}` | Secondary / accent colour — hex code, with or without `#` (saved without) | F4A61D | |
| `{{agency_font}}` | Preferred font for reports, if specified — or `default` | Montserrat | |
| `{{agency_tagline}}` | Short tagline or descriptor to appear in report footers — or leave blank | Growth-focused digital marketing | |

---

## SECTION C — Report Delivery

> Controls how SOP-7 reports are formatted and delivered.

| Variable | Description | Example | Your Value |
|---|---|---|---|
| `{{agency_contact_name}}` | Primary contact person at the agency who receives reports | Jane Smith | |
| `{{agency_contact_email}}` | Email address for report delivery | jane@agencyname.example | |
| `{{agency_report_format}}` | How the monthly report is sent — `html` (the default: the HTML file as it is, opened in a browser) or `pdf` (you print the HTML to PDF first) | html | |
| `{{agency_report_language}}` | Default report language for this agency's clients — a language-pack code: `en`, or your `{{secondary_language}}` | en | |
| `{{agency_report_notes}}` | Any standing instructions for report format, length, or content — or `none` | Include executive summary on page 1 | |

---

## SECTION D — Partnership Details

| Variable | Description | Example | Your Value |
|---|---|---|---|
| `{{agency_reseller_tier}}` | Reseller tier if applicable — `standard` / `premium` / `enterprise` / `N/A` | standard | |
| `{{agency_active_since}}` | Month and year the agency partnership began | March 2025 | |
| `{{agency_client_count}}` | Number of end clients currently under this agency — for operator reference only | 4 | |

---

## SECTION E — Notes

> Free text. Capture anything unusual about this agency's preferences, requirements, or history.
> This section is for operator reference — Claude does not inject this field into prompts.

```
{{agency_notes}}
```

---

*clients/agencies/agency-{{agency_id}}.md — Ranktiva SEO Playbook — Base v1.0 — created: {{created_date}} — last updated: {{last_updated_date}}*

# sop3-task.md
### Ranktiva SEO Playbook — Claude Task File
### SOP-3: On-Page, Schema & AI Readiness Audit
### Version: Base v1.0

> Runs after SOP-1 and SOP-2 are complete for this client.
> Primary method is Claude web fetch — no MCP needed for most steps.
> DataForSEO (dataforseo-audit connection) is optional for S1 enhancement and S4 CALL 1.
> Contains GATE 1 — system pauses after S5A until annotated document is returned.
> S5B runs separately, triggered by the operator when the annotated document arrives.

---

**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.

## CONNECTION

MCP connections active for this task:
- **Files:** read and write the local playbook folder (kept in sync by Google Drive for desktop). Never edit files through a Google Drive connector.
- **DataForSEO (optional):** use the `dataforseo` connection if available
  - Required modules: ONPAGE, SERP
  - If unavailable: all steps run normally with Claude direct fetch; optional enhancements are skipped and noted

No Google-data connection calls in this task.

---

## DATA PROVENANCE RULE (MANDATORY — every step, every output)

Every metric, count, table cell, and factual claim in any output file MUST trace to a value returned by an API call this run, or to bytes fetched from the live page this run. Nothing else may appear as data.

- P1 — Traceable or PENDING. If a value did not come back from a returned API field or a fetched page this run, do not write it. Write PENDING or NO DATA plus a short reason (endpoint failed / field absent / not fetched). An empty return is NO DATA — never 0, never an estimate.
- P2 — Never infer, carry, or back-fill. Do not copy a value from a prior month, from memory, or from a previous draft. Do not compute a value the API did not return.
- P3 — Best-practice stays labelled. Any benchmark or recommended value used in place of missing data must be labelled [BENCHMARK — not client data]. Never present a substituted value as a measured finding.
- P4 — A summary is not a fetch. A model paraphrase of a page is not a fetched byte; ground page-level facts in the structured fetch (instant_pages / content_parsing), not a recap.

This is the floor under every PENDING/fallback instruction below — it relaxes none of them.

## INPUTS REQUIRED BEFORE STARTING

Confirm the following before proceeding:

- [ ] `clients/{{domain}}/client-onboarding.md` — fully populated
- [ ] `clients/{{domain}}/sop1-dfso/` — all SOP-1 output files present
- [ ] `clients/{{domain}}/sop2-analytics/` — all SOP-2 output files present (PENDING files are acceptable)
- [ ] Client site is publicly accessible — not behind login or maintenance mode

If any condition is not met: stop and notify the operator.

---

## STEP 0 — Load Client Variables

Read `clients/{{domain}}/client-onboarding.md` in full. Extract and hold in memory:

| Variable | Used in |
|---|---|
| `{{domain}}` | All steps — fetch targets and output paths |
| `{{client_name}}` | S5A document header |
| `{{business_type}}` | S0, S2, S4 |
| `{{language}}` | S5A document language |
| `{{location_code}}` | S4 CALL 1 |
| `{{language_code}}` | S4 CALL 1 |
| `{{agency_id}}` | Master Excel update |
| `{{month_number}}` | Auto-calculated |
| `{{package}}` → `{{pkg.advanced_aeo_checks}}` | Package gating — [ADVANCED]-tagged checks (value from packages.md) |
| `{{provider_name}}` | From `business-profile.md` — your own business name; used only to keep it OUT of client-facing output |

**Auto-calculate:**
- `{{snapshot_date}}` = today's date (YYYY-MM-DD)
- `{{month_number}}` = months elapsed since `{{project_start_month}}` + 1
- `{{month_year}}` = current month and year in slug format (e.g. `june-2026`)

**Package gating:** read `{{package}}` from client-onboarding.md and load `{{pkg.advanced_aeo_checks}}` from packages.md. Checks tagged **[ADVANCED]** below run only when `{{pkg.advanced_aeo_checks}}` = yes — otherwise skip and note "skipped — not in package" in the relevant output. Checks tagged [ALL] and untagged checks run for every client.

**Check DataForSEO connection:**
- Test if the `dataforseo` connection is available
- If available: log "dataforseo connection active — optional enhancements enabled"
- If unavailable: log "dataforseo connection not available — running Claude-native only" and continue

**Check fetch method — Cloudflare detection (run if dataforseo available):**
```
Run onpage/instant_pages/live for https://{{domain}}.
Also attempt a direct fetch of https://{{domain}}.

If DataForSEO returns 200 AND direct fetch returns 403:
  Flag: "Cloudflare selective blocking confirmed"
  Use DataForSEO on_page_instant_pages for all S2 and S3 fetches
  Note in all S2/S3 outputs: sections requiring raw HTML are flagged NOT RETRIEVABLE

If both return 200:
  Flag: "Direct fetch available"
  Use Claude direct fetch for S2 and S3 (no DFSO credits needed)

If dataforseo unavailable:
  Skip preflight
  Use Claude direct fetch for S2 and S3
  Note: "Cloudflare preflight skipped — dataforseo not connected"
```

Hold the confirmed fetch method in memory for all S2 and S3 steps.

**Set output path:** `clients/{{domain}}/sop3-onpage/`

**Schema / image / link extraction — JSON-LD-capable fetch (MANDATORY):**
For ANY section that reads schema (JSON-LD), counts images/alt text, or enumerates links, a Claude direct fetch or markdown/text fetch is NOT sufficient — it renders no JavaScript and does not expose injected JSON-LD. A fetch that reports "no schema" is NOT evidence of absence (this is the exact false-negative that has missed FAQPage and whole @graph blocks). For these sections, fetch with on_page_instant_pages, enable_javascript: true, and a custom_js payload that pulls the JSON-LD from the rendered DOM. custom_js MUST assign its result to the `meta` variable — a top-level `return` is rejected (Invalid Field: custom_js, 40501). Example (keep under ~2,000 chars):
    meta = {schema: [...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent)};
Read @type / @graph from custom_js_response. Only after this rendered-DOM check returns zero JSON-LD may a page be recorded as having no schema — label it "no JSON-LD in rendered DOM", not merely "none detected". (Verified 2026-09-19: this method returns schema the native instant_pages output omits, and bypasses Cloudflare.)

**Archive prior outputs before overwrite (MANDATORY):**
S0–S4 save to fixed filenames (no {{month_year}}), so each run overwrites last month's audit and month-over-month deltas are otherwise unrecoverable. Before writing any S0–S4 file this run: if `clients/{{domain}}/sop3-onpage/` already holds audit files from a prior run, COPY the existing s0–s4 files into `clients/{{domain}}/sop3-onpage/_archive/{{snapshot_date}}/` first (copy — the current run still overwrites the working copies). If the folder is empty (first run), skip. Log the archive path or "no prior outputs to archive."


Log: `SOP-3 started — {{domain}} — {{snapshot_date}} — Month {{month_number}} — Fetch method: [direct/DataForSEO]`


**OVERLAY HOOK `H3-audit` (site type — audit checks):** if `{{site_type}}` ≠ `none`, read section `H3-audit` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.

**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.

---

## STEP 1 — S0: Page Selection

**Purpose:** Reads SOP-1 and SOP-2 output files, auto-selects the most important pages to audit in S3, produces a prioritised audit list.

**Read these files before running:**
- `clients/{{domain}}/sop1-dfso/content-analysis.md`
- `clients/{{domain}}/sop1-dfso/keywords-established.md` OR `keywords-prospecting.md` (whichever exists)
- `clients/{{domain}}/sop1-dfso/technical-seo.md`
- `clients/{{domain}}/sop2-analytics/ga4-landing-pages.md` (attach even if PENDING)
- `clients/{{domain}}/sop2-analytics/gsc-page-performance.md` (attach even if PENDING)

```
You are selecting pages to audit for an SEO on-page audit.
Client domain: {{domain}}
Business type: {{business_type}}
Snapshot date: {{snapshot_date}}

The SOP-1-DFSO and SOP-2 output files listed above have been read.

Note on technical-seo.md: pages with onpage_score below 40 should be prioritised.
If technical-seo.md is labelled "Preliminary Technical Scan — Full Crawl Pending",
site-wide issue counts are from a spot-check only — flag this in the output.

Select up to 10 pages using this priority logic:

PRIORITY 1 — Homepage (always include — covered by S2, not S3)
PRIORITY 2 — Top 3 pages by organic traffic (content-analysis.md or ga4-landing-pages.md)
PRIORITY 3 — Top 3 pages by GSC clicks (gsc-page-performance.md)
PRIORITY 4 — Top 2 pages by referring domains (content-analysis.md)
PRIORITY 5 — Pages with onpage_score below 40 (technical-seo.md) not already selected
PRIORITY 6 — High-value pages not yet selected (service pages, money pages)

Remove duplicates. Maximum 10 pages total (including homepage).
The homepage is covered by S2 — include it in the list but label it S2 (homepage).
All other pages are S3 runs.

Return in this exact markdown format. Data only — no commentary.

## S0 Audit Page List — {{domain}} — {{snapshot_date}}

| # | URL | Step | Priority Reason | Data Source |
|---|---|---|---|---|
[homepage listed as #1 with Step = S2]
[all other pages as S3]

Total pages: [number] (1 homepage S2 + [n] key pages S3)

### Fetch Method Confirmation
| Method | Status | Notes |
|---|---|---|
| Claude direct fetch | | |
| DataForSEO on_page_instant_pages | | |
| Confirmed method for S2/S3 | | |
| technical-seo.md crawl type | Full / Preliminary spot-check | |

### S3 Run Plan
For each S3 URL below, the following variables will be needed.
Read the keywords file and derive these before running S3:

| # | URL | Page Slug (for filename) | Target Keyword | SERP Features |
|---|---|---|---|---|
[one row per S3 page — derived from keyword cluster data in SOP-1 files]
```

**After S0 output is produced:**
Save `s0-audit-page-list.md` and also extract the S3 run plan table. Hold all page slugs, target keywords, and SERP features in memory — these are the variables for each S3 run in Step 4.

**Save as:** `clients/{{domain}}/sop3-onpage/s0-audit-page-list.md`

---

## STEP 2 — S1: Site Files Audit

**Purpose:** Fetches robots.txt, sitemap, llms.txt files. Checks AI crawler directives. Optional DataForSEO structured comparison for complex sites.

**Primary prompt — Claude direct fetch (no MCP needed):**

```
You are performing a site files audit for an SEO client.
Fetch each URL below and analyse it. If a URL returns 404 or error, note it as NOT FOUND.

URLs to fetch:
1. https://{{domain}}/robots.txt
2. https://{{domain}}/sitemap.xml
3. https://{{domain}}/sitemap_index.xml
3a. https://{{domain}}/wp-sitemap.xml (WordPress's own sitemap, used when no SEO plugin provides one)
3b. every sitemap URL named in robots.txt (`Sitemap:` lines), even if 2 and 3 return 404
Report "no XML sitemap" only when all of these fail.
4. https://{{domain}}/llms.txt
5. https://{{domain}}/llms-full.txt

For robots.txt — extract and report:
- Which user-agents are addressed
- All Disallow paths — list every blocked path
- All Allow paths — if any
- Sitemap declaration — URL declared in Sitemap: directive
- WordPress check: is /wp-admin/ blocked? (should be — flag if not)
- AI crawler directives — for each below, note allowed or disallowed. A blocked AI crawler = invisible to that engine; "allowed" is the baseline, not an optimization. Flag any blocked one as an AI-visibility risk:
  GPTBot (ChatGPT), ClaudeBot / anthropic-ai (Claude), PerplexityBot,
  CCBot (Common Crawl), Google-Extended (Google AI), Amazonbot,
  Bingbot (Bing — feeds Copilot and ChatGPT search), Applebot-Extended
- IndexNow: note whether the site declares IndexNow (a key file at /<key>.txt or a plugin) — presence only, do not infer.

For sitemap.xml and sitemap_index.xml — extract and report:
- Which file is active
- Total number of URLs
- Sitemap type (urlset or sitemapindex)
- lastmod dates present?
- Image or video sitemaps referenced?
- Homepage included?
- Any obviously missing key pages?

For llms.txt — extract and report:
- Does it exist? (yes / NOT FOUND)
- If yes: full content summary and whether it follows the llms.txt standard

For llms-full.txt — extract and report:
- Does it exist? (yes / NOT FOUND)
- If yes: brief content summary

Return in this exact markdown format. Data only — no commentary.

## Site Files Audit — {{domain}} — {{snapshot_date}}

### robots.txt
| Item | Value |
|---|---|
| File status | |
| User-agents addressed | |
| /wp-admin/ blocked | |
| Sitemap declared | |

#### Disallow Paths
| Path | Notes |
|---|---|

#### AI Crawler Directives
| Crawler | Bot Name | Status in robots.txt |
|---|---|---|
| ChatGPT | GPTBot | |
| Claude | ClaudeBot / anthropic-ai | |
| Perplexity | PerplexityBot | |
| Google AI | Google-Extended | |
| Common Crawl | CCBot | |
| Amazon | Amazonbot | |
| Bing (Copilot/ChatGPT) | Bingbot | |
| Apple AI | Applebot-Extended | |

### Sitemap
| Item | Value |
|---|---|
| Active sitemap file | |
| Total URLs | |
| Sitemap type | |
| lastmod dates present | |
| Image sitemap present | |
| Homepage included | |

### llms.txt
| Item | Value |
|---|---|
| File exists | |
| Follows llms.txt standard | |
| Content summary | |

### llms-full.txt
| Item | Value |
|---|---|
| File exists | |
| Content summary | |

### AI Readiness Pre-Assessment
| Signal | Status | Priority |
|---|---|---|
| llms.txt present | | |
| llms-full.txt present | | |
| AI crawlers allowed | | |
| Sitemap accessible | | |
```

**robots.txt / sitemap.xml — method note:** direct fetch (the primary method above) is how SOP-3 reads these — it already works and needs no MCP. DataForSEO has no standalone OnPage robots or sitemap live endpoint (verified via docs 2026-09-21: the OnPage API exposes instant_pages / content_parsing / lighthouse plus an async crawl, and surfaces robots/sitemap only inside a full crawl — no live parser). If a direct fetch is blocked or ambiguous, mark it PENDING per the DATA PROVENANCE RULE — do not substitute a non-existent endpoint.

**Save as:** `clients/{{domain}}/sop3-onpage/s1-site-files-audit.md`

---

## STEP 3 — S2: Homepage Full Audit

**Purpose:** Complete on-page audit of the homepage across 7 sections — title, metas, headings, schema, OG tags, internal links, content signals, WordPress detection, JS framework detection.

**Pre-flight:** Before fetching, read `clients/{{domain}}/sop1-dfso/technical-seo.md` and note any DataForSEO crawl data recorded for the homepage URL. Use as additional context alongside the live fetch — not as a replacement.

**Fetch method:** Use the confirmed method from Step 0 (Claude direct fetch or DataForSEO on_page_instant_pages).

```
You are performing a full on-page SEO audit of a website homepage.
Fetch this URL: https://{{domain}}
Business type: {{business_type}}
Snapshot date: {{snapshot_date}}

PRE-FLIGHT: technical-seo.md has been read. Note any DataForSEO homepage findings as additional context.

After fetching, extract and report:

SECTION 1 — Basic on-page elements:
- Title tag: full text, character count, keyword signals present
- Meta description: full text, character count, keyword signals present
- H1 tag: full text, count on page (should be exactly 1)
- H2 tags: list all H2 text in order
- H3 tags: list all H3 text in order
- Canonical tag: URL declared (or MISSING)
- Robots meta tag: content value (or MISSING)
- Page word count: approximate count of visible text
- Fundamentals flags: note any title or meta description at truncation risk (over-long for SERP display) or thin/empty, and whether the URL slug is descriptive vs opaque — per current SERP display norms, not a fixed character count.

SECTION 2 — Social and international tags:
- Open Graph tags: og:title, og:description, og:image, og:url (MISSING for any absent)
- Twitter Card tags: twitter:card type and twitter:title (MISSING for any absent)
- Hreflang tags: list all language/region declarations (NONE if absent)

SECTION 3 — Schema markup:
- Extract ALL JSON-LD script blocks found on the page
- For each block: @type, key properties present
- Note any malformed schema blocks
- When AggregateRating or Review is present, capture ratingValue, reviewCount, and bestRating exactly as in the markup (drives rich-result stars; trust signal). Absent → note absent; never infer a rating.
- When Article/BlogPosting (or any dated type) is present, capture datePublished and dateModified as in the markup (freshness). Absent → note absent.
- Extract schema only via the JSON-LD-capable fetch (STEP 0). Record "no JSON-LD in rendered DOM" only after that check returns zero — a markdown/direct fetch reporting "no schema" is NOT evidence of absence.

SECTION 4 — Images:
- Total img tags on page
- Images missing alt text: list src URLs
- Images with empty alt text (alt=''): count only

SECTION 5 — Internal links:
- List all internal links (href containing {{domain}} or relative paths):
  anchor text + destination URL
  Maximum 30 links — if more exist note the total count
- Flag generic/non-descriptive anchors ("click here", "read more", bare URLs) — descriptive anchor text is an architecture and relevance signal.

SECTION 6 — WordPress and CMS detection:
- Is WordPress detected? (wp-content, wp-includes, generator meta tag)
- WordPress version disclosed in meta generator tag? (security risk — note version)
- Which SEO plugins are active? Check for Yoast SEO, Rank Math, SEOPress, All in One SEO, SiteSEO, The SEO Framework
  and any other SEO plugin signal (generator tags, HTML comments, asset paths under /wp-content/plugins/).
- If no SEO plugin is detected: flag as MISSING. If two or more: flag as TWO SEO PLUGINS (they fight over titles, meta
  and schema).
- Add the result to SOP-3's operator notification as a check to make in wp-admin → Plugins before SOP-6: detection
  from outside the site can miss a plugin.

SECTION 7 — JavaScript framework detection:
- Is a JS framework detected? (React, Next.js, Vue, Angular, Nuxt, Gatsby —
  check for _next, __nuxt, ng-, react root, etc.)
- If yes: note which framework and flag JS rendering risk
  Recommendation: run Screaming Frog in JS rendering mode

Return in this exact markdown format. Data only — no commentary.

## Homepage Audit — {{domain}} — {{snapshot_date}}

### On-Page Elements
| Element | Content | Char Count | Notes |
|---|---|---|---|
| Title tag | | | |
| Meta description | | | |
| H1 (count) | | N/A | |
| Canonical | | N/A | |
| Robots meta | | N/A | |
| Word count | | N/A | |

### Heading Structure
| Level | Text |
|---|---|

### Social Tags
| Tag | Value | Status |
|---|---|---|
| og:title | | |
| og:description | | |
| og:image | | |
| og:url | | |
| twitter:card | | |
| twitter:title | | |

### Hreflang Tags
| Language | Region | URL |
|---|---|---|

### Schema Markup
| Schema Type | Key Properties Present | Status |
|---|---|---|

### Images
| Metric | Value |
|---|---|
| Total images | |
| Missing alt text | |
| Empty alt text | |

#### Images Missing Alt Text (src URLs)
| Image URL |
|---|

### Internal Links (up to 30)
| Anchor Text | Destination URL |
|---|---|

### WordPress & CMS Detection
| Signal | Detected | Notes |
|---|---|---|
| WordPress | | |
| WP version disclosed | | |
| Yoast SEO | | |
| RankMath | | |
| Other SEO plugin | | |
| JS framework | | |
```

**Optional DataForSEO enhancement — Core Web Vitals (run if dataforseo available) [ALL]:**
Run on_page_lighthouse for https://{{domain}} (homepage). Capture the performance score and the Core Web Vitals it returns (LCP, CLS, INP/TBT) exactly as returned — do not estimate or grade beyond the API output. Append to s2-homepage-audit.md under "### Core Web Vitals (homepage)". If dataforseo is unavailable or the call errors, write PENDING — never fabricate CWV values (DATA PROVENANCE RULE).

**Save as:** `clients/{{domain}}/sop3-onpage/s2-homepage-audit.md`

---

## STEP 4 — S3: Key Page Audits (Loop)

**Purpose:** Audits each key page on the S0 list. Same structure as S2 but focused on keyword relevance and SERP feature opportunities. Runs once per page.

**Before starting this step:**
Read `clients/{{domain}}/sop3-onpage/s0-audit-page-list.md` to confirm the S3 run plan (page URLs, slugs, target keywords, SERP features).

**Run S3 once for each S3 URL in the audit list, in order.**
For each run, substitute the correct values from the S3 Run Plan table produced in Step 1 (S0).

**Pre-flight for each page:** Read `clients/{{domain}}/sop1-dfso/technical-seo.md` and check for any DataForSEO crawl data recorded for `{{page_url}}`. Note the onpage_score if present.

**Prompt template — run once per page with values substituted:**

```
You are performing a full on-page SEO audit of a specific page.
Fetch this URL: {{page_url}}
Page name: {{page_name}}
Client domain: {{domain}}
Target keyword for this page: {{target_keyword}}
SERP features for target keyword: {{serp_features}}
Snapshot date: {{snapshot_date}}

PRE-FLIGHT: technical-seo.md has been read.
Note any DataForSEO crawl data for {{page_url}} (onpage_score, specific issues detected).

SERP FEATURE ACTIONS:
- featured_snippet → add a concise answer block near the top of the page
- people_also_ask → add FAQPage schema
- local_pack → add LocalBusiness schema + optimise GBP
- ai_overview → add Entity schema + llms.txt entry

After fetching, extract and report:

SECTION 1 — Basic on-page elements:
- Title tag: full text, character count
  Does it contain {{target_keyword}} or a close variant?
- Meta description: full text, character count
  Does it contain {{target_keyword}} or a close variant?
- H1 tag: full text, count on page
  Does it contain {{target_keyword}} or a close variant?
- H2 tags: list all in order
- H3 tags: list all in order
- Canonical tag: URL declared (or MISSING)
- Robots meta tag: content value (or MISSING)
- Page word count: approximate — flag if under 300 words (thin content)
- Fundamentals flags: note any title or meta description at truncation risk (over-long for SERP display) or thin/empty, and whether the URL slug is descriptive vs opaque — per current SERP display norms, not a fixed character count.

SECTION 2 — Keyword placement signals:
Is {{target_keyword}} or a close variant present in:
title tag / H1 / first paragraph / meta description /
at least one H2 / image alt text — YES or NO for each

SECTION 3 — Social tags:
- Open Graph: og:title, og:description, og:image (MISSING if absent)
- Twitter Card: type (MISSING if absent)

SECTION 4 — Schema markup:
- Extract ALL JSON-LD script blocks
- For each: @type, key properties present
- When AggregateRating or Review is present, capture ratingValue, reviewCount, and bestRating exactly as in the markup (drives rich-result stars; trust signal). Absent → note absent; never infer a rating.
- When Article/BlogPosting (or any dated type) is present, capture datePublished and dateModified as in the markup (freshness). Absent → note absent.
- Note schema missing only after the JSON-LD-capable fetch (STEP 0) returns zero JSON-LD in the rendered DOM — a "no schema" from a markdown/direct fetch is NOT evidence of absence.

SECTION 5 — Images:
- Total img tags
- Images missing alt text: list src URLs

SECTION 6 — Internal links:
- List all internal links: anchor text + destination URL (max 20)
- Note total count if over 20
- Are there internal links pointing TO {{page_url}} from other pages?
- Flag generic/non-descriptive anchors ("click here", "read more", bare URLs).

SECTION 7 — Content quality signals:
- Content depth: substantive / thin (under 300w) / very thin (under 100w)
- Duplicate or boilerplate content detected?
- Keyword stuffing signals?
- Search intent match for {{target_keyword}}:
  informational / commercial / transactional / navigational
- E-E-A-T signals [ALL]: named author/byline present? author credentials or bio? clear, reachable about/contact? outbound citations to sources? visible published/updated date? (Weight higher for YMYL topics — health, finance, legal.)
- Answer-first structure [ALL]: does the page open with a direct, self-contained answer to {{target_keyword}} that could be lifted as a passage, or is it buried? (Also aids featured snippets.)
- Query fan-out coverage [ADVANCED]: does it address the obvious follow-on sub-questions (the PAA fan-out) for {{target_keyword}}, or only the head term?
- Focus vs bloat [ALL]: tightly focused on one intent, or a diluted catch-all that's hard to extract a clean answer from?

SECTION 8 — JS rendering quick check:
- Any signs of JS rendering that may hide content from this audit?

Return in this exact markdown format. Data only — no commentary.

## Page Audit — {{page_url}} — {{snapshot_date}}

### On-Page Elements
| Element | Content | Char Count | Contains Target KW? |
|---|---|---|---|
| Title tag | | | |
| Meta description | | | |
| H1 (count) | | N/A | |
| Canonical | | N/A | N/A |
| Robots meta | | N/A | N/A |
| Word count | | N/A | N/A |

### Heading Structure
| Level | Text |
|---|---|

### Keyword Placement Signals (target: {{target_keyword}})
| Location | Present? |
|---|---|
| Title tag | |
| H1 | |
| First paragraph | |
| Meta description | |
| At least one H2 | |
| Image alt text | |
| SERP feature opportunity | {{serp_features}} |

### Social Tags
| Tag | Value | Status |
|---|---|---|
| og:title | | |
| og:description | | |
| og:image | | |
| twitter:card | | |

### Schema Markup
| Schema Type | Key Properties Present | Status |
|---|---|---|

### Images
| Metric | Value |
|---|---|
| Total images | |
| Missing alt text | |

### Internal Links (up to 20)
| Anchor Text | Destination URL |
|---|---|

### Content Quality Signals
| Signal | Assessment |
|---|---|
| Content depth | |
| Duplicate / boilerplate | |
| Keyword stuffing | |
| Search intent match | |
| SERP feature opportunity | {{serp_features}} |
| JS rendering risk | |
```

**Save each file as:** `clients/{{domain}}/sop3-onpage/s3-page-audit-{{page_name}}.md`
*(Replace `{{page_name}}` with the actual slug — e.g. `s3-page-audit-services.md`)*

**After all S3 runs complete:** confirm one file exists per S3 URL in the audit list. Log the count.

---

## STEP 5 — S4: Schema & AI Readiness Summary

**Purpose:** Synthesises all S1–S3 outputs into a consolidated schema inventory, gap analysis, cross-site issues list, and AI readiness verdict. The output of this step feeds directly into SOP-4.

**Read these files before running:**
- `clients/{{domain}}/sop3-onpage/s1-site-files-audit.md`
- `clients/{{domain}}/sop3-onpage/s2-homepage-audit.md`
- All `clients/{{domain}}/sop3-onpage/s3-page-audit-*.md` files
- `clients/{{domain}}/sop1-dfso/technical-seo.md`

**Operator pre-delivery note (manual — 5 minutes, improves accuracy):**
Before running S4, optionally open Google Rich Results Test:
`https://search.google.com/test/rich-results?url=https://{{domain}}`
Run for the homepage and top 2–3 service pages.
If you run this, paste confirmed rich result types into s4 as a note at the top.
This step is optional — S4 runs without it.

**CALL 1 — SERP-based schema detection (if dataforseo connection available):**

```
Using DataForSEO MCP (SERP module):
Endpoint: serp/google/organic/live/advanced
Queries: {{domain}} (branded), plus the primary keyword for each of the top 3
service pages from the S0 list
location_code: {{location_code}}, language_code: {{language_code}}

Parse se_results for: rich_snippet, faq, local_pack, knowledge_panel item_types.
If any appear for the client URL: schema is confirmed valid from Google's perspective.
Add as confirmed entries in SECTION 1.
Live endpoint — synchronous, no task polling.
```
> **Redirect links:** before reading any position or result URL from this call, apply master-runner "LIVE SERP — GOOGLE REDIRECT ("GOTO") LINKS".

FALLBACK — if CALL 1 returns an error or empty results:
  Wait 30 seconds and retry once with identical parameters.
  If retry also fails: fall back to Yoast/RankMath inference for SECTION 1.
  Note in s4: "SERP schema detection failed — Yoast inference used."
  Do not leave SECTION 1 blank — always produce the schema inventory.

If dataforseo not connected: skip CALL 1 entirely, rely on Yoast inference.

**Main S4 prompt:**

```
You are creating a schema and AI readiness summary for an SEO audit.
Client domain: {{domain}}
Business type: {{business_type}}
Snapshot date: {{snapshot_date}}

All S1, S2, S3 output files and technical-seo.md from SOP-1-DFSO have been read.
CALL 1 SERP results (if available) have been noted above as confirmed schema entries.

SECTION 1 — Schema inventory:
List every unique schema @type found across ALL audited pages.
For each type: which pages it appears on, whether complete or missing key properties.
Mark as CONFIRMED if validated by CALL 1 or Google Rich Results Test.
For AggregateRating/Review: record the ratingValue and reviewCount captured in S2/S3 (or "none found"). For Article/BlogPosting: record whether dateModified is present and report the date as captured — do not judge recency with a fixed cutoff.

SECTION 2 — Schema completeness score by business type ({{business_type}}):
Evaluate which schema types are expected and whether they are present.

ALL SITES:
- Organization or LocalBusiness
- WebSite with SearchAction (sitelinks searchbox)
- BreadcrumbList (on inner pages)

LOCAL BUSINESSES (if applicable):
- LocalBusiness with name, address, telephone, openingHours
- AggregateRating

SERVICE BUSINESSES:
- Service
- FAQPage

BLOGS / CONTENT SITES (if applicable):
- Article or BlogPosting with author, datePublished

SECTION 3 — Schema gaps and recommendations:
For each missing schema type: why it matters and which page to add it to. Justify each on SEO / rich-result / entity-clarity grounds — schema is an SEO and entity signal, NOT a lever that makes AI assistants cite the site. Do not recommend schema "to get cited by AI" or imply a citation guarantee.

SECTION 4 — On-page issues summary (cross-site):
Consolidated list of the most common issues from all S2 and S3 files.
Ranked by frequency and severity.
Categories: title tags / meta descriptions / H1 issues / missing alt text /
thin content / keyword placement gaps / missing canonical / missing OG tags /
internal link issues / orphan or shallow-linked key pages (no internal inbound links from the audited set) / non-descriptive anchor text / weak E-E-A-T signals on key pages (missing author, credentials, dates, citations)

SECTION 5 — WordPress and CMS summary:
Summarise WordPress and SEO plugin findings across all pages.
Also reference the Technology Stack section from technical-seo.md (DataForSEO).
Flag: version disclosed / missing SEO plugin / JS rendering risk.

SECTION 6 — AI readiness verdict:
Based on s1-site-files-audit.md:
- llms.txt: present / missing / needs improvement
- llms-full.txt: present / missing
- AI crawlers: all allowed / some blocked / all blocked
- Sitemap: accessible / missing / broken
- Overall verdict: STRONG / PARTIAL / POOR (a qualitative access verdict — do NOT convert it into a numeric AI-visibility score).
Include 3 specific recommendations to improve AI visibility. Keep them honest about payoff: llms.txt is cheap hygiene (low effort, uncertain benefit — recommend it as such, not a guaranteed lever); crawler access and clean structure are the real baseline. Do not promise AI citations from any single change.

Return in this exact markdown format. Data only — no commentary.

## Schema & AI Readiness Summary — {{domain}} — {{snapshot_date}}

### Schema Inventory (all audited pages)
| Schema Type | Pages Found On | Completeness | Confirmed? |
|---|---|---|---|

### Schema Completeness Score
| Expected Schema Type | Required For | Present? | Pages |
|---|---|---|---|

### Schema Gaps & Recommendations
| Missing Schema | Business Reason | Add to Page |
|---|---|---|

### On-Page Issues Summary (cross-site)
| Issue Type | Pages Affected | Severity |
|---|---|---|

### WordPress & CMS Summary
| Finding | Status | Recommendation |
|---|---|---|

### AI Readiness Verdict
| Dimension | Status | Notes |
|---|---|---|
| llms.txt | | |
| llms-full.txt | | |
| AI crawlers | | |
| Sitemap | | |
| Overall verdict | | |

### AI Readiness Recommendations
| # | Recommendation | Priority |
|---|---|---|
```

**Save as:** `clients/{{domain}}/sop3-onpage/s4-schema-ai-readiness-summary.md`

---

## STEP 6 — S5A: Data Validation Document

**Purpose:** Reads all SOP-1, SOP-2, and SOP-3 output files and produces a client-facing Word document in the client's language. This is the GATE 1 deliverable.

**Run only after all S0–S4 outputs are saved and QA checklist below is confirmed.**

**QA checklist — confirm before running S5A:**
- [ ] `s0-audit-page-list.md` — at least 4 URLs selected
- [ ] `s1-site-files-audit.md` — robots, AI crawler table, llms.txt all populated
- [ ] `s2-homepage-audit.md` — all 7 sections populated, schema section not blank
- [ ] One `s3-page-audit-*.md` file for every S3 URL on the S0 list
- [ ] `s4-schema-ai-readiness-summary.md` — AI readiness verdict populated (STRONG / PARTIAL / POOR)
- [ ] WordPress version disclosure noted if detected
- [ ] JS rendering risk noted if a JS framework was detected
- [ ] No `{{variables}}` remaining in any file

If any item is not checked: stop, resolve it, then re-confirm before running S5A.

**Read these files before running S5A:**
- All files from `clients/{{domain}}/sop1-dfso/`
- All files from `clients/{{domain}}/sop2-analytics/` (skip State B PENDING files)
- `s1-site-files-audit.md`, `s2-homepage-audit.md`, all `s3-page-audit-*.md`, `s4-schema-ai-readiness-summary.md`

```
You are preparing a client-facing data validation document for an SEO engagement.
Client domain: {{domain}}
Client business name: {{client_name}}
Document language: {{language}}
Month and year: {{month_year}}
SEO data source: DataForSEO (SOP-1-DFSO) + GA4, GSC & GBP via the Google-data connection in connectors.md (SOP-2) + on-page audit (SOP-3)

All SOP-1-DFSO, SOP-2, and SOP-3 output files have been read.

STEP 1 — READ THESE FILES BEFORE WRITING:
- `clients/{{domain}}/sop1-dfso/keywords-prospecting.md` OR `keywords-established.md`
  Extract for every keyword in the selected list: keyword text, search_volume, keyword_difficulty, rank_absolute (current position).
- `clients/{{domain}}/sop1-dfso/competitors.md`
  Extract selected competitors and relevance notes.
- `clients/{{domain}}/sop3-onpage/s4-schema-ai-readiness-summary.md`
  Extract top technical issues.
- `clients/{{domain}}/sop3-onpage/s0-audit-page-list.md`
  Extract content gap signals.
- `clients/agencies/agency-{{agency_id}}.md`
  Extract {{agency_display_name}} and {{agency_website}} for branding.

STEP 2 — BRANDING RULE (mandatory):
Read {{agency_display_name}} from the agency file above.
This name MUST appear in: the document header, the footer of every page, and the approval instruction text.
NEVER use "{{provider_name}}" (your own business name) or any other company name in this document.
If the agency file is unavailable, stop and notify the operator — do not proceed.

STEP 3 — PRODUCE THE DOCUMENT:
Produce a single Word document (.docx) written entirely in {{language}}.
Exception: URLs, domain names, tool names, and SEO terms with no equivalent stay in English.

LANGUAGE PACK (mandatory): every fixed string below is a `{{label.*}}` from
`language-packs/{{language_pack}}/labels.md`, and every format rule a `{{lang.*}}` from its locale.md.
Follow `language-packs/en/writing-standards.md` and, if {{language_pack}} is not `en`, the pack's own
writing-standards.md. A missing label → HARD STOP naming the key.

DOCUMENT DIRECTION (mandatory):
Set the entire document direction to {{lang.text_direction}} (ltr = left-to-right, rtl = right-to-left).
This applies to: page layout, paragraph alignment, table cell alignment, and header/footer.
If {{lang.text_direction}} = rtl: every paragraph, table, and heading must be RTL-aligned — no LTR
paragraphs anywhere in the document.

COVER PAGE (mandatory — exact structure, no deviations):
The first page is a cover page with no body text. It contains only these lines in order:
- Line 1 (centered): {{agency_display_name}}
- Line 2 (centered, smaller): {{agency_tagline}}
- [vertical space]
- Line 3 (centered, large bold): {{label.s5a_doc_title}}
- [vertical space]
- Line 4 (centered): {{client_name}}
- Line 5 (centered): {{domain}}
- Line 6 (centered): [current month and year per {{lang.date_format_month_year}}, month name from {{lang.month_names}}]
Body text begins on page 2. Insert a page break after the cover page.

HEADER (mandatory — identical format on every page from page 2 onwards):
Exact format: {{agency_display_name}} | {{domain}} | {{label.s5a_doc_title}} | [month and year as on the cover]
Alignment: aligned to the start of the line for {{lang.text_direction}} (right for rtl, left for ltr). Cover page: no header.

FOOTER (mandatory — identical format on every page from page 2 onwards):
Exact format: {{agency_display_name}} | {{agency_website}} | {{label.created_label}} [date per {{lang.date_format}}]
Alignment: as the header. Cover page: no footer.

STRICT STRUCTURE RULES — no deviations:
- All section headings use regular numbers: 1, 2, 3, 4, 5, 6. Never use letters as section numbers.
- All approval blocks appear only in Section 6 — never after individual sections.
- All keyword tables use exactly the 5-column format specified below.
- All approval blocks use exactly the repeating structure specified below.

The document must contain these six sections in this exact order:

SECTION 1 — INTRODUCTION
Heading: "1. {{label.s5a_sec_intro}}"
One short paragraph. Explain what this document is, why the client is receiving it,
and what they need to do. Warm and simple — no SEO jargon.
Include {{agency_display_name}} naturally in the text.

SECTION 2 — TARGET KEYWORDS
Heading: "2. {{label.s5a_sec_keywords}}"
Present 20–30 selected keywords grouped into 4–6 topic clusters.
Before each cluster table, write the cluster name as a bold heading and one sentence
explaining what this cluster represents in plain business language.

For each cluster, produce a table with exactly these 5 columns:

| {{label.s5a_kw_col_keyword}} | {{label.s5a_kw_col_volume}} | {{label.s5a_kw_col_difficulty}} | {{label.s5a_kw_col_position}} | {{label.s5a_kw_col_reason}} |
|---|---|---|---|---|

Column rules:
- {{label.s5a_kw_col_volume}}: monthly search volume from SOP-1 data. Write the number. If unavailable: "N/A".
- {{label.s5a_kw_col_difficulty}}: keyword difficulty score from SOP-1 data. Write the number. If unavailable: "N/A".
- {{label.s5a_kw_col_position}}: current ranking position from SOP-1 ranked keywords data. If not ranked: "{{label.not_ranked}}".
- {{label.s5a_kw_col_reason}}: one short specific reason in plain business language, written in {{language}}.
  FORBIDDEN: generic reasons such as "relevant topical coverage for the business", in any language.
  REQUIRED: a specific reason tied to the data or business context.
  Examples of acceptable reasons (shown in English; write them in {{language}}):
  "High demand and low competition: a page-one opportunity"
  "The term customers search right before they book"
  "Already ranking at position 12, so a small improvement can reach page one"
  "A service you offer that no competitor covers directly"

SECTION 3 — COMPETITOR LANDSCAPE
Heading: "3. {{label.s5a_sec_competitors}}"
List 5–8 selected competitors. Produce a table with exactly these 3 columns:

| {{label.s5a_comp_col_name}} | {{label.s5a_comp_col_site}} | {{label.s5a_comp_col_why}} |
|---|---|---|

{{label.s5a_comp_col_why}} must be specific — explain exactly why this competitor matters for this client.
No metrics or scores.

SECTION 4 — TOP TECHNICAL PRIORITIES
Heading: "4. {{label.s5a_sec_technical}}"
Top 5–8 technical issues from the SOP-3 audit.
Use a numbered list. For each: bold issue heading + 2–3 sentences of plain-language explanation.
Write as if explaining to a business owner with no technical background.
No code, no HTML tags, no tool names.

SECTION 5 — CONTENT GAPS
Heading: "5. {{label.s5a_sec_content}}"
3–5 content opportunities not currently on the site.
Use a numbered list. For each: bold opportunity heading + 2–3 sentences explaining it in business terms.
Draw from keyword gap data and competitor gap data in the attached files.

SECTION 6 — APPROVAL AND FEEDBACK
Heading: "6. {{label.s5a_sec_approval}}"
Opening line: "{{label.s5a_approval_intro}}"

Then produce exactly 4 approval blocks using this exact repeating structure for each:

[Section name in bold — e.g. {{label.s5a_sec_keywords}}]
☐ {{label.s5a_approved_line}}
{{label.notes_label}}
_______________________________________________
_______________________________________________
_______________________________________________

Sections to cover in order: {{label.s5a_sec_keywords}} / {{label.s5a_sec_competitors}} / {{label.s5a_sec_technical}} / {{label.s5a_sec_content}}

End the document with:
"{{label.thanks_line}}"
Footer on every page: "{{agency_display_name}} | {{agency_website}} | {{label.created_label}} [date per {{lang.date_format}}]"

Produce as a formatted Word .docx file.
```

**Save as:** `clients/{{domain}}/sop3-onpage/data-validation-{{month_year}}.docx`

---

## ⏸ GATE 1 — SYSTEM PAUSE

**Update MASTER-CLIENT-STATUS.xlsx before pausing:**

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Open `MASTER-CLIENT-STATUS.xlsx` from the top-level clients folder.
Update the row for `{{domain}}`:

| Column | Value |
|---|---|
| Current SOP | SOP-3 |
| Current Status | Gate 1 — awaiting client review of data validation document |
| Last Updated | {{snapshot_date}} |
| SOP-3 Folder | clients/{{domain}}/sop3-onpage/ |

**Notify operator:**

---

**⏸ GATE 1 — {{client_name}} ({{domain}})**

SOP-3 audit complete. Data validation document ready.

**File to share:** `clients/{{domain}}/sop3-onpage/data-validation-{{month_year}}.docx`

**Action required:**
1. Share the .docx with your client or partner agency (via Google Drive shared link). In-house: review it yourself and save your marked-up copy as in step 3.
2. Request annotated return within 3–5 business days
3. Save the returned, annotated document at the CANONICAL INBOUND PATH — keep the base name, add the `-APPROVED` suffix:
   `clients/{{domain}}/sop3-onpage/data-validation-{{month_year}}-APPROVED.docx`
4. Trigger continuation: `Resume data validation for {{domain}} {{month_year}}` (runs S5B / STEP 7)

**Do not run SOP-4 until Step 7 (S5B) confirms "SOP-4 Cleared".**

---

*This task is now paused. Resume when the annotated document is saved at the canonical inbound path above.*

---

## STEP 7 — S5B: Reconcile Feedback

> **Run this step separately, from the trigger `Resume data validation for {{domain}} {{month_year}}`
> (the single clean re-entry point after Gate 1). This step does not run automatically after the Gate 1 pause.**

**⛔ MANDATORY GATE CHECK — before reconciling:**
1. Read `clients/{{domain}}/sop3-onpage/data-validation-{{month_year}}-APPROVED.docx`.
2. If it does not exist → STOP. Output: "Annotated data-validation not found at
   data-validation-{{month_year}}-APPROVED.docx in sop3-onpage/. Save the client-returned annotated
   document at that path and re-trigger `Resume data validation for {{domain}} {{month_year}}`."
   Do not proceed, and do not reconcile from the un-annotated outbound document.

**Inputs required before running:**
- [ ] `clients/{{domain}}/sop3-onpage/data-validation-{{month_year}}-APPROVED.docx` — the returned, annotated document, saved at this canonical path
- [ ] `clients/{{domain}}/sop1-dfso/keywords-established.md` or `keywords-prospecting.md`
- [ ] `clients/{{domain}}/sop1-dfso/competitors.md`

```
You are reconciling client or agency feedback on an SEO data validation document.
Client domain: {{domain}}
Month and year: {{month_year}}

The returned annotated data-validation document and SOP-1-DFSO keyword and competitor
files have been provided. Read the annotated document section by section.
Apply all feedback as follows:

KEYWORDS:
Remove any keywords the client flagged.
Add any they requested.
If the client removes a high-opportunity keyword, flag it:
"Removed per client request — recommend revisiting in 3 months as this term
shows strong search volume."

COMPETITORS:
Remove or add as requested. No flag needed.

TECHNICAL:
Note any feedback. No file changes — technical issues are fixed in execution.

CONTENT GAPS:
Note any feedback. Adjustments applied in SOP-5.

After processing all feedback, produce reconciliation-summary-{{month_year}}.md
with four sections:
1. APPROVED AS-IS — every section approved without changes
2. CHANGES APPLIED — every change made, before and after
3. FLAGGED FOR REVIEW — high-opportunity items removed at client request
4. SOP-4 Cleared — confirm which files are approved and ready

End the file with this exact line on its own (master-runner and SOP-4 look for this exact
text, with this capitalisation, before any strategy work starts):
SOP-4 Cleared

If all sections approved with no changes, output:
"S5B Complete — all sections approved with no changes. SOP-4 Cleared."
```

**Save as:** `clients/{{domain}}/sop3-onpage/reconciliation-summary-{{month_year}}.md`

---

## CLOSING STEPS

*(Run after S5B completes — not after the Gate 1 pause)*

### 1 — Output File Check

Confirm all files exist in `clients/{{domain}}/sop3-onpage/`:
- [ ] `s0-audit-page-list.md`
- [ ] `s1-site-files-audit.md`
- [ ] `s2-homepage-audit.md`
- [ ] `s3-page-audit-[slug].md` — one per S3 URL
- [ ] `s4-schema-ai-readiness-summary.md`
- [ ] `data-validation-{{month_year}}.docx`
- [ ] `reconciliation-summary-{{month_year}}.md`

For any missing file: log and include in operator notification.

---

### 2 — Update MASTER-CLIENT-STATUS.xlsx

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Open `MASTER-CLIENT-STATUS.xlsx` from the top-level clients folder.
Update the row for `{{domain}}`:

| Column | Value |
|---|---|
| Current SOP | SOP-3 |
| Current Status | SOP-3 complete — SOP-4 cleared |
| Last Updated | {{snapshot_date}} |

---

### 3 — Append to system-improvement-log.md

Open `clients/system-improvement-log.md` (inside your `clients/` folder, never in the playbook's own folder; if it does not exist yet, create it there with the heading `# System Improvement Log`).
Append this entry:

**Before appending — correction propagation:** if this run found any prior claim false (a wrong metric, a page reported present/live that is not, a mis-recorded keyword/competitor/schema), apply CORRECTION PROPAGATION from master-runner.md now — patch every derived file, don't just note it here.

```markdown
---
## {{snapshot_date}} — SOP-3 — {{domain}} — Month {{month_number}}

**Fetch method used:** Claude direct fetch / DataForSEO on_page_instant_pages
**Cloudflare blocking detected:** YES / NO
**Pages audited:** S2 homepage + [n] S3 pages

**DataForSEO enhancements run:**
- S4 CALL 1 SERP schema detection: YES / NO — reason if skipped; fallback used if YES

**Steps with issues:**
[List any pages that failed to fetch, returned incomplete data, or triggered JS rendering flags]
If none: "None."

**AI readiness verdict:** STRONG / PARTIAL / POOR

**Client feedback summary (from S5B):**
[Brief note on what was approved, what changed, any high-opportunity items removed]

**Suggestions for improvement:**
[Any prompt, fetch, or output format changes worth considering]
If none: "None at this time."

**Overall run quality:** Clean / Minor issues / Major issues
```

---

### 4 — Operator Notification

Deliver this summary:

---

**✅ SOP-3 Complete — {{client_name}} ({{domain}}) — {{snapshot_date}}**

**Month:** {{month_number}} | **AI Readiness verdict:** [STRONG / PARTIAL / POOR]

**Files produced:**
- [list each file saved]

**Fetch method:** [direct / DataForSEO]
**Pages audited:** homepage (S2) + [n] key pages (S3)

**Key findings:**
- Schema gaps: [count] — [most critical missing type]
- Critical on-page issues: [count]
- AI readiness: [verdict + one-line summary]

**Client feedback:** [Approved as-is / [n] changes applied / [n] high-opportunity items flagged]

**Next step:** Run `sop4-task.md` for {{domain}}.

---

*sop3-task.md — Ranktiva SEO Playbook — Base v1.0*

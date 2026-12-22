# master-runner.md
### Ranktiva SEO Playbook — Claude Orchestration File
### Monthly Master Run — Full SEO Delivery Sequence
### Version: Base v1.0

> Points at one client domain and orchestrates the complete monthly SOP sequence.
> This file is the top-level trigger for the automation system.
> All logic lives in the individual task files — this file sequences and gates them.
> Hard gates: Gate 1 (data validation), Content-plan review, Gate 2 (content approval), Gate 3 (draft review); quarter-boundary months add the Strategy Approval Gate. (SOP-5 Gate S0 is a fallback only — used if onboarding did not create brand-voice-card.md.)
> Edit only the VARIABLES block per client run — never modify the sequencing logic.

---

## HOW TO USE

To run a full monthly cycle for a client:

1. Open your playbook project in the Claude desktop app
2. Type: `Run master-runner.md for [domain]`
3. Confirm the variables are correct when prompted
4. Claude handles the rest — notifying you at each gate

To run a specific SOP only (not the full sequence):
Type: `Run sop3-task.md for [domain]` — Claude runs that task in isolation.

---

## VARIABLES (set per run)

```
DOMAIN: {{domain}}
MONTH_YEAR: {{month_year}} (e.g. june-2026): the month of the client's open cycle (its `CYCLE STARTED` line in cycle-log.md), not today's date; only a new cycle takes the current month
MONTH_NUMBER: {{month_number}} (auto-calculated from project_start_month)
REPORT_LANGUAGE: {{report_language}} (a language-pack code: en, or your {{secondary_language}})
LANGUAGE_PACK: {{language_pack}} (client content language: en, or your {{secondary_language}})
SITE_TYPE: {{site_type}} (local-service or none — selects the overlay)
LOCAL_SEO: {{local_seo}} (yes or no)
PACKAGE: {{package}} (a package name from packages.md — its values load as {{pkg.*}}; HARD STOP if not found there)
BUSINESS PROFILE: load every variable in business-profile.md ({{provider_name}}, {{business_mode}}, {{secondary_language}}, {{google_data_connector}}, …) — same for all clients
```

All other variables are read from `clients/{{domain}}/client-onboarding.md` and
`clients/agencies/agency-{{agency_id}}.md` automatically.

---

## WHO REVIEWS AND RECEIVES (by `{{business_mode}}`)

Every "share", "send" and "save the returned file" step for Gate 1, the content plan, Gate 2 and the
monthly report goes to the reviewer for the business mode set in `business-profile.md`:

| `{{business_mode}}` | Reviewer (Gate 1, content plan, Gate 2) | The monthly report goes to |
|---|---|---|
| `agency-white-label` | Your partner agency (which may involve its client) | Your partner agency, which delivers it to its client |
| `direct` | Your client | Your client |
| `in-house` | You: review the document yourself and save your marked-up copy at the same inbound path | You or your team |

The quarterly strategy approval and Gate 3 / Gate 3M are always the operator's. The SOP-4 strategy report
(Month 1 and quarter months) is approved by the operator first, then shared with the reviewer above (`in-house`:
kept). Gates, inbound paths and
resume phrases are the same in every mode, and the white-label rules always run (in `direct` and `in-house`
they simply find nothing to hide).

---

## NO SILENT DEVIATION (every run, and every SOP run on its own)

The operator approves every step. That includes every exception. Read this section before a run starts.

**1. Follow the playbook as it stands,** including every change the operator made through its own change routes
(`playbook-change-task.md`, **Update my packages**, **Update my business profile**). On its own, Claude never:
- changes a package limit or a setting;
- skips, shortens or replaces a step (a step marked optional still runs when its stated condition is met);
- changes which data is pulled, or how it is selected or sorted;
- alters, relaxes or works around a check, a gate or a scan, including by editing a script or a working copy of one.

**2. Not a deviation:** anything the playbook itself tells Claude to do or allows (retries, fallback routes, skip
conditions, a value it tells Claude to work out, marking data PENDING or not available, fixing the cause of a
failed check and running it again, the error handling), and how Claude carries out a step as written, which
includes the order of independent calls where the result is the same. Claude does not ask about these.

**3. When Claude believes a deviation is needed or better** (cost, credit, time, a tool that fails, a site that
behaves unusually), it stops before the deviation and tells the operator in one short message: what it wants to do
differently, why, what it costs or saves, and what the playbook's own route would be. Several exceptions needed at
the same point go into one message. Then it waits. Only the operator's clear yes allows the exception, and for
this run only. Claude does not go looking for exceptions.

**4. The operator's own instruction is enough.** When the operator tells Claude to do something differently, Claude
does it and records it, with no proposal step. The exception: gates, hard stops, mandatory checks and the one-cycle
rule keep their own rules and their own operator phrases, and whatever the playbook says cannot be bypassed or waived
by operator instruction stays that way.

**5. Lasting changes have their own route.** An exception covers one run (this client, this cycle) and is never
carried into the next. If the operator wants it every month, Claude points to **Update my packages** or
**Change my playbook: …**.

**6. Every exception is recorded at once** in `clients/{{domain}}/cycle-log.md`, whether Claude proposed it or the
operator instructed it:

`EXCEPTION | {{snapshot_date}} | <step> | <what was changed> | <reason> | decided by: <operator instruction, or operator approved Claude's proposal>`

The operator notification that ends each SOP lists that run's exceptions, or says `Exceptions this run: none`.

**7. A run with nobody to ask** (scheduled or unattended): Claude does not deviate. It stops that step, appends

`EXCEPTION NEEDED | {{snapshot_date}} | <step> | <what Claude wants to do differently> | <why> | <the playbook's own route>`

to the client's cycle log, carries on only with steps that do not depend on it, and names the question in its
closing message. The next session that reads this client's cycle log asks the open question first, before other
work, and records the answer.

**8. Telling the operator afterwards is never enough.** If Claude finds it has already deviated, it says so in its
next message, before any other work, and records it as an `EXCEPTION` line with `decided by: Claude, without approval`.
The operator decides whether the result stands.

**9. This section replaces nothing.** Hard stops, gates, mandatory checks and the existing error handling stand as
written. Where one of them already says what to do, Claude does that.

---

## LANGUAGE PACKS & OVERLAYS (loaded before any SOP runs)

**Language packs** live in `language-packs/<code>/`: `locale.md` (formats and market settings),
`labels.md` (every fixed client-facing string) and `writing-standards.md`. `en` is the base pack and is
always loaded; its writing-standards.md holds the universal rules every other pack builds on.
`language-packs/_template/` is never loaded; it is the starting point for a new pack.

| Token | Resolves from |
|---|---|
| `{{lang.<key>}}` | `language-packs/<code>/locale.md` |
| `{{label.<key>}}` | `language-packs/<code>/labels.md` |
| `{{dash_ban}}` | `language-packs/en/writing-standards.md` → Settings (default `on`; the operator may switch it off) |

`<code>` is the language of the output being written:
- client content (SOP-5, SOP-6, brand voice card, SOP-3 S5A document) → `{{language_pack}}`
- SOP-7 report → `{{report_language}}`
- SOP-4 report → `en` for the English blocks, `{{report_l2}}` for the secondary-language blocks (SOP-4 STEP 0)
- SOP-1 / SOP-2 market settings (e.g. `{{lang.ads_language_code}}`, `{{lang.keyword_patterns}}`, `{{lang.ai_platforms}}`) → `{{language_pack}}`

`{{language_pack}}` and `{{report_language}}` must each be `en` or the business's `{{secondary_language}}`
(business-profile.md). `{{language}}` and `{{language_code}}` are filled from the content pack's
`language_name` and `labs_language_code`.

**HARD STOP** (before the first SOP): a pack folder the run needs, or any of its three files, is missing;
or a `{{lang.*}}` / `{{label.*}}` key the run needs is missing from the active pack. Name the pack and the key.
Key-coverage check (run whenever a pack is added or changed): every key in `language-packs/en/locale.md`
and `language-packs/en/labels.md` must also exist in the other pack.

**Overlays** live in `overlays/<site_type>/overlay.md`. `{{site_type}}` (client-onboarding.md) is
`none`, `local-service`, or the name of any folder in `overlays/` (never `_template`). Each SOP reads its own section at the OVERLAY HOOK at the end of its STEP 0
(SOP-1 `H1-research` … SOP-7 `H7-report`). Overlay additions are additive only: they never override a
gate, HARD STOP, data-integrity, white-label, package or language-pack rule. **HARD STOP** if
`{{site_type}}` ≠ `none` and `overlays/{{site_type}}/overlay.md` does not exist.
`overlays/_template/` is never loaded.

---

## SYSTEM FILES / DEPENDENCIES (single source of truth)

Every file the flow depends on, and which SOP consumes it. System-level files live in the
playbook folder root (alongside the task files). Client-scoped files live under
`clients/{{domain}}/` and are created by onboarding-task.md. If a rule is not in one of the files
listed here, it is not part of the flow.

**Task / orchestration files (SOP root):**

| File | Role |
|---|---|
| master-runner.md | This file — sequences and gates the monthly run |
| onboarding-task.md | One-time client setup — creates the client folder tree |
| sop1-task.md … sop7-task.md | The seven SOP task files |
| pulse-check-task.md | Weekly pulse check |
| news-check-task.md | Monthly Ranktiva news line (read-only; START block) |

**System-level inputs / templates (SOP root) — consumed by:**

| File | Consumed by |
|---|---|
| language-packs/en/ (locale.md, labels.md, writing-standards.md) | Every step that writes client-facing text (SOP-3 S5A, SOP-4 report, SOP-5, SOP-6 checks, SOP-7 report) plus SOP-1/SOP-2 market settings — universal writing rules incl. the dash setting `{{dash_ban}}` |
| language-packs/{{secondary_language}}/ | Same, for clients or reports in the secondary language (only if set) |
| overlays/{{site_type}}/overlay.md | Each SOP's OVERLAY HOOK (end of STEP 0) when `{{site_type}}` ≠ none |
| TEMPLATE-site-formatting.md | onboarding STEP 4B and SOP-6 STEP 0 (create site-formatting-{{domain}}.md; SOP-6 RULE 3.8) |
| TEMPLATE-client-onboarding.md | onboarding-task.md (client-onboarding.md structure) |
| onboarding-form-1-client.md / onboarding-form-2-operator.md | onboarding-task.md inputs (saved per client as `clients/<domain>/client-inputs/form-1.md` and `form-2.md`) |
| capability-map.md | Reference — overview of the current tool stack (rewritten for version 1.0). Task files are authoritative. |
| connectors.md + connectors/{{google_data_connector}}.md | SOP-2, SOP-7, pulse-check-task.md, onboarding — which connection supplies GA4/GSC/GBP, per-step field recipes, client-ID rules, known gaps |

**Reference / logs (not run inputs):**

| File | Role |
|---|---|
| clients/system-improvement-log.md | Append-only self-improvement log — every SOP closing step + the error handler append here. Created by the first SOP that logs (header `# System Improvement Log`); the operator never creates it |
| playbook-changes-log.md | Every playbook change (official update packs, your own changes, rollbacks) — written by `tools/playbook_tool.py`, never by hand |
| clients/MASTER-CLIENT-STATUS.xlsx | Per-client status tracker — updated at each gate |

**Logging convention (single home for findings & decisions):** Every finding, issue, or anomaly a run encounters is appended to `clients/system-improvement-log.md` — never a new ad-hoc file. An issue that affects more than one client or the system itself is recorded in that file's **KNOWN ISSUES (cross-client register)** at its top (add the item, or update its status), not only as a dated entry. Do not create standalone findings or notes files anywhere in the client tree or the SOP root. **STANDING RULE — any change to a playbook / SOP / system file (this file, onboarding-task.md, sop1–sop7-task.md, language-packs/, overlays/, templates, or any file that governs how runs behave) goes through `playbook-change-task.md` — never a direct edit. The change tool backs the file up, applies the approved change, verifies it and records it in `playbook-changes-log.md`; `rollback-task.md` undoes it.**

**Canonical per-client inputs (created by onboarding-task.md), consumed by each SOP:**

| SOP | Reads |
|---|---|
| SOP-1 | client-onboarding.md |
| SOP-2 | client-onboarding.md, sop1-dfso/ |
| SOP-3 | client-onboarding.md, sop1-dfso/, sop2-analytics/ |
| SOP-4 | **CLIENT-RULES-AND-DECISIONS.md + client-inputs/ (read FIRST — binding)**, client-onboarding.md, sop1-dfso/, sop2-analytics/, sop3-onpage/ (+ reconciliation-summary containing "SOP-4 Cleared") |
| SOP-5 | **CLIENT-RULES-AND-DECISIONS.md + client-inputs/ (read FIRST — binding)**, client-onboarding.md (CANONICAL NAP block), sop4-strategy/ (P1–P11), strategy.md, sop3-onpage/, brand-voice-card.md, language-packs/en/ + language-packs/{{language_pack}}/ |
| SOP-6 | **CLIENT-RULES-AND-DECISIONS.md + client-inputs/ (read FIRST — binding)**, sop5-content/approved/ (approved files, prefix-routed), client-onboarding.md, sop4-strategy/p3-keyword-strategy.md (M1), site-formatting-{{domain}}.md |
| SOP-7 | sop6-execution/{{month_year}}/work-log, kpi-tracker.md, BASELINE-SNAPSHOT.md, agency logo, client-onboarding.md, agency file |

**Gate re-entry — canonical inbound paths.** At each human gate, the operator saves the returned
file at ONE fixed path, and ONE trigger resumes the flow by reading it. No hand-populating folders.

| Gate | Outbound (shared with client) | Canonical inbound (operator saves returned file here) | Resume trigger |
|---|---|---|---|
| Content plan review | content-plan-{{month_year}}.docx | `content-plan-{{month_year}}-approved.docx` (Claude converts it to `-approved.md` in SOP-5 STEP 4.0) | `Content plan approved for {{domain}}` |
| Gate 1 — Data validation | data-validation-{{month_year}}.docx | `sop3-onpage/data-validation-{{month_year}}-APPROVED.docx` | `Resume data validation for {{domain}} {{month_year}}` |
| Gate 2 — Content approval | content-review-{{month_year}}.docx | `sop5-content/content-review-{{month_year}}-APPROVED.<ext>` (approval window on and no reply by the deadline → the outbound file saved as `-APPROVED.docx` by the SOP-5 STEP 7 silent-approval route) | `Resume content approval for {{domain}} {{month_year}}` |
| Gate 3M — Manual apply (SOP-6 manual mode) | change-list-{{month_year}}.md | — (the operator applies the items on the website; the reply lists them) | `Manual changes applied for {{domain}} {{month_year}}: [IDs or all]` |

**Backup & retention (single source of truth — every step that edits the tracker or a core file MUST follow this):**

Before editing the tracker or any core SOP/system file, write a snapshot of it first. **Then, in the same step, count the snapshots for that target; if the count now exceeds the limit, MOVE the oldest excess snapshot(s) to `clients/_old-backups/` immediately** (move, never delete). "Keep N" is an instruction to prune on every write — not a passive description.

| Target | Before edit, write snapshot → | Limit | After writing, if over limit → |
|---|---|---|---|
| Tracker `clients/MASTER-CLIENT-STATUS.xlsx` | `clients/MASTER-CLIENT-STATUS.backup-{{date}}[-{{label}}].xlsx` | 10 most recent | MOVE oldest excess to `clients/_old-backups/` |
| Core SOP/system files | made automatically in `_backups/` by `tools/playbook_tool.py` on every playbook change (`playbook-change-task.md`) | all kept (rollback needs them) | never moved or deleted by a run |

`clients/_old-backups/` is the roll-off archive — files are only ever moved there, never deleted, and nothing there is auto-removed.

**Temporary files.** A run that needs a scratch file writes it only in `clients/{{domain}}/_scratch/`, never inside an SOP
output folder. Claude can't delete files, so scratch files stay there; they are never read as results.

**Lock handling (MASTER-CLIENT-STATUS.xlsx):** before opening the tracker to write, check for a lock — a lock file `clients/~$MASTER-CLIENT-STATUS.xlsx`, or a failed open/write. If locked, do NOT overwrite (a human has it open and your write will be lost or corrupt theirs). Write the intended update to `clients/MASTER-CLIENT-STATUS.pending-{{snapshot_date}}-{{domain}}.md` (row + sheet, plain text) and flag it for the operator to apply when the workbook is closed. Never block the run on a locked tracker. Applies to every SOP that writes the tracker.

**Applying queued tracker updates.** When the operator types `Apply pending tracker updates`, check that the
workbook is not locked, apply each `clients/MASTER-CLIENT-STATUS.pending-*.md` file oldest first (row and sheet
as written), move each applied file to `clients/_old-backups/` (never delete it), and report what changed. If
the workbook is still locked, say so and change nothing.

---

## DATAFORSEO CONNECTION ROUTING

One DataForSEO connection serves every SOP: the official remote DataForSEO MCP server, connected in `START-HERE.md`
Stage 2b (you sign in on DataForSEO's page; no password is stored). It provides `api_request` (an authenticated call to
any DataForSEO API endpoint on your account) and documentation tools (`docs_index`, `docs_search`). Every DataForSEO
call in the SOPs routes through this rule; the SOP task files reference this section by name rather than restating it.

**PRIMARY — `api_request` for every DataForSEO call.** Each SOP call names its endpoint path (for example
`Endpoint: dataforseo_labs/google/keyword_ideas/live`). Send it with `api_request` to `/v3/<path>` with the parameters
the SOP lists. Where a SOP names a tool instead of a path, translate it with this table. For any endpoint not listed,
look up its exact path with `docs_search` — never guess a path.

| Name used in a SOP | Endpoint path (`/v3/…`) |
|---|---|
| `on_page_instant_pages` | `on_page/instant_pages` |
| `on_page_lighthouse` | `on_page/lighthouse/live/json` |
| `on_page_content_parsing` | `on_page/content_parsing/live` |
| `dataforseo_labs_google_ranked_keywords` | `dataforseo_labs/google/ranked_keywords/live` |
| `dataforseo_labs_google_historical_serp` | `dataforseo_labs/google/historical_serps/live` |
| `business_data_business_listings_search` | `business_data/business_listings/search/live` |
| `backlinks_summary` | `backlinks/summary/live` |
| `serp_locations` | `serp/google/locations` (GET) |
| goto-link converter | `appendix/goto_url_converter` (POST; free) |

**Optional second connection.** If DataForSEO's local MCP server (one tool per endpoint) is also connected, a named
tool may be used for the same endpoint — it is the same account and returns the same data. Never switch connections
in the middle of a multi-call pull.

**Connection failure.** If an `api_request` call fails at the *connection* level (connector not loaded, transport
error, no response), retry the same call once. If it fails again, the item is a PENDING per ERROR HANDLING (do not
fabricate; note it in the affected output and in the report), and log it in `system-improvement-log.md` under a dated
heading `### DataForSEO connection failure — {{snapshot_date}}` with the endpoint and the reason.
A data-level empty-or-error *response* (the endpoint answered but returned no rows, or returned a DataForSEO error
payload) is **not** a retry trigger — it is a genuine PENDING per ERROR HANDLING; create the PENDING placeholder.

### LIVE SERP — GOOGLE REDIRECT ("GOTO") LINKS

Google now wraps many result links as `https://google.com/goto?url=…`. In DataForSEO live SERP results
(`serp/google/organic/live/regular` and `/advanced`) such an item's `url` holds the redirect and its `domain`
field reads `google.com`. Every SOP step that reads a position or a result URL from a live SERP call follows this
rule; the task files point here instead of repeating it.

1. Never match the client's pages or a competitor on the `domain` field alone.
2. Before reading any position or result URL, send every google.com/goto link in the response to DataForSEO's
   goto-link converter through `api_request`: `POST appendix/goto_url_converter`, body `[{"goto_urls": [ … ]}]`
   (free; at most 100 links per request). Each result row returns `{goto, url}`: `goto` is the link you sent,
   `url` the real address. Match positions and URLs (the client's pages, competitor URLs) on the resolved URLs.
3. A link that stays unresolved, or a converter call that fails: match on the item's `breadcrumb` when it names
   a site, and mark that position `unverified`. A breadcrumb that names no site (for example a follower count)
   identifies nothing: leave that result unmatched and `unverified`.
4. Never record a page as "not ranking" because of an unresolved redirect link.

The converter call is part of the SERP step, not a routing fallback, and it costs nothing.

---

## DATAFORSEO SPEND VISIBILITY

Surface each client's DataForSEO spend so it never surprises on the invoice:
- Every `api_request` response carries a `cost` field (USD) in DataForSEO's full reply, but the connector's short default
  reply can leave it out. Each SOP that calls DataForSEO adds up the `cost` of its calls and records the total in that
  SOP's operator notification. Where a reply has no `cost`, use DataForSEO's list price for that call and label the total
  `estimated (list prices)`. The real spend is the difference in the DataForSEO dashboard balance before and after the
  SOP; say so in the notification.
- SOP-7 aggregates the cycle's spend across SOPs and, if it exceeds the operator-set threshold (client-onboarding.md or
  system config), flags it in the operator notification. The threshold is operator-set; the run is never blocked on spend.
- Calls made outside the playbook are not in these sums: the DataForSEO dashboard remains the source of truth for the
  account's total spend.
---

## CLIENT COMMITMENTS

Any recurring or pending promise made to a client (in a message, a call or a document) is recorded in
`clients/{{domain}}/client-commitments.md` BEFORE the message carrying the promise is sent. Tell Claude
"Record a commitment for {{domain}}: …" and it adds the row (it creates the file with the layout below when missing).

| # | Date made | Promise (plain words) | Fulfilled by (SOP step) | Status |
|---|---|---|---|---|
| 1 | 2026-10-01 | Example: one new blog post every month | SOP-5 S2A | active |

Status is `active`, `pending`, `fulfilled` or `retired`. Only the operator changes a status.

At the start of every monthly cycle (right after the `CYCLE STARTED` line is written), read the file if it exists.
For each `active` or `pending` row:
1. Confirm the named "Fulfilled by" step exists in the current task files.
2. No step fulfils it, or the step is missing → tell the operator before running the cycle: "Commitment <#> has no fulfilling SOP step."
3. A `pending` row that a step depends on (for example a change waiting for the client's confirmation) is shown to the operator before that step runs.
A commitment is never dropped silently. The file is internal: it is never sent to a client.

---

## MONTHLY EXECUTION SEQUENCE

**⛔ CLIENT-RULES PRELOAD (mandatory — before any content SOP produces anything).** Every content SOP
(SOP-4, SOP-5, SOP-6) begins by reading `clients/{{domain}}/CLIENT-RULES-AND-DECISIONS.md` and every file
in `clients/{{domain}}/client-inputs/` (created and maintained by onboarding-task.md) and treats the hard
rules and committed instructions as BINDING for the run — output must reflect the client's committed
instructions; a client rule wins over a task-file default unless it conflicts with a hard gate, a
factual/verification requirement, or the CANONICAL NAP. The read + binding lives in each SOP's STEP 0; this
line is the single-source reminder that it is not optional. If the rules file is missing, the SOP flags that
onboarding did not seed it and continues from client-onboarding.md.

```
START → onboarding confirmed? → check client-onboarding.md exists and is populated
                                 check CLIENT-RULES-AND-DECISIONS.md + client-inputs/ exist (created by onboarding); if absent, flag onboarding gap
                                 check BASELINE-SNAPSHOT.md exists — Month 1: not yet, Step 1.0 writes it (nothing to run by hand); Month 2+: if it is missing, stop and ask the operator before continuing (the baseline is permanent and is built only on the first cycle)
                                 check the tracker: if this client's Current Status in MASTER-CLIENT-STATUS.xlsx is `Paused`, stop and tell the operator to type `Resume {{domain}}` first (see PAUSING A CLIENT)
                                 check for an open cycle: if cycle-log.md has a "CYCLE STARTED" line for an earlier month with no SOP-7 report file yet (no .html report in sop7-reports/<that month-year>/) and no "CYCLE CLOSED" line for that month, that cycle is still open: do not start a new cycle. In a scheduled run, skip this client and say so. In a run the operator started, tell the operator which month is open and where it stopped, and give the restart phrase for it (ERROR HANDLING) and the phrase `Close cycle for {{domain}} <month-year>` (SCHEDULING, "Open cycle"). A cycle that is carrying on keeps its own {{month_year}}
                                 record the run: append "CYCLE STARTED — {{month_year}} — {{snapshot_date}}" to clients/{{domain}}/cycle-log.md (create it if missing; skip this if this month's line is already there, e.g. after a restart) — the run record the weekly schedule checks
                                 Ranktiva news: if {{news_check}} is on and news was not checked this calendar month, run news-check-task.md (read-only, never blocks, never in client files; in a scheduled run with nobody to read it, skip it until the operator starts a run)
                                 if Month 1: check clients/{{domain}}/brand-voice-card.md exists (created by onboarding STEP 4); if absent, flag onboarding gap — SOP-5 S0A/S0B runs as fallback
                                 if Month 1 (the client's first cycle): Phase 1 starts with Step 1.0 — full SOP-1 + SOP-2 — before the SOP-3 audit; SOP-1 writes BASELINE-SNAPSHOT.md
                                 compute {{quarter_boundary}}: TRUE if {{month_number}} > 1 AND ({{month_number}} − 1) mod 3 == 0 (months 4, 7, 10, 13…)
                                 on a quarter-boundary month the run does a QUARTERLY RE-STRATEGY (full SOP-1/2 + full SOP-3 (S0–S5B, through Gate-1 data validation) in Phase 1 → SOP-4 quarterly mode → Strategy Approval Gate) before content; all other months run the standard monthly flow unchanged.
```

### ═══════════════════════════════════════════════════════════
### PHASE 1: DATA COLLECTION (start of month)
### ═══════════════════════════════════════════════════════════

**⟳ Step 1.0 — MONTH 1 AND QUARTER-BOUNDARY MONTHS ({{month_number}} == 1, or {{quarter_boundary}} == TRUE):**
Before Step 1.1, run fresh data collection to feed the Month 1 strategy or the quarterly re-strategy:
- Run `sop1-task.md` — FULL audit (all 9 prompts, not the targeted metrics re-run). Connection: DataForSEO MCP → sop1-dfso/
- Run `sop2-task.md` — Connection: Google-data connection per `connectors.md` (GA4, GSC, GBP) + DataForSEO (W8 on-page signals, W12) → sop2-analytics/
On Month 1 this is the client's baseline: SOP-1 also writes the permanent BASELINE-SNAPSHOT.md, so the operator never runs SOP-1 or SOP-2 by hand before the first cycle. On quarter-boundary months it repeats the same full collection. SOP-3 (Step 1.1) and SOP-4 (Phase 2) then read this fresh data. On every other month, SKIP Step 1.0 and start at Step 1.1.

**Step 1.1 — SOP-3: On-Page Audit Update**
Run: `sop3-task.md`
Connection: Claude direct fetch + optional DataForSEO
Produces: updated s0–s4 audit files in sop3-onpage/
Note: S0–S4 only — S5A (data validation) runs as part of Gate 1 below.
Gate: S5A data validation document → Gate 1

---

### ⏸ GATE 1 — Data Validation Document

*(Runs on Month 1 and on quarter-boundary months (4, 7, 10…). On a normal Month 2+ month, SOP-3 is S0–S4 only and this data-validation gate does not run — see the Month-1-vs-2+ table. On a boundary month it runs, producing the reconciliation-summary the quarterly SOP-4 requires.)*

After SOP-3 S4 is complete:
- Run S5A from sop3-task.md to produce data-validation-{{month_year}}.docx
- Operator shares it with the reviewer (your client or partner agency; in-house: you review it yourself — see WHO REVIEWS AND RECEIVES)
- The reviewer annotates and returns it → operator saves the returned file at the CANONICAL INBOUND PATH:
  `clients/{{domain}}/sop3-onpage/data-validation-{{month_year}}-APPROVED.docx`
- Resume trigger: `Resume data validation for {{domain}} {{month_year}}` → runs S5B (SOP-3 STEP 7),
  which reads the -APPROVED file, reconciles feedback, and writes reconciliation-summary-{{month_year}}.md
- SOP-4 does not run until "SOP-4 Cleared" is confirmed in reconciliation-summary

**⛔ HARD GATE — S5B MUST BE CONFIRMED BEFORE SOP-4 RUNS**
Before triggering Step 2.1, Claude must:
1. Read `clients/{{domain}}/sop3-onpage/reconciliation-summary-{{month_year}}.md` from the local project folder
2. Search the file content for the exact string: `SOP-4 Cleared`
3. If the file does not exist → STOP. Notify operator: "reconciliation-summary-{{month_year}}.md not found in sop3-onpage/. S5B has not been run. Do not proceed to SOP-4 until S5B is complete and the file contains 'SOP-4 Cleared'."
4. If the file exists but does not contain the exact string `SOP-4 Cleared` → STOP. Notify operator: "reconciliation-summary-{{month_year}}.md exists but SOP-4 Cleared confirmation is missing. Review the file and re-run S5B if needed."
5. Only if the exact string `SOP-4 Cleared` is found → proceed to Step 2.1.

This gate cannot be bypassed by operator instruction. The file check is mandatory on every run.

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Update MASTER-CLIENT-STATUS.xlsx: `Gate 1 — awaiting client data validation`

**Operator action:** Share data validation doc → receive annotated return → save as `data-validation-{{month_year}}-APPROVED.docx` → trigger `Resume data validation for {{domain}} {{month_year}}` → S5B confirms SOP-4 Cleared

---

### ═══════════════════════════════════════════════════════════
### PHASE 2: STRATEGY (after Gate 1 cleared)
### ═══════════════════════════════════════════════════════════

**Step 2.1 — SOP-4: SEO Strategy Generation**
*(Runs on Month 1 = full first build, and on every quarter-boundary month = quarterly re-strategy mode. Skipped on all other months.)*
**Pre-check (mandatory):** Confirm Gate 1 hard gate passed — `reconciliation-summary-{{month_year}}.md` must contain `SOP-4 Cleared`. If not confirmed, do not run this step.
Run: `sop4-task.md`
Mode: pass `first-build` when `{{month_number}} == 1`; pass `quarterly` when `{{quarter_boundary}} == TRUE`. In quarterly mode SOP-4 regenerates from the fresh Phase-1 SOP-1/2/3 data and reconciles against 3 months of history — see sop4-task.md.
Connection: No MCP — reads SOP-1/2/3 output files (plus execution-tracker.md, learnings-log.md, kpi-tracker.md in quarterly mode)
Produces: 11 strategy .md files + HTML report (English + optional secondary language); on Month 1 creates strategy.md + site-intelligence.md + kpi-tracker.md; on a quarter boundary UPDATES strategy.md (merge + changelog) after the Strategy Approval Gate.
Run condition: `{{month_number}} == 1` OR `{{quarter_boundary}} == TRUE`. Otherwise skip — strategy.md and sop4-strategy/ from the last build remain active.

---

### ⏸ STRATEGY APPROVAL GATE (quarter-boundary months only)

*(Runs only when {{quarter_boundary}} == TRUE. On Month 1 and non-boundary months, skip — proceed straight to Phase 3.)*

After SOP-4 quarterly mode produces the reconciled/adjusted strategy (regenerated from fresh data + crossed against 3 months of history):
- Operator reviews the proposed strategy changes (the quarterly reconciliation output).
- Operator approves / adjusts / rejects each change.
- Resume trigger: `Strategy approved for {{domain}} {{month_year}}` → SOP-4 applies the approved changes to strategy.md (merge + changelog); the flow then proceeds to Phase 3.
- strategy.md is NOT updated and content does NOT proceed until this approval returns.

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Update MASTER-CLIENT-STATUS.xlsx: `Quarter-boundary — awaiting strategy approval`

**Operator action:** Review the quarterly strategy update → approve/adjust → trigger `Strategy approved for {{domain}} {{month_year}}`

---

### ═══════════════════════════════════════════════════════════
### PHASE 3: CONTENT (after SOP-4 — strategy files must exist)
### ═══════════════════════════════════════════════════════════

> SOP-5 reads `sop4-strategy/` (P1–P11) and `strategy.md`, so it must run AFTER SOP-4.
> On Month 2+ SOP-4 is skipped, but strategy.md / sop4-strategy/ already exist from Month 1
> (or the last quarterly rebuild), so SOP-5's inputs are satisfied either way.

**Step 3.1 — SOP-5: Monthly Content Plan (S0C)**
Run: S0C step from `sop5-task.md` only
Connection: No MCP — reads strategy files
Produces: content-plan-{{month_year}}.md + content-plan-{{month_year}}.docx
Gate: Content Plan Review (below) → operator confirms before Step 3.2

---

### ⏸ CONTENT PLAN REVIEW (internal gate inside SOP-5)

After S0C produces the content plan:
- Operator shares `content-plan-{{month_year}}.docx` with the reviewer (your client or partner agency; in-house: you review it yourself)
- The reviewer annotates and returns it → operator saves the returned Word file, unchanged, at the CANONICAL INBOUND PATH:
  `clients/{{domain}}/content-plan-{{month_year}}-approved.docx`
  (SOP-5 STEP 4.0 converts it to `content-plan-{{month_year}}-approved.md`; the operator never converts it by hand.
  An edited plan saved directly as `-approved.md` also works.)
- Resume trigger: `Content plan approved for {{domain}}` → SOP-5 STEP 4 hard-reads the -approved file,
  diffs it against the original, applies every change, then begins production.

**Operator action:** Share content plan → receive annotated return → save as `content-plan-{{month_year}}-approved.docx` → trigger `Content plan approved for {{domain}}`

---

**Step 3.2 — SOP-5: Content Production (S1–S6)**
Run: remaining steps from `sop5-task.md`
Connection: No MCP — Claude writes from strategy files
Produces: all content assets in sop5-content/ + content-review-{{month_year}}.docx
Gate: content approval → Gate 2

---

### ⏸ GATE 2 — Content Approval

After SOP-5 content production is complete:
- SOP-5 STEP 6 builds the lean content-review-{{month_year}}.docx
- Operator shares it with the reviewer (your client or partner agency; in-house: you review it yourself)
- The reviewer annotates with approval marks and returns it → operator saves the returned package at
  the CANONICAL INBOUND PATH:
  `clients/{{domain}}/sop5-content/content-review-{{month_year}}-APPROVED.<ext>`
  (`<ext>` = .docx, .html, or .md — whatever the operator received back)
- Optional approval window (`{{approval_window_days}}` in `business-profile.md`; `off` by default; never in `in-house` mode): when it is a number and this client was told the rule in advance (an active row in `client-commitments.md` dated on or before the send date), SOP-5 GATE 2 records the send date and the deadline on the tracker line. No reply at all by the deadline → the operator may use the silent-approval route in SOP-5 STEP 7. A piece with an open client question is never approved by silence. The run still waits for the operator's resume phrase; nothing proceeds on its own.
- Resume trigger: `Resume content approval for {{domain}} {{month_year}}` → SOP-5 STEP 7 reads the
  -APPROVED package, applies any revisions, and writes each approved piece into sop5-content/approved/
  with the SOP-6 filename contract + APPROVED header. The operator no longer hand-populates approved/.

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Update MASTER-CLIENT-STATUS.xlsx: `Gate 2 — awaiting content approval`

**Operator action:** Share content review doc → receive approved/marked return (or, with an approval window and no reply by the deadline, use the SOP-5 STEP 7 silent-approval route) → save as `content-review-{{month_year}}-APPROVED.<ext>` → trigger `Resume content approval for {{domain}} {{month_year}}`

---

### ═══════════════════════════════════════════════════════════
### PHASE 4: EXECUTION (mid-month, after Gate 2)
### ═══════════════════════════════════════════════════════════

**Step 4.1 — SOP-6: Execution**
Run: `sop6-task.md`
Mode: **automated** when `{{cms}}` = `wordpress` and Respira is connected (Respira MCP works directly on the LIVE WordPress install); **manual** for any other website, or when the operator chooses it because Respira isn't connected (SOP-6 asks).
Files: the local playbook folder.
Produces (automated): new content built as DRAFTS ON LIVE (new pages E1b, posts E2); changes to published pages prepared on Respira copies (E1a refreshes, E3 homepage, internal links) or as change-lists (E4), plus schema (E5) and llms.txt (E6). Nothing is public until E8; nothing is written to a live original; every change is snapshot-backed and reversible via per-snapshot restore. No staging clone, no site copy, no migration.
Produces (manual): a change list (`change-list-{{month_year}}.md`) with the exact approved text for the operator or the site's web person to apply. Claude writes nothing to the website.
Gate: automated → E7 draft review → Gate 3; manual → Gate 3M (the operator confirms what was applied) → E8.5 live verification

---

### ⏸ GATE 3 — Draft Review & Approval (E7)

After E1–E6 build the drafts (new content as drafts on live; changes to published pages prepared on Respira copies or as change-lists) — nothing public yet:
- Operator runs the E7 review IN CHAT (never site-by-site): for each item Claude returns a preview URL + screenshot (new drafts, copies of published pages) or a change-list (E4 batch meta), with the E7 design-check numbers; the operator marks approve / needs-changes per item.
- Operator returns the APPROVED list (`{{publish_list}}`) — the exact new drafts to publish and the copies / meta changes to go live.
- E8 (Go-Live, sop6 E1c): each change to a published page is on a Respira copy and goes live by approval — an approval link the operator opens on any device, or the operator's chat "approve" naming the pages (after seeing each preview), after which Claude runs the approval. Approval keeps the post ID and URL; Claude reads the title and SEO fields back. Brand-new pages and posts are published in place. Auto-snapshot-backed; every cache layer is purged afterwards. No staging clone and no site copy — Respira works directly on the live install; rollback is per-snapshot restore.
- E8.5 runs the BLOCKING live-domain verification + the site-level scrub on the PRODUCTION domain (indexability, robots.txt incl. the AI-crawler allow-list, schema @id/url on production, /llms.txt at the no-slash URL). Any failure keeps the run INCOMPLETE.
- E9 compiles the work log.

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Update MASTER-CLIENT-STATUS.xlsx: `Gate 3 — draft review`

**Operator action:** Review draft previews / change-lists in chat → return the APPROVED list → E8 publishes + applies, E8.5 verifies, E9 compiles

### ⏸ GATE 3M — Manual Apply & Confirm (SOP-6 manual mode)

Replaces Gate 3 when SOP-6 runs in manual mode (any website that is not WordPress with Respira):
- SOP-6 M1 delivers `change-list-{{month_year}}.md` — the exact approved text per item (IDs M-01, M-02 …).
- The operator (or the site's web person) applies the items, then replies `Manual changes applied for {{domain}} {{month_year}}: [IDs or all]`.
- SOP-6 M3 marks the applied items, runs E8.5 on them (including the "approved text is live" check), and carries unapplied items to next month.
- E9 compiles the work log.

Update MASTER-CLIENT-STATUS.xlsx: `Gate 3M — change list with operator`

**Operator action:** Apply the change list → reply with the applied IDs → E8.5 verifies, E9 compiles

---

### ═══════════════════════════════════════════════════════════
### PHASE 5: REPORTING (end of month)
### ═══════════════════════════════════════════════════════════

**⟳ MONTH 1 AND QUARTER-BOUNDARY MONTHS (Step 1.0 ran this cycle):** SKIP Steps 5.1 (SOP-1) and 5.2 (SOP-2) — the full SOP-1 audit and SOP-2 already ran in Phase 1 this month, and SOP-7 pulls its own report-month metrics live (it reads BASELINE + trackers + live DataForSEO/GA4/GSC/GBP, never sop1-dfso/ or sop2-analytics/). Run only Step 5.3 (SOP-7). On all other months, run 5.1 → 5.2 → 5.3 as normal.

**Step 5.1 — SOP-1: DataForSEO Data Collection (monthly metrics only)**
Run: `sop1-task.md` (P1, P2A/2B, P4, P7 — targeted metrics re-run, not full audit)
Connection: DataForSEO MCP
Note: Month 2+ runs only the metrics-relevant prompts (domain health, keywords, backlinks, local).
Full audit (all 9 prompts including technical and content analysis) runs in Phase 1 (Step 1.0)
on Month 1 and on quarter-boundary months.
Produces: updated sop1-dfso/ files

**Step 5.2 — SOP-2: Analytics & Search Console Collection**
Run: `sop2-task.md`
Connection: Google-data connection per `connectors.md` (GA4 W1–W4, GSC W5–W8, GBP W9–W11) + DataForSEO (W8 on-page signals, W12 AI-visibility)
Produces: updated sop2-analytics/ files

**Step 5.3 — SOP-7: Monthly Reporting**
Run: `sop7-task.md`
Connection: DataForSEO (R1, VG, and AT when `{{pkg.ai_tracked_questions}}` = yes) + Google-data connection per `connectors.md` (R2 GA4, R3 GSC, R4 GBP, VG) + no MCP (A0/R5/LL/MS/R6a/R6b)
Produces: self-contained white-label HTML report
Month 1 skip: R2, R3, DD, R4 skipped — kickoff report format used

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Update MASTER-CLIENT-STATUS.xlsx: `Month {{month_number}} report delivered — {{report_month}}`

**Operator action:** Review report (open it once on desktop and once on a phone) → send the HTML file as it is, or print it to PDF first when the agency file says `pdf` → send it: to the partner agency (`agency-white-label`), to your client (`direct`), or keep it / share it with your team (`in-house`)

---

## FULL SEQUENCE DIAGRAM

```
client-onboarding.md confirmed
 │
 ▼
 ┌─────────────────────────────────────────────────────────┐
 │              PHASE 1: DATA COLLECTION                    │
 │                    SOP-3 (S0–S4)                        │
 └──────────────────────────┬──────────────────────────────┘
                            │
              ⏸ GATE 1 — Data Validation
       Operator shares → reviewer returns → saved as
       data-validation-{{month_year}}-APPROVED.docx → S5B
       ⛔ Hard file check: reconciliation-summary
          must contain "SOP-4 Cleared" before Phase 2
                            │
 ┌──────────────────────────▼──────────────────────────────┐
 │                 PHASE 2: STRATEGY                       │
 │               SOP-4 (Month 1 first-build;               │
 │              quarterly mode months 4/7/10…)             │
 └──────────────────────────┬──────────────────────────────┘
                            │
 ┌──────────────────────────▼──────────────────────────────┐
 │                  PHASE 3: CONTENT                       │
 │   SOP-5 S0C (plan) → ⏸ plan review → SOP-5 S1–S6       │
 │   (reads sop4-strategy/ — always runs AFTER SOP-4)      │
 └──────────────────────────┬──────────────────────────────┘
                            │
              ⏸ GATE 2 — Content Approval
       Operator shares → reviewer returns → saved as
       content-review-{{month_year}}-APPROVED.<ext> →
       STEP 7 populates sop5-content/approved/
                            │
 ┌──────────────────────────▼──────────────────────────────┐
 │           PHASE 4: EXECUTION (mid-month)                │
 │    SOP-6 E0–E6 (drafts) → GATE 3 → E8 publish → E9    │
 └──────────────────────────┬──────────────────────────────┘
                            │
              ⏸ GATE 3 — Draft Review (E7)
         Operator reviews draft previews → returns approved list → E8 publishes
         (manual mode: change list → ⏸ GATE 3M → E8.5 verifies → E9)
                            │
 ┌──────────────────────────▼──────────────────────────────┐
 │              PHASE 5: REPORTING (end of month)          │
 │              SOP-1 (metrics) → SOP-2 → SOP-7           │
 └──────────────────────────┬──────────────────────────────┘
                            │
             Report sent (agency, client or in-house)
                            │
              MONTH COMPLETE — schedule next month
```

**Quarter-boundary variation ({{quarter_boundary}} == TRUE, months 4/7/10…):** Phase 1 also runs full SOP-1 + SOP-2 before SOP-3; Phase 2 runs SOP-4 in quarterly mode; a ⏸ Strategy Approval Gate follows Phase 2 before Phase 3; Phase 5 skips SOP-1/SOP-2. All other phases and gates are identical to the diagram above.

**First-run variation (Month 1):** Phase 1 also runs full SOP-1 + SOP-2 before SOP-3 (Step 1.0), and SOP-1 writes the permanent BASELINE-SNAPSHOT.md; Phase 5 then skips SOP-1/SOP-2. Everything else follows the diagram above.

---

## MONTH 1 vs MONTH 2+ DIFFERENCES

| Step | Month 1 | Month 2+ |
|---|---|---|
| Brand voice card | Created + approved at onboarding (STEP 4); S0A/S0B/Gate S0 only as fallback if missing | Skip — card exists; refined via SOP-5 STEP 7 feedback capture |
| SOP-4 strategy | Full 11-prompt run + living memory files | Skip — EXCEPT quarter-boundary months (4, 7, 10…): quarterly re-strategy (regenerate + reconcile) |
| SOP-3 scope | Full S0–S5B including data validation | S0–S4 only — no full data validation — EXCEPT quarter-boundary months (4, 7, 10…): full S0–S5B incl. Gate-1 data validation, like Month 1 (produces the reconciliation-summary the quarterly SOP-4 requires) |
| SOP-7 format | Kickoff Report (sections listed in sop7-task.md STEP 12) | Standard Report (sections listed in sop7-task.md STEP 12) |
| SOP-7 R2/R3/DD/R4 | Skipped — no data yet | Run normally |
| kpi-tracker.md | Created from baseline | New row added |
| strategy.md | Created | Read only — updated at each quarter boundary via SOP-4 quarterly mode + Strategy Approval Gate |
| site-intelligence.md | Created | Appended monthly |
| SOP-1 scope | Full 9-prompt baseline run, plus full SOP-2, at the start of the cycle (Phase 1, Step 1.0); writes BASELINE-SNAPSHOT.md | Targeted metrics re-run (4–5 prompts) — EXCEPT quarter-boundary months: full audit in Phase 1 |

---

## GATE MANAGEMENT

Gates are pause points where the system waits for operator or client action.
The system does not time out — it waits indefinitely until the operator triggers the next step.

**Triggering continuation after a gate:**
- After Gate 1: `Resume data validation for {{domain}} {{month_year}}` — runs SOP-3 S5B, reads `data-validation-{{month_year}}-APPROVED.docx`
- After content plan review: `Content plan approved for {{domain}}` — runs SOP-5 STEP 4, reads `content-plan-{{month_year}}-approved.md`
- After Gate 2: `Resume content approval for {{domain}} {{month_year}}` — runs SOP-5 STEP 7, reads `content-review-{{month_year}}-APPROVED.<ext>` and populates sop5-content/approved/
- After Gate 3: `Publish list confirmed for {{domain}}: [list]`
- After Gate 3M (SOP-6 manual mode): `Manual changes applied for {{domain}} {{month_year}}: [IDs or all]` — runs SOP-6 M3 (records the applied items, then E8.5 live verification). There is no inbound file: the reply itself lists the applied items.

Every resume trigger reads its gate's canonical inbound file (see the SYSTEM FILES / DEPENDENCIES
table). If that file is absent, the resuming step hard-stops and tells the operator where to save it —
it never proceeds from the un-annotated outbound document or assumes a folder was hand-populated.

**If a gate is stuck (client unresponsive):**
- After 5 business days with no response: notify the operator
- After 10 business days: flag in MASTER-CLIENT-STATUS.xlsx as `BLOCKED — gate [n] unresponsive`
- Do not skip gates or proceed without confirmation

---

## ERROR HANDLING

**If any SOP task fails mid-run:**
- Stop the sequence at the failed step
- Log the failure in system-improvement-log.md
- Notify operator with: which step failed, error details, recommended action, and the exact restart phrase below
- Do not attempt to automatically resume — operator must confirm restart

**Restarting after a stop:** the operator fixes the cause named in the message, then types
`Run master-runner.md for {{domain}} from Step <n.n>` (the failed step, for example `from Step 3.2`). master-runner
does not add a second `CYCLE STARTED` line, checks that the files of the steps before Step <n.n> exist, and
continues from that step with the same gates. It never re-runs a step whose gate has already been passed. If an
earlier step's files are missing, it names them and stops.

**Restarting inside an SOP.** When the stop happened inside an SOP, the restart phrase names that SOP's step. The
SOP first reads its own file records and skips every item they show as done (SOP-6: `session-manifest.md`,
`publish-log.md`, `work-log-entries.md` and the Respira snapshots; SOP-1: the files marked PARTIAL; every SOP: `clients/{{domain}}/cycle-log.md`
and its own output files). States that count as done: `published-live`, `live-verified`, `applied-by-operator`, or a data
call whose result is saved. The skip relies only on these files, never on chat history. If a step's record is unclear
or missing, ask the operator instead of redoing it. Tell the operator what was skipped.

**A new task, or a chat that got too long.** A long run can reach the chat's length limit, and the operator may carry
on in a new task. In a new task, read `clients/{{domain}}/cycle-log.md`, `CLIENT-RULES-AND-DECISIONS.md` and the status
tracker before asking anything, never ask again for an answer already recorded there, and give the operator the exact
restart phrase for the step where the run stopped. If the operator asks "Where did <domain>'s run stop?", answer from
those files.

**If the linked computer can't be reached mid-run** (it went to sleep or offline, or the Claude desktop app closed; file calls fail, for example with a 502 error, or the computer shows as "Asleep or app closed"):
- Stop at the current step. Write nothing from memory, and never mark a step done whose result was not saved to its file
- Tell the operator: wake the computer, open the Claude desktop app, wait until the computer shows as connected, then tell Claude to carry on or type the restart phrase
- On return, re-read the files first (the cycle log, the SOP's own records and its output files) and continue from the last saved step, as in "Restarting inside an SOP". Never repeat a change that is already recorded

**If the Respira connection drops during SOP-6:**
- Save publish-log entries completed so far
- Stop at the current E-step
- Notify operator: which E-step was in progress, and what is published-live vs still draft-on-live
- Resume from the stopped step only — do not restart from E0. Respira works direct-on-live with every write snapshot-backed, so a dropped connection leaves no half-migrated state — the last snapshot is the recovery point.

**If a data source returns no data:**
- Follow the fallback logic in the relevant task file
- Create PENDING placeholder files as instructed
- Continue the sequence — do not block on missing data
- PENDING sections appear in the final report with appropriate notes

---

## CORRECTION PROPAGATION (MANDATORY)

When any run finds a claim in an already-produced file false — a wrong metric, a page reported done/live that is not, a mis-recorded keyword/competitor/schema, a schema marked present that is absent — logging it is not enough. Correct it everywhere it was propagated, in the same run that found it.

1. Identify derived files: strategy.md, sop4-strategy/ P-files, kpi-tracker.md, execution-tracker.md, the delivered SOP-7 report for the affected month, MASTER-CLIENT-STATUS.xlsx.
2. Patch each (following Backup & retention first). Mark each line [CORRECTED {{snapshot_date}}: was <old>, now <new> — reason].
3. Log the propagation in system-improvement-log.md: the false claim, every file patched, the corrected value.
4. If a delivered report is affected, flag it for re-issue in the operator notification — a wrong client-delivered figure is not closed by a log line.

Precedent: SOP-7 STEP 7.5 (VG) already overwrites metrics in-run on a verification mismatch. This generalises that to any prior claim, across files.

## SKIPPED / MISSED MONTH HANDLING

A skipped month = a calendar month where no full cycle ran (client paused, capacity, onboarding delay) — distinct from the Month-1-vs-2+ gates. Detect at run start: if the prior month's SOP-7 report (`sop7-reports/{{prev_month_year}}/`) does not exist AND {{month_number}} > 1, a month was skipped.

When detected:
1. Do NOT treat this run as the missed month. Keep {{month_number}} on the true elapsed count (SOP-4 auto-calculate) — never renumber to hide the gap.
2. Carry forward content-plan items that were planned-but-not-produced (check execution-tracker.md / the last content-plan-*-approved) into this month's plan, marked [carried forward from {{skipped_month}}].
3. Record the skip in system-improvement-log.md and in the SOP-7 report narrative.
4. Do not fabricate metrics for the skipped month. Recover the delta against the missing month from historical_rank_overview where the series carries that month (SOP-7 R1 CALL 7, skipped-month recovery) — label it "recovered from historical_rank_overview". Only where the history lacks the month too is the delta written "— (prior month not run — no comparison)".

---

## SCHEDULING

Set up once for all clients in `START-HERE.md` Stage 7: Claude creates the three tasks with its scheduling tool
(needs this computer, working folder = the playbook folder, automatic approval), and the operator allows folder
access once for each task on the **Scheduled** page and turns on **Automatically approve** in its settings if it
is not already on. Fallback: create the task on the **Scheduled** page, or type `/schedule`.
Claude offers hourly, daily, weekly, weekdays or manual schedules — there is no monthly option — so the monthly
run is a **weekly** task with a "not started yet" guard. "Active client folders" = every folder in `clients/` except
`agencies/`, folders whose name starts with `_`, and folders without `client-onboarding.md` (forms saved, not
onboarded yet). Clients whose Current Status in `clients/MASTER-CLIENT-STATUS.xlsx` is `Paused` are skipped too
(see PAUSING A CLIENT).

| Scheduled task | Frequency | What it does |
|---|---|---|
| SEO monthly run | Weekly | For each active client folder (one at a time, alphabetical): if `clients/<domain>/cycle-log.md` has no `CYCLE STARTED — <this month-year>` line and no earlier cycle of that client is still open (see "Open cycle" below), run master-runner.md for that client; otherwise skip it and say why. |
| SEO weekly pulse | Weekly | Run pulse-check-task.md for each active client folder. |
| SEO weekly intel scan | Weekly | Run weekly-intel-scan-task.md. |

**Run record (what the guard checks).** At START, master-runner appends `CYCLE STARTED — {{month_year}} — {{snapshot_date}}`
to `clients/{{domain}}/cycle-log.md`. The weekly task starts a client's cycle whenever this month's line is missing,
whatever the date: a missed week delays the run, it never skips the month. A cycle started by hand
(`Run master-runner.md for {{domain}}`) writes the same line, so the schedule never starts it twice.

**Open cycle (one cycle at a time for each client).** A cycle is open from its `CYCLE STARTED` line until its SOP-7 report file exists (`sop7-reports/<month-year>/{{domain}}-seo-[kickoff/report]-<month-year>.html`). While a client's earlier cycle is open, neither the weekly task nor a run started by hand starts a new one. The open cycle is finished first, and every step of it, SOP-7 included, keeps that cycle's `{{month_year}}` even when the calendar has moved into the next month. The weekly task skips such a client and says "<domain>: the <month-year> cycle is still open (stopped at <last recorded step>)". To give up an open cycle that will not be finished, the operator types `Close cycle for {{domain}} <month-year>`: Claude appends `CYCLE CLOSED — <month-year> — {{snapshot_date}} — not completed` to the cycle log and changes nothing else. The next run then starts the current month, and SKIPPED / MISSED MONTH HANDLING applies to the unfinished month.

Scheduled tasks run in the cloud and reach the local playbook folder through the Claude desktop app, so the computer must be on, online and running the app at the scheduled time; each task needs the playbook folder as its working folder, with access allowed once on the **Scheduled** page (START-HERE Stage 7). A run that could not reach the folder changes nothing, even if it shows as finished; the monthly run picks the client up the next week.

The quarterly strategy review is not a separate scheduled task. The monthly run auto-detects a quarter-boundary month ({{month_number}} > 1 AND ({{month_number}} − 1) mod 3 == 0 → months 4, 7, 10…) and runs the quarterly re-strategy inline (full SOP-1/2/3 in Phase 1 → SOP-4 quarterly mode → Strategy Approval Gate).

The monthly run covers the full 5-phase sequence. It will pause at each gate and resume
when the operator confirms. The full cycle typically spans 3–4 weeks across a calendar month.

---

## MULTI-CLIENT OPERATION

When multiple clients are on the same schedule:
- Claude runs clients sequentially, not in parallel
- Order: alphabetical by domain by default
- To reprioritise: `Run master-runner.md for {{domain}} next`
- Gates are independent per client — approving one client's gate does not affect others

---

## PAUSING A CLIENT

- `Pause {{domain}}`: set the client's Current Status in MASTER-CLIENT-STATUS.xlsx to exactly `Paused` (nothing
  else in the cell; lock handling applies) and append `PAUSED — {{snapshot_date}}` to `clients/{{domain}}/cycle-log.md`.
  Every schedule then skips the client. A gate that is already waiting stays as it is; nothing is cancelled or
  deleted. If the operator answers that gate while the client is paused, the step runs and updates Current Status
  as usual, which ends the pause; type `Pause {{domain}}` again to keep the client paused.
- `Resume {{domain}}`: set Current Status to exactly `Active` and append `RESUMED — {{snapshot_date}}` to the cycle
  log. The next monthly run starts this month's cycle if it has not started; months missed while paused are
  handled by SKIPPED / MISSED MONTH HANDLING.
- `Run master-runner.md for {{domain}}` on a paused client stops at START and asks the operator to resume it first.

---

## FIRST RUN CHECKLIST (new client onboarding)

Before the first `master-runner.md` run for a new client, confirm:

- [ ] `onboarding-task.md` completed — client-onboarding.md populated
- [ ] Agency file exists: `clients/agencies/agency-{{agency_id}}.md`
- [ ] Agency logo saved in `clients/agencies/` under the file name given in the agency file (`{{agency_logo}}`), or the agency file says `none`
- [ ] Client folder created: `clients/{{domain}}/`
- [ ] All expected subfolders created by onboarding-task.md
- [ ] `{{cms}}` set in client-onboarding.md. WordPress with automated execution: Respira MCP connected and pointed at the live {{domain}} install (any other website: SOP-6 runs in manual mode)
- [ ] WordPress with automated execution: design profile `clients/{{domain}}/site-formatting-{{domain}}.md` built from at least 2 operator-approved pages and operator-verified (onboarding STEP 4B), or listed as an outstanding item (it holds SOP-6 page builds only)
- [ ] Google-data connection per `connectors.md` connected; this client's GA4 property ID / Search Console property string / GBP location ID (local clients) appear in its account list and match client-onboarding.md
- [ ] DataForSEO MCP active and connection verified
- [ ] Row added to MASTER-CLIENT-STATUS.xlsx

If all items confirmed: type `Run master-runner.md for {{domain}}` to begin (or let the `SEO monthly run` schedule start it). The first run collects the full SOP-1 and SOP-2 baseline before the audit, so no SOP is ever run by hand to get started.

---

*master-runner.md — Ranktiva SEO Playbook — Base v1.0*

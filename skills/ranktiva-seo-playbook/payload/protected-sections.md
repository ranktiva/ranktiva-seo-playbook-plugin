# protected-sections.md
### Ranktiva SEO Playbook — Protected Sections Registry
### Version: Base v1.0

> **What this file is.** The list of safety-critical text in the playbook: approval gates, resume
> phrases, HARD STOP lines, mandatory checks (⛔), and whole sections that hold guardrails and
> data-integrity rules. `playbook-change-task.md` checks every change against this list.
>
> - A change that touches anything here is a **protected change**.
> - Changes you or the intel review suggest can only be **proposed** (saved to `_proposals/`), never applied.
> - Official update packs may change protected text, but only after you type the confirmation
>   `I confirm this changes a safety gate`, and the pack must update this registry in the same pack.
> - Never edit this file by hand. The playbook's change tool reads it; a hand edit makes every later check unreliable.
>
> **Columns:** kind (`line` = an exact line, `phrase` = exact words anywhere, `section` = a whole
> section from its heading to the next heading of the same level, `file` = the whole file), file,
> expected count, section fingerprint, and the exact text.

## Registry

~~~~~~registry
line	START-HERE.md	1	-	| `tools/playbook_tool.py` not found | **HARD STOP.** "The playbook's change tool is missing, so I can't safely make any change. Copy the `tools` folder from your original playbook download back into this folder (same place, same name), then type **continue setup**." | stage `IN PROGRESS` |
line	START-HERE.md	1	-	| Python is not available, or Claude can't run commands in this folder | **HARD STOP.** "I can't run the playbook's change tool here. Please check: (1) the Claude desktop app is open and up to date; (2) this task runs inside the project connected to your playbook folder (Stage 1b); (3) start a new task in that project and type **continue setup**. If it still fails, share the exact message I show you in the Ranktiva Community (members) or as a GitHub issue (github.com/ranktiva/ranktiva-seo-playbook/issues). Setup can't continue without it, because every setup choice is saved through this tool." Show the exact error text. | stage `IN PROGRESS` |
phrase	START-HERE.md	7	-	continue setup
line	TEMPLATE-client-onboarding.md	1	-	> ⛔ **DO NOT PRE-FILL THESE.**
line	TEMPLATE-site-formatting.md	1	-	# If found → HARD STOP.
line	TEMPLATE-site-formatting.md	1	-	noindex_check_required: true      # Claude reads robots meta after every page creation; noindex → HARD STOP
line	TEMPLATE-site-formatting.md	1	-	h1_assertion_required: true       # Exactly one H1 per page; zero or 2+ → HARD STOP
line	connectors.md	1	-	`{{google_data_connector}}` is set in `business-profile.md`. **Version 1.0 ships one adapter: `windsor`** (`connectors/windsor.md`). If the value names an adapter file that does not exist → **HARD STOP** and tell the operator.
line	connectors.md	1	-	**One connection serves every client.** Every data call MUST pass this client's identifier for that source. A call without it can silently return another client's data, or all clients' data summed together. A call whose returned rows carry a different account/property than the one requested is a **HARD STOP**.
line	create-overlay-task.md	1	-	- adds, removes or changes a gate (⏸), a resume phrase, a mandatory check (⛔) or a HARD STOP. If an
line	create-overlay-task.md	1	-	Used by: <the later step that reads it, and how>. <Never a HARD STOP.>
line	master-runner.md	1	-	PACKAGE: {{package}} (a package name from packages.md — its values load as {{pkg.*}}; HARD STOP if not found there)
line	master-runner.md	1	-	**HARD STOP** (before the first SOP): a pack folder the run needs, or any of its three files, is missing;
line	master-runner.md	1	-	gate, HARD STOP, data-integrity, white-label, package or language-pack rule. **HARD STOP** if
line	master-runner.md	1	-	**⛔ CLIENT-RULES PRELOAD (mandatory — before any content SOP produces anything).** Every content SOP
line	master-runner.md	1	-	### ⏸ GATE 1 — Data Validation Document
line	master-runner.md	1	-	**⛔ HARD GATE — S5B MUST BE CONFIRMED BEFORE SOP-4 RUNS**
line	master-runner.md	1	-	### ⏸ STRATEGY APPROVAL GATE (quarter-boundary months only)
line	master-runner.md	1	-	### ⏸ CONTENT PLAN REVIEW (internal gate inside SOP-5)
line	master-runner.md	1	-	### ⏸ GATE 2 — Content Approval
line	master-runner.md	1	-	### ⏸ GATE 3 — Draft Review & Approval (E7)
line	master-runner.md	1	-	### ⏸ GATE 3M — Manual Apply & Confirm (SOP-6 manual mode)
line	master-runner.md	1	-	⏸ GATE 1 — Data Validation
line	master-runner.md	1	-	⛔ Hard file check: reconciliation-summary
line	master-runner.md	1	-	│   SOP-5 S0C (plan) → ⏸ plan review → SOP-5 S1–S6       │
line	master-runner.md	1	-	⏸ GATE 2 — Content Approval
line	master-runner.md	1	-	⏸ GATE 3 — Draft Review (E7)
line	master-runner.md	1	-	(manual mode: change list → ⏸ GATE 3M → E8.5 verifies → E9)
line	master-runner.md	1	-	**Quarter-boundary variation ({{quarter_boundary}} == TRUE, months 4/7/10…):** Phase 1 also runs full SOP-1 + SOP-2 before SOP-3; Phase 2 runs SOP-4 in quarterly mode; a ⏸ Strategy Approval Gate follows Phase 2 before Phase 3; Phase 5 skips SOP-1/SOP-2. All other phases and gates are identical to the diagram above.
phrase	master-runner.md	4	-	Resume data validation for {{domain}} {{month_year}}
phrase	master-runner.md	4	-	Resume content approval for {{domain}} {{month_year}}
phrase	master-runner.md	2	-	Strategy approved for {{domain}} {{month_year}}
phrase	master-runner.md	4	-	Content plan approved for {{domain}}
phrase	master-runner.md	1	-	Publish list confirmed for {{domain}}
phrase	master-runner.md	3	-	Manual changes applied for {{domain}} {{month_year}}
line	onboarding-task.md	1	-	**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.
line	onboarding-task.md	1	-	| `{{language_pack}}` | Form 2 | Section B — `en` or the business's `{{secondary_language}}`; HARD STOP if `language-packs/<code>/` is missing |
line	onboarding-task.md	1	-	| `{{site_type}}` | Form 2 | Section B — default from `{{business_type}}` (local service → `local-service`, otherwise `none`); HARD STOP if set and `overlays/<site_type>/overlay.md` is missing |
line	onboarding-task.md	1	-	| `{{package}}` | Form 2 | Section C — must exactly match a package name in packages.md (HARD STOP if not) |
line	packages.md	1	-	- **No match → HARD STOP.** Report: "Package '{{package}}' is not defined in packages.md. Add it there, or correct the client's package name." Do not guess and do not fall back to another package.
line	pulse-check-task.md	1	-	**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.
line	sop1-task.md	1	-	**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.
line	sop1-task.md	1	-	| `{{package}}` | Package name — load its `{{pkg.*}}` values from packages.md (HARD STOP if not found); sets the crawl cap and link-prospecting scope |
line	sop1-task.md	1	-	**OVERLAY HOOK `H1-research` (site type — research seeds, SERP features):** if `{{site_type}}` ≠ `none`, read section `H1-research` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.
line	sop1-task.md	1	-	**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.
line	sop1-task.md	1	-	# ⛔ DO NOT OVERWRITE — this is the permanent engagement baseline
line	sop2-task.md	1	-	**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.
line	sop2-task.md	1	-	**MULTI-CLIENT WARNING:** One Google-data connection serves every client. Every call MUST carry this client's exact identifier, as the adapter file specifies: every GA4 call passes `{{ga4_property_id}}`, every GSC call passes `{{gsc_site_url}}`, every GBP call passes `{{gbp_location_id}}` — exactly one identifier per call. Never run a query without its identifier: on the v1.0 connection an omitted identifier returns **all clients' data**, silently. If returned rows carry a different account/property than the one requested → HARD STOP.
line	sop2-task.md	1	-	**OVERLAY HOOK `H2-analytics` (site type — analytics and KPI pulls):** if `{{site_type}}` ≠ `none`, read section `H2-analytics` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.
line	sop2-task.md	1	-	**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.
line	sop3-task.md	1	-	**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.
line	sop3-task.md	1	-	**OVERLAY HOOK `H3-audit` (site type — audit checks):** if `{{site_type}}` ≠ `none`, read section `H3-audit` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.
line	sop3-task.md	1	-	**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.
line	sop3-task.md	1	-	writing-standards.md. A missing label → HARD STOP naming the key.
line	sop3-task.md	1	-	## ⏸ GATE 1 — SYSTEM PAUSE
line	sop3-task.md	1	-	**⏸ GATE 1 — {{client_name}} ({{domain}})**
line	sop3-task.md	1	-	**⛔ MANDATORY GATE CHECK — before reconciling:**
phrase	sop3-task.md	3	-	Resume data validation for {{domain}} {{month_year}}
line	sop4-task.md	1	-	**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.
line	sop4-task.md	1	-	**⛔ HARD STOP — Gate 1 enforcement (run this check before anything else):**
line	sop4-task.md	1	-	**⛔ FIRST — read the client's standing rules and inputs (mandatory, before producing anything).**
line	sop4-task.md	1	-	| `{{package}}` → `{{pkg.*}}` | P3, P6, P8, P9, P10 scope calibration — values from packages.md (HARD STOP if the package is not found) |
line	sop4-task.md	1	-	opens in `{{report_language}}`. Load `language-packs/{{report_l2}}/` (locale, labels, writing-standards); missing → HARD STOP.
line	sop4-task.md	1	-	**OVERLAY HOOK `H4-strategy` (site type — strategy architecture):** if `{{site_type}}` ≠ `none`, read section `H4-strategy` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.
line	sop4-task.md	1	-	**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.
line	sop4-task.md	1	-	⛔ COMPETITOR BENCHMARKING RULE — apply before building the table:
line	sop4-task.md	1	-	⛔ HEADING HIERARCHY RULE — apply before building the fixes table:
line	sop4-task.md	1	-	⛔ PRODUCT PAGE RULE — apply if the client has eCommerce or product pages:
line	sop4-task.md	1	-	⛔ COMPETITOR BENCHMARKING RULE — apply the same exclusion logic used in P2:
phrase	sop4-task.md	3	-	Strategy approved for {{domain}} {{month_year}}
line	sop5-task.md	1	-	**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.
line	sop5-task.md	1	-	must be present in the playbook folder. Missing pack → HARD STOP (master-runner → LANGUAGE PACKS & OVERLAYS).
line	sop5-task.md	1	-	**⛔ FIRST — read the client's standing rules and inputs (mandatory, before producing anything).**
line	sop5-task.md	1	-	| `{{package}}` → `{{pkg.*}}` | S0C, S1A, S2A, S3A, S4A, S5A, S6A — values from packages.md (HARD STOP if the package is not found) |
line	sop5-task.md	1	-	**OVERLAY HOOK `H5-content` (site type — content types):** if `{{site_type}}` ≠ `none`, read section `H5-content` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.
line	sop5-task.md	1	-	**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.
line	sop5-task.md	1	-	## ⏸ GATE S0 — BRAND VOICE APPROVAL (fallback — only when brand-voice-card.md was missing)
line	sop5-task.md	1	-	**⏸ GATE S0 — Brand Voice — {{client_name}} ({{domain}})**
line	sop5-task.md	1	-	## ⏸ CONTENT PLAN REVIEW GATE
line	sop5-task.md	1	-	⛔ MANDATORY GATE CHECK — before writing a single word:
line	sop5-task.md	1	-	## ⏸ GATE 2 — CLIENT CONTENT APPROVAL
line	sop5-task.md	1	-	**⏸ GATE 2 — Content Approval — {{client_name}} ({{domain}}) — {{month_year}}**
line	sop5-task.md	1	-	**⛔ MANDATORY GATE CHECK — before doing anything else:**
phrase	sop5-task.md	2	-	Resume content approval for {{domain}} {{month_year}}
phrase	sop5-task.md	1	-	Content plan approved for {{domain}}
line	sop6-task.md	1	-	**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.
line	sop6-task.md	1	-	**⛔ FIRST — read the client's standing rules and inputs (mandatory, before building or publishing anything).**
line	sop6-task.md	1	-	Confirm all FOUR record files now exist on disk in `clients/{{domain}}/sop6-execution/{{month_year}}/`: `staging-notes.md`, `session-manifest.md`, `open-items.md`, `publish-log.md`. If any is missing after the create steps above → **HARD STOP.** Re-create the missing file(s) and re-assert. Do not enter the E1–E6 content loop until all four exist. (A past incident showed that an execution folder can be left empty; this gate prevents that.)
line	sop6-task.md	1	-	**OVERLAY HOOK `H6-execution` (site type — execution specifics):** if `{{site_type}}` ≠ `none`, read section `H6-execution` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.
line	sop6-task.md	1	-	**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.
line	sop6-task.md	1	-	## MANUAL MODE — change list for any website (M1 → ⏸ GATE 3M → E8.5 → E9)
line	sop6-task.md	1	-	### ⏸ GATE 3M — MANUAL APPLY & CONFIRM
line	sop6-task.md	1	-	**⏸ GATE 3M — Change list ready — {{client_name}} ({{domain}}) — {{month_year}}**
line	sop6-task.md	1	-	scan every @id/url/sameAs/mainEntityOfPage — HARD STOP if any carries a staging/non-production
line	sop6-task.md	1	-	(respira_add_html; production-domain guard HARD STOP; head add-on is manual).
line	sop6-task.md	1	-	STEP 2 — PRODUCTION-DOMAIN GUARD (HARD STOP — run before any write)
line	sop6-task.md	1	-	{{domain}}): HARD STOP — rewrite it to https://{{domain}}/… and notify the operator. The
line	sop6-task.md	1	-	## ⏸ GATE 3 — DRAFT REVIEW & APPROVAL (E7)
line	sop6-task.md	1	-	**⏸ GATE 3 — E7 Draft Review — {{client_name}} ({{domain}})**
line	sop6-task.md	1	-	Assert each file below exists on disk AND is non-empty in `clients/{{domain}}/sop6-execution/{{month_year}}/`. Any missing or empty file → **HARD STOP**: report the run INCOMPLETE to the operator, name the missing/empty file, and do NOT hand off to SOP-7.
line	sop6-task.md	1	-	- [ ] `publish-log.md` — exists AND non-empty: one row per delivered item (State `draft-on-live`/`published-live`/`live-verified`), OR the explicit "No items built this cycle" line. A draft-only cycle (drafts built and previewed but not yet published at E8) STILL requires this file populated with `draft-on-live` rows — its absence/emptiness is a HARD STOP, not an acceptable end state (a past incident showed that a cycle can otherwise end with no publish record).
phrase	sop6-task.md	2	-	Publish list confirmed for {{domain}}
phrase	sop6-task.md	3	-	Manual changes applied for {{domain}} {{month_year}}
line	sop7-task.md	1	-	**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.
line	sop7-task.md	1	-	- [ ] Agency logo file present at `clients/agencies/{{agency_logo}}` (the logo field in the agency file, e.g. `clients/agencies/demo-agency-logo.png`), or `{{agency_logo}}` = `none` (no logo: the report shows `{{agency_name}}` as text, and this check is skipped) — HARD STOP only if a logo file is named and that file is missing
line	sop7-task.md	1	-	These govern every metric and every delivered-content claim. Violating any is a HARD STOP.
line	sop7-task.md	1	-	the report matches source within tolerance. Any mismatch = HARD STOP.
line	sop7-task.md	1	-	| `{{package}}` → `{{pkg.report_depth}}` | R6a — report depth from packages.md (HARD STOP if the package is not found) |
line	sop7-task.md	1	-	**OVERLAY HOOK `H7-report` (site type — report KPIs):** if `{{site_type}}` ≠ `none`, read section `H7-report` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.
line	sop7-task.md	1	-	**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.
line	sop7-task.md	1	-	re-pull is itself a HARD STOP (a past incident showed that this mismatch is a real failure mode).
line	sop7-task.md	1	-	Result: PASS / HARD STOP
line	sop7-task.md	1	-	**⛔ If ANY assertion (A1/A2/A3) or the property/account match fails → HARD STOP.** Do NOT proceed
line	sop7-task.md	1	-	does not relax the HARD STOP below.
line	sop7-task.md	1	-	**⛔ HARD STOP — missing/incomplete execution record.** If `sop6-execution/{{month_year}}/` is
line	sop7-task.md	1	-	- [ ] `vg-verification-{{month_year}}.md` — Result: PASS (HARD STOP recorded if any assertion failed)
line	connectors/windsor.md	1	-	- **W-2 — Check the returned account.** Where rows carry `account_id` / `account_name`, confirm they match the requested ID. Mismatch → HARD STOP.
line	language-packs/en/labels.md	1	-	> below — a missing key is a HARD STOP (master-runner → LANGUAGE PACKS & OVERLAYS).
line	overlays/_template/overlay.md	1	-	> override or remove a gate, a HARD STOP, a data-integrity rule, a white-label rule, a package limit
line	overlays/local-service/README.md	1	-	| anything else | `overlays/<site_type>/overlay.md` — must exist, otherwise HARD STOP |
line	overlays/local-service/README.md	1	-	An addition says **which step** it applies to and **what it adds**. It never overrides a gate, HARD STOP,
line	overlays/local-service/README.md	1	-	content opportunity for SOP-4 P5, never a HARD STOP.
line	overlays/local-service/overlay.md	1	-	> override or remove a gate, a HARD STOP, a data-integrity rule, a white-label rule, a package limit
section	sop1-task.md	1	af244b7f290d	## DATA PROVENANCE RULE (MANDATORY — every step, every output)
section	sop2-task.md	1	72c66ac9d8df	## DATA PROVENANCE RULE (MANDATORY — every step, every output)
section	sop3-task.md	1	601eb66ecd47	## DATA PROVENANCE RULE (MANDATORY — every step, every output)
section	sop4-task.md	1	ef1e147b6456	## CLIENT-FACING OUTPUT RULES — apply to every word in the strategy document
section	sop4-task.md	1	7653ec0b45e0	### 13.5 — VALIDATION GATE (verify the SAVED .html file)
section	sop6-task.md	1	69e5f2f5da22	## CROSS-CUTTING RULES (apply across all E-steps)
section	sop7-task.md	1	0382fceff73f	## DATA INTEGRITY RULES (MANDATORY — apply to every data step)
section	sop7-task.md	1	1ee38410b92d	## STEP 13.5 — R6c: White-label String Scan (BLOCKING)
section	master-runner.md	1	37ddf6b03c67	## LANGUAGE PACKS & OVERLAYS (loaded before any SOP runs)
section	master-runner.md	1	43170a267e9e	## GATE MANAGEMENT
section	master-runner.md	1	e441d632f45b	## NO SILENT DEVIATION (every run, and every SOP run on its own)
section	connectors.md	1	34b6ad5cfdb1	## 2. Client identifiers (from `client-onboarding.md` SECTION 4)
section	connectors/windsor.md	1	ab6a778b4f05	### B1. Call pattern (every recipe)
section	TEMPLATE-client-onboarding.md	1	337ec0d8fcd4	### CANONICAL NAP — COPY VERBATIM, NEVER RE-TYPE
section	onboarding-task.md	1	67abe6215ece	### NAP grounding & reconciliation — identity integrity (mandatory)
section	create-overlay-task.md	1	0af0617d89af	## RULES (never relaxed)
section	weekly-intel-scan-task.md	1	7d818b9fa4d8	## RULES (never relaxed)
section	intel-review-task.md	1	ae42a076290f	## RULES (never relaxed)
section	help-task.md	1	290ac2484fd2	## RULES (never relaxed)
file	protected-sections.md	-	-	protected-sections.md
file	playbook-changes-log.md	-	-	playbook-changes-log.md
file	playbook-change-task.md	-	-	playbook-change-task.md
file	rollback-task.md	-	-	rollback-task.md
file	tools/playbook_tool.py	-	-	tools/playbook_tool.py
~~~~~~

*protected-sections.md — Ranktiva SEO Playbook — Base v1.0*

# pulse-check-task.md
### Ranktiva SEO Playbook — Claude Task File
### Weekly Pulse Check
### Version: Base v1.0

> Runs weekly for all active clients from the `SEO weekly pulse` scheduled task, on the day and time chosen in START-HERE Stage 7.
> Lightweight — 4 checks (3 anomaly checks + a read-only AI-visibility surface). Not a full data pull.
> Purpose: catch problems early before the monthly run, not replace it.
> Fast and cheap — minimal DFSO calls. Target runtime: under 5 minutes per client.
> Output: pulse-note-[YYYY-MM-DD].md — Green / Amber / Red status.

---

## SCHEDULE

Set up once in `START-HERE.md` Stage 7 as the `SEO weekly pulse` task, on the day and time the operator chose
(recorded in `setup-status.md` → Answers → Schedules). To run it by hand for one client:
`Run pulse-check-task.md for <domain>`.

Runs for each active client sequentially. If a client is mid-gate (waiting for approval),
skip the pulse check for that client and list it as "skipped: waiting at a gate" in this run's summary to the operator. Clients whose Current Status in
`clients/MASTER-CLIENT-STATUS.xlsx` is `Paused` are skipped without a note.
Before the checks, and also for a client that is skipped at a gate, read `clients/{{domain}}/cycle-log.md`. An `EXCEPTION NEEDED` line with no answer recorded under it (master-runner → NO SILENT DEVIATION, point 7) is reported in this run's summary to the operator, whatever the pulse status: "<domain>: a question from <date> is waiting at <step>: <what Claude wants to do differently>". The pulse check only reports it; it never answers it and never changes the cycle log.

---

**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.

## CONNECTION

- **DataForSEO MCP:** `dataforseo` connection — DATAFORSEO_LABS only
- **GA4 (Check 2):** the Google-data connection in `connectors.md` — adapter file recipe PULSE-C2
- **Files:** read and write the local playbook folder (kept in sync by Google Drive for desktop). Never edit files through a Google Drive connector.

---

## INPUTS REQUIRED

- [ ] `clients/{{domain}}/client-onboarding.md` — populated
- [ ] `clients/{{domain}}/BASELINE-SNAPSHOT.md` — exists
- [ ] At least one previous `pulse-note-*.md` OR the BASELINE-SNAPSHOT for comparison

---

## STEP 0 — Load Variables

Read `clients/{{domain}}/client-onboarding.md`. Extract and hold:

- `{{domain}}`, `{{client_name}}`, `{{location_code}}`, `{{language_code}}`
- `{{ga4_property_id}}`, `{{local_seo}}`, `{{agency_id}}`
- `{{google_data_connector}}` (from `business-profile.md`)
- `{{package}}`

**Auto-calculate:**
- `{{check_date}}` = today's date (YYYY-MM-DD)
- `{{check_week}}` = current week label (e.g. `Week of 2026-06-01`)

**Find comparison baseline:**
Look for the most recent `pulse-note-*.md` in `clients/{{domain}}/pulse-checks/`.
If none exists: use `BASELINE-SNAPSHOT.md` as the comparison point.
Hold the comparison source as `{{last_pulse_source}}`.

**Create pulse-checks folder if needed:** `clients/{{domain}}/pulse-checks/`

Log: `Pulse check started — {{domain}} — {{check_date}}`

---

## CHECK 1 — Keyword Position Drop

**Purpose:** Catch any priority keyword that dropped more than 20 positions since last week.
**Connection:** DataForSEO MCP

```
Using DataForSEO MCP (DATAFORSEO_LABS):
Endpoint: dataforseo_labs/google/ranked_keywords/live
Target: {{domain}}
location_code: {{location_code}}, language_code: {{language_code}}
limit: 50, order_by: ["ranked_serp_element.serp_item.etv,desc"]

From the results, identify any keyword where:
  rank_absolute is MORE than 20 positions worse than the position recorded
  in {{last_pulse_source}} for the same keyword.

Output format:
CHECK 1 — KEYWORD DROP
Status: GREEN / AMBER / RED
  GREEN: no keywords dropped more than 20 positions
  AMBER: 1–2 keywords dropped 20+ positions — worth monitoring
  RED:   3+ keywords dropped, or any priority keyword (top 10 by ETV) dropped 20+

If AMBER or RED — list affected keywords:
| Keyword | Previous Position | Current Position | Drop |
|---|---|---|---|
```

---

## CHECK 2 — Traffic Anomaly

**Purpose:** Catch any week where organic traffic is more than 30% below the previous week.
**Connection:** GA4 source in `connectors.md` (recipe PULSE-C2)

```
Using the GA4 source in `connectors.md` (recipe PULSE-C2), GA4 property {{ga4_property_id}} ONLY — one connection serves all clients, and an omitted property ID returns every client's data, so always pass this client's property ID:
GA4 Property ID: {{ga4_property_id}}
Query: organic sessions for the past 7 days vs the prior 7 days.

Output format:
CHECK 2 — TRAFFIC ANOMALY
Status: GREEN / AMBER / RED
  GREEN: traffic within 30% of prior week — no anomaly
  AMBER: traffic down 30–50% vs prior week — possible issue
  RED:   traffic down more than 50% vs prior week — investigate immediately

This week organic sessions: [value]
Prior week organic sessions: [value]
Change: [% and direction]
```

If the GA4 source returns no data (State B client with thin data): output CHECK 2 — SKIPPED — insufficient data and mark GREEN.

---

## CHECK 3 — Priority Keyword Overtaken

**Purpose:** Check if a competitor has overtaken the client on their top 3 highest-value keywords.
**Connection:** DataForSEO MCP (uses CALL 3 results from Check 1 — no extra credits)

```
From the ranked_keywords data retrieved in Check 1:
Identify the top 3 keywords by ranked_serp_element.serp_item.etv (ETV).

For each of the 3 keywords, check if the client's position changed in a way
that suggests a competitor moved into positions 1–3 ahead of them.
Specifically: if the client was in position 1–3 last week and is now 4+ —
flag that a competitor likely overtook them on that keyword.

Output format:
CHECK 3 — COMPETITOR OVERTAKE
Status: GREEN / AMBER / RED
  GREEN: client holds position on all top 3 keywords
  AMBER: client dropped out of top 3 on 1 keyword
  RED:   client dropped out of top 3 on 2+ keywords

| Keyword | Previous Position | Current Position | Status |
|---|---|---|---|
```

---

## CHECK 4 — AI Visibility (Google AI Overview) — surface only

**Purpose:** Surface the client's current Google AI Overview visibility each week, without a fresh paid pull.
**Connection:** None — reads the existing ai-visibility.md (produced by SOP-2 W12 on the monthly run). This check never triggers a new DataForSEO call.

```
Read the latest clients/{{domain}}/sop2-analytics/ai-visibility.md (produced monthly by SOP-2 W12; this pulse reads it, it does not pull fresh).

If present, surface — Google AI Overview surface ONLY, labelled AI-answer visibility NOT traffic, no composite score:
  Mention footprint: domain mentions + AI-search-volume.
  AIO citation presence: ranking terms triggering an AI Overview / terms where the client is cited.
Always show the file's snapshot date (a monthly file read weekly). Do NOT include any ChatGPT line — chat_gpt is US/English-only and off for this market (internal to ai-visibility.md).

If ai-visibility.md is absent, or its snapshot date is older than ~5 weeks (the monthly SOP-2 run is overdue): mark PENDING and note "AI-visibility refreshed on the monthly SOP-2 run, not weekly — data stale/absent." Never fabricate a weekly AI-visibility figure.

Output format:
CHECK 4 — AI VISIBILITY (surface)
Status: GREEN (surfaced, current) / AMBER (stale — monthly run overdue) / PENDING (absent)
As of: [ai-visibility.md snapshot date]
AI-Overview mentions: [value] | AI-search-volume: [value]
AIO citation presence: [terms triggering AIO] / [terms where client cited]
(Surface-only and informational — a PENDING or AMBER here does NOT set the pulse Overall Status.)
```

## STEP 1 — Compile Pulse Note

Compile the three check results into a single pulse note:

```markdown
# Pulse Check — {{domain}} — {{check_date}}
{{check_week}}

## Overall Status: [GREEN / AMBER / RED]
(Worst status across the three anomaly checks — Check 1/2/3. Check 4 AI-visibility is surface-only and does not set the Overall Status.)

---

### Check 1 — Keyword Drop: [GREEN / AMBER / RED]
[Output from Check 1]

### Check 2 — Traffic Anomaly: [GREEN / AMBER / RED]
[Output from Check 2]

### Check 3 — Competitor Overtake: [GREEN / AMBER / RED]
[Output from Check 3]

### Check 4 — AI Visibility (surface): [GREEN / AMBER / PENDING]
[Output from Check 4]

---

## Action Required
[If all GREEN: "No action required — proceed to next weekly check."]
[If any AMBER: "Monitor — flag for review before monthly SOP-1 run if still present next week."]
[If any RED: "Operator notification sent — investigate before next scheduled run."]
[If the cycle log holds an open `EXCEPTION NEEDED` line: "A question is waiting for you since <date> at <step>: <the question>. Open a task for this client to answer it." Add this line whatever the status.]

## Comparison baseline used: {{last_pulse_source}}
```

**Save as:** `clients/{{domain}}/pulse-checks/pulse-note-{{check_date}}.md`

---

## STEP 2 — Notify Operator (Amber or Red only)

If overall status is GREEN: no notification. Log completion and move to next client.

If overall status is AMBER or RED:

---
**⚠️ Pulse Check — {{client_name}} ({{domain}}) — {{check_date}}**

**Status: [AMBER / RED]**

[Summary of which checks triggered and what was found]

**Recommended action:**
- [AMBER] Review before next week's pulse check. If still present, investigate before monthly SOP-1.
- [RED] Investigate now. Check for: algorithm update (run A0), technical issue (check GSC coverage), manual penalty (check GSC manual actions), or competitor campaign launch.

Pulse note saved: `clients/{{domain}}/pulse-checks/pulse-note-{{check_date}}.md`

---

## STEP 3 — Update MASTER-CLIENT-STATUS.xlsx

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Open `MASTER-CLIENT-STATUS.xlsx` from the top-level clients folder.
Update the row for `{{domain}}`:

| Column | Value |
|---|---|
| Last Updated | {{check_date}} |
| Notes | Last pulse: [GREEN/AMBER/RED] — {{check_date}} |

*Only update the Notes column — do not change Current SOP or Current Status during a pulse check.*

---

*pulse-check-task.md — Ranktiva SEO Playbook — Base v1.0*

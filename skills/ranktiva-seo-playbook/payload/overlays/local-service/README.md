# README — Site-type overlays (local-service)
### Ranktiva SEO Playbook — Base v1.0

## What an overlay is
The playbook has one **core engine** (the seven SOPs) and small **site-type overlays** that hold only
what differs for a type of website. The client's `{{site_type}}` (set at onboarding) picks the overlay:

| `{{site_type}}` | Overlay loaded |
|---|---|
| `local-service` | `overlays/local-service/overlay.md` (ships with v1.0) |
| `none` | no overlay — core only |
| anything else | `overlays/<site_type>/overlay.md` — must exist, otherwise HARD STOP |

Onboarding default: `{{business_type}}` = local service → `local-service`; any other business type → `none`.
`{{site_type}}` picks the overlay; `{{local_seo}}` still switches the local steps inside the core.

## How an SOP uses it
Each SOP has one **OVERLAY HOOK** at the end of its STEP 0. The hook reads one named section:

| SOP | Hook section | What an addition can cover |
|---|---|---|
| SOP-1 | `H1-research` | extra research seeds, SERP features to check |
| SOP-2 | `H2-analytics` | extra analytics / KPI pulls |
| SOP-3 | `H3-audit` | extra audit checks |
| SOP-4 | `H4-strategy` | strategy architecture (page types, site structure) |
| SOP-5 | `H5-content` | extra content types and their rules |
| SOP-6 | `H6-execution` | execution specifics (schema types, page templates) |
| SOP-7 | `H7-report` | extra report KPIs |

An addition says **which step** it applies to and **what it adds**. It never overrides a gate, HARD STOP,
data-integrity rule, white-label rule, package limit or language-pack rule.

## How to add something
Ask Claude, e.g. "Add a check to the local-service overlay: …". Claude runs it through the
playbook-change task (exact before/after shown, your approval, backup, verify) and records it as an
**overlay** change, not a core change. You never edit the file by hand.

To build an overlay for a new site type, copy `overlays/_template/` (the create-overlay task does
this for you) and fill in only the sections where that site type differs.

## Illustrative example — NOT ACTIVE
The block below is an **example only**. It lives in this README, which no SOP reads, so it never runs.
It shows the shape of an addition. If you wanted it, you would ask Claude to add it to `overlay.md`.

```
## H3-audit  (SOP-3 — audit checks)
**Core coverage (stays in core, v1.0):** …
**Additions:**
- [EXAMPLE — NOT ACTIVE] At S3 (key page audits), for every service page also check:
  is there a visible "areas we serve" line naming {{city}} and nearby areas?
  Record PRESENT / MISSING per page in the s3 page audit file. MISSING is a
  content opportunity for SOP-4 P5, never a HARD STOP.
```

Notice what the example does: it names the step (S3), adds one check, says where the result is written,
and says how the result is used. It doesn't change any existing check or gate.

*README.md — overlays/local-service — Ranktiva SEO Playbook — Base v1.0*

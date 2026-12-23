# overlay.md — Local / service business
### Ranktiva SEO Playbook — Site-type overlay `local-service`
### Version: Base v1.1.0

> **What this file is.** The site-type overlay for local and service businesses (clinics, practitioners,
> trades, studios, firms with a physical location or service area). Each SOP reads one section of this
> file at its OVERLAY HOOK (end of STEP 0) when the client's `{{site_type}}` = `local-service`.
>
> **v1.0 status — additive only.** The local/service logic this playbook was built on still lives in
> the core SOPs, switched by `{{local_seo}}` and the practitioner fields. Nothing has been moved out of
> the core. Each section below lists where that logic lives ("Core coverage") and holds an empty
> "Additions" slot. Anything added later goes through the playbook-change task and is marked as an
> overlay change. See `README.md` in this folder for how additions work and a worked example.
>
> **Rules for every addition:** additions add steps, checks, seeds, content types or KPIs. They never
> override or remove a gate, a HARD STOP, a data-integrity rule, a white-label rule, a package limit
> (`{{pkg.*}}`) or a language-pack rule. If an addition conflicts with the core, the core wins and the
> conflict is logged to `clients/system-improvement-log.md`.

---

## H1-research  (SOP-1 — research seeds, SERP features)
**Core coverage (stays in core, v1.0):** STEP 2B CALL 1 city seeds (`{{city}}` when `{{local_seo}}` = yes);
STEP 7 Local SEO Data (local pack visibility, local keyword rankings, GBP profile, reviews); STEP 8 Local SEO Baseline.
**Additions:** none in v1.0.

## H2-analytics  (SOP-2 — analytics and KPI pulls)
**Core coverage (stays in core, v1.0):** W9 GBP visibility and actions, W10 GBP search terms, W11 GBP reputation and reviews (all gated by `{{local_seo}}`).
**Additions:** none in v1.0.

## H3-audit  (SOP-3 — audit checks)
**Core coverage (stays in core, v1.0):** local-pack SERP signal → LocalBusiness schema + GBP recommendation (S3); Organization / LocalBusiness schema checks (S4).
**Additions:** none in v1.0.

## H4-strategy  (SOP-4 — strategy architecture)
**Core coverage (stays in core, v1.0):** STEP 3 P3 local keyword map (city + service and practitioner-type + location terms); STEP 7 P7 Local SEO & GBP Plan (skipped when `{{local_seo}}` = no).
**Additions:** none in v1.0.

## H5-content  (SOP-5 — content types)
**Core coverage (stays in core, v1.0):** service pages, local landing pages, practitioner bio and credentials (`{{practitioner_*}}` fields), GBP business description, NAP copied verbatim from the CANONICAL NAP block.
**Additions:** none in v1.0.

## H6-execution  (SOP-6 — execution specifics)
**Core coverage (stays in core, v1.0):** LocalBusiness schema on the homepage and local pages; local landing pages built from approved content.
**Additions:** none in v1.0.

## H7-report  (SOP-7 — report KPIs)
**Core coverage (stays in core, v1.0):** R4 GBP monthly pull; report Section 11 Local SEO (GBP actions, search terms, reviews), included only when `{{local_seo}}` = yes.
**Additions:** none in v1.0.

*overlay.md — overlays/local-service — Ranktiva SEO Playbook — Base v1.1.0*

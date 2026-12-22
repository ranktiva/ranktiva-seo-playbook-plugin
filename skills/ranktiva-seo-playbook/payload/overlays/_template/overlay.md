# overlay.md — TEMPLATE
### Ranktiva SEO Playbook — Site-type overlay template
### Version: Base v1.0

> **How to use this template.** Copy this folder to `overlays/<site_type>/` (e.g. `overlays/ecommerce/`)
> — the create-overlay task does this for you through the playbook-change mechanism. Fill in only
> the sections where this site type differs from the core; leave the rest as "none". Then set the
> client's `{{site_type}}` to the folder name. See `overlays/local-service/README.md` for how hooks work
> and a worked example.
>
> **Rules for every addition:** additions add steps, checks, seeds, content types or KPIs. They never
> override or remove a gate, a HARD STOP, a data-integrity rule, a white-label rule, a package limit
> (`{{pkg.*}}`) or a language-pack rule. Each addition names the step it applies to and where its
> result is written.

---

## H1-research  (SOP-1 — research seeds, SERP features)
**Additions:** none.

## H2-analytics  (SOP-2 — analytics and KPI pulls)
**Additions:** none.

## H3-audit  (SOP-3 — audit checks)
**Additions:** none.

## H4-strategy  (SOP-4 — strategy architecture)
**Additions:** none.

## H5-content  (SOP-5 — content types)
**Additions:** none.

## H6-execution  (SOP-6 — execution specifics)
**Additions:** none.

## H7-report  (SOP-7 — report KPIs)
**Additions:** none.

*overlay.md — overlays/_template — Ranktiva SEO Playbook — Base v1.0*

# Update pack 1.0.1 — EXAMPLE (read only, cannot be installed)
### Ranktiva SEO Playbook — Base v1.0

> This is a worked example of the update-pack format described in `update-packs/FORMAT.md`.
> Claude can **check** it (a dry run that changes nothing) so you can see what installing a pack looks
> like. It refuses to **install** it because of the `example: yes` line below.

pack: 1.0.1
min_base_version: 1.0
source: official
example: yes
released: 2026-10-04
summary: Two small clarifications: one in the core (packages.md) and one in the local-service overlay README.

## CHANGE uc-1.0.1-01
layer: core
op: replace
file: packages.md
section: ## RULES FOR EDITING THIS FILE
protected: no
new_keys: none
reason: Makes clear which package rows must be a single number. Ranges are fine where a row describes a typical amount, but limits the SOPs count against need one number.
BEFORE:
~~~~~~text
- `yes` / `no` rows accept only `yes` or `no`.
~~~~~~
AFTER:
~~~~~~text
- `yes` / `no` rows accept only `yes` or `no`.
- Rows the SOPs count against (`crawl_pages`, `meta_descriptions_per_month`, `service_pages_per_month`, `blog_posts_per_month`, `monthly_word_budget`) take a single number. A range such as `3 to 5` is fine only in rows that describe a typical amount (`pieces_per_month`, `new_referring_domains_per_month`).
~~~~~~

## CHANGE uc-1.0.1-02
layer: overlay:local-service
op: replace
file: overlays/local-service/README.md
section: ## How to add something
protected: no
new_keys: none
reason: Tells you how to undo an overlay change, so nobody is tempted to edit the overlay by hand.
BEFORE:
~~~~~~text
**overlay** change, not a core change. You never edit the file by hand.
~~~~~~
AFTER:
~~~~~~text
**overlay** change, not a core change. You never edit the file by hand.
To undo an overlay change, ask Claude to roll it back ("Roll back change <ID>"); the rollback task
restores the backup it made.
~~~~~~

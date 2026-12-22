# Ready-made change: turn the dash rule back ON
### Ranktiva SEO Playbook — Base v1.0

> Used by `playbook-change-task.md` when you say "Turn the dash rule back on".
> Claude copies this file to `_changes/lc-<date>-<nn>.md`, gives the change a fresh ID, and runs it
> through the normal change steps (summary, your approval, backup, apply, verify). Do not run it from here.

pack: local
source: operator
summary: Ban em dashes and en dashes in client-facing writing again, and run the SOP dash scans.

## CHANGE lc-READY-dash-on
layer: language-pack:en
op: replace
file: language-packs/en/writing-standards.md
section: ## Settings
protected: no
new_keys: none
reason: Switches the default style rule back on. No em dash or en dash in client-facing output, and the SOPs run their literal dash scans again.
BEFORE:
~~~~~~text
| `dash_ban` | off |
~~~~~~
AFTER:
~~~~~~text
| `dash_ban` | on |
~~~~~~

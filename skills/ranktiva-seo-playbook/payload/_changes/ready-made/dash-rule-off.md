# Ready-made change: turn the dash rule OFF
### Ranktiva SEO Playbook — Base v1.0

> Used by `playbook-change-task.md` when you say "Turn off the dash rule".
> Claude copies this file to `_changes/lc-<date>-<nn>.md`, gives the change a fresh ID, and runs it
> through the normal change steps (summary, your approval, backup, apply, verify). Do not run it from here.

pack: local
source: operator
summary: Allow em dashes and en dashes in client-facing writing, and skip the SOP dash scans.

## CHANGE lc-READY-dash-off
layer: language-pack:en
op: replace
file: language-packs/en/writing-standards.md
section: ## Settings
protected: no
new_keys: none
reason: You prefer to allow dashes in client writing. With the rule off, the SOPs stop running their dash scans and writers may use dashes sparingly. You can switch it back on at any time.
BEFORE:
~~~~~~text
| `dash_ban` | on |
~~~~~~
AFTER:
~~~~~~text
| `dash_ban` | off |
~~~~~~

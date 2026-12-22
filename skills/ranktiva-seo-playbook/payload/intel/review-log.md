# review-log.md
### Ranktiva SEO Playbook — Intel review decisions (append-only)
### Version: Base v1.0

> **What this is.** Your decisions on intel findings and source suggestions, written by
> `intel-review-task.md` after each choice you make. The newest line for a finding is its current
> decision. The weekly scan reads this file (to skip decided items and dismissed sources) but never
> writes to it.
>
> **Append-only.** Lines are added at the end and never changed or removed. To change your mind, run the
> review again: a new line overrides the older one (an accepted change is undone with `rollback-task.md`).

---

## LINE FORMAT

The lines below are **illustrative examples, not real decisions**: they use the impossible date
2000-01-01, sit inside a code block and above the LOG line. Only lines **below the LOG line** are real.

```
ILLUSTRATIVE EXAMPLES — not real decisions
2000-01-01 · F-20000101-01 · ACCEPTED · edit → ic-F-20000101-01
2000-01-01 · F-20000101-01 · CHANGE RESULT · ic-F-20000101-01 · APPLIED | PROPOSED | SKIPPED | NOT MADE — <short note>
2000-01-01 · F-20000101-02 · ACCEPTED · awareness only, no playbook change
2000-01-01 · F-20000101-03 · REJECTED · reason: <one line>
2000-01-01 · F-20000101-04 · DEFERRED · until 2000-01-29 (4 weeks)
2000-01-01 · S-20000101-01 · SOURCE ADDED · <name> · weight 2 · backup _backups/intel-sources.md.<timestamp>.bak
2000-01-01 · S-20000101-02 · SOURCE DISMISSED · <name> · <url>
```

---

## LOG (the review appends below this line)


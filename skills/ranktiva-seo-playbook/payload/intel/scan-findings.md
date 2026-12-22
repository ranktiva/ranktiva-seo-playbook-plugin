# scan-findings.md
### Ranktiva SEO Playbook — Intel scan findings (append-only)
### Version: Base v1.0

> **What this is.** Everything the weekly intel scan (`weekly-intel-scan-task.md`) has found, in the
> order it found it. You review the findings with `intel-review-task.md` ("Review my intel findings");
> your decisions go in `intel/review-log.md`, not here.
>
> **Append-only.** The scan adds new lines at the end of the LOG and never changes or removes anything
> already written. Nobody else writes to this file. Don't edit it by hand: if something looks wrong,
> reject the finding in the review and give the reason.
>
> **A finding is not a change.** Nothing here alters your playbook. A finding only reaches the playbook
> if you accept it in the review and then approve the exact edit in `playbook-change-task.md`.

---

## HOW TO READ THIS FILE

**Run markers.** Every run starts with `RUN START` and ends with `RUN END`. A `RUN START` with no
`RUN END` after it means the run was interrupted, and the next run repeats that window.

**Finding IDs.** `F-<YYYYMMDD>-<NN>`: the run date plus a number. A change made from a finding gets the ID
`ic-<finding ID>`, for example `ic-F-20000101-03`.

**Status.** `new` (medium or high confidence, ready for review) · `watch` (low confidence, such as one
expert's view without data; shown in the review but not a basis for a change on its own) · `expired`
(a `watch` item nobody reviewed and nothing corroborated within `watch_expiry_weeks`; leaves the queue).
The scan records later changes as `STATUS` lines. Review decisions (accepted, rejected, deferred) live in
`intel/review-log.md`.

**Evidence types,** strongest first: official confirmation · data study · controlled test · expert
observation · opinion · rumour.

**Record format.** The blocks below are **illustrative examples, not real findings**. Every example uses the
impossible date 2000-01-01, sits inside a code block and above the LOG line. The scan and the review only
ever read entries **below the LOG line**.

```
ILLUSTRATIVE EXAMPLE — not a real finding
### F-20000101-01 · new
found: 2000-01-01 · published: 2000-01-01
title: <one plain line: what changed or was found>
sources: <followed source> (official, w3) · <second source> (reporter, w2)
urls: https://… · https://…
origin: <original publisher, if different from the followed source; else "same">
summary: <two to four sentences, paraphrased>
quote: "<optional, under 15 words>" — <source>        (or: none)
evidence: official confirmation | data study | controlled test | expert observation | opinion | rumour
confidence: high | medium | low
corroboration: <independent sources saying the same, or none>
conflicts: <finding IDs or playbook sections that disagree, or none>
focus: <focus topic matched, or "outside focus — high confidence">
affects: <core | overlay:<x> | language-pack:<x>> · <file> → <section heading> · protected: yes | no
suggested change: <plain language; "awareness only — no playbook change" when nothing should change>
status: new | watch
```

Other lines the scan appends (illustrative examples):

```
ILLUSTRATIVE EXAMPLES — not real entries
STATUS F-20000101-01 → corroborated · 2000-01-01 · by F-20000101-02 · confidence low → medium · status watch → new
STATUS F-20000101-04 → expired · 2000-01-01 · no review and no corroboration after 8 weeks
BELOW CAP 2000-01-01 · <title> · <url> · <evidence>, <confidence>
### S-20000101-01 · source suggestion
name: <name> · type: official | expert | reporter · url: <url> · suggested weight: 2
why: <cited in F-…, F-… | origin of high-confidence F-…>
```

---

## LOG (the scan appends below this line)


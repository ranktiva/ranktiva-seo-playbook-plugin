# playbook-changes-log.md
### Ranktiva SEO Playbook — Playbook Changes Log

> **What this file is.** Every change ever made to your playbook, one row per event, newest at the bottom:
> official update packs, changes you asked for, accepted intel findings, skips, proposals and rollbacks.
> The playbook's change tool writes this file. **Never edit it by hand**: rollbacks read it to find the right backup.
>
> - **Base version** = the official Ranktiva release your playbook is built on. Only official update packs change it.
> - **Local revision** = how many changes you (or your intel reviews) have made on top of that base. It only goes up.
> - Each changed file's own header shows the same idea for that file, e.g. `Base v1.0 · local r3`.

- **Base version:** v1.1.1
- **Local revision:** r0
- **Last change:** none yet

**Result values:** APPLIED · FAILED-RESTORED (verification failed, the file was put back automatically) · SKIPPED · PROPOSED (protected, saved to `_proposals/`, never applied) · ALREADY-APPLIED · ROLLED-BACK · PACK-FINISHED · PACK-FAILED-RESTORED · PACK-ROLLED-BACK

| When (UTC) | Change ID | Pack | Source | Layer | File | Section | Protected | Result | Backup | Fingerprint before → after | Version after | Approved by | Reason / note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

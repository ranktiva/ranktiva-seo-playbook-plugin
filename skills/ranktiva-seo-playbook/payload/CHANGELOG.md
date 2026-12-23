# CHANGELOG.md
### Ranktiva SEO Playbook — Changelog
### Version: Base v1.1.1

> **What this file is.** What changed in each official release of the playbook, newest first. Your own
> changes are not listed here: they are in `playbook-changes-log.md`, which also shows your current base
> version and local revision.

---

## 1.1.1 — December 2026

- **One yes installs an update.** Claude tells you in a few sentences what is new and asks once. It asks more only when
  the update meets text you changed yourself, or changes a safety gate. You can still see every change if you want to.
- If anything fails during an update, Claude undoes the whole update by itself.
- To install this version, Claude asks you to type `I confirm this changes a safety gate`, because the update rules are
  protected text. No approval gate for your client work changed.

## 1.1.0 — December 2026

- **New monthly report design,** and three new parts: the client's own results by month, what changed and why (with a
  step chart), and AI search as its own section. Every section of the old report is still there.
- **AI traffic:** clicks from Google's AI answers (Search Console) and visits from AI assistants such as ChatGPT (Google
  Analytics), collected every month, shown apart and never counted twice.
- The report has no scripts and loads nothing from the web, so it shows complete in email and phone previews.
- The KPI tracker fills Leads and has two new columns, AI Clicks and AI Visits.
- One new paid step: the rankings of up to three competitors, about $0.07 per client per month.
- Before a report is saved, Claude lists every exception from the instructions and waits for your yes or no.
- No approval gate changed.

## 1.0.1 — December 2026

- New second way in: the Ranktiva plugin for the Claude desktop app. It copies the playbook into a folder you
  add to a chat, starts setup, and later offers official updates (**Update my playbook**). The download still
  works as before.
- README and START-HERE Stage 1 explain the plugin route. With the plugin, a Claude project is optional.
- The recommended model is now "the newest Sonnet model" instead of a fixed version number.
- No rules, approval gates or SOP steps changed.

## Free edition — December 2026

- The playbook is now free (license: PolyForm Shield 1.0.0, `LICENSE.md`). The license-number step is gone;
  setup Stage 1 now asks once about the free release notes (ranktiva.com/free).
- New: the monthly Ranktiva news line (`news-check-task.md`, `{{news_check}}` in `business-profile.md`, on by
  default; switch it off with **Change my playbook: news_check off**).
- Support: stuck operators are pointed to the Ranktiva Community first (members); **Ask for help: …** still answers from the playbook's files; bugs as GitHub issues.
- Sign-up links for DataForSEO, Windsor.ai and Respira go through ranktiva.com/go/… (Ranktiva may earn a
  commission; your price is the same).

## How updates arrive

Official updates come as **update packs**, never as replacement files, so your own changes are kept.

1. You receive a folder named `update-pack-<version>` with a `pack.md` inside. Put the whole folder into
   `update-packs/`.
2. In your Claude project, type **Install update pack `<version>`**.
3. Claude checks the whole pack first, tells you in a few sentences what is new, and asks once whether to install it.
   Only a change that meets text you customised gets its own question: Claude shows it next to your version and
   drafts an adapted change for you to approve, or you skip it.
4. Changes to safety gates, if a pack has any, are shown together at the end and install only if you type
   exactly `I confirm this changes a safety gate`.
5. When the pack finishes, your base version moves to the pack's version. If the final check fails, every
   change from the pack is undone automatically.

To undo a pack later: **Roll back update pack `<version>`**. Packs must be installed in order: a pack
says which base version it needs.

The exact file format is in `update-packs/FORMAT.md`. `update-packs/_example/` holds a read-only example
pack you can check but not install.

### What each release entry lists

```
## v<version> — <release date>
Needs: base v<minimum version>
- Fixes: <what was wrong, what changed, which file>
- Improvements: <what it does better, which file>
- New: <new tasks, overlays or language packs>
- Safety gates: <any protected text that changes, and why> (or "none")
- New settings: <new {{variables}} and their defaults> (or "none")
- After installing: <anything you need to do> (or "nothing")
```

---

## v1.0 — first release

The first release of the Ranktiva SEO Playbook.

- **Monthly delivery engine:** `master-runner.md` and seven SOPs (data collection, analytics, on-page and
  AI-readiness audit, strategy, content, execution, reporting), with approval gates at fixed points
  (data validation, strategy changes on quarter months, content plan, content approval, and publishing:
  Gate 3, or Gate 3M for other websites) and quarterly re-strategy built in.
- **Guided setup:** `START-HERE.md` in nine resumable stages, with progress saved to `setup-status.md`.
- **Your business and packages:** agency white-label, direct or in-house delivery; packages defined by
  capability in `packages.md`.
- **Google data:** connector-agnostic, with the Windsor.ai connection guide in `connectors/windsor.md`.
  Data a connection can't supply is marked as not available, never guessed.
- **Any website:** fully automated execution on WordPress with Respira; a change list with live
  verification for any other website.
- **Languages:** English base pack, a Spanish example pack, not native-reviewed (neutral Latin-American Spanish, needs a native
  speaker's review), a blank template, and `create-language-pack-task.md`.
- **Site types:** the local / service business overlay, a blank template, and `create-overlay-task.md`.
- **Safe changes:** `playbook-change-task.md`, `rollback-task.md`, the change tool
  (`tools/playbook_tool.py`), the protected-sections registry, and the update-pack format.
- **Weekly intel:** `weekly-intel-scan-task.md` and `intel-review-task.md`, with a starter source list.
- **Weekly pulse check** for every client.
- **Demo client and samples:** Brightside Dental (fictional) and illustrative sample outputs.
- **Documentation:** this changelog, `README.md`, `OPERATOR-REFERENCE-CARD.md`,
  `WHY-IT-WORKS-THIS-WAY.md`, `capability-map.md` and `LICENSE.md`.

*CHANGELOG.md — Ranktiva SEO Playbook — Base v1.1.1*

# README.md
### Ranktiva SEO Playbook
### Version: Base v1.1.0

**Ranktiva SEO Playbook by Izzy Seri.** Free. https://ranktiva.com

## What this is

The Ranktiva SEO Playbook is a ready-made SEO, GEO & AEO automation framework for Claude: a working
system you install in a folder and run in Claude. It takes a client website from onboarding to a
white-label monthly report: research, analytics, an on-page and AI-readiness audit, strategy, content,
changes on the website, and reporting. Claude does the work. You approve at a few fixed points (the
gates) and send the results. It is a framework because it keeps growing with you: update packs, site-type
overlays and language packs extend it without overwriting your own changes.

It works for agencies selling white-label SEO, freelancers selling directly to clients, and owners
running SEO on their own websites. Content and reports are in English, with one optional second
language (a Spanish pack is included as an example, not native-reviewed: have a native speaker review it before client use).

The Setup and user guide (it comes with the free download from ranktiva.com/free) explains each part. Inside your Claude project, type **Ask for help: …**
whenever you're unsure: it answers from these files and never changes anything.

## Free, and how to get more

The playbook is free. Get the Setup and user guide and the release notes (updates and news) with the free
sign-up at ranktiva.com/free. The Ranktiva Community ($49 a month) gives you help from Izzy Seri, who built it
and runs his own agency on it, new features and premium add-ons as each one is ready, and people running the
same playbook: ranktiva.com/pricing.

## Open START-HERE first

**With the Ranktiva plugin (simplest).** In the Claude desktop app, add the Ranktiva SEO Playbook plugin.
Start a new chat, click **Add folder** and choose an empty folder (best inside your Google Drive for desktop
folder), then type **Start setup**. The plugin copies the playbook into that folder and starts setup. When a
new release comes out, type **Update my playbook**.

**From the download.**

1. Put this folder inside your Google Drive for desktop folder, so it stays synced.
2. Open the folder in your Claude project.
3. Paste the project instructions into your Claude project (the text is in `START-HERE.md`, Stage 1b, and in lesson 3.2 of the guide).
4. Type **Start setup**.

`START-HERE.md` walks you through nine short stages: your folder, the tools check, your business profile,
your packages, language, intel sources, schedules, a practice run with a fictional demo client, and your
first real client. You can stop at any point and type **continue setup** later.

Don't edit playbook files by hand. Every change goes through Claude, which backs up first, shows you the
exact before and after, and can undo it.

The playbook's files end in `.md`. They are plain text written for Claude, so you rarely need to open them.
To read one, ask Claude, or open it in a plain text editor. Don't convert or re-save them with Google Docs
or Word: a converted copy can break the playbook.

## Folder map

**Start and run**

| File | What it is |
|---|---|
| `START-HERE.md` | Guided setup. Run this first. |
| `setup-status.md` | Your setup progress (written by START-HERE). |
| `master-runner.md` | The monthly run for one client: runs the SOPs in order and pauses at each gate. |
| `sop1-task.md` … `sop7-task.md` | The seven SOPs: data collection, analytics, audit, strategy, content, execution, reporting. |
| `report-design.md` | The design of the monthly client report: stylesheet, building blocks and chart rules. SOP-7 reads it. |
| `onboarding-task.md` | Onboards a new client from the two forms. |
| `pulse-check-task.md` | The weekly pulse check for each client. |
| `weekly-intel-scan-task.md` | The weekly scan of your intel sources. |
| `intel-review-task.md` | You accept, reject or defer what the scan found. |
| `help-task.md` | **Ask for help: …** answers your questions from the playbook. Read-only. |
| `news-check-task.md` | The monthly Ranktiva news line (at most once a month; read-only; can be switched off). |

**Change the playbook safely**

| File | What it is |
|---|---|
| `playbook-change-task.md` | The only way the playbook is changed: your requests, intel findings, update packs. |
| `rollback-task.md` | Undoes any change, or a whole update pack. |
| `create-overlay-task.md` | Builds a site-type overlay (for example SaaS or e-commerce). |
| `create-language-pack-task.md` | Builds a new language pack. |
| `protected-sections.md` | The list of safety-critical text (gates, resume phrases, guardrails). Never edit it by hand. |
| `playbook-changes-log.md` | Every change ever made to your playbook. |

**Your settings and client templates**

| File | What it is |
|---|---|
| `business-profile.md` | Your business name, how you deliver SEO (agency, direct or in-house) and your second language. |
| `packages.md` | Your packages and what each one includes. |
| `connectors.md` | Which connection supplies Google Analytics, Search Console and Business Profile data. |
| `TEMPLATE-client-onboarding.md` | The per-client settings template (onboarding fills in a copy in each client's folder as `client-onboarding.md`). |
| `onboarding-form-1-client.md` | Form 1, for the client. |
| `onboarding-form-2-operator.md` | Form 2, for you. |
| `TEMPLATE-site-formatting.md` | How a client's website formats its pages (filled in per client). |
| `TEMPLATE-ai-tracked-prompts.md` | The questions SOP-7 asks ChatGPT about each month for a client (copied per client when the package includes tracked AI questions). |
| `TEMPLATE-MASTER-CLIENT-STATUS.xlsx` | The blank client status tracker. Setup and onboarding copy it to `clients/MASTER-CLIENT-STATUS.xlsx`. |

**Reference**

| File | What it is |
|---|---|
| `README.md` | This file. |
| `Setup and user guide.html` | Your reference guide: 51 short lessons, for when you want to look something up. If it isn't in your folder, get it with the free sign-up at ranktiva.com/free. |
| `OPERATOR-REFERENCE-CARD.md` | One page: the phrases you type, every gate and its resume phrase, the schedules. |
| `WHY-IT-WORKS-THIS-WAY.md` | The reasoning behind the design. |
| `capability-map.md` | What the playbook does for you, what you finish, and what stays manual. |
| `CHANGELOG.md` | What changed in each release, and how update packs arrive. |
| `LICENSE.md` | The license terms. |

**Folders**

| Folder | What it holds |
|---|---|
| `agencies/` | The agency file template (white-label branding and delivery settings). |
| `connectors/` | The connection guide for Windsor.ai (`windsor.md`). |
| `language-packs/` | `en` (always loaded), `es` (example, not native-reviewed) and `_template`. |
| `overlays/` | Site-type overlays: `local-service` and `_template`. |
| `intel/` | Your intel source list, the scan findings and your review log. |
| `samples/` | Illustrative sample outputs for the fictional demo client. |
| `update-packs/` | The update-pack format (`FORMAT.md`) and a read-only example pack (`_example/`). |
| `_changes/` | Change files. `ready-made/` holds the dash-rule switch. |
| `_backups/` | Backups the change tool takes before every change. Never delete them. |
| `tools/` | `playbook_tool.py`, the small program Claude uses to apply, check and undo changes. |

Created as you work (you never create these by hand):

| Folder or file | Made by | What it is for |
|---|---|---|
| `clients/` | START-HERE Stage 1 | One folder per client (made by onboarding), your agency files and the status tracker. |
| `clients/system-improvement-log.md` | The first SOP that logs something | The playbook's notebook: every SOP and the error handler append issues and findings here, with a cross-client "known issues" list at the top. Read it when something looks wrong. |
| `clients/_old-backups/` | The backup rules in `master-runner.md` | Older snapshots of the status tracker and client files, moved here when the most recent ones are kept. Nothing is ever deleted. |
| `clients/<domain>/client-commitments.md` | Claude, the first time you say "Record a commitment for <domain>: …" | Promises you made to this client, each with the SOP step that keeps it. Checked at the start of every monthly cycle. Internal only. |
| `clients/<domain>/ai-tracked-prompts.md` | Onboarding STEP 4C (only when the package has `ai_tracked_questions` = yes) | The questions SOP-7 asks ChatGPT about each month for this client, and the first-run baseline. |
| `_proposals/` | `playbook-change-task.md` | Ideas that touch protected text: saved, never applied. |
| `clients/<domain>/_scratch/` | Any SOP that needs a temporary file | Temporary working files from a run. Claude can't delete files, so they stay here. They are never read as results; you can clear the folder by hand. |

## What you need

- The Claude desktop app on a paid Claude plan, using the newest Sonnet model, and Google Drive for desktop.
- Nothing to install for Python: Claude's own workspace already has Python 3 and runs the change tool
  there (setup checks it).
- A DataForSEO account (required).
- A Windsor.ai account for Google Analytics, Search Console and Business Profile data (required for
  client work).
- Respira, only if you want changes applied to WordPress sites automatically. Any other website works
  through a change list that you or the site's web person apply.

Setup gives exact steps for each one.

## Questions and bugs

Stuck? Members get Izzy's help in the Ranktiva Community (ranktiva.com/pricing). You can also type
**Ask for help: …** in your Claude project. Bugs only, please,
as GitHub issues: github.com/ranktiva/ranktiva-seo-playbook/issues.

## Ranktiva news

Once a month at most, when there is news (an update, a new version, a premium add-on), the playbook shows one
short line with a link at the start of a monthly run. It sends nothing about you or your clients. Ask Claude to
switch it off at any time.

## License

PolyForm Shield License 1.0.0 (`LICENSE.md`): free for any business, client work included; not to be sold,
resold or repackaged as a competing product. Keep this notice in every copy:

Required Notice: Ranktiva SEO Playbook by Izzy Seri. Copyright Release Media Inc. (https://ranktiva.com)

*README.md — Ranktiva SEO Playbook — Base v1.1.0*

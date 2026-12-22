# OPERATOR-REFERENCE-CARD.md
### Ranktiva SEO Playbook — Operator Reference Card
### Version: Base v1.0

> One page to keep open while you work. Type the phrases in a task in your Claude project with your playbook folder
> open. Replace `<domain>` with the client's domain and `<month-year>` with the month being worked on,
> written the same way as in the client's files.

## 1. Phrases you type

| To do this | Type |
|---|---|
| Set up the playbook | **Start setup** |
| Carry on with setup | **continue setup** |
| Onboard a new client (forms saved as `clients/<domain>/client-inputs/form-1.md` and `form-2.md`) | **Run onboarding-task.md for `<domain>`** |
| Run a client's monthly cycle now | **Run master-runner.md for `<domain>`** |
| Run one SOP on its own | **Run sop3-task.md for `<domain>`** (any SOP number) |
| Put a client first in the queue | **Run master-runner.md for `<domain>` next** |
| Restart a run that stopped, after fixing the cause | **Run master-runner.md for `<domain>` from Step `<n.n>`** |
| Carry on in a new task (the chat got too long, or you came back later) | the restart phrase from Claude's last message; if you don't have it, ask **Where did `<domain>`'s run stop?** |
| Pause a client (every schedule skips it) / start it again | **Pause `<domain>`** / **Resume `<domain>`** |
| Give up an unfinished month, so the next one can start | **Close cycle for `<domain>` `<month-year>`** |
| Apply tracker updates queued while the tracker was open | **Apply pending tracker updates** |
| Redo one setup stage | **Revisit Stage `<n>`** |
| Change your business profile / your packages | **Update my business profile** / **Update my packages** |
| Run the intel scan by hand | **Run the intel scan** |
| Decide on the scan's findings | **Review my intel findings** |
| Change something in the playbook | **Change my playbook: …** (say what, in your own words) |
| Allow long dashes in client writing / ban them again | **Turn off the dash rule** / **Turn the dash rule back on** |
| Build a site-type overlay | **Create an overlay for `<site type>`** |
| Add something to an existing overlay | **Add … to the `<name>` overlay** |
| Build a language pack | **Create a language pack for `<language>`** |
| Mark a reviewed pack as no longer draft | **Mark the `<code>` pack reviewed** |
| Change something in a language pack you already have | **Change the `<code>` pack: …** |
| Install an official update pack | **Install update pack `<version>`** |
| Undo one change | **Undo change `<ID>`** · **Undo my last playbook change** |
| Undo a whole update pack | **Roll back update pack `<version>`** |
| Record a promise you made to a client, so every monthly cycle checks it | **Record a commitment for `<domain>`: …** |
| Ask how something works, what a word means or why a run stopped | **Ask for help: …** (your question) |
| Switch off the monthly Ranktiva news line | **Change my playbook: news_check off** |

**Asking for support.** Stuck? Members get Izzy's help in the Ranktiva Community (ranktiva.com/pricing).
You can also type **Ask for help: …** for an answer from the playbook's own files. Found a bug? Report it at github.com/ranktiva/ranktiva-seo-playbook/issues.

## 2. Gates and resume phrases

Each gate pauses the client's run until you reply with the exact phrase. Save the returned file at the
path shown **before** you type the phrase: the resuming step reads that file and stops if it is missing.
A gate never times out and never skips itself.

| Gate | When | What you do | Save the returned file as | Then type |
|---|---|---|---|---|
| ⏸ Gate 1 — Data validation | Month 1 and quarter months (4, 7, 10…) | Send the data-validation document to your client or partner agency, who marks it up (in-house: review it yourself) | `clients/<domain>/sop3-onpage/data-validation-<month-year>-APPROVED.docx` | `Resume data validation for <domain> <month-year>` |
| ⏸ Strategy approval | Quarter months only | Review the proposed strategy changes; approve, adjust or reject each one | (no file) | `Strategy approved for <domain> <month-year>` |
| ⏸ Content plan review | Monthly | Send the content plan (.docx) to your client or partner agency, who marks it up (in-house: review it yourself) | `clients/<domain>/content-plan-<month-year>-approved.docx` (Claude converts it; don't) | `Content plan approved for <domain>` |
| ⏸ Gate 2 — Content approval | Monthly | Send the content review document to your client or partner agency, who approves or marks changes (in-house: review it yourself) | `clients/<domain>/sop5-content/content-review-<month-year>-APPROVED.<docx, html or md>` | `Resume content approval for <domain> <month-year>` |
| ⏸ Gate 3 — Draft review (WordPress with Respira) | Monthly | Review each draft preview or change list in chat; approve or ask for changes | (no file) | `Publish list confirmed for <domain>: [list]` |
| ⏸ Gate 3M — Manual apply (any other website) | Monthly | Apply the change list yourself, or send it to the site's web person | (no file) | `Manual changes applied for <domain> <month-year>: [IDs or all]` |

Type each phrase exactly as it appears in the table, with nothing added or left out. Two of them have no
month-year: `Content plan approved for <domain>` and `Publish list confirmed for <domain>: [list]`.
In the Gate 3 phrase, `[list]` is the slugs of the pages and posts you approve, separated by commas. In the
Gate 3M phrase, `[IDs or all]` is the change-list IDs (for example `M-01, M-03`) or the word `all`.

Gate 1 has a second check you can't override: strategy work starts only when the reconciliation summary
contains `SOP-4 Cleared`. If a client hasn't answered after 5 business days, Claude tells you; after 10,
the client is marked as blocked at that gate.

**Exceptions.** Claude follows the playbook as it stands. If it thinks a limit, a step, the data or a check should be handled differently, it asks you first in one short message and waits for your yes; your own instruction is enough and needs no proposal. An exception covers one run, is written to `clients/<domain>/cycle-log.md`, and is listed when the run reports. For a lasting change use **Update my packages** or **Change my playbook: …**. A scheduled run never deviates: it notes the question and asks you next time.

## 3. Schedules (set up in START-HERE Stage 7)

| Scheduled task | How often | What it does |
|---|---|---|
| `SEO monthly run` | Weekly | Starts this month's cycle for every client whose cycle hasn't started yet and whose earlier month is finished. A missed week delays a cycle; it never skips a month. |
| `SEO weekly pulse` | Weekly | Quick Green / Amber / Red check on each client; tells you about Amber and Red. |
| `SEO weekly intel scan` | Weekly | Adds new findings to `intel/scan-findings.md`. Changes nothing else. |

Scheduled tasks run in the cloud but reach your playbook folder through the desktop app, so your computer
must be on, online and running the Claude desktop app at the scheduled time. Each task's folder must show a
check mark on the **Scheduled** page (you allow it once; a warning triangle means the task can't reach your
files), and each task needs automatic approval (turn on **Automatically approve** in its settings if it is
off). Clients marked `Paused` are skipped. Scheduled runs never change the playbook, and the monthly run
still waits for you at every gate.

## 4. Your manual steps

| Task | When |
|---|---|
| Send each gate's document and save what comes back (section 2) | Each cycle |
| Approve the strategy changes (quarter months) and the Gate 3 publish list | Each cycle |
| Apply the change list for websites that are not WordPress with Respira | Monthly, when used |
| Link building and outreach, up to the package's target | Monthly |
| Citations and business listings | As needed |
| Upload the disavow file in Search Console | When a new list is produced |
| Business Profile posts and photos | Monthly, if you offer them |
| Strategy call | Monthly, if the package includes one |
| Check the monthly report on desktop and phone, then send it (HTML, or PDF if you prefer) | Monthly |

## 5. The intel flow

1. **Scan (scheduled):** reads your sources in `intel/intel-sources.md`, grades how solid each item is,
   and appends findings to `intel/scan-findings.md`.
2. **Review (you, about ten minutes a week):** type **Review my intel findings**. For each finding choose
   **Accept**, **Reject** (with a reason) or **Defer** (4 weeks by default).
3. **Change (only if you accepted a playbook change):** Claude drafts the exact edit and shows it through
   `playbook-change-task.md`. Accepting a finding is not approving an edit: the edit gets its own approval.

## 6. Changing and undoing

- Every change shows you what changes and why, with the exact text before and after. Reply **approve**
  to apply it. A backup is taken first, the result is checked, and a failed check puts the file back.
- **Create tasks** (overlay, language pack): one summary of all the files and one approval. They install
  all or nothing: if one file fails, the ones already created are undone.
- Text that guards a gate, a resume phrase or a data rule is **protected**. Your own and intel changes to
  it are saved as proposals in `_proposals/`, never applied. Only an official update pack can change it,
  after you type exactly `I confirm this changes a safety gate`.
- To see where the playbook stands, ask Claude to run `python3 tools/playbook_tool.py status` (version,
  recent changes, draft packs) or `verify` (safety text, variables and language packs all intact).

## 7. Monthly cycle at a glance

| Step | When | What happens | What you do | What you type to continue |
|---|---|---|---|---|
| Start | Each month (the `SEO monthly run` schedule, or by hand) | Claude records the cycle and loads the client's settings | Nothing | Nothing, or `Run master-runner.md for <domain>` |
| Data and audit (SOP-1, SOP-2, SOP-3) | Every month; full data collection in Month 1 and quarter months | Keyword, ranking and analytics data; on-page and AI-readiness audit | Nothing | Nothing |
| Gate 1: data validation | Month 1 and quarter months | Claude writes the data-validation document | Send it to the reviewer, save the returned file | `Resume data validation for <domain> <month-year>` |
| Strategy (SOP-4) | Month 1 and quarter months | Claude builds or updates the strategy and the strategy report | Approve the report, then share it with your client or partner agency (in-house: keep it). Quarter months: approve each strategy change | Quarter months: `Strategy approved for <domain> <month-year>` |
| Content plan (SOP-5) | Monthly | Claude writes the content plan (.docx) | Send it to the reviewer, save the returned file | `Content plan approved for <domain>` |
| Content and Gate 2 (SOP-5) | Monthly | Claude writes the content and the review document | Send it to the reviewer, save the returned file | `Resume content approval for <domain> <month-year>` |
| Changes on the website (SOP-6) | Monthly | WordPress with Respira: drafts and previews. Any other website: a change list | Review the drafts, or apply the change list | `Publish list confirmed for <domain>: [list]` or `Manual changes applied for <domain> <month-year>: [IDs or all]` |
| Live checks (SOP-6) | Monthly | Claude checks every change on the live site | Nothing | Nothing |
| Monthly report (SOP-7) | End of month | Claude writes the white-label report | Check it, then send the HTML file (or a PDF) | Nothing (the cycle is done) |

The exact order and the Month 1 differences are in `master-runner.md` (MONTHLY EXECUTION SEQUENCE and
MONTH 1 vs MONTH 2+ DIFFERENCES).

*OPERATOR-REFERENCE-CARD.md — Ranktiva SEO Playbook — Base v1.0*

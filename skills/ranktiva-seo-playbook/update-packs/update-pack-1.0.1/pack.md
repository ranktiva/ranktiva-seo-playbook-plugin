# Update pack 1.0.1
### Ranktiva SEO Playbook — the Ranktiva plugin route

pack: 1.0.1
min_base_version: 1.0
source: official
released: 2026-12-21
summary: Setup instructions for the new second way in: the Ranktiva plugin for the Claude desktop app, which installs and updates the playbook for you. It also names the newest Sonnet model instead of a fixed version. No rules, gates or SOP steps change.

## CHANGE uc-1.0.1-01
layer: core
op: replace
file: README.md
section: ## Open START-HERE first
protected: no
new_keys: none
reason: Adds the Ranktiva plugin as the simplest way to install and update the playbook. The steps for the download stay the same.
BEFORE:
~~~~~~text
1. Put this folder inside your Google Drive for desktop folder, so it stays synced.
~~~~~~
AFTER:
~~~~~~text
**With the Ranktiva plugin (simplest).** In the Claude desktop app, add the Ranktiva SEO Playbook plugin.
Start a new chat, click **Add folder** and choose an empty folder (best inside your Google Drive for desktop
folder), then type **Start setup**. The plugin copies the playbook into that folder and starts setup. When a
new release comes out, type **Update my playbook**.

**From the download.**

1. Put this folder inside your Google Drive for desktop folder, so it stays synced.
~~~~~~

## CHANGE uc-1.0.1-02
layer: core
op: replace
file: START-HERE.md
section: ### 1b. Connect the folder to Claude — *Verified November 2026*
protected: no
new_keys: none
reason: Tells plugin users which steps of 1b they can skip, and that a Claude project is optional for them.
BEFORE:
~~~~~~text
You need the Claude desktop app (macOS or Windows) on a paid Claude plan (Pro or higher).
~~~~~~
AFTER:
~~~~~~text
**Installed with the Ranktiva plugin?** Your folder is already connected to this chat, so skip steps 1 and 2.
A project is optional. Without one, add the folder and choose the newest Sonnet model in each new chat. With one, follow
steps 1 to 5 and add the same folder.

You need the Claude desktop app (macOS or Windows) on a paid Claude plan (Pro or higher).
~~~~~~

## CHANGE uc-1.0.1-03
layer: core
op: replace
file: START-HERE.md
section: ### 1c. Check
protected: no
new_keys: none
reason: Setup no longer asks plugin users to paste project instructions when they work in a chat outside a project.
BEFORE:
~~~~~~text
   `not yet`). This is never a stop: setup carries on either way, and Stage 1 is not marked `PARTIAL` because of it.
~~~~~~
AFTER:
~~~~~~text
   `not yet`). This is never a stop: setup carries on either way, and Stage 1 is not marked `PARTIAL` because of it.
   If setup runs in a chat outside a project (the plugin route), save `not needed (plugin)` and do not ask.
~~~~~~

## CHANGE uc-1.0.1-04
layer: core
op: replace
file: CHANGELOG.md
protected: no
new_keys: none
reason: Records this release in the changelog.
BEFORE:
~~~~~~text
## Free edition — December 2026
~~~~~~
AFTER:
~~~~~~text
## 1.0.1 — December 2026

- New second way in: the Ranktiva plugin for the Claude desktop app. It copies the playbook into a folder you
  add to a chat, starts setup, and later offers official updates (**Update my playbook**). The download still
  works as before.
- README and START-HERE Stage 1 explain the plugin route. With the plugin, a Claude project is optional.
- The recommended model is now "the newest Sonnet model" instead of a fixed version number.
- No rules, approval gates or SOP steps changed.

## Free edition — December 2026
~~~~~~

## CHANGE uc-1.0.1-05
layer: core
op: replace
file: START-HERE.md
section: ### 1b. Connect the folder to Claude — *Verified November 2026*
protected: no
new_keys: none
reason: Names the newest Sonnet model, so the text stays right when a new version comes out.
BEFORE:
~~~~~~text
4. In the model menu, choose **Sonnet 5.5**. It runs every SOP and gate, and uses much less of your plan's
~~~~~~
AFTER:
~~~~~~text
4. In the model menu, choose the newest **Sonnet** model. It runs every SOP and gate, and uses much less of your plan's
~~~~~~

## CHANGE uc-1.0.1-06
layer: core
op: replace
file: START-HERE.md
section: ## STAGE 7 — Schedules — *Verified October 2026*
protected: no
new_keys: none
reason: Names the newest Sonnet model, so the text stays right when a new version comes out.
BEFORE:
~~~~~~text
- **When:** weekly, on the operator's day and time, in the operator's timezone. **Model:** Sonnet 5.5.
~~~~~~
AFTER:
~~~~~~text
- **When:** weekly, on the operator's day and time, in the operator's timezone. **Model:** the newest Sonnet model.
~~~~~~

## CHANGE uc-1.0.1-07
layer: core
op: replace
file: START-HERE.md
section: ## STAGE 7 — Schedules — *Verified October 2026*
protected: no
new_keys: none
reason: Names the newest Sonnet model, so the text stays right when a new version comes out.
BEFORE:
~~~~~~text
and time, set **Working folder** to the playbook folder and **Approval** to automatic, and choose the model
Sonnet 5.5. Then allow folder access as in step 2.
~~~~~~
AFTER:
~~~~~~text
and time, set **Working folder** to the playbook folder and **Approval** to automatic, and choose the newest
Sonnet model. Then allow folder access as in step 2.
~~~~~~

## CHANGE uc-1.0.1-08
layer: core
op: replace
file: README.md
section: ## What you need
protected: no
new_keys: none
reason: Names the newest Sonnet model, so the text stays right when a new version comes out.
BEFORE:
~~~~~~text
- The Claude desktop app on a paid Claude plan, using the Sonnet 5.5 model, and Google Drive for desktop.
~~~~~~
AFTER:
~~~~~~text
- The Claude desktop app on a paid Claude plan, using the newest Sonnet model, and Google Drive for desktop.
~~~~~~

## CHANGE uc-1.0.1-09
layer: core
op: replace
file: README.md
section: ## Folder map
protected: no
new_keys: none
reason: Says where to get the guide, because the plugin does not include it.
BEFORE:
~~~~~~text
| `Setup and user guide.html` | Your reference guide: 51 short lessons. You don't need to read it first; open it with a double click when you want to look something up. |
~~~~~~
AFTER:
~~~~~~text
| `Setup and user guide.html` | Your reference guide: 51 short lessons, for when you want to look something up. If it isn't in your folder, get it with the free sign-up at ranktiva.com/free. |
~~~~~~

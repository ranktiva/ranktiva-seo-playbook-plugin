---
name: ranktiva-seo-playbook
description: Runs the Ranktiva SEO Playbook, an SEO, GEO & AEO framework for client websites. Use when the user types a playbook phrase such as "Start setup", "continue setup", "Ask for help:", "Run master-runner.md for DOMAIN", "Run onboarding-task.md for DOMAIN", "Run sop1-task.md to sop7-task.md for DOMAIN", "Change my playbook:", "Install update pack", "Undo change", "Update my playbook", or asks to install or set up the Ranktiva SEO Playbook. Installs the playbook into the connected folder on first use, then follows the playbook's own files.
---

# Ranktiva SEO Playbook

This plugin carries the full Ranktiva SEO Playbook (`payload/`, 65 files, Base v1.1.0). The playbook does
not run from inside the plugin. It runs from a folder on the user's computer that the user connects to
this chat: on first use this skill copies the playbook into that folder once, and from then on the
**files in that folder are the rules**. This skill only finds the folder, installs or updates the
playbook there, and hands over.

## Rules (always)

1. **Never print or paste the contents of a file in `payload/` into the chat.** Move them as files
   (copy commands and file-saving tools), never by typing their text.
2. **Never overwrite or delete a file in the user's folder.** The install stops if a playbook file is
   already there. Updates go only through the playbook's own update-pack system.
3. **One folder.** Work only in the playbook folder the user connected. Never touch any other folder.
4. **After hand-over, the folder's files decide.** Read `README.md` and `OPERATOR-REFERENCE-CARD.md` in
   the folder before answering; when the user asks for a task file, read it from the folder and follow it
   exactly. Never edit the playbook's rule files directly: changes go only through
   `playbook-change-task.md`. Files that setup and client runs create (such as `setup-status.md` and
   everything in `clients/`) are written the way the task files say. Do not work from memory of earlier chats.
5. **No secrets.** Never ask for or store an API key, password or token.

## Step 1: Find the playbook folder

1. List the folders connected to this chat.
   - **None:** say: "To use the Ranktiva SEO Playbook, open this chat in the Claude desktop app, choose
     **Add folder** and connect the folder you want the playbook in. A new, empty folder inside your
     Google Drive for desktop folder is best, for example `My Drive/Ranktiva SEO Playbook`. Then type
     **Start setup** again." Stop.
   - **More than one:** ask which one is the playbook folder. Use only that one.
2. A folder **has the playbook** if it contains both `START-HERE.md` and `playbook-changes-log.md`.

## Step 2: Install, update or hand over

**A. The folder does not have the playbook.**
- If the user asked to start or install (for example **Start setup**, "install the playbook"): follow
  `references/install.md`, then continue with **C**.
- Otherwise: say the playbook isn't installed in this folder yet, and that typing **Start setup** installs
  it and starts the guided setup. Stop.

**B. The folder has the playbook.** Read the line `- **Base version:** v…` in the folder's
`playbook-changes-log.md` and compare it with this plugin's playbook version, **v1.1.0**. New installs already have this version, so a fresh install goes straight to **C**; the update steps below are for folders that hold an older version.
- Same version: go to **C**.
- The plugin's version is newer:
  - If they typed **Update my playbook**: follow `references/update.md`.
  - If they typed **Start setup** or **continue setup**: ask once, before any setup step: "A playbook
    update (v…) is ready. I recommend installing it before setup, because it includes the latest setup
    steps. It takes about a minute and keeps your own changes. Install it now?" On yes, follow
    `references/update.md`, then go to **C**. On no, go to **C**.
  - Otherwise: tell the user once, in one line, that a new playbook release (v…) is available and that
    typing **Update my playbook** installs it safely, keeping their own changes and client files. Then go
    to **C** and carry on with what they asked.
- The folder's version is newer than the plugin's: say the plugin is out of date and can be updated from
  the Claude app's plugin settings; carry on with **C** (the folder decides).
- If the user typed **Update my playbook** and the versions are the same: say the playbook is up to date.

**C. Hand over to the playbook.** Read `README.md` and `OPERATOR-REFERENCE-CARD.md` in the folder. Then
do what the user asked exactly as the folder's files say: **Start setup** and **continue setup** run
`START-HERE.md` from its STEP 0; every other phrase is looked up in `OPERATOR-REFERENCE-CARD.md`
section 1 and runs the task file it names. From here on, Rule 4 applies to the whole chat.

## About this plugin

- Ranktiva SEO Playbook by Izzy Seri. Free. https://ranktiva.com
- The Setup and user guide and the release notes come with the free sign-up at ranktiva.com/free.
- License: PolyForm Shield 1.0.0 (see `payload/LICENSE.md`).
- Bugs: github.com/ranktiva/ranktiva-seo-playbook/issues

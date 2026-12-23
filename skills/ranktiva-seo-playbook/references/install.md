# Install the playbook into the user's folder

Run this only from SKILL.md, Step 2A. It copies the 65 playbook files from `payload/` into the user's
connected folder, checks every one, and never overwrites anything.

## 1. Check the folder

1. List what is already in the connected folder (top level and one level down).
2. If any path from `MANIFEST.md5` already exists in the folder, **stop**: say which file is in the way,
   that nothing was copied, and that the playbook should go into a new, empty folder. Never overwrite.
3. If the folder has other files that are not playbook files, say so in one line and ask whether to
   install the playbook here anyway or use a new, empty folder instead. Wait for the answer.
4. Tell the user in one line: "Installing the Ranktiva SEO Playbook (65 files) into <folder name>. This
   takes under a minute." Then go on without waiting.

## 2. Copy

Find this skill's own directory (the one that holds `SKILL.md`, `MANIFEST.md5` and `payload/`).
Copy everything in `payload/`, keeping every subfolder, into the root of the connected folder. Use the
most direct method available, in this order:

a. A shell that can see both the skill directory and the connected folder: copy with one command
   (for example `cp -r payload/. <folder>/`).
b. Otherwise: copy `payload/` with a shell command into your workspace's outputs area, then use the tool
   that saves files from your workspace to the user's computer, writing each file to its own path in the
   connected folder (subfolders included).

Never create a playbook file by typing its text, and never read a payload file into the chat.

## 3. Check

Compute the MD5 of every copied file as it now sits in the user's folder (with a shell on the user's
computer if you have one; otherwise read the files back into your workspace with a file tool and hash
them there) and compare with `MANIFEST.md5`.

- **All 65 match:** say "The playbook is installed (65 files, Base v1.1.0). The files listed under Outputs in this chat are the playbook you just installed; your folder holds the real copies." Say it once. Then continue with SKILL.md, Step 2C.
- **Any file missing or different:** copy that file again once and check again. If it still fails, stop
  and list the files that failed; tell the user nothing else was changed and that they can try again in a
  new chat or download the playbook from ranktiva.com/free instead.

## 4. Never

- Never overwrite, rename or delete a file in the user's folder.
- Never install into the user's home folder itself or into a folder that holds other people's client files.
- Never run setup steps before the check in section 3 has passed.

# Update my playbook

Run this only from SKILL.md, Step 2B, when the user typed **Update my playbook** and this plugin carries a
newer playbook release than the folder's `Base version`.

A newer plugin brings the new release in two forms: the full playbook in `payload/` (used only for new
installs) and one **official update pack** per release in `update-packs/update-pack-<version>/`.
Existing folders are always updated through the update packs, never by copying the full playbook over
them, so the user's own changes, client files and history are kept.

## Steps

1. List the update packs in this plugin (`update-packs/update-pack-*/`) that are newer than the
   folder's Base version, oldest first.
2. For each one, if the folder's `update-packs/` does not already contain that pack folder, copy the pack
   folder into the folder's `update-packs/` (same copy rules as `install.md` section 2: copy as files,
   never by typing; never overwrite). Check each copied file's MD5 against the plugin's copy.
3. Tell the user in 2 to 4 short sentences what is new in all waiting releases together, name every new cost, say that
   their own changes and client files are kept and that the update can be undone, and ask once: "Install it?" If they
   type **show me the changes**, show the list first and ask again.
4. On yes, hand over to the playbook: for each pack, oldest first, follow `playbook-change-task.md` in the folder
   (check, back up, apply, verify, log, finish). The user's yes is the approval for every change with the status READY.
   Don't ask again for each change, also when the folder still holds an older `playbook-change-task.md` that takes the
   changes one at a time. Ask separately only for a CONFLICT with the user's own change, and for changes to safety
   gates, which need the exact words the task file gives. Do not apply a pack any other way.
5. If a pack reports a conflict with the user's own change, follow `playbook-change-task.md` (it explains
   the choices). Never force a pack.

## If this plugin has no update pack for the gap

If the plugin's version is newer but no update pack covers the step from the folder's version, stop and
say so: nothing was changed, and the user should report it at
github.com/ranktiva/ranktiva-seo-playbook/issues.

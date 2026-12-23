# sop6-task.md
### Ranktiva SEO Playbook — Claude Task File
### SOP-6: Execution — automated on WordPress (Respira), or a change list for any website
### Version: Base v1.1.0

> Runs after Gate 2 is cleared and approved files are in `sop5-content/approved/`.
> Default mode: nothing is ever written to a live published original. **Every change to a published page (body, internal links, page title, SEO title, SEO description) is made on a Respira copy**; brand-new pages and posts are built as **drafts on the live install** — no staged clone, no site copy, no migration. Claude returns the previews in chat; the operator reviews and approves at E7. At E8 each copy goes live by **approval** (E1c): the operator opens an approval link on any device, or writes "approve" in chat naming the pages and Claude runs the approval. Approval keeps the original's post ID and URL. Brand-new pages and posts are published in place (same ID and slug). Every change is snapshot-backed and reversible via per-snapshot restore.
> **Two modes** (chosen first, in CONNECTION → Execution mode): **automated** — WordPress with Respira, as described
> throughout this file; **manual** — any website: Claude writes a change list with the exact approved text, you or the
> site's web person apply it, and Claude verifies the live pages (MANUAL MODE section).
> In automated mode, Respira MCP must be active and connected to {{domain}} before this task runs. Confirm before starting.
> Contains Gate 3 (E7) — an in-chat **preview / change-list review + approval** gate. It is a human gate, NOT manual publishing; the operator never goes site-by-site. Approving needs no WordPress sign-in (E1c). WordPress admin is used only to remove items (RULE 3.1).
> Client approval is separate and unchanged: clients approve CONTENT AS A FILE at Gate 2. Clients never see the site or the drafts.
> Work log entries are written to `work-log-entries.md` in the month's execution folder as each step completes, and compiled in E9.

---

**⛔ NO SILENT DEVIATION (this task too, also when it is run on its own).** Before the first step, read the section NO SILENT DEVIATION in `master-runner.md` and follow it. In short: no change to a limit, a setting, a step, the data pulled or a check without the operator's yes first, or the operator's own instruction; every exception is recorded at once in `clients/{{domain}}/cycle-log.md` and listed in this task's operator notification.

## CONNECTION

**Execution mode — decide first, before any Respira call.**
1. Read `{{cms}}` from client-onboarding.md. If it is blank: fetch `https://{{domain}}/wp-json/`; a WordPress REST
   response → propose `wordpress`, otherwise `other`; confirm with the operator and record it in client-onboarding.md.
2. `{{cms}}` ≠ `wordpress` → `{{sop6_mode}}` = `manual`. Skip the Respira readiness handshake and E0 Parts A–D.
3. `{{cms}}` = `wordpress` → run the Respira readiness handshake below. If probe 1 or 2 fails, stop and ask the
   operator: "Respira isn't connected to {{domain}}. Connect it and reply **retry**, or reply **manual mode** to get
   this month's change list instead." Only an explicit **manual mode** reply sets `{{sop6_mode}}` = `manual`.
   Otherwise `{{sop6_mode}}` = `automated`.
4. Record `SOP-6 mode: automated|manual — <reason>` in `staging-notes.md` and in the operator notification.

MCP connections active for this task:
- **Respira MCP (automated mode only):** must be active and connected to {{domain}} before starting. Respira operates directly on the **LIVE** WordPress install.
- **Files:** read and write the local playbook folder (kept in sync by Google Drive for desktop). Never edit files through a Google Drive connector.

**No DataForSEO / Google-data connection calls for data COLLECTION.** **DataForSEO is permitted for VERIFICATION** (front-end render, indexability, schema, llms.txt checks) by any SOP step.

**Respira readiness handshake — run before anything else.** Run these probes in order:
0. **TOOLS PRESENT** — confirm `respira_create_approval_link` and `respira_approve_duplicate` are both in this chat's tool list (they need a current Respira plugin and connector). Either one missing → stop and ask the operator: "Respira's approval tools aren't available in this chat. Update the Respira plugin and connector, start a new chat and reply **retry**; or reply **manual mode** to get this month's change list instead."
1. **ACTIVE SITE** — call `respira_get_active_site`. Confirm it resolves to {{domain}}. If it targets a different site → `respira_switch_site` to {{domain}}. If {{domain}} is not connected → STOP and notify the operator.
2. **BUILDER / ENVIRONMENT** — call `respira_get_builder_info`. Record page builder + version, WordPress + PHP version, active theme, and RTL/locale. Hold for E1/E3.
3. **SEO PLUGIN** — detect the active SEO plugin and set `{{seo_plugin}}` (the SEO plugin confirmed in E0; RankMath / SEOPress also supported). (Month >1 may instead read it from the previous `staging-notes.md`.)
4. **DIRECT-EDIT POSTURE** — confirm direct editing (`respira_allow_direct_edit`; WordPress admin → Respira settings; per-site; default OFF) is **OFF** and note it. It stays OFF for the run: page changes, titles and SEO fields all go on a Respira copy and go live by approval (E1c). It is switched ON only under the RULE 3.3 fallback. Also confirm **Auto-publish drafts is OFF** (preserves the human gate; OFF by default).
5. **CACHE STACK** — identify every cache layer the site has and how each is purged (cache plugin, server cache, host CDN) and record it in the profile §10. `respira_purge_cache` reports which layers it purged and which it did not find: read that report and purge the rest by the profile's method. The purge method is required before front-end verification (CROSS-CUTTING RULE 3.4). If nobody knows it, use the header check in E8.5 ("no page cache found").

Do not proceed past a step-0, step-1 or step-2 failure. Step 3–5 findings are recorded and branch as noted.

---

## OPERATOR SETUP CHECK (automated mode)

One check limits a step until it passes. It never blocks a run:

1. **Focus keyword access.** Some Respira connections cannot read the SEO plugin's focus-keyword field
   (`_yoast_wpseo_focuskw`), so it could not be restored from a snapshot. Test once per site: `respira_read_page` with
   `include=meta.all`. If that is blocked, **E4 writes meta title + description only** (no focus keyword) and the E7
   focus-keyword check is N/A; record the result in `staging-notes.md`. If it works, E4 may also write the focus keyword.
> **Note (not a setup item) — schema placement:** body-native JSON-LD (E5) is the standard for all packages, including the AEO/GEO Full layer. Google reads JSON-LD in head or body; no head placement or manual procedure is required.

---

## RESPIRA MCP — CONFIRMED CAPABILITY REFERENCE
*Verified September 2026 on a test WordPress site by independent evidence — storage extract / raw builder read / front-end fetch — never tool self-report, native tools only. Update this block if capabilities change.*

### CAN DO (native, verified)

| Capability | Native tool | Status |
|---|---|---|
| Build a new Elementor page from native widgets | `respira_build_page` | verified |
| Edit an existing Elementor element in place | `respira_update_element` | verified |
| Add a native paragraph / text | `respira_add_text` | verified |
| Add an HTML widget (carries `<script type="application/ld+json">`) into page **body** | `respira_add_html` | verified |
| Duplicate a page (draft, auto-snapshots a `base`) | `respira_create_page_duplicate` | verified |
| Write per-post SEO meta (title, description) — on a Respira copy or a new draft, never on a published original (RULE 3.3 fallback aside) | `respira_update_page` (`seo` field, or the SEO plugin's `meta` keys) | verified |
| Put a Respira copy live onto its original (keeps the original's post ID and URL; a snapshot is taken first) | `respira_create_approval_link` (the operator approves) / `respira_approve_duplicate` (Claude, only after a chat "approve") | per the tools' descriptions (November 2026); read back on the first live run for each site |
| Read back allowlisted meta (title, metadesc) | `respira_read_page` (`include=meta` → `meta.allowlisted`) | verified |
| Extract persisted builder content (cache-immune read) | `respira_extract_builder_content` | verified |
| Content-search persisted builder data | `respira_find_element` | verified |
| Create/update/list/read a **custom-post-type** post | `respira_create_custom_post`, `respira_update_custom_post`, `respira_list_custom_posts`, `respira_get_custom_post` | verified |
| Set a featured image natively (existing attachment or upload) | `respira_update_custom_post` / `create_custom_post` (`featured_media`) | verified |
| Copy-content inject of a duplicate onto the live original. Possible, but **not a go-live path** (go-live = E1c approval) | `respira_extract_builder_content` → `respira_inject_builder_content` (`mode:replace`, `confirm_replace:true`, `edit_target:"live"`) | verified |
| Enumerate per-post snapshots | `respira_list_snapshots` | verified |
| Roll back via per-snapshot restore | `respira_restore_snapshot` | verified |
| Editor-integrity / outline parse | `respira_get_page_outline` | verified |
| Ability / schema discovery | `respira_search_abilities`, `respira_get_elementor_widget_schema`, `respira_get_builder_info`, `respira_get_active_site` | verified |

### CANNOT DO (native path proven absent)

| Not possible natively | Evidence | Consequence |
|---|---|---|
| Session-level rollback (`respira_restore_session`) | verified — returns `session_id is required` even with a valid id from `begin_session`; the param isn't reaching the backend | **Rollback = per-snapshot restore only.** Report bug to Respira. |
| Remove (trash or delete) a page, post or copy through Respira | On a published page Respira puts any edit, including a status change, on a draft copy, so a "trash" status makes a new copy instead of removing anything; `respira_delete_page` and `respira_reject_duplicate` can delete for good | **Never remove anything through Respira.** Removal = WordPress admin only (RULE 3.1). |
| Inject JSON-LD into `<head>` | verified — no schema-emitting ability; Yoast schema meta unverifiable + can't emit custom types; no head/snippet tool; `elementor_add_custom_js` strips `<script>` | Schema is **body-only** natively. Body JSON-LD is the standard; no head placement needed. See E5. |
| Write a web-root file (e.g. hand-authored `/llms.txt`) | verified — only `write_theme_file`/`append_theme_file` exist (theme dir), no root write | llms.txt = SOP-6 hands the exact approved file to whoever has hosting access to upload to the site root (E6); no llms.txt plugin. |
| Read focus keyword back | verified — `_yoast_wpseo_focuskw` not in `meta.allowlisted`; `include=meta.all` blocked (the test connection lacked that scope) | Don't write focuskw unless the OPERATOR SETUP CHECK passes. |
| Purge every cache layer in one call | `respira_purge_cache` purges the caching plugins it recognises and reports them (`purged` / `not_found`); a server cache or CDN it does not list is not purged | Read its report; purge any other layer by the profile's method (§10), then confirm a fresh response. See RULE 3.4. |
| Install/activate a plugin | verified — install/activate abilities exist but are hard-gated by site-wide `respira_enable_plugin_management` (=0) | Plugin install = manual/operator, scoped on-then-off. Not needed for SOP-6. |
| List custom post types | verified — `respira_list_custom_post_types` returns 0 (theme-registered CPTs aren't Respira-created) | Enumerate CPTs from the design profile (§8), not from Respira. |
| Hard-delete safely | `respira_delete_page` can delete for good | **Never call `respira_delete_page` or `respira_reject_duplicate`.** Removal = WordPress admin Trash only (RULE 3.1). |

### DRAFT PREVIEW / REVIEW ARTIFACT (native, verified — feeds the E7 gate)

`respira_mint_design_preview(post_id)` renders an **unpublished draft's real design** — inside the live theme's header/footer — via a **15-minute signed URL** that requires **no login and no publish**, so the draft is directly screenshottable. This is the **E7 review artifact** for E1 built drafts and E3 edited duplicates. On Theme-Builder themes the plain `?preview=true` URL shows a login-walled 404/shell — do **NOT** use it; use `respira_mint_design_preview`.

### RESPIRA OPERATING NOTES (apply every run)
- **Move top-level sections one at a time.** A batch move to the page root can land a section inside another one. Use single moves for root-level sections; batch moves only inside a section.
- **Insert photos by URL, with alt text on each image element.** A background image carries no alt text at all.
- **Signed preview links expire.** Mint a fresh `respira_mint_design_preview` link each time a preview is sent (15 minutes by default; pass `ttl_days` when a person will open it later), state its expiry next to it, and never reuse an old link.
- **Approval has two routes, neither needs a WordPress sign-in (E1c).** An approval link the operator opens, or `respira_approve_duplicate` after the operator's chat "approve" naming the pages. The Respira key's user must be a WordPress administrator. If the site asks for an approval token, show the operator what will change and send the token back only after their yes.
- **Never test a capability with a write.** A write to a published page that changes nothing still creates a stray copy waiting for approval. Test settings by reading them. If a stray copy is created, record it in session-manifest.md and have it removed in WordPress admin (RULE 3.1).
- **Build new builder elements inside a section,** not loose at the top level (a loose element can gain an unwanted boxed wrapper).
- **Never overwrite a draft that changed since you read it.** Pass `expected_version` on page updates where the tool offers it; on a version conflict, read again and reapply your change. The HTML widget tool (`respira_add_html`, used for structured data) takes no version and should only add to a page, so check around its write: read the page's current content just before it writes, read the page back just after, and confirm that the earlier content is still there with the widget added. If earlier content is gone, restore the page from the snapshot taken before that write (RULE 3.2), tell the operator, and record it in session-manifest.md. This is a check before and after the write, never a refusal: replacing a draft with approved content and adding to a draft both stay allowed.

---

## CROSS-CUTTING RULES (apply across all E-steps)
*Per-step sections REFERENCE these rules rather than repeat them.*

### 3.1 No hard delete; removal in WordPress admin only
- `respira_delete_page` and `respira_reject_duplicate` can delete for good. Both are **banned** in this SOP.
- Removing anything (rejected drafts, stray copies, leftover backup copies, published pages) is done **in WordPress admin only, by the operator** (Pages or Posts → Trash; recoverable). Claude gives the operator the exact title and post ID of each item and records each removal in session-manifest.md.
- **Never** set a page or post to status `trash` through Respira: on a published page Respira puts the change on a new draft copy instead of removing anything.

### 3.2 Snapshots & rollback
- Snapshots are **per-post** and **auto-captured** — there is no "take a snapshot" tool. They appear on duplication (`base`) and around writes (`before_edit` / `before_live_edit` / `after_live_edit` / `after_edit`).
- Enumerate with `respira_list_snapshots`; roll back with `respira_restore_snapshot` (verified byte-exact via `builder_hash`).
- `restore_session` is **broken** — never rely on it.
- The write response does **not** surface the `snapshot_uuid`; retrieve it via `list_snapshots`.
- **Meta-only writes are NOT covered by the snapshot's `allowlisted_meta_hash` for non-allowlisted keys** (e.g. focuskw) — another reason not to write focuskw.

### 3.3 Direct-edit gate (fallback only)
Direct editing (`respira_allow_direct_edit`; WordPress admin → Respira settings; per-site; default OFF) gates all writes to live published originals. It stays **OFF**.
- **Titles and SEO fields never need direct editing at go-live.** Body, internal links, page title, SEO title and SEO description all go on the Respira copy and go live by approval (E1c).
- **Fallback:** direct editing is switched ON only for a field the approval is proven not to carry (E1c read-back → OPEN item), and only with the operator's approval for that named scope (page + field). Sequence: the operator approves the scope → ON → write only that field → OFF → read the setting back and confirm it is OFF. Record the ON/OFF times in session-manifest.md; close the OPEN item only after the read-back matches. If the setting won't save, hand the field over as a change-list item instead (`handed-over`, verified at E8.5).
- Keep **Auto-publish drafts OFF** (preserves the human gate; it is OFF by default).

### 3.4 Cache: purge-before-verify
- `/llms.txt` and pages can be served as **long-lived static assets** by Nginx (`Cache-Control: max-age=315360000`, `Expires 2037`). Respira **cannot** purge this edge layer.
- **Meta writes self-purge** (verified: front-end served new values immediately).
- **Builder-content writes to existing live pages do NOT reliably self-purge** (verified: front-end stale after inject-to-live).
- **Snapshot restores and settings/file writes (llms.txt) do NOT self-purge.**
- **Rule:** after any approval of a copy onto a live page (E1c), any settings/file write, or any rollback → **purge every cache layer the site has before front-end verification** (profile §10 `cache_purge_method`: cache plugin, server cache, host CDN). New pages/drafts have no prior cache. When in doubt, purge.
- **Every layer, then a fresh response.** A site can stack several caches. After purging, confirm a cache MISS (profile §10 `cache_miss_header`) or a demonstrably fresh render on the **plain** URL before any front-end check. A request with a cache-bypass header or query string proves nothing about what visitors are served (E8.5).
- **After any Respira write session** (including approvals): purge as above, then confirm that the page's builder-generated CSS files load (HTTP 200) on the plain URL (E8.5 check 12).
- If nobody knows the cache setup, the E8.5 header check decides ("no page cache found").

### 3.5 Independent verification
Every SOP verification step reads **persisted data** (`extract_builder_content` / `read_page include=meta`) or **front-end HTML** (after purge) — never tool self-report alone. For "does it render" claims, use a front-end fetch (WebFetch / browser DOM / DataForSEO; **not curl** — the host may be egress-blocked to curl).
- **Confirm a web-fetch result with DataForSEO before acting on it.** A "page still live / page gone / file stale" result from a web fetch can come from the fetch tool's own cache. Confirm it with DataForSEO `on_page_instant_pages` first.

### 3.6 Assert indexability on the production domain
In the direct-on-live model there is no separate clone site. Any draft, duplicate preview, or legacy environment may carry a `noindex, nofollow` or non-production robots context — **never read that as the live signal.** E8.5 must assert indexability **only against the production domain** post-go-live.

### 3.7 Native-only discipline
No arbitrary PHP execution, no raw page-builder data blobs, and no non-native writes in the monthly content path. If a step is only possible non-natively, that is a finding, not a workaround.

### 3.8 Design profile: real, operator-verified, required before a page build
- Every WordPress client has `clients/{{domain}}/site-formatting-{{domain}}.md` documenting the site's **real** design system, built from **at least 2 live pages the operator confirms look right**, never from pages the playbook built (they can carry the playbook's own mistakes).
- Required contents (`TEMPLATE-site-formatting.md` §14): banner settings; section and card patterns; background rhythm; typography; image usage; the standard contact block; an approved template page ID; and the page skeleton (the section order a page follows).
- The profile records its reference pages and the operator's confirmation (`reference_pages`, `operator_verified: true`, date).
- **Hold rule:** if the profile is missing, lacks a required item, or was never checked against operator-approved pages, E1 and E3 do not build. Build or verify the profile first (onboarding STEP 4B), then resume. Steps that build no page layout (E2 posts, E4, E5, E6) may run. A file that only records past fixes is not a design profile.

---

## INPUTS REQUIRED BEFORE STARTING

- [ ] `clients/{{domain}}/CLIENT-RULES-AND-DECISIONS.md` — read in full; hard rules and committed instructions held as binding (read FIRST — see STEP 0)
- [ ] `clients/{{domain}}/client-inputs/` — every file read
- [ ] `clients/{{domain}}/sop5-content/approved/` — contains this month's approved content files
- [ ] `clients/{{domain}}/client-onboarding.md` — available for variables
- [ ] `clients/{{domain}}/sop4-strategy/p3-keyword-strategy.md` — available (Month 1 only for E0 Part C)
- [ ] `clients/{{domain}}/site-formatting-{{domain}}.md` — design profile (automated mode): present, complete and operator-verified against at least 2 operator-approved pages (RULE 3.8). Missing / incomplete / unverified → E1 and E3 wait until it is built or verified. Includes the **taxonomy model** (category-model vs CPT-model) and the **theme-capability** facts read in E0.
- [ ] Automated mode: Respira MCP connected and verified (readiness handshake above passed). Manual mode: not needed.

If any condition is not met: stop and notify operator.

---

## STEP 0 — Load Client Variables

**⛔ FIRST — read the client's standing rules and inputs (mandatory, before building or publishing anything).**
Before building or editing any page, read `clients/{{domain}}/CLIENT-RULES-AND-DECISIONS.md` in full and
EVERY file in `clients/{{domain}}/client-inputs/` (both created and maintained by onboarding-task.md).
Treat the hard rules and committed instructions as BINDING — every page built, edited, or published this
run must reflect the client's committed instructions. Where a client rule conflicts with a default in this
task file, the client rule wins, UNLESS it conflicts with a hard gate, a factual/verification requirement,
the CANONICAL NAP, or the snapshot-before-write / no-hard-delete safety rules — then STOP and flag the
operator rather than guess. If `CLIENT-RULES-AND-DECISIONS.md` is missing, note it in the operator
notification and continue from client-onboarding.md, but flag that onboarding did not seed the rules file.

Read `clients/{{domain}}/client-onboarding.md`. Extract and hold in memory:

| Variable | Used in |
|---|---|
| `{{domain}}` | All steps |
| `{{client_name}}` | Notifications |
| `{{hosting_provider}}` | E0 Part B — caching/plugin decisions |
| `{{local_seo}}` | GBP delivery note in E9 |
| `{{city}}` | GBP delivery note |
| `{{agency_id}}` | Master Excel |
| `{{month_number}}` | Auto-calculated |

**Auto-calculate:**
- `{{snapshot_date}}` = today's date (YYYY-MM-DD)
- `{{month_number}}` = months elapsed since `{{project_start_month}}` + 1
- `{{month_year}}` = current month-year slug (e.g. `june-2026`)

**Determine monthly vs Month 1 logic:**
- `{{month_number}}` = 1 → run E0 Parts B, C, and D
- `{{month_number}}` > 1 → skip E0 Parts B, C, and D; read `{{seo_plugin}}`, the taxonomy model, and theme-capability facts from the previous `staging-notes.md` / the design profile.

**Read approved content list:**
Scan `clients/{{domain}}/sop5-content/approved/` and hold a list of all files present.
Determine which execution steps to run based on what is in the approved folder:
- Any `s1a-*` or `s3a-*` files → run E1 (once per file) — service pages, local landing pages
- Any `s2a-*` or `s6a-*` files → run E2 (once per file) — blog posts and case studies. Case studies default to POSTS; if the strategy designates one as a cornerstone PAGE, route that file to E1 instead.
- Any `s4a-homepage-*` file → run E3
- Any `s5a-meta-*` file → run E4
- Any `s5d-author-schema-*` file → run E5. (E5 also handles any standalone JSON-LD block targeting a page not already given inline schema in E1/E2; its replace-if-exists guard keeps this idempotent.)
- Any `s5c-llms-txt-*` file → run E6
- Any `s5b-gbp-description-*` file → NOT executable via Respira (no GBP integration); route to operator delivery and log under E9 off-site work

Note: S1A/S2A approved files carry a `-reviewed-` infix; the `s1a-*` / `s2a-*` prefix globs still match them.

**Manual mode:** the same routing decides what goes into the change list. Each routed file becomes one or more
change-list items in MANUAL MODE M1 instead of an E1–E6 build. GBP files still go to operator delivery.

**Initialise work log collection:**
Create `clients/{{domain}}/sop6-execution/{{month_year}}/work-log-entries.md` if it does not exist (create the folder first if needed; on a restart keep the file and everything in it). `{{work_log_entries}}` means the content of this file. Each of E1–E8 appends its WORK LOG ENTRY block to the file on disk as soon as the step completes, never only in chat, so a new task, a long chat or a lost connection loses nothing. E9 compiles the full list from the file.

**Create execution folder if needed:**
Ensure `clients/{{domain}}/sop6-execution/{{month_year}}/` exists.
If not: create it. Create an empty `staging-notes.md` file inside it. (Name retained for continuity with existing client folders; holds the E0 audit + session notes. It does not imply a staging environment.)

**Set output path:** `clients/{{domain}}/sop6-execution/{{month_year}}/`

**Create session manifest:**
Create `clients/{{domain}}/sop6-execution/{{month_year}}/session-manifest.md` with the following content:

```
# Session Manifest — {{domain}} — {{month_year}}
Session date: {{snapshot_date}}

## Planned operations
[Claude lists each planned E1/E2/E3/E4/E5/E6 operation — slug, type, action]

## Creation registry
[Append one line per created item: CREATED: [slug] | ID: [id] | Type: [page/post] | Timestamp: [ts]]

## Status changes
[Append one line per status change: STATUS CHANGE: [slug] | ID: [id] | [old]→[new] | Timestamp: [ts] | Reason: [reason]]

## E8.5 live verification
[One line per URL verified: VERIFIED LIVE: [slug] | [result] | [timestamp]]

## Open items
[Mirror of open-items.md entries — any OPEN item recorded here too]

## Policy: Claude NEVER hard-deletes content.
Removals (rejected drafts, stray copies, leftover backup copies) are done in WordPress admin only, by the operator (Trash; recoverable). Each removal is logged above with its post ID.
Respira is NEVER used to remove anything: no status "trash", no respira_reject_duplicate.
respira_delete_page (permanent) is BANNED (CROSS-CUTTING RULE 3.1).
Any hard-delete is a manual operator action — must be recorded here with reason and actor.

## Approvals and direct editing
[One line per go-live: APPROVED: [slug] | original ID: [id] | copy ID: [id] | route: approval link / chat "approve" ([operator's words, ts]) | read-back: title / SEO title / SEO description match: yes/no | Timestamp: [ts]]
[RULE 3.3 fallback only: DIRECT-EDIT ON/OFF: [scope] | ON [ts] | OFF [ts] | OFF confirmed by read-back]
```

**Create open-items.md:**
Create `clients/{{domain}}/sop6-execution/{{month_year}}/open-items.md` (empty — entries appended during E1–E8 as deferrals and failures arise). Any OPEN item logged here blocks E9 from marking the run complete.

**Create publish-log.md (delivery record — the canonical record SOP-7 reads):**
Create `clients/{{domain}}/sop6-execution/{{month_year}}/publish-log.md` NOW, with the header below. This is the per-item delivery record. Every item built as a draft on live is appended here at E1/E2/E3 with State `draft-on-live`; E8 annotates published items to `published-live`; E8.5 annotates verified items to `live-verified`. It is written at build time and does NOT depend on go-live (E8) running — never left empty once SOP-6 has built anything.

```
# Publish Log — Delivery Record — {{domain}} — {{month_year}}
Generated by SOP-6 on {{snapshot_date}}.
State legend: draft-on-live → published-live → live-verified. SOP-7 counts ONLY published-live and live-verified as delivered; draft-on-live means built-but-not-published (NOT delivered).
Manual mode: handed-over → applied-by-operator → live-verified. SOP-7 counts ONLY live-verified manual items as delivered; handed-over items not applied this cycle are carried to next month (not failures).

| Slug | Type | Title | State | Draft-preview / Live URL | Live-verified (E8.5) | Timestamp |
|------|------|-------|-------|--------------------------|----------------------|-----------|
```

**Record-file creation gate (BLOCKING — assert before running E1):**
Confirm all FOUR record files now exist on disk in `clients/{{domain}}/sop6-execution/{{month_year}}/`: `staging-notes.md`, `session-manifest.md`, `open-items.md`, `publish-log.md`. If any is missing after the create steps above → **HARD STOP.** Re-create the missing file(s) and re-assert. Do not enter the E1–E6 content loop until all four exist. (A past incident showed that an execution folder can be left empty; this gate prevents that.)

**Load design profile** *(automated mode only — manual mode skips it)*:
Read `clients/{{domain}}/site-formatting-{{domain}}.md`.

Apply RULE 3.8. The profile is usable only if it exists, holds every required item (§14) and is marked `operator_verified: true` with at least 2 operator-approved reference pages the playbook did not build.

- **If ABSENT, INCOMPLETE or NOT operator-verified:** E1 and E3 wait (there is no "bootstrap" build). Before any E1/E3 item:
  1. Tell the operator: "The design profile for {{domain}} is missing / incomplete / unverified. Page builds are on hold until it is built or verified. Please name at least 2 live pages that look right."
  2. Create the file from `TEMPLATE-site-formatting.md` if absent. Read the operator's reference pages (builder settings, reads only, plus the rendered look) and fill every required item, including the approved template page ID and the page skeleton.
  3. Show the operator the filled profile next to the reference pages. Only on their confirmation set `operator_verified: true`, `reference_pages` and the date.
  4. Then run E1/E3. Until then, log `OPEN: DESIGN PROFILE — E1/E3 on hold` in open-items.md. E2, E4, E5 and E6 may run.

- **If PRESENT, complete and operator-verified:** apply all profile rules at E1/E3 build time; every draft still passes the E7 DESIGN CHECK.

**Log:** `SOP-6 started — {{domain}} — {{snapshot_date}} — Month {{month_number}}`


**OVERLAY HOOK `H6-execution` (site type — execution specifics):** if `{{site_type}}` ≠ `none`, read section `H6-execution` of `overlays/{{site_type}}/overlay.md` now and apply its additions at the steps it names. Additions are additive only: they never override a gate, HARD STOP, data-integrity rule, white-label rule, package limit or language-pack rule. An empty section means nothing to add. `{{site_type}}` ≠ `none` and the overlay file missing → HARD STOP.

**Language pack:** `{{lang.*}}` and `{{label.*}}` resolve from `language-packs/<code>/` as set out in master-runner → LANGUAGE PACKS & OVERLAYS (client content: `{{language_pack}}`; client reports: `{{report_language}}`). Missing pack or key → HARD STOP.

---

## MANUAL MODE — change list for any website (M1 → ⏸ GATE 3M → E8.5 → E9)

*(Runs only when `{{sop6_mode}}` = `manual`. Automated mode continues at STEP 1.)*

In manual mode Claude writes nothing to the website. You (or the site's web person) apply the approved changes by
hand from a change list; Claude then checks the live pages. CROSS-CUTTING RULES 3.1–3.4 and 3.7 have nothing to act
on in this mode; RULE 3.5 (independent verification) and RULE 3.6 (indexability on the production domain) apply to E8.5.

### M1 — Build the change list

Build `clients/{{domain}}/sop6-execution/{{month_year}}/change-list-{{month_year}}.md` from the approved files routed
in STEP 0. If the operator will forward it to someone else, also save it as `change-list-{{month_year}}.docx` (docx
skill), with the same content.

Rules:
- Copy approved content exactly. Never rewrite, shorten or "improve" text the client approved at Gate 2.
- Every item gets an ID (`M-01`, `M-02`, …), a target URL, what to do, and the exact text to paste.
- JSON-LD uses the production domain `https://{{domain}}/…` in every `@id`, `url` and `sameAs`.
- Instructions are plain and platform-neutral ("in your website editor"). If `{{cms_name}}` is set you may name the
  platform, but never invent platform-specific menu paths.
- Client content stays in `{{language_pack}}`; the instructions around it are in English.
- Homepage changes: read the current text from the live page first, and show current → new for each section.

Change-list structure:

```
# Change list — {{client_name}} ({{domain}}) — {{month_year}}
Prepared {{snapshot_date}}. Apply each item, then tell Claude which items you applied.

## How to use this list
1. Apply the items in order. Each one says where, what, and the exact text.
2. Copy the text exactly as written — don't retype it.
3. When done, reply in Claude: Manual changes applied for {{domain}} {{month_year}}: M-01, M-02 … (or: all)

## M-01 — New page: [page title]            (from an s1a-/s3a- file)
- Create a new page at: https://{{domain}}/[slug]
- Page heading (H1): [exact]
- SEO title: [exact]
- Meta description: [exact]
- Page content: [exact approved body, with its headings and lists]
- Internal links to add: [anchor text → URL, …]
- Schema: add the JSON-LD block from item [M-xx] to this page (or: none)
- Applied: ☐ yes ☐ skipped

## M-02 — New blog post: [title]            (from an s2a-/s6a- file)
- Same fields as a page, plus category and tags.

## M-03 — Homepage changes                  (from the s4a- file)
- For each section: Current text (exact, from the live page) → New text (exact).

## M-04 — SEO titles and descriptions       (from the s5a- file)
| Page URL | Current title → New title | Current description → New description |

## M-05 — Schema (JSON-LD)                  (from the s5d- file and page schema)
- One block per page: add it to the page body, or to the site's custom-code area for that page.

## M-06 — llms.txt                          (from the s5c- file)
- Publish this exact file at https://{{domain}}/llms.txt (site root, plain text).

## Not for the website — Google Business Profile description (from the s5b- file)
- Enter this text in the Business Profile yourself: [exact]
```

For each item, add a row to `publish-log.md` with State `handed-over` (URL = the target URL), and list each item in
`session-manifest.md` under Planned operations.

### ⏸ GATE 3M — MANUAL APPLY & CONFIRM

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Update MASTER-CLIENT-STATUS.xlsx:
- Current Status: `Gate 3M — change list with operator`

Notify operator:

---
**⏸ GATE 3M — Change list ready — {{client_name}} ({{domain}}) — {{month_year}}**

**File:** `clients/{{domain}}/sop6-execution/{{month_year}}/change-list-{{month_year}}.md` (plus the .docx if you asked for one)

**Action required:**
1. Apply the items on the website, or send the list to the person who edits the site.
2. Reply with the items that are now live: `Manual changes applied for {{domain}} {{month_year}}: M-01, M-03` (or `all`).
3. Items you don't list are carried over to next month — nothing is lost.

Claude then checks every applied item on the live site (E8.5) before anything counts as delivered.

---

*This task is now paused. It resumes only on the reply above.*

### M3 — On resume: record, then verify live

*(Runs from the trigger `Manual changes applied for {{domain}} {{month_year}}: [IDs or all]`.)*

1. In `publish-log.md`, set each listed item from `handed-over` to `applied-by-operator` (with a timestamp). Items not
   listed stay `handed-over`; add "carried to next month" to their row. Do NOT put carried items in `open-items.md`
   (they are not failures).
2. Set `{{publish_list}}` = the live URLs of the applied items and run **STEP 5.5 — E8.5** for them, with these
   manual-mode adjustments:
   - **Check 7 in manual mode — the approved text is live:** besides the body text comparison, the page's `<title>`,
     meta description and H1 match the change list exactly (compare after trimming whitespace); for schema items
     the expected JSON-LD `@type` is present; for llms.txt the served file matches the change list. A mismatch is
     a FAILED check (OPEN), with the difference shown. Checks 8 and 12 do not run in manual mode; checks 9 to 11
     do (check 9: title and H1 only).
   - **Site-level S1:** check `robots.txt` and each page's meta robots only (there is no WordPress setting to read).
   - **Cache:** if a check fails right after the change was applied, ask the operator to clear the site's cache (if it
     has one) and re-run that check once before recording it OPEN.
   - On pass, set the item's State to `live-verified`.
3. Continue with STEP 6 — E9. Work-log entries for manual items read:
   `[CONTENT] Change-list item M-xx applied by your team and verified live  │  [URL]  │  [client benefit]`

---

## STEP 1 — E0 Part A: Pre-Execution Checklist

**This is an operator step. No Claude prompt. Notify operator to run the checklist.**

Notify operator:

---
**📋 E0 Part A — Pre-Execution Checklist — {{client_name}} ({{domain}})**

Before proceeding, confirm every item:

**Always:**
- [ ] Respira MCP toggle enabled in Claude connected tools
- [ ] `respira_get_active_site` resolves to {{domain}} (Respira is pointed at the correct live site)
- [ ] WordPress admin accessible to the operator (needed to remove items, RULE 3.1, and for any manual operator steps)
- [ ] Direct editing confirmed OFF (per-site; default OFF). It stays OFF: titles and SEO fields go on the copy. ON only under the RULE 3.3 fallback
- [ ] `respira_create_approval_link` and `respira_approve_duplicate` are in this chat's tool list (CONNECTION step 0)
- [ ] Auto-publish drafts is OFF (preserves the human gate)
- [ ] Approved content files present in `sop5-content/approved/`
- [ ] `sop6-execution/{{month_year}}/` folder and `staging-notes.md` created
- [ ] `site-formatting-{{domain}}.md` present, complete and operator-verified (RULE 3.8). Otherwise E1/E3 wait until it is built or verified

**Month 1 only:**
- [ ] First time SOP-6 has run for this client — confirmed
- [ ] Respira connected and pointed at the live {{domain}} install
- [ ] `sop4-strategy/p3-keyword-strategy.md` is available

If any item cannot be confirmed: stop. Do not proceed until resolved.
Confirm when checklist is complete.

---

## STEP 2 — E0 Part B: Plugin Audit (operator/manual)
*(Month 1 only — skip if `{{month_number}}` > 1)*

If `{{month_number}}` > 1:
Read `clients/{{domain}}/sop6-execution/` for the most recent previous `staging-notes.md`.
Extract the "SEO plugin in use" line and hold as `{{seo_plugin}}`. Log and proceed to Step 4.

**Respira cannot list or install plugins in the default posture.** The plugin-management abilities exist but are hard-gated by a site-wide setting, `respira_enable_plugin_management` (default OFF). That toggle is **not enabled by default and is NOT required for SOP-6 content execution.** So the Month-1 plugin audit is an **operator/manual** step — Claude does not auto-list or auto-install plugins.

**If Month 1 — read before running:**
- `clients/{{domain}}/client-onboarding.md`

Notify operator:

---
**🔌 E0 Part B — Plugin Audit (manual) — {{client_name}} ({{domain}})**
Hosting provider: {{hosting_provider}}

In wp-admin → Plugins, confirm the following and report back. Claude will record your findings in `staging-notes.md`; it will NOT install anything (Respira plugin management is disabled by default and is not needed for SOP-6).

**SEO plugin (must have exactly one):** Yoast SEO, RankMath, or SEOPress.
  - If exactly one is active → tell Claude which; all meta-field steps (E1–E5) use it. Set `{{seo_plugin}}`.
  - If none is active → install and activate one manually (Yoast SEO, Rank Math or SEOPress; Respira cannot install plugins), then tell Claude. Append to `staging-notes.md`: "SEO plugin installed manually by operator — {{seo_plugin}}."

**XML sitemap:** confirm enabled in the SEO plugin.

**Schema:** SOP-produced JSON-LD is injected by E5 (body-native by default). Do NOT rely on the SEO plugin's schema UI for SOP blocks. Note in the audit: schema delivery = E5 body-native JSON-LD (+ optional manual head add-on).

**Caching / performance:** note the caching/edge stack (this feeds CONNECTION step 5 and RULE 3.4). {{hosting_provider}} may provide server-level caching. Do NOT install a caching plugin.

**Security / backup:** flag if absent; do NOT install. Alert only.

**Report to Claude:**
  ✓ SEO plugin in use: [name]
  ✓ Sitemap: [enabled/disabled]
  ✓ Cache/edge stack: [method]
  ⚠ Flagged — operator decision needed: [list with reason]

Claude appends this report to `sop6-execution/{{month_year}}/staging-notes.md`.

---

**After E0 Part B:** hold `{{seo_plugin}}` in memory for all E1–E5 steps this session.

**Save to:** `clients/{{domain}}/sop6-execution/{{month_year}}/staging-notes.md`

---

## STEP 3 — E0 Part C: Content-Model Setup (branch by taxonomy model)
*(Month 1 only — skip if `{{month_number}}` > 1)*

**The site's taxonomy model is a per-site PROFILE FACT, read from `site-formatting-{{domain}}.md` (§8). It is NOT discoverable via Respira** (`respira_list_custom_post_types` returns 0 for theme-registered CPTs). Two models:

- **Category-model site** — content is organized as WordPress categories/tags.
- **CPT-model site** — content is organized as topic-named **custom post types** (example: a CPT-model site organises content as topic-named custom post types (recorded in the design profile)). This site type does **not** use WordPress categories for content.

**Read before running:**
- `clients/{{domain}}/sop4-strategy/p3-keyword-strategy.md`
- `clients/{{domain}}/site-formatting-{{domain}}.md` (§8 — taxonomy model + cluster→term/CPT map)

**BRANCH on the profile's taxonomy model:**

**IF category-model:**
1. Extract topic clusters from `p3-keyword-strategy.md`. Table: | Cluster name | Proposed category name | Slug |
2. Check existing categories (`respira_list_terms`). Create a category only if an approved post this month (an `s2a-`/`s6a-` file in `approved/`) will be filed in it; list the other proposed categories in `staging-notes.md` for later months and do not create them. For each category needed now: SKIP if it exists with the correct slug; CREATE if missing (`respira_create_term`, exact lowercase-hyphen slug, 1-sentence description from the cluster summary); flag RENAME if it exists with a different slug.
3. Output table: | Category name | Slug | Action | Description added |

**IF CPT-model:**
1. Enumerate the site's topic CPTs **from the design profile (§8)** — not from Respira.
2. Map each SOP-4 content cluster to the correct **existing** CPT. Table: | Cluster name | Target CPT | Notes |
3. Do NOT create categories. Do NOT force categories/tags onto CPT posts — CPT posts use whatever taxonomies the theme attached to that CPT (record those in the profile if not already there).
4. If a cluster has no matching CPT → flag for operator (a new CPT is a theme/dev change, not a Respira content step).

Append the resulting table (either branch) to: `clients/{{domain}}/sop6-execution/{{month_year}}/staging-notes.md`.

---

## STEP 3.5 — E0 Part D: Theme-Capability Check (per-site, site-layer fact)
*(Month 1 only — skip if `{{month_number}}` > 1)*

**This is a client-site-layer fact, not a Respira capability.** Some themes do not render certain elements on CPT/post singles, and asserting them as publish-layer checks produces false failures (seen in testing: a topic-CPT single template rendered **no on-page featured image** and **no related-posts block** — identical across all existing posts of that type; this is a theme limitation, not an E2 defect).

Determine and record in `site-formatting-{{domain}}.md` (and `staging-notes.md`) for this site:

| Theme-capability | How to determine | Consequence for E-step checks |
|---|---|---|
| Renders a featured image on CPT/post singles? | Inspect an existing published single of the target type on the live front end (after cache purge) | If NO → E2 must NOT assert "featured image displays on post"; the featured-image check = "valid `_thumbnail_id` set (feeds og:image / schema)" only. |
| Renders a related-posts block on CPT/post singles? | Same inspection | If NO → E7 must NOT assert "related-posts renders ≥1 post" for this site. |
| Body line-height source | Compare a widget-set line-height against the rendered value | Seen in testing: widget-level `line-height` loses to the Elementor global kit (rendered ~1.42 vs set 2em). Set body line-height at column/kit level or verify post-build; note in profile §3. |

Record each as a boolean/value in the profile. E2/E7 read these facts and adjust their assertions accordingly.

---

## STEP 4 — Content Execution Loop (E1–E6)

**Run only the steps that correspond to files in `sop5-content/approved/`.**
**New content (E1b pages, E2 posts) is built as a DRAFT ON THE LIVE install — so it renders inside the live theme's global header/footer for E7 preview — and is published in place at E8 after approval. Every change to a published page (E1a refreshes, E3 homepage, internal links into existing pages, page titles, SEO titles and descriptions, E4 batch meta) is made on a Respira copy and goes live by approval at E8 (E1c). Nothing is written to a live original. Everything is snapshot-backed and reversible. Nothing new is public until E8.**

**No-delete policy (reinforced by CROSS-CUTTING RULE 3.1):**
Claude NEVER hard-deletes pages or posts, and **NEVER calls `respira_delete_page` or `respira_reject_duplicate`.** If an item is rejected at E7 or not approved for go-live, the operator removes it in WordPress admin (RULE 3.1: Trash; recoverable); Claude gives its title and post ID. Never through Respira with a "trash" status. Record all status changes in `session-manifest.md`. Hard-deletes require manual operator action and must be recorded in the manifest with reason and actor. (A past incident showed that a run can end with an empty execution folder, no notes preserved, and pages later found hard-deleted with no record.)

**Design conformance rules live only in the site design profile.**
Approved content files (SOP-5 output) carry copy and meta only — they do NOT carry per-widget builder settings. If an approved file contains an `_elementor_hints` block or any widget-level instructions (alignment, font-weight, hero height), ignore them. Apply design settings from `site-formatting-{{domain}}.md` exclusively.

**SEO meta on every create AND rewrite.** After creating a new page/post OR rewriting an existing one, always (re)write its SEO meta title + description so the meta never describes superseded copy. Title ≤ ~60 chars, description ≤ ~155 chars, exact-match keyword + brand. Which SEO plugin and which meta fields to write is site-specific — see the client's site-formatting profile. For an existing published page the meta is written **on the Respira copy** and goes live with the approval (E1c), never on the live original. Verify by reading the meta back after the write (`read_page include=meta`), and again on the live page after approval (E1c read-back). **Do NOT write `_yoast_wpseo_focuskw` unless the OPERATOR SETUP CHECK passed for this site** (RULE 3.2) — otherwise E4 writes title + description only.

**New blog posts join the correct populated home (branch by taxonomy model).**
- **Category-model:** assign the site's main **populated PARENT** blog category and set it as primary — never leave a new post alone in a fresh count-1 child term (a related-posts block then renders empty on themes that show one). Keep any specific sub-topic child term as secondary. The populated parent category is named in the profile (§8).
- **CPT-model:** create the post in the **correct existing topic CPT** (per E0 Part C map). Do not force categories/tags. (Whether a related-posts block even renders is a theme-capability fact — see E0 Part D.)

**After each step, append its WORK LOG ENTRY block to `{{work_log_entries}}` (the file `work-log-entries.md`), and save the file at once.**

**Content authoring model (applies to E1, E2, E3) — native Respira.**
Respira builds and edits the site's page builder **natively** — no raw builder data blobs and no hand-run PHP. How content is authored depends on the target:
- **New pages (E1b)** → built through Respira (`respira_build_page`, then `respira_update_page` for slug, title and SEO fields) from the client's page skeleton and approved template page (RULE 3.8): clone the template page's designed sections, then put the approved copy into them. A bare or unstyled build is never allowed.
- **Existing pages: refreshes (E1a), the homepage (E3) and internal links into existing pages** → work on a Respira copy (draft) and edit within it via `respira_update_element` (read the element's current HTML, modify, write it back — the field is monolithic; never rebuild it from scratch, or surrounding formatting/existing links are lost). Never write to the live page. The copy goes live by approval (E1c).
- **Blog posts (E2)** → native custom-post publish (CPT-model) or standard `post_content` as clean semantic HTML in the site's text direction; posts are not builder pages.
- **Schema (E5)** → body-native JSON-LD by default (`respira_add_html`); native `<head>` is impossible.

**Builder editing — native.**
Respira builds/edits Elementor natively via `respira_build_page` / `respira_update_element`; verify **render + clean editor-open + exactly one H1**. No workaround steps are needed (no meta-corruption fixes, escape preconditions, manual builder backups or raw builder templates), because Respira edits the builder natively (verified in testing: native build with a clean editor open; native in-place link edit).

---

### E1 — Page Push: REFRESH (E1a) or NEW page (E1b), published via E1c
*(Repeat once per approved page file — s1a-* or s3a-* files)*

> **E1 PROFILE CHECK (RULE 3.8) — run first.** If `site-formatting-{{domain}}.md` is missing, lacks a required item, or is not operator-verified against at least 2 operator-approved pages → E1 waits. Build or verify the profile first, get the operator's confirmation, then resume.

> **PATH SELECTION.** The approved file targets a page that already exists (a refresh, or additions to a page that already has a URL) → **E1a**. A page that does not exist yet → **E1b**. Record the path in session-manifest.md.

**E1a — REFRESH of an existing page**
- Always work on a **Respira copy (draft)** of the page (`respira_create_page_duplicate`; it auto-snapshots a `base`). **Never write to the live page.**
- **Never replace the whole page structure** (no whole-page `inject_builder_content` in `replace` mode with a fresh tree, no `respira_build_page` over an existing page, no full-content `respira_update_page`). That is how a designed page turns into bare text.
- **Keep the page's existing designed sections.** Edit text in place in the existing elements (`respira_update_element`, read-modify-write), or add sections **cloned from the approved template page** (profile §14) and then replace their text.
- **Copy goes in word for word from the approved file**: nothing added, removed or reordered; paragraph breaks kept. Where a pattern needs words the approved file does not have (a button label, card titles, contact-block labels), mark it NEEDS OK for the operator and leave it out by default.
- Page title, SEO title and SEO description changes are written **on the copy**. They also go in the E7 change-list (old → new), go live with the approval, and are read back at E1c.
- If Respira refuses an update because the new copy is much shorter than the page, tell the operator the old and new word counts and ask; on a clear yes, follow the confirmation Respira gives, after checking a snapshot exists.

**E1b — NEW page (built through Respira; no page-editor step)**
- `respira_build_page` makes the draft (`status: "draft"`), with the page template from the profile's `new_page_settings.page_template`.
- `respira_update_page` then sets the slug, the title and the SEO fields, and `noindex` only when the page must be noindex. If the theme needs extra layout settings (`new_page_settings.theme_layout_keys`), set them and read them back; a key that did not store → OPEN item.
- Build from the client's **page skeleton** and **approved template page** (profile §14): clone the template page's designed sections in skeleton order, then put the approved copy into them, word for word.
- **A bare or unstyled build is never allowed**: no stack of unstyled elements, no section with empty settings, no single top-level section holding the whole body.

**E1c — Go-live (both paths; executed at E8, after the E7 DESIGN CHECK passes and the operator approves)**
- **Published pages (E1a, E3, internal links into existing pages, E4 meta):** every change is on the Respira copy. Nothing is written to the live original. The copy goes live by ONE of two routes:
  - **(a) Approval link** — `respira_create_approval_link` for the copy; the operator opens the link (no WordPress sign-in) and approves, on any device. State the link's expiry.
  - **(b) Chat "approve"** — `respira_approve_duplicate`, run by Claude ONLY after the operator has seen each page's preview and written "approve" in chat naming the pages. The approval covers only the pages it names; it never carries to other pages or later runs. Never pass `force` unless the operator says the live page's newer change may be overwritten.
- **What approval does:** it keeps the original's post ID and URL and puts the copy's changes on the live page, with a snapshot taken first.
- **Read-back after every approval:** the live title, SEO title and SEO description each match the approved values (`respira_read_page` on the original ID, plus the rendered `<title>`). A field that did not carry → **OPEN item**; its only fix is the RULE 3.3 fallback.
- **Watch the SEO description most.** It is the field most likely not to carry over when a copy is approved, so its read-back matters most: never skip it, and never report a page as verified on the title alone.
- **Confirm no draft title suffix leaked** into the live title or the breadcrumb.
- **Brand-new page or post (no original):** published in place — status `publish` on the draft (same ID and slug). Run the same read-back.
- **End of E8:** list any leftover copies or backup copies Respira made; give the operator their titles and post IDs to trash in WordPress admin (RULE 3.1). Record each one in session-manifest.md.

> **BUILD-FIDELITY CALLOUT (verified in testing — read before building; see also the RESPIRA MCP capability reference).** Elementor widgets built via `respira_build_page` / `respira_inject_builder_content` MUST use these exact shapes, or the content stores but renders **BLANK / DEFAULT**:
> - **text-editor** → widget type `"text-editor"`, body HTML in the **`editor`** field. NEVER type `"text"` and NEVER a `"content"` field (that is the `kind:unknown` fallback → renders blank).
> - **icon-list** → items under **`icon_list[]`**, each `{ "text": "...", "selected_icon": { "value": "fas fa-check", "library": "fa-solid" } }`. NEVER `items[]` (an empty `icon_list` renders Elementor's default placeholders, e.g. "List Item #1/#2/#3" in the site's language).
> - **heading** → renders reliably. **Exactly one H1**, placed where the design profile says (for example an H1 in the banner with the theme title hidden, or the theme page title with no body H1). Never both.
> - `respira_add_text` / `respira_add_icon_list` are proven backups; `build_page` with the correct fields is sufficient. Body line-height may render at kit level, not widget level — set it at column/kit or verify post-build (E0 Part D / profile §3).
> - **Storage-passing ≠ render-passing.** Every build MUST be render-verified at E7 (mint-preview screenshot). One-H1 and widget-type fidelity are asserted from STORAGE (`respira_extract_builder_content`); the screenshot confirms it actually renders.

**For each approved page file (`s1a-*` / `s3a-*`) in the approved folder:**

Variables per file (read from the approved content file header):
`{{page_title}}` | `{{page_slug}}` | `{{page_url}}` | `{{page_type}}` (service page / local landing page)
`{{target_keyword}}` | `{{page_template}}` (or 'default')
`{{related_pages}}` — from the SOP-5 `link_map`; derive from `p3-keyword-strategy.md` only if absent
`{{default_author_id}}` — the design-profile default author

**Pre-run check:**
- [ ] Approved content file read
- [ ] `{{seo_plugin}}` confirmed from E0
- [ ] E1 PROFILE CHECK passed: design profile complete and operator-verified (RULE 3.8)
- [ ] Path chosen: E1a (existing page, ID: [id]) or E1b (new page)
- [ ] Approved template page ID and page skeleton read from the profile (§14)
- [ ] E1b only: `{{page_slug}}` does not already exist on `{{domain}}` (`respira_list_pages` / `respira_find_element`)
- [ ] `{{default_author_id}}` read from the design profile

```
You are executing SOP-6 E1 for client {{domain}}. Respira MCP is active on the LIVE install.
SEO plugin: {{seo_plugin}}. Target keyword: {{target_keyword}}.
Approved content: {{page_title}}
Path: [E1a REFRESH of page ID … | E1b NEW page] (E1 PATH SELECTION above).
Model: DRAFT ON LIVE. All work happens on a draft (E1a: a Respira copy of the existing page;
E1b: a new draft page), so it renders inside the live theme's header/footer for E7 review.
Nothing is public until E1c go-live at E8. Never write to the live page.

STEP 1 — Create the draft (native)
  E1a REFRESH: respira_create_page_duplicate on the existing page (draft; auto-snapshots a
    `base`). Edit text in place in the existing designed elements (respira_update_element,
    read-modify-write). Add any missing section by cloning it from the approved template page
    (profile §14), then replace its text. NEVER replace the whole page structure.
  E1b NEW: respira_build_page makes the draft from the page skeleton by cloning the approved
    template page's designed sections in skeleton order (profile §14), then replace their text:
    - title: {{page_title}} | status: "draft" | template: per the profile's new_page_settings
    - author: {{default_author_id}}
    Then respira_update_page: slug {{page_slug}}, title, and any theme layout keys the profile
    lists (read them back). A bare or unstyled build is never allowed.
  Both: copy goes in word for word from the approved file. Every new element uses the
  BUILD-FIDELITY shapes above. Exactly one H1, placed per the profile.
Note the draft ID (E1a: also the original page ID).
Append to session-manifest.md: CREATED: {{page_slug}} | ID: [id] | Type: page | Timestamp: [ts]
Append to publish-log.md a row with State `draft-on-live`:
  `| {{page_slug}} | page | {{page_title}} | draft-on-live | [draft-preview url] | — | [ts] |`
(append immediately on creation, so an interrupted run still leaves a delivery record).

STEP 2 — Apply the design profile at build time (site-formatting-{{domain}}.md)
Apply all profile rules: banner settings, section/card patterns, background rhythm, typography,
image usage, the standard contact block, and the page-skeleton order. Cloned template sections
already carry these settings; do not strip or override them. Alignment comes from the profile
per element type (profile Section 2), never from a blanket rule. No section may be left with
empty settings (unstyled). Images: insert by URL with alt text on each image element
(RESPIRA OPERATING NOTES).
The profile must already be operator-verified (E1 PROFILE CHECK). There is no "bootstrap" build.

STEP 3 — SEO meta (native, no focuskw)
Extract 'Meta title:' and 'Meta description:' from the approved file. Write via
respira_update_page with a `meta` object (E4 mechanism): _yoast_wpseo_title,
_yoast_wpseo_metadesc (RankMath/SEOPress equivalents per {{seo_plugin}}). Title ≤ ~60,
description ≤ ~155; flag overflow. Do NOT write _yoast_wpseo_focuskw unless the OPERATOR SETUP
CHECK passed for this site. Verify by reading back: respira_read_page include=meta.
E1b: write the SEO fields on the new draft. E1a: write the page title and SEO fields on the COPY
(its ID), never on the live original. Put old → new in the E7 change-list; they go live with the
approval and are read back on the live page at E1c.

STEP 4 — Internal linking pass (link-map driven, native in place)
Uses the SOP-5 link_map for this piece (source slug | target slug | anchor | notes).
For each link that targets an EXISTING page:
  a) Find the target text-editor element on the source page (respira_find_element).
  b) respira_update_element on that element: READ its current `editor` HTML, ADD the anchor to
     the existing wording (or a short, natural clause), and WRITE the whole field back. The
     `editor` field is MONOLITHIC — never rebuild it from scratch, or surrounding formatting and
     existing links are lost.
  c) A link written INTO an existing LIVE page is a refresh of that page: make it on a Respira
     copy of that page (E1a rules); the copy goes live by approval via E1c. Never write the link
     to the live page. Links added to THIS draft need nothing extra.
  d) Verify: the anchor renders in the element HTML and navigates to the correct target.
  Output: | Source slug | Anchor text | Target: {{page_url}} | Method | Status |
IF the link_map is ABSENT: do NOT invent link sources. Append to open-items.md
  `OPEN: LINK MAP MISSING — {{page_slug}} | internal links not inserted this cycle | Operator: add link_map to the SOP-5 content pack`
  and mark internal links DEFERRED for this piece (blocks E9 completion; surfaced at E7).

STEP 5 — Register body-native JSON-LD (E5 mechanism)
If the approved file carries a JSON-LD block for this page, inject it body-native now via
respira_add_html (`<script type="application/ld+json">…</script>`), per E5. BEFORE writing,
scan every @id/url/sameAs/mainEntityOfPage — HARD STOP if any carries a staging/non-production
host; schema must carry https://{{domain}}/….
If no block → note "No inline schema —
E5 handles any standalone block."

STEP 6 — Verify the build (storage + render)
  - STORAGE: respira_extract_builder_content — confirm the widget TYPES are correct
    (text-editor with `editor`; icon-list with `icon_list[]`), exactly one H1 (placed per the
    profile), and 0 sections with empty settings. Assert from STORAGE / published data, NOT
    from the preview.
  - RENDER: the E7 mint-preview screenshot (respira_mint_design_preview) confirms the content
    actually renders (not blank / default). Storage-passing ≠ render-passing.
  - The E7 DESIGN CHECK runs on this draft before it is presented for approval.
Draft-on-live; go-live happens at E8 via E1c, after the E7 DESIGN CHECK passes and the operator
approves. Reject → the operator removes it in WordPress admin (RULE 3.1). Never a "trash" status
through Respira. NEVER respira_delete_page.

STEP 7 — Confirm and output work log entry
  ✓ Path: [E1a refresh of ID … / E1b new] | Draft ID: [id] | Preview: [url, expiry]
  ✓ Design profile applied: template page [id], skeleton order kept, 0 unstyled sections
  ✓ SEO meta set (title + description; no focuskw) via {{seo_plugin}}
  ✓ Internal links: [n inserted / DEFERRED — see open-items.md]
  ✓ Schema: [body-native injected / not in approved file]
  ✓ Build verified: widget types correct (storage) | one H1 (storage) | renders (E7 preview)
  ✓ Session manifest + publish-log updated

--- WORK LOG ENTRY E1 ---
[CONTENT] Built {{page_type}} as a draft on live: {{page_title}}  │  {{page_url}}  │  Targets '{{target_keyword}}' — adds a dedicated ranking page for this keyword cluster (published at E8 after approval).
[ON-PAGE] Added internal links on [n] existing pages pointing to {{page_url}}  │  —  │  Improves crawlability and topical authority signals for the new page.
--- END WORK LOG ENTRY ---
```

Append WORK LOG ENTRY block to `{{work_log_entries}}`.

---

### E2 — Blog Post Push (native draft on live)
*(Repeat once per approved blog post file — s2a-* files; case studies routed here as s6a-* files)*

**For each approved blog post file (`s2a-*`, or `s6a-*` case studies):**

Variables per file:
`{{post_title}}` | `{{post_slug}}` | `{{post_url}}` | `{{target_keyword}}`
`{{cpt_or_category}}` — the target topic CPT (CPT-model) OR the populated parent blog category (category-model), per the E0 Part C map
`{{tags}}` — category-model only; 3–5 relevant tags
`{{featured_image}}` — REQUIRED; an existing attachment ID or an image to upload
`{{default_author_id}}` — the design-profile default author

**Pre-run check:**
- [ ] Approved content file read
- [ ] Taxonomy model known (CPT-model vs category-model) from E0 Part C
- [ ] `{{default_author_id}}` read from the design profile
- [ ] A featured image is available (attachment ID or file) — E2 does not publish without one

```
You are executing SOP-6 E2 for client {{domain}}. Respira MCP is active on the LIVE install.
SEO plugin: {{seo_plugin}}. Target keyword: {{target_keyword}}.
Approved content: {{post_title}}
Model: DRAFT ON LIVE — create the post as a draft; published at E8 after approval. Posts are
NOT Elementor.

STEP 1 — Author the body (clean semantic HTML, site text direction)
Write the approved body as clean semantic HTML: H2/H3, `<p>`, `<ul>`/`<ol>`, `<a>`, one
`<strong>` lead-in on the opening paragraph, in the site's text direction. No builder widgets, no Elementor.

STEP 2 — Create the post as a DRAFT, into the correct taxonomy (branch by E0 Part C)
  - CPT-model site → respira_create_custom_post(type:<cpt>) into the matching topic CPT (per
    the E0 Part C cluster→CPT map). Do NOT force categories/tags onto CPT posts.
  - Category-model site → create a standard post; assign the main populated PARENT blog category
    as primary (never a fresh count-1 child term) + any sub-topic child as secondary; add
    {{tags}} (create if missing).
  Set: title {{post_title}} | slug {{post_slug}} | status "draft" | author {{default_author_id}}
    | post_content = the STEP 1 HTML.
Note the new post ID.
Append to session-manifest.md: CREATED: {{post_slug}} | ID: [id] | Type: post | Timestamp: [ts]
Append to publish-log.md a row with State `draft-on-live`:
  `| {{post_slug}} | post | {{post_title}} | draft-on-live | [draft-preview url] | — | [ts] |`

STEP 3 — Featured image (REQUIRED)
Set a featured image via featured_media (an existing attachment, or upload one and set
descriptive alt text). A post is not delivered without one (prevents the blank-thumbnail
defect; feeds og:image / schema).
FEATURED-IMAGE CHECK = "valid `_thumbnail_id` set" ONLY. Do NOT assert the thumbnail DISPLAYS
on the post, and do NOT assert a related-posts block renders — whether the theme renders either
on this content type is an E0 Part D theme-capability fact, not an E2 check.
If no image is available: do NOT publish silently — log `OPEN: {{post_slug}} — FEATURED IMAGE
MISSING` in open-items.md; the post is INCOMPLETE until resolved.

STEP 4 — SEO meta (native, no focuskw)
respira_update_page `meta` object (E4 mechanism) → _yoast_wpseo_title / _yoast_wpseo_metadesc
(per {{seo_plugin}}). ≤ ~60 / ≤ ~155; flag overflow. Do NOT write _yoast_wpseo_focuskw (OPEN
ACTION ITEMS). Verify via respira_read_page include=meta.

STEP 5 — Schema + internal links
  - If the approved file carries a JSON-LD block for this post → inject body-native via E5
    (respira_add_html; production-domain guard HARD STOP; head add-on is manual).
  - Internal links per the SOP-5 link_map — same read-modify-write mechanism as E1 STEP 4
    (monolithic field; a link into an existing live page is made on a Respira copy of that
    page and goes live by approval via E1c, never written to the live page). No link_map →
    log OPEN as in E1 STEP 4.

STEP 6 — Verify (storage + render) and output work log entry
Persisted read (respira_get_custom_post / respira_read_page) confirms body + a valid
`_thumbnail_id` + meta. The E7 mint-preview screenshot confirms the rendered post. Reject →
the operator removes it in WordPress admin (RULE 3.1; recoverable). Never a "trash" status
through Respira. NEVER respira_delete_page.
  ✓ Post built as draft on live: {{post_title}} | {{cpt_or_category}} | Status: draft
  ✓ Featured image: [valid _thumbnail_id set / OPEN — missing, logged]
  ✓ SEO meta set (title + description; no focuskw) via {{seo_plugin}}
  ✓ Internal links: [n inserted / DEFERRED — see open-items.md]
  ✓ Session manifest + publish-log updated

--- WORK LOG ENTRY E2 ---
[CONTENT] Built blog post as a draft on live: {{post_title}}  │  {{post_url}}  │  Targets '{{target_keyword}}' — builds topical authority in the {{cpt_or_category}} cluster (published at E8 after approval).
[ON-PAGE] Added internal links on [n] existing pages pointing to {{post_url}}  │  —  │  Strengthens topical cluster linking and crawl signals.
--- END WORK LOG ENTRY ---
```

Append WORK LOG ENTRY block to `{{work_log_entries}}`.

---

### E3 — Homepage Copy Update (on a Respira copy, live by approval via E1c, snapshot-backed)
*(Run only if s4a-homepage-* file is in approved folder)*

Variables: `{{homepage_id}}` | `{{homepage_slug}}` (typically '/') | `{{target_keyword}}` (primary homepage keyword)

**Pre-run check:**
- [ ] `s4a-homepage-*` approved file read
- [ ] Design profile loaded (`site-formatting-{{domain}}.md`)
- [ ] Homepage ID confirmed (STEP 1)

```
You are executing SOP-6 E3 for client {{domain}}. Respira MCP is active on the LIVE install.
SEO plugin: {{seo_plugin}}. Task: update homepage copy from the approved file.
Approved file: s4a-homepage-[date].md
Model: the homepage uses the site's "designed" template. Every change (body, title, SEO title,
SEO description) is made on a Respira COPY. At E8 the copy goes live by approval (E1c), which
keeps the homepage's post ID and URL (never a fresh page).

STEP 1 — Identify the homepage
respira_get_active_site / respira_list_pages → confirm which page is set as the homepage.
Note its ID {{homepage_id}}, slug, current title and meta.

STEP 2 — Duplicate for review
respira_create_page_duplicate on {{homepage_id}} (draft; auto-snapshots a `base`). ALL E3
edits are made on THIS duplicate so the live homepage is untouched until E8.

STEP 3 — Apply the approved text to the copy (native, within the copy)
E1a REFRESH rules apply in full: keep the designed sections, edit text in place, copy word for
word, never replace the whole page structure (E1 PROFILE CHECK first). Read the design profile
(site-formatting-{{domain}}.md) and apply it to every element touched. For each changed section:
respira_update_element — READ the element's current field HTML, MODIFY it, WRITE it back (the
field is MONOLITHIC — never rebuild from scratch). PRESERVE every section NOT named in the
approved file. Use the E1 BUILD-FIDELITY shapes for any new widget.

STEP 4 — SEO meta (native, no focuskw)
respira_update_page `meta` object on the duplicate → _yoast_wpseo_title / _yoast_wpseo_metadesc
(per {{seo_plugin}}). ≤ ~60 / ≤ ~155. Do NOT write _yoast_wpseo_focuskw unless the OPERATOR SETUP CHECK passed.
Verify via respira_read_page include=meta.

STEP 5 — Preview for E7
respira_mint_design_preview on the duplicate → screenshot the in-context render (real
header/footer) for the E7 gate. Append to publish-log.md a row with State `draft-on-live`:
  `| {{homepage_slug}} | homepage | Homepage | draft-on-live | [duplicate-preview url] | — | [ts] |`

GO-LIVE (executed at E8, after the E7 DESIGN CHECK passes and the operator approves): the copy
goes live by approval, E1c route (a) approval link or (b) chat "approve" naming the homepage
(same ID / URL). Read back the live title, SEO title and SEO description against the approved
values (a field that did not carry → OPEN item; fix only via the RULE 3.3 fallback); confirm no
title suffix leaked into the title or breadcrumb. Then purge every cache layer and confirm a
fresh response before front-end verification (RULE 3.4). Rollback = per-snapshot restore
(respira_list_snapshots → respira_restore_snapshot); NEVER respira_restore_session (broken),
NEVER respira_delete_page.
If Respira refuses an update because the new copy is much shorter than the live page, tell the operator the old and new
word counts and ask. On a clear yes, follow the confirmation Respira gives in its reply, after checking a snapshot exists
(respira_list_snapshots).

STEP 6 — Confirm and output work log entry
  ✓ Homepage edit prepared on a copy | Copy ID: [id] | Preview: [url, expiry]
  ✓ Design profile applied (alignment, typography, component vocab)
  ✓ SEO meta updated (title + description; no focuskw) via {{seo_plugin}}
  ✓ Sections changed: [list] | Sections preserved unchanged: [list]

--- WORK LOG ENTRY E3 ---
[ON-PAGE] Refreshed homepage copy (published at go-live, snapshot-backed)  │  {{domain}}  │  Sharpens homepage messaging and meta to better target '{{target_keyword}}'.
--- END WORK LOG ENTRY ---
```

Append WORK LOG ENTRY block to `{{work_log_entries}}`.

---

### E4 — Batch Meta Descriptions Update (change-list at E7; one Respira copy per page, live by approval at E8)
*(Run only if s5a-meta-* file is in approved folder)*

```
You are executing SOP-6 E4 for client {{domain}}. Respira MCP is active on the LIVE install.
SEO plugin: {{seo_plugin}}. Task: batch meta title + description update on published pages,
through Respira copies and approval (E1c). Nothing is written to a live original.
Approved file: s5a-meta-descriptions-[date].md

STEP 1 — Read the approved batch file
Extract each entry: | Page slug | New meta title | New meta description | (Focus keyword — NOT
written this cycle) |. Count the total pages.

STEP 2 — Present the CHANGE-LIST for approval (before any write)
For each entry: resolve the slug to a page/post ID (respira_list_pages / respira_find_element;
if unresolved → note NOT FOUND: [slug] and skip) and read current meta (respira_read_page
include=meta). Present old → new for title and description, per page. E4 writes to LIVE
published originals, so the operator approves the change-list at E7 BEFORE any write. (This is
the E7 review artifact for E4 — a change-list, not a screenshot.)

STEP 3 — No writes in this loop
E4 makes NO writes to live in the execution loop. STEP 2 has only PREPARED and PRESENTED the
change-list (slugs resolved to IDs, current meta read, old → new title/description per page).
Nothing is written to any live original here. That change-list is the E7 review artifact; the
operator approves it at E7 BEFORE any meta is written.

GO-LIVE (executed at E8, after the operator approves the old → new change-list at E7): the same
copy + approval route as pages (E1c). No direct editing. Keep Auto-publish drafts OFF. For each
APPROVED entry, in order:
  a) Make one Respira copy of the page (respira_create_page_duplicate; for a post, the post
     duplicate tool) carrying ONLY the meta change: write the new SEO title and description on
     the COPY. PRESERVE SEO-plugin template variables (for example %%sep%%, %%sitename%%)
     exactly. Do NOT write the focus keyword unless the OPERATOR SETUP CHECK passed.
  b) Read back the copy (respira_read_page) — confirm it holds the new title + description.
     Flag if title > ~60 or description > ~155 chars.
  c) The copies go live via E1c: (a) an approval link per copy, or (b) chat "approve". One chat
     "approve" may name the whole batch; before it, send the batch list with each copy's ID, its
     read-back meta and its preview link, so each page's preview has been seen.
  d) Read back each live page per E1c (title, SEO title, SEO description vs approved). A field
     that did not carry → OPEN item; fix only via the RULE 3.3 fallback.
Only APPROVED entries get a copy; NOT FOUND / unapproved slugs are never touched. After the
approvals, purge every cache layer per RULE 3.4 before front-end verification.
If a copy can't be approved for a page (the approval fails twice), don't write around it: give the
operator the approved titles and descriptions as a change list to paste into each page's SEO plugin
box, mark them `handed-over`, and verify them live at E8.5.

STEP 4 — Error handling
During change-list prep (STEP 2): if a slug does not resolve → note NOT FOUND: [slug] and skip
it; it never reaches the change-list. At go-live (E8): on a failed copy write or approval → ⚠ FAILED: [slug] —
[reason]; log it and continue. List all NOT FOUND / FAILED entries for the operator.

STEP 5 — Confirm and output work log entry
Summary (change-list prepared for E7): [n] entries presented | [n] skipped (not found). The
[n] updated / [n] failed counts are recorded at E8 go-live.

--- WORK LOG ENTRY E4 ---
[ON-PAGE] Updated meta titles and descriptions on [n] live pages (published at go-live)  │  —  │  Improves click-through rate from search results across key service and content pages.
--- END WORK LOG ENTRY ---
```

Append WORK LOG ENTRY block to `{{work_log_entries}}`.

---

### E5 — Schema JSON-LD Injection (body-native default; head = manual add-on)
*(Run only if an s5d-author-schema-* file is present, or a standalone JSON-LD block targets a page not handled inline in E1/E2)*

```
You are executing SOP-6 E5 for client {{domain}}. Respira MCP is active on the LIVE install.
SEO plugin: {{seo_plugin}}. Task: inject approved JSON-LD schema — body-native.
Inputs: any s5d-author-schema-* file, JSON-LD blocks registered by E1/E2, and any standalone
block targeting a page not given inline schema in E1/E2.

STEP 1 — Collect schema → page/post map
For each block, resolve the target slug to a page/post ID (E1/E2 already hold the ID; for the
s5d author/Person schema → the About/author page). VALIDATE each block is syntactically valid
JSON (it parses; no unclosed brackets/quotes).

STEP 1.5 — Schema coverage, AggregateRating gate, freshness, framing (apply what SOP-5 emitted)
Schema is applied as an SEO / rich-result / entity signal — NOT as an AI-citation lever; apply it for those reasons and never imply it guarantees AI citation.
The approved blocks (SOP-5 SCHEMA EMIT) are the ones to apply body-native, per @type:
 - Service (service pages) · FAQPage (pages with an FAQ block) · LocalBusiness (homepage / local pages) · Article or BlogPosting (blog posts / case studies) · Person (s5d author). Apply each to its target page via STEP 3; replace-if-exists keeps it idempotent.
 - AggregateRating — REAL REVIEWS ONLY (HARD gate): apply an AggregateRating node only if the emitted block carries real review data (ratingValue + reviewCount from the SOP-3 audit / the client's real reviews). If a block has an AggregateRating you cannot tie to real reviews, STRIP that node, apply the rest, and log `OPEN: {{slug}} — AggregateRating not applied (no verified real reviews)` in open-items.md. NEVER apply a fabricated or placeholder rating.
 - Freshness on updates: when the target is a REWRITE/REFRESH of existing content (E3, or an E1/E2 rewrite), set the Article/BlogPosting block's dateModified to this go-live date and keep the original datePublished. A refresh with a stale dateModified carries no freshness signal.

STEP 2 — PRODUCTION-DOMAIN GUARD (HARD STOP — run before any write)
Scan every @id, url, sameAs, and mainEntityOfPage value in every block. If any carries a
staging or non-production host (e.g. *.staging.* / preview hosts, or any host other than
{{domain}}): HARD STOP — rewrite it to https://{{domain}}/… and notify the operator. The
production domain must be hardcoded (a real client page hardcodes production even on
staging). Proceed only once every value references {{domain}}.

STEP 3 — Inject body-native (idempotent) via respira_add_html
For each target page, inject the block as an HTML widget carrying
`<script type="application/ld+json">…</script>` into the page BODY (respira_add_html).
Replace-if-exists: if the page already has a SOP JSON-LD block of the same @type (from E1/E2
inline), REPLACE it rather than adding a duplicate. This matches a common real-world pattern — the Yoast
base graph (auto) + a custom inline JSON-LD HTML widget.
NATIVE `<head>` IS IMPOSSIBLE via Respira (capability note only). Body JSON-LD is the standard for
all packages, including the AEO/GEO Full layer; no head placement is required.
If Respira's security check refuses the `<script>` widget on this site, never switch the check off and don't work around
it: use the SEO plugin's built-in schema; if custom JSON-LD is still needed, add it with a header-code plugin, or hand
it over with the change list. Mark it `handed-over`; E8.5 check 5 verifies it live.

STEP 4 — Verify and output work log entry
respira_extract_builder_content / respira_read_page → confirm the block is stored with the
expected @type and that every @id/url/sameAs references {{domain}}. E7 confirms the body
`<script type="application/ld+json">` renders on the preview; the full Google Rich Results Test
(and any head add-on) is confirmed on the production URL at E8.5.
Summary: [n] blocks injected | [n] failed. Pages with schema: slug → @type.

--- WORK LOG ENTRY E5 ---
[TECHNICAL] Injected body-native JSON-LD on [n] pages (types: [list @types])  │  —  │  Enables rich results and clarifies the business entity for search engines (an SEO / rich-result / entity signal — not a guarantee of AI citation).
--- END WORK LOG ENTRY ---
```

Append WORK LOG ENTRY block to `{{work_log_entries}}`.

---

### E6 — llms.txt Delivery (hand-over and upload to the site root)
*(Run only if s5c-llms-txt-* file is in approved folder)*

```
You are executing SOP-6 E6 for client {{domain}}. Task: deliver llms.txt.
Approved file: s5c-llms-txt-[date].md
Respira cannot write a root file, and Yoast's llms.txt setting builds its own list and cannot serve custom text, so the
approved file is handed over for upload. Never install an llms.txt plugin.

STEP 1 — Produce the file
Copy the approved text exactly into `sop6-execution/{{month_year}}/llms.txt` (plain text, UTF-8).

STEP 2 — Hand it over
Give the file path and a one-line instruction to whoever has hosting access (the operator or the client): upload it
unchanged to the site root so it is served at https://{{domain}}/llms.txt (hosting file manager or SFTP). If the SEO
plugin also generates an llms.txt, switch that feature off so only the uploaded file is served. Log the item in
publish-log.md as `handed-over`.

STEP 3 — On confirmation: purge every cache layer
/llms.txt can be served as a long-lived static asset (RULE 3.4). Purge every cache layer the site has (profile §10)
and confirm a fresh response on the plain URL.

STEP 4 — VERIFY the served file
GET https://{{domain}}/llms.txt (NO trailing slash) → HTTP 200 + Content-Type: text/plain; the served text matches the
approved file word for word (E8.5 llms.txt served-file check). On pass the item becomes `live-verified`; until then it
stays `handed-over` and carries to next month, like a manual-mode item.

STEP 6.5 — AI-crawler allow-list in robots.txt
Apply / confirm the AI-crawler allow-list via the SEO plugin's robots.txt editor ({{seo_plugin}} — Yoast / RankMath), so the AI crawlers the SOP-3 audit / strategy allows are not blocked. Apply ONLY the directives the SOP-3 audit / strategy called for — never invent crawler rules; the audit is the source of truth and any list here is illustrative (the audited set: GPTBot, ClaudeBot, PerplexityBot, CCBot, Google-Extended, Amazonbot, Bingbot, Applebot-Extended). This is SEO-plugin-native or operator — Respira cannot write a root file, so do NOT attempt a root robots.txt write. Root /llms.txt is uploaded by whoever has hosting access (STEP 2 above), never written by Respira. Record exactly which crawler directives were applied — that recorded set is what E8.5 S5 verifies.

STEP 7 — Save reference and output work log entry
Save the approved content to sop6-execution/{{month_year}}/llms-txt-delivered.md
(header: "llms.txt delivered (uploaded to the site root) on {{snapshot_date}}").

--- WORK LOG ENTRY E6 ---
[TECHNICAL] Delivered llms.txt (uploaded to the site root + edge-cache purged + verified word for word)  │  https://{{domain}}/llms.txt  │  Establishes AI crawler directives — signals which content AI systems may index and cite.
--- END WORK LOG ENTRY ---
```

Append WORK LOG ENTRY block to `{{work_log_entries}}`.

---

## ⏸ GATE 3 — DRAFT REVIEW & APPROVAL (E7)

**E7 is the DESIGN-APPROVAL gate.** The client already approved the CONTENT as a file at Gate 2; E7 is the OPERATOR's VISUAL check that each build actually rendered correctly, IN CHAT, which then triggers go-live (publishing new drafts, approving copies). It is NOT manual publishing. The operator approves the look from the preview URL, not from the report. Go-live at E8 is by approval (E1c): an approval link the operator opens on any device, or a chat "approve" naming the pages, given after seeing each page's preview. No WordPress sign-in is needed to approve.

Scope note: nothing here is live-public yet. New content (E1b/E2) exists as **drafts on the live install**; changes to published pages (E1a, E3 homepage) exist as **Respira copies** with a preview; E4 batch meta is a **change-list** old→new (its copies are made after this approval). Nothing is applied to a live original. E7 is the gate before any draft is published or any copy goes live.

### E7 DESIGN CHECK (mandatory before any E1 draft or E3 copy is presented; a failure blocks its publish)
Run these checks on each draft BEFORE it is presented for approval. Every check reports a number. Any failure: fix it on the draft and re-run the whole check.

| # | Check | How | Pass |
|---|---|---|---|
| D1 | Unstyled sections | Count sections/containers whose settings are empty, from storage (`respira_extract_builder_content`) | **0** |
| D2 | H1 count | Storage + rendered page | **exactly 1** |
| D3 | Banner | Banner settings vs the profile (height desktop/mobile, background, spacing, H1 typography); rendered values reported | as defined in the profile |
| D4 | Section-title alignment | Rendered alignment of every section-title heading | as defined in the profile (matching / total reported) |
| D5 | Background pattern | Sections carrying the profile's background(s), in the profile's rhythm | as defined in the profile (count reported) |
| D6 | Standard contact block | Present, with the profile's form / headings / image | **1** present |
| D7 | Card text size | Rendered font size and weight of card body text | per the profile (values reported) |
| D8 | Sideways scroll on a phone | Page width at a 390px-wide viewport | **≤ 390** (no sideways scroll) |
| D9 | Screenshots | Desktop **1440** and mobile **390**, each next to the approved template page; saved to `sop6-execution/{{month_year}}/shots/` | no visible deviation from the template page |
| D10 | Preview URL | A full, clickable preview URL (fresh, expiry stated) sent to the operator | sent |

- **Scroll each section into view before measuring.** Backgrounds and images load lazily, so a section not yet scrolled into view gives false readings.
- A value the run cannot measure (no browser available) is reported as "not measured", never as a pass; the operator's look at the preview then decides it.
- The check reports the numbers, not just PASS. **The operator approves the look from the preview, not from the report.**
- E3 homepage copy: run D1, D2, D6, D8, D9 and D10 with the live homepage as the reference, plus D3–D5 and D7 where the homepage uses those patterns.

**How E7 works:**
1. Claude returns ONE review artifact PER item, in chat:
   - **E1 draft / E3 copy** (DESIGN CHECK passed) → call `respira_mint_design_preview(post_id)` (the 15-min signed URL that renders the unpublished draft's real design inside the live theme's header/footer, no login/publish — capability reference), open it in the browser, and **screenshot the IN-CONTEXT render** (real header/footer). Post the screenshot **+** the preview URL.
   - **E2 post** → the rendered post preview (mint-preview screenshot) + preview URL.
   - **E4 batch meta** → the per-page **CHANGE-LIST** (old → new title/description) — no screenshot.
   Present each item under a single **per-page approval ask: approve / needs-changes.**
2. **Purge the edge cache before reviewing any preview URL that points at an existing or duplicated live page** (RULE 3.4). New E1 drafts have no prior cache.
3. **Assert one-H1 and build-fidelity (correct widget types) from STORAGE** (`respira_extract_builder_content`), NOT from the screenshot — the screenshot confirms the visual render (content is not blank/default); storage confirms the structure.
4. **Content-only render is an ON-DEMAND DIAGNOSTIC, not a per-page default.** Only when an in-context screenshot looks wrong and build-vs-template must be isolated: set `_wp_page_template=elementor_canvas`, then mint a second preview to see the body alone. Do not produce this per page by default.
5. Operator reviews each item and returns an **APPROVED list** — exact titles/slugs of new E1b/E2 drafts approved to publish, and the copies (E1a, E3 homepage) and E4 meta changes approved to go live — which triggers E8. The APPROVED list is not by itself the chat "approve" for `respira_approve_duplicate` unless it says "approve" and names the pages (E1c route b).
6. Rollback reference: every live write (at E8) is auto-snapshot-backed (per-post; enumerate via `respira_list_snapshots`, roll back via `respira_restore_snapshot`). There is no "take a snapshot" step — snapshots are auto-captured (RULE 3.2). `restore_session` is broken; never rely on it.

Update MASTER-CLIENT-STATUS.xlsx:
- Current Status: `Gate 3 — draft review — operator action required`

Notify operator:

---
**⏸ GATE 3 — E7 Draft Review — {{client_name}} ({{domain}})**

Below are the preview URLs and change-lists for everything built this cycle. Review each and return the APPROVED list. Nothing is public until you approve and E8 runs.

When you have reviewed everything, reply with exactly:
`Publish list confirmed for {{domain}}: [list]`
where `[list]` is the slugs of the items you approve (new drafts and existing-page edits), separated by commas, for example `Publish list confirmed for {{domain}}: services, about-us`. Nothing you leave out is published.

**How go-live works (E1c):** each change to a published page is on a Respira copy. For each one, tell me which route you want: **(a)** I send an approval link, and you open it and approve on any device; or **(b)** you write "approve" here naming the pages (after you have seen each preview), and I run the approval for exactly those pages. Brand-new pages and posts are published directly. Approval keeps each page's ID and URL; I read back the title, SEO title and SEO description afterwards.

**FIRST: purge the edge cache before opening any preview URL that points at an existing/duplicated live page** (a cached response can mask alignment bugs, broken widget output, and stale meta). New drafts have no prior cache.

**Computed-style sampling — STATUS: UNVERIFIED — not yet exercised in testing (informational only).**
*The DataForSEO `custom_js` approach for returning computed `text-align` / `font-weight` values has NOT yet been exercised in testing. Treat computed-style results as informational — do not rely on them alone. Human-eye review below remains the authoritative gate.* On the first run that includes this check: report the raw DataForSEO `on_page_instant_pages` `custom_js` output alongside each result; the operator confirms the values make sense for the actual page. Once confirmed on ≥1 real page for this site, mark VERIFIED in `site-formatting-{{domain}}.md` (Section 2 or a note under Section 10) and rely on it thereafter.

| Check | Pass condition | Status |
|---|---|---|
| Body `text-align` (computed) | Matches profile Section 2 (right for RTL, left for LTR — not center) | UNVERIFIED — report raw output |
| H2 `text-align` (computed) | Matches profile Section 4 | UNVERIFIED — report raw output |
| Body `font-weight` (computed) | ≤ profile's normal weight (typically 400) | UNVERIFIED — report raw output |

**Per-item structured review (complete for EACH item built in E1/E2/E3 — mark PASS / FAIL / N/A):**

Content checks:
- [ ] PASS / FAIL — Elementor pages verified on the rendered preview or in the Elementor editor (NOT Gutenberg — a builder page always shows "broken block" in Gutenberg; that is expected, not a failure). Blog posts: previewed normally.
- [ ] PASS / FAIL — Content renders inside the global header/footer; no floating raw content
- [ ] PASS / FAIL — Title, headings, body render correctly; Elementor pages open cleanly in the Elementor editor (no recovery / "content was modified" prompt)
- [ ] PASS / FAIL — No placeholder text visible ({{variables}}, [TBD], lorem ipsum, leftover FALLBACK text)
- [ ] PASS / FAIL — No broken formatting — headings, paragraphs, lists display cleanly
- [ ] PASS / FAIL — Text direction matches the site (RTL sites render right-aligned, LTR left-aligned — NOT centered)
- [ ] PASS / FAIL — No body paragraph renders heavier than the site's normal font weight (no accidental bold pages)
- [ ] PASS / FAIL — H1 is visible above the fold and NOT clipped by the sticky header or a negative margin (exactly one H1, placed per the profile)
- [ ] PASS / FAIL — Related-posts block shows ≥1 post — **N/A if E0 Part D recorded that this theme does not render related-posts on this content type**
- [ ] PASS / FAIL — E7 DESIGN CHECK D1–D10 all pass, numbers recorded (component vocabulary, section structure and skeleton order match the profile and the approved template page)
- [ ] PASS / FAIL — Every blog post has a valid `_thumbnail_id` set (feeds og:image / schema) — **on-page featured-image display is N/A if E0 Part D recorded that this theme does not render it on this content type**

SEO meta checks:
- [ ] PASS / FAIL — Each new page's meta title + description populated (read back via `read_page include=meta`)
- [ ] PASS / FAIL — Meta title under 60 characters on each page
- [ ] PASS / FAIL — Meta description under 155 characters on each page
- [ ] PASS / FAIL — Focus keyword set on each new page/post — **N/A unless the OPERATOR SETUP CHECK passed; otherwise E4 writes title + description only**
- [ ] PASS / FAIL / N/A — Dash scan (— and –), only while {{dash_ban}} = on (the default; N/A if off), a literal character scan per `language-packs/en/writing-standards.md` §4: no em dash (U+2014) and no en dash (U+2013) in body copy, post **excerpt**, **page and post titles**, **SEO titles and descriptions**, and **menu labels**; and no " - " (space, hyphen, space) in any page title (WordPress shows it as a dash in menus and breadcrumbs). Fix = punctuation only: a comma by default, a period between two full sentences, ranges as {{lang.range_style}}. Re-scan until 0.

Schema checks:
- [ ] PASS / FAIL — For each item with injected schema: inspect the rendered body for `<script type="application/ld+json">` with the expected `@type` (body-native default). Full Google Rich Results Test is deferred to E8.5 — a draft is not publicly fetchable.
- [ ] PASS / FAIL — No JSON-LD `@id`/`url`/`sameAs` references a non-production host (must be `https://{{domain}}/…`)

Internal linking checks:
- [ ] PASS / FAIL — Preview each existing page that received a new internal link — link renders naturally
- [ ] PASS / FAIL — Clicking each new link navigates to the correct page
- [ ] PASS / FAIL — For each item with DEFERRED internal links: were the links made on copies of the target pages (E1a) and queued for E1c approval? If not, the item remains OPEN in open-items.md.

llms.txt check (if E6 ran):
- [ ] PASS / FAIL — `https://{{domain}}/llms.txt` (no trailing slash) loads as plain text (no HTML wrapper)
- [ ] PASS / FAIL — URLs populated on pages AND CPTs (not just categories); no empty `[title]()` entries; content matches the approved file

Mobile check:
- [ ] PASS / FAIL — Mobile 390px covered by DESIGN CHECK D8 + D9 (no sideways scroll; screenshot next to the template page)
- [ ] PASS / FAIL — No content overflow, broken headings, or missing images on mobile

**Any FAIL = re-run the relevant E prompt and repeat the check before proceeding.**

**Final gate:**
- [ ] ALL items above checked
- [ ] All FAILs resolved (re-run confirmed)
- [ ] DESIGN CHECK passed on every E1/E3 item, and the operator approved the look from the preview URL
- [ ] APPROVED list confirmed — exact titles and slugs of new drafts to publish, and copies / meta changes to go live by approval, at E8 (route a or b per page)

Only trigger E8 when ALL items above are PASS (or N/A) and the operator has returned the APPROVED list.
When E7 is complete, provide the `{{publish_list}}` for E8.

---

## STEP 5 — E8: Go-Live (approve approved copies live + publish approved new drafts)

**E7 must be fully complete and the operator must have returned the APPROVED list (`{{publish_list}}`).**

There is **no staged-clone→live migration**. Go-live for every change to a published page (E1a refreshes, E3 homepage, internal links into existing pages, E4 batch meta, page titles, SEO titles and descriptions) = **approval of the Respira copy (E1c)**: route (a) an approval link the operator approves on any device, or route (b) `respira_approve_duplicate` after the operator's chat "approve" naming the pages. Approval keeps the original's post ID and URL; every approval is read back. Brand-new pages (E1b) and posts (E2) are published in place. Direct editing stays OFF (RULE 3.3 fallback only). Every change is snapshot-backed (auto per-post) and reversible via per-snapshot restore.

`{{publish_list}}` — the items approved at E7. Format (slug | type | title):
```
[slug] | page | [Page Title]
[slug] | post | [Post Title]
```
(Copies approved at E7 — refreshes, homepage, batch-meta pages — go live by approval per section B; new drafts are published per section B; section C is the RULE 3.3 fallback only.)

```
You are executing SOP-6 E8 for client {{domain}}. Respira MCP is active (live install).
Task: approve the E7-approved copies live and publish the E7-approved new drafts — sequential, one at a time, snapshot-backed. Nothing is written to a live original.

APPROVED LIST — the ONLY items to act on. Do not touch anything not on this list:
{{publish_list}}

PROCESS:
A) Direct editing stays OFF. Keep Auto-publish drafts OFF. Each change to a published page is already on its Respira copy (E1a, E3, internal links, page title, SEO title and description); E4 copies are made now, per E4 GO-LIVE (one copy per approved page, meta change only).

B) For each approved item — E1c:
   1. COPY of a published page (E1a refresh, E3 homepage, internal-link copy, E4 meta copy): go live by ONE route —
      (a) respira_create_approval_link for the copy → send the link and its expiry; the operator opens it and approves on any device; or
      (b) respira_approve_duplicate — ONLY after the operator has seen this page's preview and written "approve" in chat naming this page. Never for a page the "approve" did not name; it never carries to other pages or later runs.
      Record the route and (for b) the operator's words + timestamp in session-manifest.md.
   2. NEW page (E1b) or NEW post (E2), no original: status "publish" on the draft (same ID/slug/URL); confirm by persisted read.
   3. Read back after every approval / publish: same post ID and URL; the live title, SEO title and SEO description each match the approved values (respira_read_page + rendered <title>); no draft suffix in the title or the breadcrumb.
      - A field that did not carry → OPEN item in open-items.md; its only fix is the RULE 3.3 fallback (section C).
   4. publish-log.md: set that item's State to published-live and stamp the timestamp.
   If a copy or draft is not found or not ready → ⚠ NOT READY: [slug]. Do not approve or publish. Continue to next item.

C) RULE 3.3 FALLBACK ONLY — for a field the read-back proved the approval did not carry:
   1. Ask the operator to approve the named scope (page + field). Only then: direct editing ON → write that field only on the live original (exactly the approved value; PRESERVE SEO-plugin template variables) → OFF.
   2. Read the setting back and confirm it is OFF; read the field back. Record ON/OFF times in session-manifest.md. Close the OPEN item only when the read-back matches.

D) PURGE every cache layer the site has after this Respira write session (approvals, builder writes, settings/file writes) per profile §10, read respira_purge_cache's report for the layers it did not reach, and confirm a fresh response on each plain URL and that each page's builder CSS files load (RULE 3.4).

E) If the RULE 3.3 fallback was used: confirm direct editing is OFF by reading the setting back.

F) LEFTOVER COPIES: list any copy or backup copy Respira left behind. Give the operator each one's title and post ID to trash in WordPress admin (RULE 3.1). Record each one in session-manifest.md. Never through Respira.

G) Immediately trigger E8.5.

ROLLBACK: per-snapshot restore only (respira_list_snapshots → respira_restore_snapshot). NEVER respira_restore_session (broken). NEVER respira_delete_page or respira_reject_duplicate. Removing anything = WordPress admin only (RULE 3.1); never a "trash" status through Respira.

FINAL SUMMARY:
  ✓ New drafts published live: [n]
  ✓ Copies approved live: [n] (route a: [n] / route b: [n]) | read-back mismatches (OPEN): [n]
  ✓ Leftover copies handed to the operator to trash: [n]
  ⚠ Not ready / skipped: [n] — [slugs]

--- WORK LOG ENTRY E8 ---
[CONTENT] Published [n] approved new items and [n] approved page updates live (snapshot-backed)  │  —  │  Approved content is now live on the production domain, with per-post rollback available.
--- END WORK LOG ENTRY ---
```

**Update in place (never overwrite):** `clients/{{domain}}/sop6-execution/{{month_year}}/publish-log.md` — annotate published items to `published-live`; the `draft-on-live` rows from E1/E2/E3 remain for anything not published. Append an "E8 go-live summary" line of published slugs.
Append WORK LOG ENTRY block to `{{work_log_entries}}`.

---

## STEP 5.5 — E8.5: Live-Domain Verification (blocking)

*(Runs immediately after E8 — or, in manual mode, from M3 after GATE 3M, with the adjustments listed there. Required — cannot be deferred to SOP-7. Any failure blocks tracker finalization.)*

Run the following checks on each live URL from `{{publish_list}}`.

**Verification tools:** front-end fetch (WebFetch / browser DOM, logged out) and DataForSEO `on_page_instant_pages` (`enable_javascript: true` + `custom_js`) are BOTH permitted (DataForSEO is allowed for verification). A "page still live / page gone / file stale" result from a web fetch is confirmed with DataForSEO before acting on it (RULE 3.5).

**URL + cache rule (mandatory; a check on any other URL does not count):**
- Check the **plain, logged-out URL** `https://{{domain}}/[slug]`: no query string, no preview parameter, no cache-bypass parameter or header, no signed-in session.
- First **purge every cache layer the site has** (profile §10). Then confirm a **cache MISS** (profile §10 `cache_miss_header`) or a demonstrably fresh render on that plain URL. A cache-bypass request is NOT a valid check.
- Never verify from storage alone and call it live. If a fresh response cannot be confirmed, the check stays OPEN — unless the header check below finds no page cache at all (then record "no page cache found", per the existing cache rule).

**Slow or guarded hosts:** if responses take over 10 seconds, allow up to 60 seconds per fetch and retry a failed fetch
twice, a minute apart, before recording a check as failed. Record a timeout as "timed out", not as a page failure, and
tell the operator; a site that looks down only to the run is often the host's firewall, not an outage.

**Checks per live URL (`https://{{domain}}/[slug]`):**

| # | Check | Pass condition |
|---|---|---|
| 1 | HTTP status | 200 |
| 2 | `<meta name="robots">` | `index,follow` (or absent = indexable default) — asserted on the PRODUCTION domain (RULE 3.6) |
| 3 | `<title>` element | present and non-empty |
| 4 | H1 element | exactly one present |
| 5 | JSON-LD (if E5 ran for this page) | body `<script type="application/ld+json">` with expected `@type`; every `@id`/`url`/`sameAs` uses the PRODUCTION domain (never a draft/duplicate/preview host) |
| 6 | `/llms.txt` (if E6 ran) | see the llms.txt served-file check below |
| 7 | Text comparison: the live page's visible text vs the approved file (scripted; formatting and whitespace ignored) | 0 differences (punctuation-only dash fixes approved at E7 listed separately) |
| 8 | Automated mode: E7 DESIGN CHECK D1–D8 re-run on the live page (sections scrolled into view) + desktop 1440 / mobile 390 screenshots | all pass, numbers recorded |
| 9 | Title / breadcrumb | live `<title>`, H1 and breadcrumb carry no draft title suffix |
| 10 | Cache state on the plain URL after purge | MISS or fresh render recorded, or "no page cache found" |
| 11 | Sitemap — every newly published or changed URL that should be indexed | listed in the live XML sitemap (the sitemap index → the right child sitemap; try `/sitemap_index.xml`, `/sitemap.xml`, then `/wp-sitemap.xml`) with `lastmod` on or after the go-live date. Fetch the sitemap through DataForSEO, not a cached web fetch. Missing URL or old `lastmod` → OPEN item. Do NOT change SEO-plugin settings without the operator's approval. |
| 12 | Automated mode: builder CSS | every builder-generated CSS file the plain URL loads returns 200 |

**llms.txt served-file check (E6):** GET `https://{{domain}}/llms.txt` (NO trailing slash) → HTTP 200 + `Content-Type: text/plain`; the served text matches the approved file word for word (compare after trimming trailing whitespace; any other difference is a FAILED check, with the difference shown). Until it passes, the item stays `handed-over`, like a manual-mode item; on pass it becomes `live-verified`. If stale → purge the edge cache and re-check (the file may be served as a long-lived static asset; every future llms.txt change needs the same purge).

**Site-level post-go-live scrub (run ONCE per go-live, in addition to the per-URL checks):**

| # | Check | Pass condition (on the LIVE production domain) |
|---|---|---|
| S1 | Site-wide indexability | WP Settings → Reading → "Discourage search engines" is OFF; `https://{{domain}}/robots.txt` has no site-wide `Disallow: /` |
| S2 | Per-page robots | each published URL resolves to `index,follow` (not a carried-over noindex) |
| S3 | Schema domain | every JSON-LD `@id`/`url` uses the PRODUCTION domain `https://{{domain}}/…` |
| S4 | llms.txt | `https://{{domain}}/llms.txt` (NO trailing slash) returns HTTP 200 + `Content-Type: text/plain`, text matches the approved file word for word |
| S5 | AI-crawler allow-list (if E6 / robots ran) | `https://{{domain}}/robots.txt` does not Disallow ANY AI crawler that E6 recorded as applied per the SOP-3 audit / strategy (verify EXACTLY that recorded set — e.g. from the audited set GPTBot, ClaudeBot, PerplexityBot, CCBot, Google-Extended, Amazonbot, Bingbot, Applebot-Extended, whichever the audit called for); llms.txt served (S4) |

**Re-verify on first live run (mechanism validated, live output still to confirm; do NOT treat as passed).**
On the FIRST live SOP-6 run for a site, these could not be proven in testing (validated only mechanism, not live output). Confirm each explicitly and record as PASS or as an OPEN item — do not fold an unproven one into "passed":
- **Production-domain output** in schema `@id`/`url`/`sameAs` and in llms.txt (drafts/duplicates/previews may carry a non-production host).
- **True `<head>` render + validator behavior** (needs the public URL + Google Rich Results Test).
- **Live-domain indexability** (assert on the production domain).
- **Edge-cache purge behavior on the ACTUAL production host** — wire/confirm the per-site purge method captured at onboarding (CONNECTION step 5); it may differ from what testing observed. If the client doesn't know the cache setup, fetch two live pages and read the response headers (`Cache-Control`, `Age`, `X-Cache`, `CF-Cache-Status`, `X-LiteSpeed-Cache`, `X-Proxy-Cache`). If none shows a page cache (no cache-hit header, no `Age`, no long `max-age`), record PASS as "no page cache found (headers checked {{snapshot_date}})" and the purge method as "none". Otherwise it stays OPEN until the operator names the purge method.

**On pass:** Log in session-manifest.md `VERIFIED LIVE: [slug] | checks 1–[n] passed | [timestamp]`, AND in publish-log.md set that item's State to `live-verified` and fill its "Live-verified (E8.5)" column with the pass timestamp.

**On failure:** Log in open-items.md AND session-manifest.md `OPEN: [slug] — CHECK [n] FAILED ([check name]) | [timestamp] | Resolution required before tracker finalization`.

**Any OPEN item from E8.5:** the run record (staging-notes.md) cannot be marked complete. The work log is compiled and delivered, but the run is explicitly marked INCOMPLETE in the operator notification with all OPEN items listed.

**Override policy:** A failed live check cannot be cleared by operator self-report alone. To close an OPEN item: the operator resolves the underlying cause; Claude re-runs the specific E8.5 check for that URL; the check must pass on re-run. If the operator believes a check is a false positive, they record the exact reason in session-manifest.md, Claude re-runs it, and if it still fails it remains OPEN — a stated false-positive reason does not substitute for a passing check.

---

## STEP 6 — E9: Work Log Compilation

**No Respira MCP needed for this step.**

Before running E9, also add any off-site work to `{{off_site_work}}`:
- Link building work done this month
- Citation submissions
- GBP description delivered to client (if applicable — log as `[LOCAL SEO] GBP description delivered to client for manual entry  │  —  │  Establishes brand voice and keyword signals in Google Business Profile.`)
- Any other off-site work not captured by E1–E8

```
You are executing SOP-6 E9 for client {{domain}}.
Task: compile the monthly work log from all session outputs.
No Respira MCP needed for this step.

STEP 0 — Read open-items.md
Read clients/{{domain}}/sop6-execution/{{month_year}}/open-items.md.
If the file contains any entries other than `DEFERRED to <month>` lines approved by the operator:
  - This run is INCOMPLETE pending operator resolution of those items.
  - List all OPEN items in the operator notification under a separate ⚠ OPEN ITEMS section.
  - State explicitly: "The execution-tracker cannot be finalized until all OPEN items
    are resolved. Work log is compiled and delivered below, but the run is marked INCOMPLETE."
If open-items.md is empty: proceed normally.

COLLECTED WORK LOG ENTRIES FROM E1–E8 (read from work-log-entries.md on disk, never from memory; if the file is missing or a completed step has no entry in it, rebuild that entry from session-manifest.md and publish-log.md and say so):
{{work_log_entries}}

OFF-SITE WORK THIS MONTH:
{{off_site_work}}

STEP 1 — Validate all entries
For each entry, confirm it follows the three-field format:
  [CATEGORY] Description  │  URL (or —)  │  Client benefit (one sentence)
Valid categories: CONTENT · ON-PAGE · TECHNICAL · LINK BUILDING · LOCAL SEO · CITATIONS · STRATEGY · OTHER
Fix any formatting errors as you go, without a question to the operator: this is an internal file, and only the layout of an entry changes, never what it says.

STEP 2 — Add off-site entries
Format each item from {{off_site_work}} using the three-field format.
Assign appropriate category.

STEP 3 — Build the work log file:

# Work Log — {{domain}} — {{month_year}}
Generated by SOP-6 E9 on {{snapshot_date}}

## Summary
| Category | Count |
|---|---|
| CONTENT | [n] |
| ON-PAGE | [n] |
| TECHNICAL | [n] |
| LINK BUILDING | [n] |
| LOCAL SEO | [n] |
| CITATIONS | [n] |
| STRATEGY | [n] |
| OTHER | [n] |
| TOTAL | [n] |

## Work Completed
[All validated entries grouped by category — CONTENT first, then ON-PAGE, TECHNICAL, etc.]

IMPORTANT: This file is the direct input to SOP-7 R5. Do not reformat after this step.
Save as: work-log-{{month_year}}.md

STEP 4 — Finalize the delivery record (publish-log.md)
Reconcile publish-log.md against the session-manifest.md CREATED registry:
  - Every CREATED item must have a row; add any missing row with its real state, checked now and never assumed (read the item on the site, the session manifest and the E8 / E8.5 records): live and verified → `live-verified`; published at E8 but not yet verified → `published-live`; still a draft → `draft-on-live`. If the new row corrects an older one, mark the older row SUPERSEDED; never remove it.
  - Carry forward E8 `published-live` / E8.5 `live-verified` states already stamped.
  - If NO items were built this cycle, write one explicit line: `No items built this cycle — [reason].`  publish-log.md is never left empty.
Assert publish-log.md now has one row per delivered item (or the explicit no-items line).
```

**Save as:** `clients/{{domain}}/sop6-execution/{{month_year}}/work-log-{{month_year}}.md`

---

## CLOSING STEPS

### 1 — Output File Check — RECORD FINALIZATION GATE (BLOCKING · assert-and-HALT)

**This gate is the SOP-6→SOP-7 contract. The run may not be reported complete until it passes.**
Assert each file below exists on disk AND is non-empty in `clients/{{domain}}/sop6-execution/{{month_year}}/`. Any missing or empty file → **HARD STOP**: report the run INCOMPLETE to the operator, name the missing/empty file, and do NOT hand off to SOP-7.
- [ ] `staging-notes.md` — E0 plugin audit and content-model setup appended
- [ ] `session-manifest.md` — creation registry complete; all E1/E2 creations logged; E8.5 results recorded
- [ ] `open-items.md` — present (empty = clean run; any entries = run marked INCOMPLETE)
- [ ] `publish-log.md` — exists AND non-empty: one row per delivered item (State `draft-on-live`/`published-live`/`live-verified`), OR the explicit "No items built this cycle" line. A draft-only cycle (drafts built and previewed but not yet published at E8) STILL requires this file populated with `draft-on-live` rows — its absence/emptiness is a HARD STOP, not an acceptable end state (a past incident showed that a cycle can otherwise end with no publish record).
- [ ] `work-log-{{month_year}}.md` — complete, category summary table present, no raw WORK LOG ENTRY blocks remaining
- [ ] Manual mode only: `change-list-{{month_year}}.md` present; publish-log rows use States `handed-over` / `applied-by-operator` / `live-verified`; carried items are marked "carried to next month"

Also confirm:
- [ ] All items on `{{publish_list}}` are confirmed published live (or failures noted in publish-log.md)
- [ ] No content that should have been published is still sitting as a draft or copy (all approved items are live; rejected items and leftover copies are handed to the operator to trash, with a manifest record)
- [ ] E8.5 checks complete for all go-live items; any OPEN items listed in operator notification

---

### 2 — Update MASTER-CLIENT-STATUS.xlsx

> *Backup + retention per master-runner manifest — snapshot before editing (keep bounded; roll older ones off to `clients/_old-backups/`).*

Open `MASTER-CLIENT-STATUS.xlsx` from the top-level clients folder.
Update the row for `{{domain}}`:

| Column | Value |
|---|---|
| Current SOP | SOP-6 |
| Current Status | SOP-6 complete — [n] items published live — E8.5 verified — ready for SOP-7 (OPEN ITEMS: [n / none]) |
| Last Updated | {{snapshot_date}} |
| SOP-6 Folder | clients/{{domain}}/sop6-execution/{{month_year}}/ |

---

### 3 — Append to system-improvement-log.md

Open `clients/system-improvement-log.md` (inside your `clients/` folder, never in the playbook's own folder; if it does not exist yet, create it there with the heading `# System Improvement Log`).
Append this entry:

**Before appending — correction propagation:** E8.5 detects staging-vs-live discrepancies; if this run found any prior claim false (a page logged live/delivered that is not, a wrong published state), apply CORRECTION PROPAGATION from master-runner.md now — patch every derived file (tracker, work log, the affected report), don't just note it here.

```markdown
---
## {{snapshot_date}} — SOP-6 — {{domain}} — Month {{month_number}}

**Items executed this month:**
[list: E1 pages / E2 posts / E3 homepage / E4 meta / E5 schema / E6 llms.txt]

**Design profile status:**
[operator_verified: true/false (reference pages: IDs) | E1/E3 held for the profile: yes/no | DESIGN CHECK failures found at E7: list with numbers, or none]

**Respira issues:**
[Any connection errors, failed writes, snapshot/rollback issues, key-scope limits (focuskw), approval read-back results (which fields carried), any RULE 3.3 fallback used]
If none: "None — Respira ran cleanly."

**E7 draft review findings:**
[Any content formatting issues, schema issues, RTL problems, mobile issues found and corrected]
If none: "None — all items passed E7 review."

**E8 go-live outcome:**
[n] new drafts published live / [n] copies approved live (route a / b) / [n] read-back mismatches / [n] not ready (list slugs if any)

**Go-live snapshot / rollback:**
[Per-post snapshots auto-captured around live writes: yes/no | any rollback performed via respira_restore_snapshot: describe or "none"]

**llms.txt:**
[Handed over + uploaded to the site root + edge cache purged + served text matches the approved file: yes / handed-over (not yet uploaded) / n/a — E6 did not run]

**E8.5 live verification:**
[n] URLs verified / [n] OPEN items (list if any)

**Computed-style check (DataForSEO custom_js):**
[First run: raw values reported and operator confirmed / VERIFIED for this site / UNVERIFIED — not exercised, human review only]

**Open items carried forward:**
[List open-items.md entries or "None — run complete."]

**Work log total entries:** [n] items across [n] categories

**Suggestions for improvement:**
[Any E prompt, schema method, or internal linking pattern worth improving]
If none: "None at this time."

**Overall run quality:** Clean / Minor issues / Major issues
```

---

### 4 — Operator Notification

Deliver this summary:

---

**✅ SOP-6 Complete — {{client_name}} ({{domain}}) — {{month_year}}**

**Month:** {{month_number}}

**Mode:** automated / manual — [reason]

**Manual mode only — applied and verified:** [IDs] · **carried to next month:** [IDs or "none"]

**Published live this cycle:**
- [list each item with its live URL]

**E8.5 live verification:**
- [list each URL with PASS or OPEN status]

**⚠ OPEN ITEMS (must be resolved before run is complete):**
- [list from open-items.md, or "None — run is complete."]

**llms.txt (if E6 ran):**
Delivered by upload to the site root. Any future change: hand over the new approved file for upload, **purge the edge cache** (it may be served as a long-lived static asset), then verify `https://{{domain}}/llms.txt` returns text/plain and matches the approved file word for word.

**Failed items (manual follow-up needed):**
- [list or "None"]

**Work log:** [n] total entries saved to `work-log-{{month_year}}.md`

**Off-site work logged:** [list or "None"]

**Next step:** After all E8.5 checks pass (and any OPEN items are resolved and re-verified): run `sop7-task.md` for {{domain}}.
Input: `clients/{{domain}}/sop6-execution/{{month_year}}/work-log-{{month_year}}.md`

---

*sop6-task.md — Ranktiva SEO Playbook — Base v1.1.0*

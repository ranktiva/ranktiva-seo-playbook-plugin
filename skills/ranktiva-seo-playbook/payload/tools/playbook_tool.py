#!/usr/bin/env python3
"""
playbook_tool.py - Ranktiva SEO Playbook change engine (Base v1.0)

Claude runs this tool. You (the operator) never need to run it by hand.
It is the only thing that edits playbook files, so every change is:
  backed up -> applied as an exact replacement -> version-bumped -> logged -> verified
and is restored automatically if verification fails.

Commands (run from anywhere; the playbook folder is found from this file's location):
  status                                  base version, local revision, recent changes
  verify                                  full health check (protected registry + variable keys)
  check    CHANGEFILE [--id ID]           dry run: classify each change, show before/after, change nothing
  apply    CHANGEFILE --id ID --approved-by "TEXT" [--confirm-protected]
  skip     CHANGEFILE --id ID --reason "TEXT" --approved-by "TEXT"
  propose  CHANGEFILE --id ID             copy a protected change to _proposals/ (never applied)
  finish   CHANGEFILE --approved-by "TEXT"   official packs: final verification, then set base version
  rollback --id ID --approved-by "TEXT" [--confirm-protected]
  rollback --pack VERSION --approved-by "TEXT" [--confirm-protected]
  registry-build [--write]                maintainers only: regenerate protected-sections.md

Exit code 0 = success, 1 = refused / failed (nothing changed, or changes restored), 2 = usage error.
Standard library only. Never deletes a file: anything removed is moved into _backups/.
"""

import argparse
import datetime
import difflib
import hashlib
import json
import os
import re
import shutil
import sys

TOOL_VERSION = "1.2"
FENCE = "~~~~~~"
REGISTRY_FILE = "protected-sections.md"
LOG_FILE = "playbook-changes-log.md"
BACKUP_DIR = "_backups"
CHANGES_DIR = "_changes"
APPLIED_DIR = "_changes/applied"
PROPOSALS_DIR = "_proposals"

# Folders that are never scanned or changed by this tool.
EXCLUDE_DIRS = {"_backups", "_changes", "_proposals", "_working", "update-packs",
                "intel", "clients", "samples", ".git", "__pycache__"}
# Files that are documentation or tool-owned: not scanned for protected strings.
NOT_SCANNED = {"README.md", "CHANGELOG.md", "LICENSE.md", "WHY-IT-WORKS-THIS-WAY.md",
               "OPERATOR-REFERENCE-CARD.md", "PROVENANCE.md", LOG_FILE, REGISTRY_FILE,
               "setup-status.md"}
# Whole files that are protected: any change to them is a protected change.
WHOLE_FILE_PROTECTED = [REGISTRY_FILE, LOG_FILE, "playbook-change-task.md",
                        "rollback-task.md", "tools/playbook_tool.py"]

# ---- What registry-build treats as protected (maintainers) -------------------------------
LINE_MARKERS = ["\u23f8", "\u26d4", "HARD STOP"]          # pause-gate sign, no-entry sign, HARD STOP
PHRASES = [
    "Resume data validation for {{domain}} {{month_year}}",
    "Resume content approval for {{domain}} {{month_year}}",
    "Strategy approved for {{domain}} {{month_year}}",
    "Content plan approved for {{domain}}",
    "Publish list confirmed for {{domain}}",
    "Manual changes applied for {{domain}} {{month_year}}",
    "continue setup",
]
SECTION_RULES = [
    ("sop1-task.md", r"^## DATA PROVENANCE RULE"),
    ("sop2-task.md", r"^## DATA PROVENANCE RULE"),
    ("sop3-task.md", r"^## DATA PROVENANCE RULE"),
    ("sop4-task.md", r"^## CLIENT-FACING OUTPUT RULES"),
    ("sop4-task.md", r"^### 13\.5 \u2014 VALIDATION GATE"),
    ("sop6-task.md", r"^## CROSS-CUTTING RULES"),
    ("sop7-task.md", r"^## DATA INTEGRITY RULES"),
    ("sop7-task.md", r"^## STEP 13\.5 \u2014 R6c"),
    ("master-runner.md", r"^## LANGUAGE PACKS & OVERLAYS"),
    ("master-runner.md", r"^## GATE MANAGEMENT"),
    ("master-runner.md", r"^## NO SILENT DEVIATION"),
    ("connectors.md", r"^## 2\. Client identifiers"),
    ("connectors/windsor.md", r"^### B1\. Call pattern"),
    ("TEMPLATE-client-onboarding.md", r"^### CANONICAL NAP"),
    ("onboarding-task.md", r"^### NAP grounding & reconciliation"),
    ("create-overlay-task.md", r"^## RULES \(never relaxed\)"),
    ("weekly-intel-scan-task.md", r"^## RULES \(never relaxed\)"),
    ("intel-review-task.md", r"^## RULES \(never relaxed\)"),
    ("help-task.md", r"^## RULES \(never relaxed\)"),
]

VER_RE = re.compile(r"(?<![A-Za-z] )\bBase v(\d+(?:\.\d+)+)(?: \u00b7 local r(\d+))?")
TOKEN_RE = re.compile(r"\{\{([^{}\n]+)\}\}")
KEYED_RE = re.compile(r"\{\{(pkg|lang|label)\.([a-z0-9_]+)\}\}")
ID_RE = re.compile(r"^[a-z]{2}-[A-Za-z0-9._-]+$")
LAYER_RE = re.compile(r"^(core|overlay:(?:[a-z0-9-]+|_template)|language-pack:(?:[a-z]{2,3}(?:-[A-Za-z0-9]+)?|_template))$")


# ---- small helpers ------------------------------------------------------------------------
def die(msg, code=2):
    print("ERROR: " + msg)
    sys.exit(code)


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc)


def stamp():
    return now_utc().strftime("%Y%m%d-%H%M%S")


def sha(text_or_bytes):
    b = text_or_bytes.encode("utf-8") if isinstance(text_or_bytes, str) else text_or_bytes
    return hashlib.sha256(b).hexdigest()[:12]


def norm(s):
    return s.replace("\r\n", "\n")


def read(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def rel(root, path):
    return os.path.relpath(path, root).replace("\\", "/")


def find_root():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    if not os.path.exists(os.path.join(root, "master-runner.md")):
        die("cannot find the playbook folder (master-runner.md not found next to tools/).")
    return root


def md_files(root):
    out = []
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in EXCLUDE_DIRS)
        for f in sorted(files):
            if f.endswith(".md"):
                r = rel(root, os.path.join(d, f))
                if r not in NOT_SCANNED:
                    out.append(r)
    return out


def esc(s):
    return str(s).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


# ---- markdown structure -------------------------------------------------------------------
def headings(text):
    """Fence-aware list of (char_offset, level, line_text)."""
    out, fence, off = [], False, 0
    for line in text.split("\n"):
        s = line.rstrip("\r")
        if re.match(r"^\s*(```|~~~)", s):
            fence = not fence
        elif not fence:
            m = re.match(r"^(#{1,6})\s+", s)
            if m:
                out.append((off, len(m.group(1)), s.rstrip()))
        off += len(line) + 1
    return out


def section_spans(text, heading_line):
    """Spans (start, end) of every section whose heading line equals heading_line."""
    hs = headings(text)
    spans = []
    for i, (off, lvl, line) in enumerate(hs):
        if line == heading_line.rstrip():
            end = len(text)
            for off2, lvl2, _ in hs[i + 1:]:
                if lvl2 <= lvl:
                    end = off2
                    break
            spans.append((off, end))
    return spans


# ---- protected registry -------------------------------------------------------------------
def entry_state(text, kind, target):
    t = norm(text)
    if kind == "line":
        return (sum(1 for l in t.split("\n") if l.strip() == target), "-")
    if kind == "phrase":
        return (t.count(target), "-")
    if kind == "section":
        spans = section_spans(t, target)
        if not spans:
            return (0, "-")
        return (len(spans), sha("".join(t[a:b] for a, b in spans)))
    return (0, "-")


def build_registry(root):
    rows = []
    files = md_files(root)
    for f in files:
        if f in WHOLE_FILE_PROTECTED:
            continue
        t = norm(read(os.path.join(root, f)))
        seen = []
        for line in t.split("\n"):
            s = line.strip()
            if s and any(m in s for m in LINE_MARKERS) and s not in seen:
                seen.append(s)
        for s in seen:
            c, h = entry_state(t, "line", s)
            rows.append(("line", f, str(c), h, s))
        for p in PHRASES:
            c, h = entry_state(t, "phrase", p)
            if c:
                rows.append(("phrase", f, str(c), h, p))
    for f, rx in SECTION_RULES:
        p = os.path.join(root, f)
        if not os.path.exists(p):
            continue
        t = norm(read(p))
        for _, _, line in headings(t):
            if re.match(rx, line):
                c, h = entry_state(t, "section", line)
                rows.append(("section", f, str(c), h, line))
                break
    for f in WHOLE_FILE_PROTECTED:
        rows.append(("file", f, "-", "-", f))
    return rows


def render_registry(rows):
    head = (
        "# protected-sections.md\n"
        "### Ranktiva SEO Playbook \u2014 Protected Sections Registry\n"
        "### Version: Base v1.0\n\n"
        "> **What this file is.** The list of safety-critical text in the playbook: approval gates, resume\n"
        "> phrases, HARD STOP lines, mandatory checks (\u26d4), and whole sections that hold guardrails and\n"
        "> data-integrity rules. `playbook-change-task.md` checks every change against this list.\n>\n"
        "> - A change that touches anything here is a **protected change**.\n"
        "> - Changes you or the intel review suggest can only be **proposed** (saved to `_proposals/`), never applied.\n"
        "> - Official update packs may change protected text, but only after you type the confirmation\n"
        ">   `I confirm this changes a safety gate`, and the pack must update this registry in the same pack.\n"
        "> - Never edit this file by hand. The playbook's change tool reads it; a hand edit makes every later check unreliable.\n>\n"
        "> **Columns:** kind (`line` = an exact line, `phrase` = exact words anywhere, `section` = a whole\n"
        "> section from its heading to the next heading of the same level, `file` = the whole file), file,\n"
        "> expected count, section fingerprint, and the exact text.\n\n"
        "## Registry\n\n"
    )
    body = FENCE + "registry\n" + "\n".join("\t".join(r) for r in rows) + "\n" + FENCE + "\n"
    foot = "\n*protected-sections.md \u2014 Ranktiva SEO Playbook \u2014 Base v1.0*\n"
    return head + body + foot


def parse_registry_text(text):
    t = norm(text)
    m = re.search(r"^" + re.escape(FENCE) + r"registry\n(.*?)^" + re.escape(FENCE) + r"\s*$", t, re.S | re.M)
    if not m:
        return None
    rows = []
    for line in m.group(1).split("\n"):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 5:
            return None
        rows.append(tuple(parts))
    return rows


def load_registry(root):
    p = os.path.join(root, REGISTRY_FILE)
    if not os.path.exists(p):
        die("protected-sections.md is missing. Restore it from _backups/ before any change.", 1)
    rows = parse_registry_text(read(p))
    if rows is None:
        die("protected-sections.md is unreadable (registry block damaged). Restore it from _backups/.", 1)
    return rows


def registry_failures(root, rows, only_file=None, texts=None):
    fails = []
    for kind, f, cnt, h, txt in rows:
        if kind == "file" or (only_file and f != only_file):
            continue
        if texts and f in texts:
            t = texts[f]
        else:
            p = os.path.join(root, f)
            if not os.path.exists(p):
                fails.append((kind, f, txt, "file missing"))
                continue
            t = read(p)
        c, hh = entry_state(t, kind, txt)
        if str(c) != cnt or (kind == "section" and hh != h):
            fails.append((kind, f, txt, "expected count %s%s, found %s%s" % (
                cnt, (" fp " + h) if kind == "section" else "", c, (" fp " + hh) if kind == "section" else "")))
    return fails


def file_states(rows, f, text):
    return {(k, t): entry_state(text, k, t) for k, ff, c, h, t in rows if ff == f and k != "file"}


# ---- variable keys ------------------------------------------------------------------------
def table_keys(path):
    if not os.path.exists(path):
        return set()
    return set(re.findall(r"^\|\s*`([a-z0-9_]+)`\s*\|", norm(read(path)), re.M))


def key_report(root, texts=None):
    """Returns (all_tokens, undefined_keyed) across scanned files. texts overrides file contents."""
    files = set(md_files(root)) | set((texts or {}).keys())
    tokens, used = set(), set()
    for f in files:
        if texts and f in texts:
            t = texts[f]
        else:
            p = os.path.join(root, f)
            if not os.path.exists(p):
                continue
            t = read(p)
        tokens.update(x.strip() for x in TOKEN_RE.findall(t))
        used.update(KEYED_RE.findall(t))

    def keys_of(path):
        if texts and rel(root, path) in texts:
            return set(re.findall(r"^\|\s*`([a-z0-9_]+)`\s*\|", norm(texts[rel(root, path)]), re.M))
        return table_keys(path)

    pkg = keys_of(os.path.join(root, "packages.md"))
    packs_dir = os.path.join(root, "language-packs")
    packs = sorted(d for d in os.listdir(packs_dir) if os.path.isdir(os.path.join(packs_dir, d))) \
        if os.path.isdir(packs_dir) else []
    undefined = set()
    for ns, k in used:
        if ns == "pkg" and k not in pkg:
            undefined.add("pkg." + k)
        if ns in ("lang", "label"):
            fname = "locale.md" if ns == "lang" else "labels.md"
            for pk in packs:
                fp = os.path.join(packs_dir, pk, fname)
                if not (os.path.exists(fp) or (texts and rel(root, fp) in texts)):
                    continue  # a pack file that does not exist yet is reported by pack_report (verify), not here
                if k not in keys_of(fp):
                    undefined.add("%s.%s (pack %s)" % (ns, k, pk))
    return tokens, undefined


# ---- language-pack coverage ----------------------------------------------------------------
PACK_FILES = ("locale.md", "labels.md", "writing-standards.md")
DRAFT_MARK = "DRAFT \u2014 needs native-speaker review"


def pack_rows(text):
    """Key -> list of cells after the key column, for every `| `key` | ... |` table row."""
    rows = {}
    for ln in norm(text).split("\n"):
        m = re.match(r"^\|\s*`([a-z0-9_]+)`\s*\|(.*)\|\s*$", ln)
        if m:
            rows[m.group(1)] = [c.strip() for c in m.group(2).split("|")]
    return rows


def pack_report(root, texts=None):
    """Every pack must have the three files and define every key of the en pack (keys read from en at run time).
    Real packs (not _template) must give every key a value. Returns (problems, drafts, packs, n_keys);
    a problem is (kind, pack, file, message). texts overrides or adds file contents (relative paths)."""
    def get(relp):
        if texts and relp in texts:
            return texts[relp]
        p = os.path.join(root, relp)
        return read(p) if os.path.exists(p) else None
    packs_dir = os.path.join(root, "language-packs")
    names = set(d for d in os.listdir(packs_dir) if os.path.isdir(os.path.join(packs_dir, d))
                and any(os.path.exists(os.path.join(packs_dir, d, x)) for x in PACK_FILES)) \
        if os.path.isdir(packs_dir) else set()  # an empty folder (e.g. left by a rollback) is not a pack
    for relp in (texts or {}):
        parts = relp.split("/")
        if len(parts) == 3 and parts[0] == "language-packs":
            names.add(parts[1])
    if "en" not in names:
        return [("missing-file", "en", "-", "the base pack language-packs/en/ is missing")], [], sorted(names), 0
    ref = {}
    for f in ("locale.md", "labels.md"):
        tx = get("language-packs/en/" + f)
        ref[f] = pack_rows(tx) if tx is not None else {}
    problems, drafts = [], set()
    for pk in sorted(names):
        for f in PACK_FILES:
            tx = get("language-packs/%s/%s" % (pk, f))
            if tx is None:
                problems.append(("missing-file", pk, f, "language-packs/%s/%s is missing" % (pk, f)))
                continue
            if pk not in ("en", "_template") and DRAFT_MARK in tx:
                drafts.add(pk)
            if f == "writing-standards.md":
                continue
            rows = pack_rows(tx)
            for k in sorted(set(ref[f]) - set(rows)):
                problems.append(("missing-key", pk, f, "%s/%s: key `%s` is missing" % (pk, f, k)))
            if pk != "_template":
                for k in sorted(rows):
                    if k in ref[f]:
                        cells = rows[k]
                        v = cells[0] if f == "locale.md" else cells[-1]
                        if v == "":
                            problems.append(("empty", pk, f, "%s/%s: key `%s` has no value" % (pk, f, k)))
    return problems, sorted(drafts), sorted(names), len(ref["locale.md"]) + len(ref["labels.md"])


# ---- change files -------------------------------------------------------------------------
def parse_changes(path):
    t = norm(read(path))
    lines = t.split("\n")
    manifest, changes, cur, i = {}, [], None, 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^## CHANGE\s+(\S+)\s*$", line)
        if m:
            cur = {"id": m.group(1)}
            changes.append(cur)
            i += 1
            continue
        m = re.match(r"^(BEFORE|AFTER):\s*$", line)
        if m and cur is not None:
            if i + 1 >= len(lines) or not lines[i + 1].startswith(FENCE):
                die("change %s: %s: must be followed by a %s fence line" % (cur["id"], m.group(1), FENCE))
            j = i + 2
            buf = []
            while j < len(lines) and lines[j].rstrip() != FENCE:
                buf.append(lines[j])
                j += 1
            if j >= len(lines):
                die("change %s: %s block is not closed with %s" % (cur["id"], m.group(1), FENCE))
            cur[m.group(1).lower()] = "\n".join(buf)
            i = j + 1
            continue
        m = re.match(r"^([a-z_]+):\s*(.*?)\s*$", line)
        if m:
            (cur if cur is not None else manifest)[m.group(1)] = m.group(2)
        i += 1
    for c in changes:
        for k, v in manifest.items():
            if k in ("source", "example") and k not in c:
                c[k] = v
        c["pack"] = manifest.get("pack", "local")
        c["min_base_version"] = manifest.get("min_base_version", "")
    return manifest, changes


def change_block_text(path, cid):
    t = norm(read(path))
    m = re.search(r"^## CHANGE\s+" + re.escape(cid) + r"\s*$(.*?)(?=^## CHANGE\s|\Z)", t, re.S | re.M)
    return ("## CHANGE " + cid + m.group(1)).rstrip() + "\n" if m else None


def vtuple(v):
    try:
        return tuple(int(x) for x in v.split("."))
    except Exception:
        return (0,)


# ---- log ----------------------------------------------------------------------------------
LOG_HEADER_COLS = ["When (UTC)", "Change ID", "Pack", "Source", "Layer", "File", "Section", "Protected",
                   "Result", "Backup", "Fingerprint before \u2192 after", "Version after", "Approved by", "Reason / note"]


def log_path(root):
    return os.path.join(root, LOG_FILE)


def ensure_log(root):
    p = log_path(root)
    if not os.path.exists(p):
        die("playbook-changes-log.md is missing. Restore it from _backups/ before any change.", 1)
    return p


def log_meta(root):
    t = norm(read(ensure_log(root)))
    base = re.search(r"^- \*\*Base version:\*\* v([\d.]+)", t, re.M)
    local = re.search(r"^- \*\*Local revision:\*\* r(\d+)", t, re.M)
    return (base.group(1) if base else "1.0"), (int(local.group(1)) if local else 0)


def set_log_meta(root, base=None, local=None, last=None):
    p = ensure_log(root)
    t = read(p)
    if base is not None:
        t = re.sub(r"^(- \*\*Base version:\*\* )v[\d.]+", lambda m: m.group(1) + "v" + base, t, count=1, flags=re.M)
    if local is not None:
        t = re.sub(r"^(- \*\*Local revision:\*\* )r\d+", lambda m: m.group(1) + "r" + str(local), t, count=1, flags=re.M)
    if last is not None:
        t = re.sub(r"^(- \*\*Last change:\*\* ).*$", lambda m: m.group(1) + last, t, count=1, flags=re.M)
    write(p, t)


def log_row(root, **kw):
    p = ensure_log(root)
    vals = [now_utc().strftime("%Y-%m-%d %H:%M")] + [esc(kw.get(k, "")) for k in
            ["id", "pack", "source", "layer", "file", "section", "protected", "result", "backup",
             "fp", "version", "approved", "note"]]
    t = read(p)
    if not t.endswith("\n"):
        t += "\n"
    t += "| " + " | ".join(vals) + " |\n"
    write(p, t)
    set_log_meta(root, last="%s %s (%s)" % (vals[0], kw.get("id", ""), kw.get("result", "")))


def log_rows(root):
    rows = []
    for line in norm(read(ensure_log(root))).split("\n"):
        if not line.startswith("| ") or line.startswith("| When") or line.startswith("|---"):
            continue
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        if len(cells) == len(LOG_HEADER_COLS):
            rows.append(dict(zip(["when", "id", "pack", "source", "layer", "file", "section", "protected",
                                  "result", "backup", "fp", "version", "approved", "note"], cells)))
    return rows


def live_applied(root):
    """id -> last APPLIED row, for changes not rolled back since."""
    state = {}
    for n, r in enumerate(log_rows(root)):
        r["_n"] = n
        if r["result"] == "APPLIED":
            state[r["id"]] = r
        elif r["result"].startswith("ROLLED-BACK") and r["note"].startswith("undoes "):
            state.pop(r["note"].split()[1], None)
    return state


def terminal_ids(root):
    out = {}
    for r in log_rows(root):
        if r["result"] in ("APPLIED", "SKIPPED", "ALREADY-APPLIED", "PROPOSED"):
            out[r["id"]] = r["result"]
    for i in list(live_applied(root).keys()):
        out[i] = "APPLIED"
    return out


# ---- versioning ---------------------------------------------------------------------------
def bump(text, source, pack_version):
    lines = text.split("\n")
    n = len(lines)
    idx = sorted(set(list(range(min(8, n))) + list(range(max(0, n - 4), n))))
    found = False
    for i in idx:
        m = VER_RE.search(lines[i])
        if not m:
            continue
        found = True
        base, local = m.group(1), int(m.group(2) or 0)
        if source == "official" or source == "official-adapted":
            base = pack_version or base
        else:
            local += 1
        new = "Base v" + base + ((" \u00b7 local r%d" % local) if local else "")
        lines[i] = lines[i][:m.start()] + new + lines[i][m.end():]
    return "\n".join(lines), found


def header_version(text):
    for line in text.split("\n")[:8]:
        m = VER_RE.search(line)
        if m:
            return m.group(0)
    return "(no version header)"


# ---- evaluation (dry run) -----------------------------------------------------------------
def is_official(src):
    return src in ("official", "official-adapted")


def evaluate(root, ch, all_changes, registry):
    r = {"id": ch.get("id"), "status": "READY", "notes": [], "protected": False, "why": []}
    cid = ch.get("id", "")
    src = ch.get("source", "")
    op = ch.get("op", "replace")
    f = ch.get("file", "")
    layer = ch.get("layer", "")
    r.update(file=f, layer=layer, source=src, op=op, section=ch.get("section", ""))

    def bad(msg):
        r["status"] = "INVALID"
        r["notes"].append(msg)
        return r

    if not ID_RE.match(cid):
        return bad("change id must look like uc-1.1.0-01 / lc-20261004-01 / ic-F0012")
    if src not in ("official", "official-adapted", "operator", "intel", "rollback"):
        return bad("source must be official, official-adapted, operator or intel")
    if op not in ("replace", "create"):
        return bad("op must be replace or create")
    if not LAYER_RE.match(layer):
        return bad("layer must be core, overlay:<name> or language-pack:<code>")
    if not f or f.startswith("/") or "\\" in f or ".." in f.split("/") or re.match(r"^[A-Za-z]:", f):
        return bad("file must be a relative path inside the playbook folder, using /")
    if f.split("/")[0] in EXCLUDE_DIRS:
        return bad("files in %s/ are not playbook files and cannot be changed this way" % f.split("/")[0])
    if layer == "core" and f.split("/")[0] in ("overlays", "language-packs"):
        return bad("layer is core but the file is in %s/ (use overlay:<name> or language-pack:<code>)" % f.split("/")[0])
    if layer.startswith("overlay:") and not f.startswith("overlays/%s/" % layer.split(":", 1)[1]):
        return bad("layer %s must target a file in overlays/%s/" % (layer, layer.split(":", 1)[1]))
    if layer.startswith("language-pack:") and not f.startswith("language-packs/%s/" % layer.split(":", 1)[1]):
        return bad("layer %s must target a file in language-packs/%s/" % (layer, layer.split(":", 1)[1]))
    if ch.get("reason", "").strip() == "":
        return bad("every change needs a plain-language reason")
    if "after" not in ch:
        return bad("AFTER block missing")
    base, _ = log_meta(root)
    if is_official(src) and ch.get("min_base_version") and vtuple(base) < vtuple(ch["min_base_version"]):
        return bad("this pack needs base v%s or later; you are on v%s. Install the earlier packs first."
                   % (ch["min_base_version"], base))
    for blk in ("before", "after"):
        if blk in ch and FENCE in ch[blk]:
            return bad("%s text may not contain the %s fence" % (blk.upper(), FENCE))

    done = live_applied(root)
    if cid in done:
        r["status"] = "ALREADY-APPLIED"
        r["notes"].append("logged as APPLIED on %s" % done[cid]["when"])
        return r

    path = os.path.join(root, f)
    after = ch["after"]
    if op == "create":
        if "before" in ch and ch["before"].strip():
            return bad("op create must not have a BEFORE block")
        if os.path.exists(path):
            if norm(read(path)) == after + "\n":
                r["status"] = "ALREADY-APPLIED"
                r["notes"].append("file already exists with exactly this content")
                return r
            r["status"] = "CONFLICT"
            r["notes"].append("file already exists with different content")
            return r
        old = None
        new_raw = after + "\n"
        eol = "\n"
        r["span"] = None
    else:
        if "before" not in ch or ch["before"] == "":
            return bad("op replace needs a non-empty BEFORE block")
        if not os.path.exists(path):
            r["status"] = "CONFLICT"
            r["notes"].append("target file not found")
            return r
        old = read(path)
        eol = "\r\n" if "\r\n" in old else "\n"
        before = ch["before"].replace("\n", eol)
        aft = after.replace("\n", eol)
        sec = ch.get("section", "").strip()
        if sec:
            spans = section_spans(old, sec)
            if not spans:
                r["status"] = "CONFLICT"
                r["notes"].append("section heading not found: " + sec)
                return r
        else:
            spans = [(0, len(old))]
        hits = []
        for a, b in spans:
            k = old.find(before, a)
            while k != -1 and k + len(before) <= b:
                hits.append(k)
                k = old.find(before, k + 1)
        if len(hits) != 1:
            ah = sum(old.count(aft, a, b) for a, b in spans)
            if not hits and ah == 1:
                r["status"] = "ALREADY-APPLIED"
                r["notes"].append("BEFORE not found but AFTER is already present once (applied earlier, outside this log?)")
                return r
            r["status"] = "CONFLICT"
            r["notes"].append("BEFORE text found %d times (must be exactly 1)%s" % (
                len(hits), " \u2014 the file was probably customised" if not hits else " \u2014 add a section anchor or a longer BEFORE"))
            if sec and spans:
                a, b = spans[0]
                r["current_section"] = norm(old[a:b])
            return r
        k = hits[0]
        new_raw = old[:k] + aft + old[k + len(before):]
        r["span"] = (k, k + len(aft))

    if f == REGISTRY_FILE and parse_registry_text(new_raw) is None:
        return bad("the changed protected-sections.md would no longer be readable")
    new, has_ver = bump(new_raw, "official" if is_official(src) else "local", ch.get("pack", ""))
    if not has_ver:
        r["notes"].append("file has no version header; version recorded in the log only")
    r["old"], r["new"], r["eol"] = old, new, eol

    # protected classification
    why = []
    if f in WHOLE_FILE_PROTECTED:
        why.append("whole file is protected")
    ost = file_states(registry, f, old or "")
    nst = file_states(registry, f, new)
    for key in ost:
        if ost[key] != nst[key]:
            why.append("%s: %s" % (key[0], key[1][:90]))
    if old is not None and r.get("span"):
        for kk, ff, c, h, txt in registry:
            if ff == f and kk == "section":
                for a, b in section_spans(old, txt):
                    if not (k + len(before) <= a or k >= b) and ("section: " + txt[:90]) not in why:
                        why.append("section: " + txt[:90])
    declared = ch.get("protected", "no").strip().lower() == "yes"
    r["protected"] = bool(why) or declared
    r["why"] = why
    if why and not declared:
        r["notes"].append("marked protected: no, but it touches protected text \u2014 treated as PROTECTED")
    if declared and not why:
        r["notes"].append("marked protected: yes (no registry entry touched)")

    # variables
    tokens_before, undef_before = key_report(root)
    new_keys = set(x.strip() for x in ch.get("new_keys", "none").split(",") if x.strip() and x.strip() != "none")
    unknown = sorted(set(x.strip() for x in TOKEN_RE.findall(after)) - tokens_before - new_keys)
    if unknown:
        r["status"] = "INVALID"
        r["notes"].append("AFTER uses variables that exist nowhere in the playbook: " + ", ".join(unknown) +
                          " (list them in new_keys only if this change set defines them)")
        return r
    _, undef_after = key_report(root, texts={f: new})
    newly = sorted(x for x in undef_after - undef_before if x.split(" ")[0] not in new_keys)
    if newly:
        r["status"] = "INVALID"
        r["notes"].append("this change leaves variables undefined: " + ", ".join(newly))
        return r
    r["deferred_keys"] = sorted(x for x in undef_after - undef_before if x.split(" ")[0] in new_keys)

    # language-pack coverage: a change may not remove a key or empty a value in any pack
    # (a missing file is allowed while a new pack is being created block by block; verify reports it)
    if f.startswith("language-packs/"):
        pb = pack_report(root)[0]
        pa = pack_report(root, texts={f: new})[0]
        deferred = set(k.split(".", 1)[1] for k in new_keys if k.split(".", 1)[0] in ("lang", "label"))
        broke = [x[3] for x in pa if x not in pb and x[0] != "missing-file"
                 and not (x[0] == "missing-key" and x[3].split("`")[1] in deferred)]
        if broke:
            r["status"] = "INVALID"
            r["notes"].append("this change breaks language-pack key coverage: " + "; ".join(broke[:8]) +
                              (" (+%d more)" % (len(broke) - 8) if len(broke) > 8 else ""))
            return r

    if r["protected"]:
        if not is_official(src):
            r["status"] = "PROTECTED-PROPOSAL-ONLY"
            r["notes"].append("protected changes from you or the intel review can only be proposed (_proposals/)")
        else:
            if f != REGISTRY_FILE and not any(c.get("file") == REGISTRY_FILE for c in all_changes) and why \
                    and why != ["whole file is protected"]:
                return bad("official pack changes protected text but does not update protected-sections.md in the same pack")
            r["status"] = "PROTECTED-NEEDS-CONFIRM"
    return r


def show_eval(r, verbose=True):
    print("=" * 78)
    print("CHANGE %s  \u2192  %s" % (r["id"], r["status"]))
    print("  file: %s   layer: %s   source: %s   op: %s" % (r.get("file"), r.get("layer"), r.get("source"), r.get("op")))
    if r.get("section"):
        print("  section: %s" % r["section"])
    print("  protected: %s%s" % ("YES" if r.get("protected") else "no",
                                 (" \u2014 " + "; ".join(r["why"])) if r.get("why") else ""))
    for n in r["notes"]:
        print("  note: " + n)
    if r.get("deferred_keys"):
        print("  new keys (must be defined by the end of this pack): " + ", ".join(r["deferred_keys"]))
    if verbose and r.get("new") is not None and r["status"] not in ("INVALID",):
        old = norm(r["old"] or "").split("\n")
        new = norm(r["new"]).split("\n")
        diff = list(difflib.unified_diff(old, new, "current", "after change", n=1, lineterm=""))
        print("  --- exact difference ---")
        for d in diff[:200]:
            print("  " + d)
        if len(diff) > 200:
            print("  ... (%d more diff lines)" % (len(diff) - 200))
    if r.get("current_section"):
        print("  --- your current section text (for an adapted change) ---")
        for l in r["current_section"].split("\n")[:120]:
            print("  | " + l)


# ---- apply --------------------------------------------------------------------------------
def backup_name(f, cid, tag=""):
    return "%s/%s.%s-%s%s.bak" % (BACKUP_DIR, f.replace("/", "__"), stamp(), cid, tag)


def archive_block(root, changefile, cid, ch):
    txt = change_block_text(changefile, cid)
    if txt is None:
        return
    meta = "pack: %s\nsource: %s\nmin_base_version: %s\n\n" % (ch.get("pack", ""), ch.get("source", ""),
                                                               ch.get("min_base_version", ""))
    write(os.path.join(root, APPLIED_DIR, cid + ".md"), meta + txt)


def do_apply(root, ch, all_changes, approved, confirm, changefile=None, note="", undo_protected=False):
    registry = load_registry(root)
    r = evaluate(root, ch, all_changes, registry)
    if undo_protected and r["status"] == "PROTECTED-PROPOSAL-ONLY":
        r["status"] = "PROTECTED-NEEDS-CONFIRM"
    show_eval(r, verbose=False)
    cid, f = ch["id"], ch["file"]
    if r["status"] == "ALREADY-APPLIED":
        if cid not in live_applied(root):
            log_row(root, id=cid, pack=ch.get("pack", "local"), source=ch.get("source", ""), layer=ch.get("layer", ""),
                    file=f, section=ch.get("section", ""), protected="-", result="ALREADY-APPLIED", backup="-",
                    fp="-", version="-", approved=approved or "-", note="; ".join(r["notes"]))
        print("RESULT: nothing to do (already applied).")
        return True
    if r["status"] == "PROTECTED-NEEDS-CONFIRM" and not confirm:
        print("RESULT: REFUSED \u2014 protected change. The operator must type: I confirm this changes a safety gate")
        return False
    if r["status"] not in ("READY", "PROTECTED-NEEDS-CONFIRM"):
        print("RESULT: REFUSED (%s). Nothing was changed." % r["status"])
        return False
    if ch.get("example", "no").lower() == "yes":
        print("RESULT: REFUSED \u2014 this is an example pack for reading only. It can be checked, never installed.")
        return False
    if not approved or len(approved.strip()) < 2:
        die("--approved-by must hold the operator's approval reply", 2)

    path = os.path.join(root, f)
    old, new = r["old"], r["new"]
    sha_before = sha(old) if old is not None else "none"
    bpath = None
    if old is not None:
        bpath = backup_name(f, cid)
        write(os.path.join(root, bpath), old)
        if sha(read(os.path.join(root, bpath))) != sha_before:
            print("RESULT: FAILED \u2014 backup could not be verified. Nothing was changed.")
            return False
    if changefile:
        archive_block(root, changefile, cid, ch)
    _, undef_was = key_report(root)

    write(path, new)

    problems = []
    disk = read(path)
    if sha(disk) != sha(new):
        problems.append("file on disk does not match the intended result")
    # independent re-derivation from the backup: nothing else changed
    if old is not None:
        bk = read(os.path.join(root, bpath))
        eol = "\r\n" if "\r\n" in bk else "\n"
        b2, a2 = ch["before"].replace("\n", eol), ch["after"].replace("\n", eol)
        k = bk.find(b2, *(section_spans(bk, ch["section"])[0] if ch.get("section") else (0,)))
        exp, _ = bump(bk[:k] + a2 + bk[k + len(b2):], "official" if is_official(ch["source"]) else "local", ch.get("pack", ""))
        if exp != disk:
            problems.append("something other than the approved text changed")
        if a2 not in disk:
            problems.append("AFTER text not present")
    else:
        exp, _ = bump(ch["after"] + "\n", "official" if is_official(ch["source"]) else "local", ch.get("pack", ""))
        if exp != disk:
            problems.append("created file does not match the approved text")
    # protected text unchanged (non-protected changes)
    if not r["protected"]:
        if file_states(registry, f, old or "") != file_states(registry, f, disk):
            problems.append("protected text changed")
    # variables
    _, undef_now = key_report(root)
    extra = sorted(x for x in undef_now - undef_was if x not in r.get("deferred_keys", []))
    if extra:
        problems.append("variables left undefined: " + ", ".join(extra))

    src = ch["source"]
    pack = ch.get("pack", "local")
    fp = "%s \u2192 %s" % (sha_before, sha(disk))
    if problems:
        if old is not None:
            write(path, read(os.path.join(root, bpath)))
            ok = sha(read(path)) == sha_before
        else:
            moved = backup_name(f, cid, "-failed-create")
            os.makedirs(os.path.dirname(os.path.join(root, moved)), exist_ok=True)
            shutil.move(path, os.path.join(root, moved))
            ok = not os.path.exists(path)
        log_row(root, id=cid, pack=pack, source=src, layer=ch["layer"], file=f, section=ch.get("section", ""),
                protected="yes" if r["protected"] else "no", result="FAILED-RESTORED", backup=bpath or "-",
                fp=fp, version="-", approved=approved, note="; ".join(problems) + ("" if ok else " | RESTORE NOT VERIFIED"))
        print("RESULT: FAILED-RESTORED \u2014 " + "; ".join(problems))
        print("        restore verified: %s" % ("yes" if ok else "NO \u2014 STOP and tell the operator"))
        return False

    base, local = log_meta(root)
    if not is_official(src):
        local += 1
    set_log_meta(root, local=local)
    log_row(root, id=cid, pack=pack, source=src, layer=ch["layer"], file=f, section=ch.get("section", ""),
            protected="yes" if r["protected"] else "no", result="APPLIED", backup=bpath or "-", fp=fp,
            version=header_version(disk), approved=approved,
            note=(note + " " if note else "") + ch.get("reason", "") +
                 (" [registry check deferred to finish]" if r["protected"] else ""))
    print("RESULT: APPLIED and verified. Backup: %s" % (bpath or "none (new file)"))
    return True


# ---- rollback -----------------------------------------------------------------------------
def rollback_one(root, row, approved, confirm, in_pack=False):
    cid, f = row["id"], row["file"]
    path = os.path.join(root, f)
    arch = os.path.join(root, APPLIED_DIR, cid + ".md")
    protected = row["protected"] == "yes"
    if protected and not confirm:
        print("REFUSED: %s is a protected change. Type: I confirm this changes a safety gate" % cid)
        return False
    if protected and not in_pack and row["pack"] != "local":
        print("REFUSED: %s is part of pack %s and changed protected text. Roll back the whole pack "
              "(rollback --pack %s) so the registry is restored with it." % (cid, row["pack"], row["pack"]))
        return False
    sha_after = row["fp"].split("\u2192")[-1].strip()
    cur = read(path) if os.path.exists(path) else None
    # created file
    if row["backup"] in ("-", ""):
        if cur is None:
            print("NOTHING TO DO: %s no longer exists." % f)
            return True
        if sha(cur) != sha_after:
            print("CONFLICT: %s was created by %s but has changed since. Not rolled back." % (f, cid))
            return False
        moved = backup_name(f, cid, "-rolled-back")
        os.makedirs(os.path.dirname(os.path.join(root, moved)), exist_ok=True)
        shutil.move(path, os.path.join(root, moved))
        _, local = log_meta(root)
        set_log_meta(root, local=local + 1)
        log_row(root, id="rb-" + cid, pack=row["pack"], source="rollback", layer=row["layer"], file=f,
                section=row["section"], protected=row["protected"], result="ROLLED-BACK (moved out)",
                backup=moved, fp="%s \u2192 none" % sha_after, version="-", approved=approved, note="undoes " + cid)
        print("ROLLED BACK %s: the created file was moved to %s" % (cid, moved))
        return True
    bk = os.path.join(root, row["backup"])
    if cur is not None and sha(cur) == sha_after and os.path.exists(bk):
        pre = backup_name(f, cid, "-pre-rollback")
        write(os.path.join(root, pre), cur)
        write(path, read(bk))
        okk = sha(read(path)) == row["fp"].split("\u2192")[0].strip()
        if not okk:
            write(path, cur)
            print("FAILED: restore could not be verified; file put back as it was. Nothing changed.")
            return False
        _, local = log_meta(root)
        set_log_meta(root, local=local + 1)
        log_row(root, id="rb-" + cid, pack=row["pack"], source="rollback", layer=row["layer"], file=f,
                section=row["section"], protected=row["protected"], result="ROLLED-BACK (restored backup)",
                backup=pre, fp="%s \u2192 %s" % (sha_after, sha(read(path))), version=header_version(read(path)),
                approved=approved, note="undoes " + cid)
        print("ROLLED BACK %s: %s restored from its backup and verified." % (cid, f))
        return True
    # file changed since: inverse replacement
    if not os.path.exists(arch):
        print("CONFLICT: %s changed since %s and the archived change is missing. Not rolled back." % (f, cid))
        return False
    _, chs = parse_changes(arch)
    orig = chs[0]
    inv = dict(orig)
    inv.update(id="rb-" + cid, before=orig["after"], after=orig["before"], source="rollback",
               pack=row["pack"], section="", reason="undo of %s (file changed since, so the exact inverse "
               "replacement is applied)" % cid, protected="yes" if protected else "no")
    if inv.get("op") == "create":
        print("CONFLICT: created file changed since; not rolled back.")
        return False
    reg = load_registry(root)
    ev = evaluate(root, inv, [inv], reg)
    if ev["status"] == "PROTECTED-PROPOSAL-ONLY" and confirm:
        ev["status"] = "PROTECTED-NEEDS-CONFIRM"
    if ev["status"] not in ("READY", "PROTECTED-NEEDS-CONFIRM"):
        show_eval(ev)
        print("CONFLICT: the inverse change cannot be applied cleanly. Not rolled back.")
        return False
    okk = do_apply(root, inv, [inv], approved, confirm, note="undoes " + cid, undo_protected=protected)
    if okk:
        # mark the inverse as a rollback of cid
        log_row(root, id="rb-" + cid, pack=row["pack"], source="rollback", layer=row["layer"], file=f,
                section=row["section"], protected=row["protected"], result="ROLLED-BACK (inverse applied)",
                backup="see previous row", fp="-", version=header_version(read(path)), approved=approved,
                note="undoes " + cid)
    return okk


def cmd_rollback(root, a):
    applied = live_applied(root)
    if a.id:
        if a.id not in applied:
            print("NOTHING TO ROLL BACK: %s is not a live APPLIED change in the log." % a.id)
            return 1
        return 0 if rollback_one(root, applied[a.id], a.approved_by, a.confirm_protected) else 1
    if a.pack:
        ordered = sorted((r for r in applied.values() if r["pack"] == a.pack), key=lambda r: -r["_n"])
        if not ordered:
            print("NOTHING TO ROLL BACK for pack %s." % a.pack)
            return 1
        if any(r["protected"] == "yes" for r in ordered) and not a.confirm_protected:
            print("REFUSED: pack %s changed protected text. Type: I confirm this changes a safety gate" % a.pack)
            return 1
        print("Rolling back %d change(s) of pack %s, newest first: %s" % (len(ordered), a.pack,
                                                                         ", ".join(r["id"] for r in ordered)))
        for r in ordered:
            if not rollback_one(root, r, a.approved_by, a.confirm_protected, in_pack=True):
                print("STOPPED at %s. Changes before it in this list were rolled back; the rest were not." % r["id"])
                return 1
        prev = None
        for r in log_rows(root):
            if r["result"] == "PACK-FINISHED" and r["pack"] == a.pack:
                m = re.search(r"was v([\d.]+)", r["note"])
                prev = m.group(1) if m else None
        if prev:
            set_log_meta(root, base=prev)
        log_row(root, id="pack-" + a.pack, pack=a.pack, source="rollback", layer="-", file="-", section="-",
                protected="-", result="PACK-ROLLED-BACK", backup="-", fp="-",
                version=("base v" + prev) if prev else "-", approved=a.approved_by, note="whole pack undone")
        print("PACK %s ROLLED BACK.%s" % (a.pack, (" Base version is v%s again." % prev) if prev else ""))
        return 0
    die("rollback needs --id or --pack")


# ---- commands -----------------------------------------------------------------------------
def cmd_check(root, a):
    man, chs = parse_changes(a.changefile)
    reg = load_registry(root)
    sel = [c for c in chs if not a.id or c["id"] == a.id]
    if not sel:
        die("no change with that id in the file")
    if man.get("pack", "local") != "local" and not a.id:
        fails = [x[:3] for x in registry_failures(root, reg)]
        _, und = key_report(root)
        write(os.path.join(root, APPLIED_DIR, "pack-%s-baseline.json" % man["pack"]),
              json.dumps({"registry": fails, "keys": sorted(und), "packs": [x[3] for x in pack_report(root)[0]],
                          "when": stamp()}, indent=1))
    print("Change file: %s   pack: %s   source: %s   changes: %d" % (
        a.changefile, man.get("pack", "local"), man.get("source", "?"), len(chs)))
    if man.get("summary"):
        print("Summary: " + man["summary"])
    worst = 0
    for c in sel:
        r = evaluate(root, c, chs, reg)
        show_eval(r)
        if r["status"] in ("INVALID",):
            worst = 1
    return worst


def cmd_apply(root, a):
    _, chs = parse_changes(a.changefile)
    c = next((x for x in chs if x["id"] == a.id), None)
    if not c:
        die("no change %s in %s" % (a.id, a.changefile))
    return 0 if do_apply(root, c, chs, a.approved_by, a.confirm_protected, changefile=a.changefile,
                         note=("adapts " + c["adapts"]) if c.get("adapts") else "") else 1


def cmd_skip(root, a):
    _, chs = parse_changes(a.changefile)
    c = next((x for x in chs if x["id"] == a.id), None)
    if not c:
        die("no change %s" % a.id)
    log_row(root, id=c["id"], pack=c.get("pack", "local"), source=c.get("source", ""), layer=c.get("layer", ""),
            file=c.get("file", ""), section=c.get("section", ""), protected=c.get("protected", ""), result="SKIPPED",
            backup="-", fp="-", version="-", approved=a.approved_by, note=a.reason)
    print("SKIPPED %s (logged). Nothing was changed." % c["id"])
    return 0


def cmd_propose(root, a):
    _, chs = parse_changes(a.changefile)
    c = next((x for x in chs if x["id"] == a.id), None)
    if not c:
        die("no change %s" % a.id)
    txt = change_block_text(a.changefile, a.id)
    dest = os.path.join(root, PROPOSALS_DIR, a.id + ".md")
    head = ("# PROPOSAL %s \u2014 NOT APPLIED\n\n> This change touches protected text (a gate, resume phrase, HARD STOP, "
            "guardrail or data-integrity rule). Changes from you or the intel review are never applied to protected "
            "text. Keep it here as a record, raise it in the community, or wait for an official update pack.\n\n"
            "- Proposed: %s\n- Source: %s\n\n" % (a.id, now_utc().strftime("%Y-%m-%d"), c.get("source", "")))
    write(dest, head + (txt or ""))
    log_row(root, id=c["id"], pack=c.get("pack", "local"), source=c.get("source", ""), layer=c.get("layer", ""),
            file=c.get("file", ""), section=c.get("section", ""), protected="yes", result="PROPOSED",
            backup="-", fp="-", version="-", approved="-", note="saved to " + rel(root, dest) + " \u2014 " + c.get("reason", ""))
    print("PROPOSED: saved to %s. Nothing in the playbook was changed." % rel(root, dest))
    return 0


def cmd_finish(root, a):
    man, chs = parse_changes(a.changefile)
    pack = man.get("pack", "local")
    if pack == "local":
        print("Nothing to finish for local changes.")
        return 0
    term = terminal_ids(root)
    pending = []
    for c in chs:
        if c["id"] in term:
            continue
        if (c["id"] + "-a") in term:
            continue
        pending.append(c["id"])
    if pending:
        print("NOT FINISHED: these changes have no decision yet: " + ", ".join(pending))
        return 1
    reg = load_registry(root)
    fails = registry_failures(root, reg)
    _, und = key_report(root)
    bl_path = os.path.join(root, APPLIED_DIR, "pack-%s-baseline.json" % pack)
    bl = json.load(open(bl_path, encoding="utf-8")) if os.path.exists(bl_path) else {"registry": [], "keys": []}
    blr = set(tuple(x) for x in bl["registry"])
    new_fails = [x for x in fails if tuple(x[:3]) not in blr]
    new_und = sorted(set(und) - set(bl["keys"]))
    new_und += ["language pack: " + x[3] for x in pack_report(root)[0] if x[3] not in set(bl.get("packs", []))]
    if new_fails or new_und:
        print("FINAL VERIFICATION FAILED for pack %s:" % pack)
        for x in new_fails:
            print("  protected: %s %s :: %s \u2014 %s" % x)
        for x in new_und:
            print("  undefined variable: " + x)
        print("Restoring the whole pack automatically...")
        ns = argparse.Namespace(id=None, pack=pack, approved_by="auto-restore after failed pack verification",
                                confirm_protected=True)
        cmd_rollback(root, ns)
        log_row(root, id="pack-" + pack, pack=pack, source="official", layer="-", file="-", section="-",
                protected="-", result="PACK-FAILED-RESTORED", backup="-", fp="-", version="-",
                approved=a.approved_by, note="final verification failed: %d protected, %d variables" % (
                    len(new_fails), len(new_und)))
        return 1
    base, _ = log_meta(root)
    newbase = pack if vtuple(pack) > vtuple(base) else base
    set_log_meta(root, base=newbase)
    log_row(root, id="pack-" + pack, pack=pack, source="official", layer="-", file="-", section="-", protected="-",
            result="PACK-FINISHED", backup="-", fp="-", version="base v" + newbase, approved=a.approved_by,
            note="was v%s; %d change(s) decided" % (base, len(chs)))
    if fails:
        print("Note: %d protected-registry mismatch(es) existed before this pack and are unchanged." % len(fails))
    print("PACK %s FINISHED. Base version: v%s." % (pack, newbase))
    return 0


def cmd_verify(root, a):
    reg = load_registry(root)
    fails = registry_failures(root, reg)
    _, und = key_report(root)
    base, local = log_meta(root)
    print("Playbook: base v%s, local r%d" % (base, local))
    print("Protected registry: %d entries, %d mismatch(es)" % (len(reg), len(fails)))
    for x in fails:
        print("  MISMATCH %s %s :: %s \u2014 %s" % x)
    print("Variables ({{pkg.*}}, {{lang.*}}, {{label.*}}): %s" % ("all defined" if not und else "%d undefined" % len(und)))
    for x in sorted(und):
        print("  UNDEFINED " + x)
    probs, drafts, packs, nkeys = pack_report(root)
    print("Language packs (%s): %s" % (", ".join(packs) or "none",
          "key coverage complete, %d keys from en" % nkeys if not probs else "%d problem(s)" % len(probs)))
    for x in probs:
        print("  PACK " + x[3])
    return 0 if not fails and not und and not probs else 1


def cmd_status(root, a):
    base, local = log_meta(root)
    rows = log_rows(root)
    print("Ranktiva SEO Playbook \u2014 base v%s \u00b7 local r%d \u2014 tool %s" % (base, local, TOOL_VERSION))
    print("Changes logged: %d   live applied: %d" % (len(rows), len(live_applied(root))))
    props = os.path.join(root, PROPOSALS_DIR)
    if os.path.isdir(props):
        print("Proposals waiting: %d (in _proposals/)" % len([x for x in os.listdir(props) if x.endswith(".md")]))
    probs, drafts, packs, _ = pack_report(root)
    real = [p for p in packs if p != "_template"]
    print("Language packs: %s \u00b7 draft packs: %s%s" % (", ".join(real) or "none", ", ".join(drafts) or "none",
          "" if not probs else " \u00b7 %d coverage problem(s), run verify" % len(probs)))
    for r in rows[-10:]:
        print("  %s  %-22s %-28s %s" % (r["when"], r["id"], r["result"], r["file"]))
    return 0


def cmd_registry_build(root, a):
    rows = build_registry(root)
    txt = render_registry(rows)
    print("%d entries (%s)" % (len(rows), ", ".join("%s %d" % (k, sum(1 for r in rows if r[0] == k))
                                                   for k in ("line", "phrase", "section", "file"))))
    if a.write:
        p = os.path.join(root, REGISTRY_FILE)
        if os.path.exists(p):
            write(os.path.join(root, backup_name(REGISTRY_FILE, "registry-build")), read(p))
        write(p, txt)
        print("written: " + REGISTRY_FILE)
    return 0


def main():
    ap = argparse.ArgumentParser(description="Ranktiva SEO Playbook change engine")
    sp = ap.add_subparsers(dest="cmd")
    sp.add_parser("status")
    sp.add_parser("verify")
    p = sp.add_parser("check"); p.add_argument("changefile"); p.add_argument("--id")
    p = sp.add_parser("apply"); p.add_argument("changefile"); p.add_argument("--id", required=True)
    p.add_argument("--approved-by", required=True); p.add_argument("--confirm-protected", action="store_true")
    p = sp.add_parser("skip"); p.add_argument("changefile"); p.add_argument("--id", required=True)
    p.add_argument("--reason", required=True); p.add_argument("--approved-by", required=True)
    p = sp.add_parser("propose"); p.add_argument("changefile"); p.add_argument("--id", required=True)
    p = sp.add_parser("finish"); p.add_argument("changefile"); p.add_argument("--approved-by", required=True)
    p = sp.add_parser("rollback"); p.add_argument("--id"); p.add_argument("--pack")
    p.add_argument("--approved-by", required=True); p.add_argument("--confirm-protected", action="store_true")
    p = sp.add_parser("registry-build"); p.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if not a.cmd:
        ap.print_help()
        return 2
    root = find_root()
    if hasattr(a, "changefile") and a.changefile and not os.path.isabs(a.changefile):
        cand = os.path.join(root, a.changefile)
        a.changefile = cand if os.path.exists(cand) else os.path.abspath(a.changefile)
    if hasattr(a, "changefile") and not os.path.exists(a.changefile):
        die("change file not found: " + a.changefile)
    return {"status": cmd_status, "verify": cmd_verify, "check": cmd_check, "apply": cmd_apply,
            "skip": cmd_skip, "propose": cmd_propose, "finish": cmd_finish, "rollback": cmd_rollback,
            "registry-build": cmd_registry_build}[a.cmd](root, a)


if __name__ == "__main__":
    sys.exit(main())

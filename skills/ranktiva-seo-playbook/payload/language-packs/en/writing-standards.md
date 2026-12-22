# writing-standards.md — Universal + English
### Ranktiva SEO Playbook — Language Pack `en`
### Version: Base v1.0
### Scope: Read by every step that writes client-facing text — SOP-3 (S5A), SOP-4 (Step 13 report), SOP-5 (all writing prompts and checks), SOP-6 (build/publish checks), SOP-7 (R6a/R6b report).

> **How this file works.** Sections §1 to §8 are **universal**: they apply to client-facing text in
> every language. Another language pack's `writing-standards.md` adds rules for that language on top of
> this file; it never replaces it. Examples are invented illustrations, not references to any client.
> These rules come in addition to the anti-AI writing rules (banned words and patterns) in SOP-5.

## Settings

| Setting | Value | What it does |
|---|---|---|
| `dash_ban` | on | Default style rule (§4). `on` = no em dash (—) or en dash (–) in client-facing output, and the SOPs run their literal dash scans. `off` = dashes allowed (used sparingly); the dash scans are skipped. Read by the SOPs as `{{dash_ban}}`. To switch it off, ask Claude ("Turn off the dash rule") — the change goes through the playbook-change task. |

---

## 1. REGISTER — Natural, native, real

- Write the way a fluent native speaker writes for a real reader in that market. Never translate a
  draft from another language string by string; compose in the target language from the source files.
- Plain language for business owners. Gloss any SEO term the reader may not know the first time it appears.
- **Keep established SEO / tooling / deal terms as they are commonly used** (SEO, GEO, backlink,
  anchor text, schema, head term, long-tail, CTR, retainer) rather than inventing a literal translation.
  In other languages, everyday words that have a natural local form are always written in that language;
  only technical terms with no natural equivalent stay in English.
- No translation-ese: a phrase can be grammatical and still be wrong because no native speaker would say it.

## 2. RHYTHM — No choppy "drill-sergeant" fragments

- No clipped, verbless fragments that start mid-thought or drop linking words.
  - ✗ "What I've learned: change doesn't start with tools."
  - ✓ "What I've learned over the years is that real change rarely starts with a new tool; it starts with…"
- Don't open a sentence in the middle of an idea. Lead in properly.
- Vary sentence length, but every sentence must be complete and flow naturally.

## 3. SUBSTANCE — No impressive-but-empty sentences

- Every sentence carries real information. Cut hollow lines that sound profound and say nothing:
  - ✗ "Depth is what matters."
  - ✗ "Here, you don't just visit. You arrive."
- If a sentence can't be tied to a concrete, grounded fact, cut it or rewrite it with substance.

## 4. PUNCTUATION & TYPOGRAPHY

- **Dash rule — DEFAULT STYLE RULE (setting `dash_ban`, default `on`).** While it is on, neither the
  em dash (— U+2014) nor the en dash (– U+2013) appears anywhere in client-facing output: body copy,
  headings, meta titles, meta descriptions, excerpts, tables, captions, CTAs and report chrome. Use a
  comma, a colon, parentheses, or two sentences. Write numeric ranges per `{{lang.range_style}}`. The
  only exemption is a registered brand or product name the client itself writes with a dash. The SOPs
  check this with a literal character scan, not by reading. This is a house style choice (dashes are a
  common tell of AI-written text), not a grammar rule: you can switch it off in Settings above.
  When `off`, use dashes sparingly and never as the default connector between clauses.
- **Phone numbers:** client-facing copy uses `{{lang.phone_local_format}}` for the client's market.
  The international format (+ country code) belongs only in schema and other technical fields.
- **No stray colons** inside a heading or sentence where none is needed.
- **Ranges:** see `{{lang.range_style}}`.
- **Proofread named entities** (people, places, products, the client's own spelling of its name).

## 5. GENDER & VOICE

- Person and number (I / we / third person) come from the Brand Voice Card only.
- In languages with grammatical gender (pack setting `grammatical_gender: yes`), gendered forms follow
  `{{client_gender}}` only. Never infer gender from a name or the live site.

## 6. MARKET DATA & KEYWORD PATTERNS (read by SOP-1, reused by SOP-4/5/7)

- **Thin volume ≠ no demand.** Low or null search_volume is a data-coverage gap, not absent demand.
  Never drop a relevant keyword on thin volume alone; label it "volume thin/unavailable — demand not disproven"
  (internal label). Where a term has no volume, write PENDING internally, never 0.
- **Language-detector flags:** DataForSEO may flag real local-market terms (loanwords, acronyms) as
  `is_another_language`. Don't drop a relevant term on that flag alone.
- **Homonyms:** a broad or ambiguous seed gets a compound seed that pins the intent (e.g. "crown" →
  "dental crown"); keep the bare term too if it is clearly on-topic.
- **Funnel mismatch:** terms whose intent targets a funnel the client doesn't serve (e.g. jobs, DIY,
  insurance-reimbursement questions for a cash-only practice) are flagged at page selection / strategy,
  not counted as service demand.
- Language-specific patterns live in the active pack's `locale.md` → `keyword_patterns`.

## 7. PASSAGE STRUCTURE & CITATION (answer-first, focused, cite pattern)

For content meant to be quotable by search and AI engines. These do not relax §1 to §6.
- **Answer-first:** open a section or an FAQ answer with a direct, self-contained answer in the first
  sentence or two, before background. This works the same in right-to-left languages.
- **Focused passages:** each heading owns one idea, answered cleanly under it. Depth comes from covering
  more real questions well, not from padding one answer.
- **Cite pattern** (where it fits naturally): anchor a substantive passage with something concrete, such
  as a specific fact or a real number with its basis. Never invent a statistic or a source.

## 8. SELF-CHECK BEFORE RETURNING CLIENT-FACING TEXT

1. Any translation-ese, calque, or word-for-word rendering? → rewrite naturally.
2. Any clipped fragment or sentence starting mid-thought? → rewrite as a full sentence.
3. Any impressive-but-empty sentence? → cut or ground it.
4. If `dash_ban` = on: any em dash (—) or en dash (–)? → replace (§4). Phone in local format? Stray colons?
5. Gendered forms consistent with `{{client_gender}}` (where the language has grammatical gender)?
6. Does it read like a fluent native wrote it for a real reader? If not, rewrite.
7. Then run the active pack's own self-check, if it has one.

*writing-standards.md — language-packs/en — Ranktiva SEO Playbook — Base v1.0*

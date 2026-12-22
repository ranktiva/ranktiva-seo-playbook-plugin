# intel-sources.md
### Ranktiva SEO Playbook — Your intel sources (edit freely)
### Version: Base v1.0

> **What this is.** The sources the weekly intel scan (`weekly-intel-scan-task.md`) follows, the settings
> it runs with, and the topics you want it to focus on.
>
> **This is your file, not a playbook file: edit it freely.** Add, remove or pause sources, change
> weights, change your focus. You can also ask Claude: "add <name> to my intel sources", "pause <name>",
> "change my intel focus to …". Claude copies this file to `_backups/` before every edit.
>
> The scan only **reads** this file. When it finds a useful source you don't follow, it suggests it in
> `intel/scan-findings.md`, and you decide in `intel-review-task.md`. Nothing is added without you.
>
> **Starter list:** English sources, URLs checked October 2026. Sites move: if a source stops working,
> the scan reports it as unreachable and carries on. Fix or pause it here.

---

## SETTINGS

| Setting | Value | What it does |
|---|---|---|
| `scan_window_days` | 7 | Normal look-back for a weekly run. |
| `catch_up_max_weeks` | 5 | After missed runs, the next run looks back to the last completed run, but never further than this. A longer gap is noted in the run marker. |
| `max_findings_per_run` | 10 | The most new findings one run records, highest confidence first, then source weight. Anything over the cap is counted and listed as "below cap" at the end of the run, never silently dropped. |
| `watch_expiry_weeks` | 8 | A `watch` finding that nobody has reviewed and nothing has corroborated after this many weeks gets the status `expired` and leaves the review queue. |
| `defer_default_weeks` | 4 | How long **Defer** hides a finding in the review before it comes back. |
| `suggest_source_min_citations` | 2 | An unlisted source is suggested when findings cite it at least this many times, or when it is the origin of one high-confidence finding. |
| `new_source_default_weight` | 2 | The weight a new source gets if you don't choose one. |

**Weights (1–3):** `3` = official (the search engine or AI platform itself) · `2` = established expert or
trade reporter · `1` = interesting, not yet proven. Weight decides order and breaks ties. It never turns an
opinion into a fact: that is what the evidence grading in the scan is for.

**Types:** `official` (the platform's own blog, documentation or status page) · `expert` (a practitioner
publishing their own work) · `reporter` (news about what others said or did; the scan grades the
underlying statement, not the report).

---

## FOCUS

**Topics to prioritise** (one per line). The scan still records anything high-confidence outside them.
- AI search visibility: AI Overviews, AI Mode, ChatGPT, Perplexity and Copilot citations (AEO / GEO)
- Local SEO and Google Business Profile
- Technical SEO: crawling, indexing, rendering, structured data
- Content quality, helpful content and E-E-A-T
- Google and Bing algorithm updates and spam policies

**My sites and markets** (helps the scan point findings at the right overlay and language pack):
- Site types: local-service
- Language packs: en
- Markets: United States

**Ignore** (topics the scan skips):
- Paid ads, unless the change affects organic results or AI answers

---

## SOURCES

Columns: **Name** · **Type** · **URL** (where new posts appear) · **Also check** (optional extra pages) ·
**Weight** · **Active** (`yes` / `no`, pause without deleting) · **Covers** · **Notes**.
To add a source, add a row: Name and URL are required; the rest can be left for Claude to fill in.

| Name | Type | URL | Also check | Weight | Active | Covers | Notes |
|---|---|---|---|---|---|---|---|
| Google Search Central Blog | official | https://developers.google.com/search/blog | Google Search Status Dashboard: https://status.search.google.com | 3 | yes | Google Search announcements, documentation and policy changes, ranking updates | The status dashboard lists confirmed ranking updates and incidents with dates. |
| Bing Webmaster Blog | official | https://blogs.bing.com/webmaster | — | 3 | yes | Bing and Copilot search, Bing Webmaster Tools, AI search performance | Posts are infrequent; an empty week is normal. |
| Aleyda Solís | expert | https://www.aleydasolis.com/en/ | SEOFOMO newsletter archive: https://www.seofomo.co/profile | 2 | yes | International SEO, AI search frameworks, weekly news roundup | The newsletter is a roundup: grade each item by its original source. |
| Kevin Indig | expert | https://www.growth-memo.com | — | 2 | yes | Data studies on AI search and organic growth | Some posts are for paid subscribers; use only what is public. |
| Lily Ray | expert | https://lilyray.nyc/blog/ | — | 2 | yes | Algorithm updates, E-E-A-T, AI search | Blogs rarely; most commentary is on social media, which the scan may not be able to read. |
| Mike King (iPullRank) | expert | https://ipullrank.com/blog | — | 2 | yes | Technical SEO, how AI search retrieves and cites content | Posts by other iPullRank authors count as this source. |
| Marie Haynes | expert | https://www.mariehaynes.com/blog/ | — | 2 | yes | Google updates, helpful content, AI and search | |
| Barry Schwartz (Search Engine Roundtable) | reporter | https://www.seroundtable.com | — | 2 | yes | Daily news on Google and Bing changes, tests and statements | High volume: keep only items that match the focus. Grade the statement being reported. |
| Suganthan Mohanadasan | expert | https://suganthan.com | — | 2 | yes | AI search behaviour, Search Console analysis, experiments | |
| Mark Williams-Cook | expert | https://withcandour.co.uk/blog | Core Updates weekly newsletter (linked from the same site) | 2 | yes | Weekly SEO news, Google statements, technical SEO | |

---

*intel-sources.md — intel — Ranktiva SEO Playbook — Base v1.0 · URLs checked October 2026*

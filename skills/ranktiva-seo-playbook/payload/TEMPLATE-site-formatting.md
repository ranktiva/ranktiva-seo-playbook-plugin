# TEMPLATE-site-formatting.md
### Ranktiva SEO Playbook — Site Formatting Profile Template
### Copy to: `clients/{{domain}}/site-formatting-{{domain}}.md`
### Fill every field before setting `validated: true`. Delete these instructions when done.
### REQUIRED (sop6-task.md RULE 3.8): build this from at least 2 live pages the operator confirms look right, never from pages the playbook built. Section 14 must be complete and `operator_verified: true`, or SOP-6 page builds (E1/E3) wait.

---

## FRONTMATTER

```yaml
domain: {{domain}}
client: {{client_name}}
validated: false        # Set to true only after Section 10 environment values are confirmed (no staging values required)
                        # and the profile has been reviewed against a live rendered page.
                        # validated:false or operator_verified:false → SOP-6 page builds (E1/E3) wait (RULE 3.8).
operator_verified: false # true ONLY after the operator confirms this profile against the reference pages below
reference_pages:          # at least 2 live pages the operator confirmed look right (NOT pages the playbook built)
  - {{page_id}}: {{url}}
  - {{page_id}}: {{url}}
approved_template_page_id: {{page_id}}   # the page E1 clones sections from (see Section 14)
last_reviewed: YYYY-MM-DD
reviewed_by: {{operator_name}}
```

---

## SECTION 1 — THEME

```
active_theme: {{theme_name}}         # e.g. Hello Elementor, Astra, GeneratePress
theme_version: {{version}}
page_builder: {{Elementor / Classic Editor / None}}
elementor_version: {{version}}       # if applicable
theme_renders_featured_image_on_singles: true | false
theme_renders_related_posts_on_singles: true | false
body_line_height_source: kit | widget
new_page_settings:            # used by SOP-6 E1b when it creates a new page
  page_template: {{the page template the approved template page uses, or default}}
  theme_layout_keys:          # only if the theme needs extra layout settings: key: value pairs read from the approved template page
    - {{key}}: {{value}}
  theme_layout_status: proven <date> | read <date> from page <ID>, not yet proven | none needed
notes: |
  # Any theme-specific layout notes (full-width templates, canvas mode, etc.)
```

---

## SECTION 2 — ALIGNMENT

> Record alignment PER ELEMENT TYPE exactly as the reference pages do it (for example section titles centred, card body text left-aligned, banner H1 centred). Never write a blanket rule such as "every heading aligned the same way": applied site-wide it gives a flat, unstyled look. Elements do not reliably inherit the site's text direction, so state the value for each element type.

```
text_direction: RTL | LTR
default_text_align: right | left     # body text inside cards / text blocks only
alignment_by_element:                # from the reference pages
  banner_h1: center | left | right
  section_title_h2: center | left | right
  card_heading: center | left | right
  card_body: left | right | center
  buttons: center | left | right
alignment_notes: |
  # e.g. "site uses RTL globally; hero CTA button align=right; icon-list align=right"
```

---

## SECTION 3 — TYPOGRAPHY

```
body_font_family: {{font_name}}      # e.g. Inter, Open Sans, Rubik
body_font_size: {{size}}             # e.g. 16px
body_line_height: {{value}}          # e.g. 1.6
heading_font_family: {{font_name}}   # if different from body
heading_line_height: {{value}}
typography_notes: |
  # e.g. "Elementor global font 'Body' = Rubik 400; heading overrides per widget"
```

---

## SECTION 4 — FONT-WEIGHT

> Claude must match these weights exactly — do not use bold where the site uses regular, and vice versa.

```
body_font_weight: {{e.g. 400}}
h1_font_weight: {{e.g. 700}}
h2_font_weight: {{e.g. 700}}
h3_font_weight: {{e.g. 600}}
emphasis_inline: bold | italic | none    # how inline emphasis is styled site-wide
font_weight_notes: |
  # e.g. "lead-in labels in service cards use font-weight 700; body paragraphs 400"
```

---

## SECTION 5 — HERO / H1 PLACEMENT

> Every new service or local page must match the site's H1 convention exactly.

```
h1_widget_type: hero-banner | heading-widget | text-editor | other
h1_position: top-of-page | below-hero-image | other
hero_has_background_image: true | false
hero_background_source: {{describe — e.g. full-width image, color overlay, gradient}}
hero_cta_present: true | false
hero_cta_text_example: {{e.g. "Contact us", "Get a quote"}}
h1_notes: |
  # e.g. "H1 is always inside a Section with a dark overlay image; CTA button below H1"
```

---

## SECTION 6 — SEO PLUGIN

```
seo_plugin: RankMath | Yoast | SEOPress | Other
seo_plugin_slug: {{e.g. seo-by-rank-math}}
robots_meta_key: rank_math_robots | _yoast_wpseo_meta-robots-noindex | other
title_meta_key: rank_math_title | _yoast_wpseo_title | other
description_meta_key: rank_math_description | _yoast_wpseo_metadesc | other
focus_keyword_key: rank_math_focus_keyword | _yoast_wpseo_focuskw | other
indexability_default: index | noindex    # what newly-created pages default to
indexability_notes: |
  # e.g. "RankMath on all three client sites; noindex is an empty string or missing key"
```

---

## SECTION 7 — SCHEMA

```
schema_delivery: body-jsonld (default, via Respira) | rank_math_schema | none
schema_plugin_key: {{meta key if plugin-based}}
production_domain: https://{{domain}}    # ALWAYS the live domain — used in @id / url / sameAs
non_production_hosts: {{preview/legacy hosts, or none}}  # NEVER in published schema
schema_types_used:
  - LocalBusiness
  - Service
  - BlogPosting
  # add/remove as applicable
schema_notes: |
  # PRODUCTION DOMAIN GUARD: Claude must scan @id, url, sameAs for any non-production host before writing.
  # If found → HARD STOP.
```

---

## SECTION 8 — BLOG TAXONOMY

```
blog_post_type: post | cpt_slug       # WordPress post type for blog/articles
primary_category_taxonomy: category | custom_taxonomy_slug
categories_in_use:
  - {{slug}}: {{label}}               # list all current categories
  - {{slug}}: {{label}}
tags_in_use: true | false
tag_taxonomy: post_tag | custom_taxonomy_slug
taxonomy_model: category | cpt          # required; SOP-6 E0 Part C branches on it
topic_cpts:                              # cpt-model only
  - {{cpt_slug}}: {{label}} — taxonomies: {{slugs|none}}
populated_parent_category: {{slug}}      # category-model only
cluster_term_map:                        # written by SOP-6 E0 Part C
  - {{cluster}}: {{term_or_cpt_slug}}
blog_taxonomy_notes: |
  # e.g. "CPT-model: topic-named CPTs, no WordPress categories on content; CPT singles use theme-attached taxonomies"
```

---

## SECTION 9 — COMPONENT VOCABULARY

> New pages must use these structural components — not plain text. "Correctly aligned plain text is still off-brand if the rest of the site uses richer layouts."

```
styled_list_type: icon-list | bullet | none
styled_list_notes: |
  # e.g. "All service-page lists use Elementor Icon List widget with checkmark icons, font 400"

lead_in_labels: true | false
lead_in_notes: |
  # e.g. "Bold lead-in (font-weight 700) before each paragraph in 'About' and service sections"

image_blocks: inline-image | background-section | icon-box | none
image_block_notes: |
  # e.g. "Service pages have a 2-column layout: text left, image widget right (50/50)"

section_dividers: true | false
section_divider_notes: |
  # e.g. "Alternating white / light-grey section backgrounds; no horizontal rules"

card_layout: true | false
card_layout_notes: |
  # e.g. "3-column equal-height cards on homepage services section; no cards on inner pages"

additional_components: |
  # Any site-specific structural patterns not listed above
  # e.g. "FAQ accordion on every service page"; "Sticky CTA bar on mobile"
```

---

## SECTION 10 — ENVIRONMENT VALUES

> These values are required before `validated: true`. Confirm from the live site, not from memory.

```
production_domain: https://{{domain}}
respira_site: {{name as listed by respira_list_sites}}
cache_purge_method: {{every cache layer and how each is purged, e.g. cache plugin + server cache + CDN; or "none" (headers checked <date>)}}
cache_miss_header: {{how a fresh (uncached) response shows on the plain URL, e.g. x-cache-status: MISS; or "none"}}
homepage_post_id: {{integer}}                        # post ID of the site homepage
default_author_id: {{integer}}                       # wp_users.ID for content authorship
robots_txt_override: true | false
environment_notes: |
  # Any additional IDs or paths confirmed for this client
```

---

## SECTION 11 — INTERNAL LINKING

> Claude does not auto-invent internal links. All links must come from the SOP-5 content pack `link_map` field.

```
link_map_source: sop5-content-pack | manual | none
internal_link_style: anchor-text-only | contextual-sentence | other
links_open_new_tab: true | false
internal_linking_notes: |
  # e.g. "Link map delivered in approved-content.md under 'link_map:'; absent map → OPEN item"
  # e.g. "All internal links in body text; no sidebar or footer link clusters"
```

---

## SECTION 12 — ROLLBACK

```
rollback_method: Respira per-write snapshot → respira_restore_snapshot; verify with respira_diff_snapshots
rollback_notes: |
  # Any client-specific rollback notes
```

---

## SECTION 13 — INDEXABILITY DEFAULTS

```
new_page_default_robots: index | noindex
noindex_check_required: true      # Claude reads robots meta after every page creation; noindex → HARD STOP
h1_assertion_required: true       # Exactly one H1 per page; zero or 2+ → HARD STOP
indexability_notes: |
  # e.g. "RankMath default = index; but plugin settings page may override per post type"
  # Assert index on the PRODUCTION domain at E8.5; drafts/duplicates may carry noindex — never read that as the live signal.
```

---

## SECTION 14 — DESIGN SYSTEM (REQUIRED for SOP-6 page builds)

> Taken from the reference pages in the frontmatter, by reading their builder settings (reads only) and their rendered look. Record real values (sizes, colours, media IDs), not descriptions. This section is what the SOP-6 E7 DESIGN CHECK measures against.

```
banner:                          # the page-title banner on inner pages
  layout: {{e.g. full-width section, content at the bottom}}
  min_height_desktop: {{e.g. 45vh}}
  min_height_mobile: {{e.g. 20vh}}
  background: {{media ID / file, size, position}}
  margin_padding: {{values}}
  h1: {{font / size desktop → mobile / weight / alignment}}
  extras: {{e.g. breadcrumb under the H1; theme title hidden}}
section_patterns:                # one entry per pattern used on the reference pages
  - name: {{e.g. intro with image}}
    container: {{settings: direction, width, background, padding, gap}}
    content: {{elements + typography + alignment}}
card_patterns:
  - name: {{e.g. text card / step card}}
    settings: {{background colour, radius, padding, width, shadow}}
    text: {{heading size/weight/alignment; body size/weight/alignment}}
background_rhythm: |
  # Which background each band uses, in order (e.g. "white, light grey, white; banner uses the brand image")
typography:                      # observed on the elements, not only the site-wide defaults
  h1: {{…}}
  h2_section_title: {{…}}
  h2_in_card: {{…}}
  h3: {{…}}
  body: {{size desktop → mobile / weight}}
  buttons: {{…}}
image_usage: |
  # Section backgrounds vs image elements, sizes, effects; brand asset media IDs; photos available, with alt text
contact_block:                   # the standard contact block every page ends with
  container: {{settings}}
  heading_text: {{exact words}}
  form: {{form element + button label/colours}}
  image: {{media ID, size, or none}}
  source_element: {{page ID + element ID to clone it from}}
approved_template_page_id: {{page_id}}   # same as frontmatter; E1 clones sections from here
page_skeleton:                   # section order per page type
  service_page: {{e.g. banner → intro → what's included → process → FAQ → contact}}
  other_types: {{…}}
design_notes: |
  # Anything a builder needs to reproduce the look; known exceptions
```

---

*Copy to `clients/{{domain}}/site-formatting-{{domain}}.md` and fill all fields before setting validated:true.*
*TEMPLATE-site-formatting.md — Ranktiva SEO Playbook — Base v1.0*

# Track A Clanker & Canonical Cleanup Packet (2026-11-28)

**Status:** PARTLY APPLIED. The page meta rows in `seo-meta-updates.json` (pages 2808, 2672 and 2666) went live on 2026-12-04 with Kris's approval; see the [December 5 receipt](../../../docs/current-state/reports/site-audit-aurora-176-2026-12-05.md). Still prep only: the page body fixes and the homepage description option (`advanced_seo_front_page_description`), which needs wp-admin. Any further live write requires separate explicit approval from Kris Krüg and pre-write snapshots.

## Scope

### 1. Tracked page body fixes for review

| Page | ID | Slug | Change |
|---|---:|---|---|
| Work | `2672` | `work` | Render `Ethọ́s Lab Block Party` with numeric character references in the HTML payload so the writer can store it. |
| About | `1208` | `about` | Add a space before `<br />` in `I make things. <br />I bring people together.` in `content/source-packs/content-architecture-2026/wp-payloads/about.html` so screen readers and crawlers do not mash the sentences together. |
| Photography | `12013` | `photography` | Add a space before `<br />` in `In the room. <br />Behind the lens.` in `content/source-packs/content-architecture-2026/wp-payloads/photography.html`. |
| Data Centres Reading Guide | `13069` | `data-centres-public-compute-and-the-public-interest` | Remove the duplicate `<h1>` in `content/drafts/2026-11-24-data-centres-guide-redesign/build.py`, `guide.css`, and `content.new.html` by matching the repo's visually hidden `.aurora-page-header` `<h1>` + `<h2 class="dc-hero__title">` pattern. |

The regenerated guide preserves the two introduction paragraphs from the
[public compute citation changes](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1377).
Both paragraphs were visible on the published guide in the December 1 readback.

### 2. Live SEO title & meta description cleanup (`seo-meta-updates.json`)

Live public HTML readback on 2026-11-28 found stale Jetpack SEO metadata stored in `wp_postmeta` / `wp_options`:

- `/subscribe/` (page `2808`): live `<meta name="description">` still reads *"Subscribe to my newsletter, and let's explore this thrilling landscape together. Learn, grow, and be inspired as we navigate the ever-evolving..."* and `<title>` reads *"Stay Connected With Kris Krüg Email Newsletter"*.
- `/work/` (page `2672`): live meta uses `Ethos Lab` and `BC+AI`.
- `/generative-ai-services/` (page `2666`) and `/` (homepage): live meta uses `BC+AI` instead of `BC + AI`.

For the Work description, use `Ethos Lab` in plain text. The database cannot
store the accented spelling exactly, and numeric references in this metadata
field would be stored as literal text.

**Dependency note:** `theme/kk-aurora/inc/seo-meta-rest.php` previously registered `jetpack_seo_html_title` and `advanced_seo_description` for `post` only, not `page`. Once Aurora `1.7.5` deploys (registering both keys for `page`), the page meta rows in `seo-meta-updates.json` can be applied cleanly through the REST API with readback. The homepage option `advanced_seo_front_page_description` updates in wp-admin (or WP-CLI).

## Verification & Rollback Plan (for future live apply)

1. Capture live `context=edit` snapshots for pages `2672`, `1208`, `12013`, `13069`, `2808`, `2666` into `backup/YYYYMMDD-HHMMSS/`.
   In the same private directory, record whether
   `advanced_seo_front_page_description` exists and save its exact value if
   present, including an empty string. Use an authorized admin interface that
   reads the stored option and distinguishes an empty value from a missing
   option. Stop if the lookup fails or the interface cannot distinguish
   those states. Capture the logged-out homepage description for comparison.
2. Dry-run each payload diff against fresh live `content.raw` with slug/ID/status
   checks before any write. Build the apply delta against that snapshot using
   only the changes in the table. Stop if the candidate would overwrite
   unrelated live content, including the guide's citation changes.
3. Apply only after explicit KK live-write approval. Verify the page changes
   through authenticated `context=edit` readback and logged-out public HTML.
   Verify the homepage option through the authorized admin interface and
   confirm the logged-out homepage renders the intended description.
4. Restore the saved page `content.raw` and `meta` values if rollback is needed.
   Restore the exact previous homepage option value if it existed, including
   an empty string. If the snapshot shows it was absent, delete the option
   created during apply. Use the same admin interface to confirm the option
   matches the snapshot, then check the logged-out homepage description
   against the pre-write readback.

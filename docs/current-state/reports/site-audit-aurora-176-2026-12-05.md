# Site audit, live repairs and Aurora 1.7.6: December 4 to 6, 2026

Kris asked for an audit of kriskrug.co on December 4. He approved each live
step below in the project thread. This receipt records what changed on the
live site, what shipped in the repo, and what still waits on him.

## Audit findings (December 4, logged out)

The findings are listed most important first.

1. The homepage hero button read `CURRENT WORK ?`, and 12 more homepage arrows
   showed `?`. The labels had been broken since at least August 1. The cause
   is the latin1 (cp1252) posts table: any character outside that set that was
   stored raw became `?`.
2. The same bug garbled the Musqueam, Squamish and Tsleil-Waututh names on the
   Reconciliation page (3899) and on two posts, and printed `M?ori` on a third.
   Arrows and hyphens were lost in three more posts.
3. Titles and descriptions:
   - The #1368 packet (including the 2023 `/subscribe/` blurb) was waiting on
     Aurora 1.7.5, which went live on December 3 (#1400).
   - Seven more pages needed fixes, including Contact, whose title repeated
     the name.
4. The privacy page is a 2023 manifesto that never mentions the Google
   Analytics tag the site runs.
5. 105 posts from 2004 to 2013 carry double-encoding mojibake such as `â€™`.
6. `/events/` has 44 images without width and height, and its hero image loads
   late.
7. The certificate check planned for November 27 left no record, and the
   certificate was reported to expire on December 26. This was not verified
   from the audit environment.

These checked healthy: Speaking and the booking emails, no layout shift on the
homepage, and a proper 404 for missing pages.

The two repair packets were merged in #1403:
[`2026-12-04-character-loss-repair`](../../../content/drafts/2026-12-04-character-loss-repair/README.md)
and [`2026-12-04-seo-meta-followup`](../../../content/drafts/2026-12-04-seo-meta-followup/README.md).

## Live repairs (December 4, 4:50 PM Pacific, Kris approved)

The repairs were applied with the repo's writers. Before any write, a
`context=edit` snapshot of all 24 objects went to the ignored
`.generated/current-state/live-apply-2026-12-04/`. Each item's `find` count
matched the packet before it was written.

| Object | Change |
|---|---|
| Saved template `kk-aurora//front-page` (12661) | 13 `?` labels stored as `&#8594;`; editor readback byte-exact |
| Posts 4495 and 7781 | `Sḵwx̱wú7mesh` and `Māori` restored as numeric references |
| Posts 11171, 11700 and 11358 | Arrows and hyphens restored |
| Pages 2808, 2672, 2666 (#1368) and 2418, 2316, 2672, 12013, 2250, 2409, 3948 | Listed `jetpack_seo_html_title` and `advanced_seo_description` values only |

Not applied:

- **Page 3899 and post 3084 (Nation names).** WordPress keeps no revisions on
  this site, so the original spelling could not be recovered. These wait on
  Kris to confirm a spelling.
- **The seven `needs_revision_lookup` posts.** They have no revisions to
  recover from.
- **`advanced_seo_front_page_description`.** The Jetpack settings endpoint
  returned 404, and no WP-CLI was available. This needs wp-admin.
- **The `/blog/` title.** Page 2316 is the posts page, and the theme title
  filter only handled singular views. Aurora 1.7.6 fixed this (below).

Rollback is to restore the saved snapshots.

## Aurora 1.7.6 (December 5, Kris approved)

The repo work:

- #1404 applies the approved title on the first posts page. It also stores
  the 14 arrows in `templates/front-page.html` as `&#8594;`.
- #1405 bumps the version to 1.7.6.
- #1406 records the release in the
  [deploy ledger](../../../theme/kk-aurora/CHANGELOG.md).
- The ledger now also marks 1.7.5 as live since December 3, and records that
  1.7.4 first reached production inside that release.

The release:

- Deployed over Pagely SFTP with `scripts/deploy_theme_sftp.py`, from a clean
  worktree at `origin/main` 8c3570c.
- Ran from 16:18:49 to 16:19:24 America/Vancouver (23:18 to 23:19 UTC).
- 67 files were staged, checked, then atomically swapped.
- The 1.7.5 rollback seat is `kk-aurora.bak-1796512733`. To roll back, swap
  the two directory names back.

Readback right after the swap:

- Public `style.css` reads 1.7.6, and `make check-live-parity` passes.
- The cache-busted `/blog/` title reads
  `Writing on AI, Creativity and Community | Kris Krüg`.
- The canonical `/blog/` served the cached 1.7.5 page until the cache cleared,
  because no purge was run. The edge reported a MISS, so the stale copy was
  most likely the Jetpack Boost page cache.
- The homepage shows 14 `→` labels and no `?` labels.
- `/blog/page/2/` keeps its fallback title, and the latest post returns 200.
- The pixel gate did not run.

## Readback (December 6, logged out)

| Check | Result |
|---|---|
| `<title>` and meta description on all nine changed pages, canonical and cache-busted | All match the packet values, including the canonical `/blog/` |
| Homepage | 14 arrows, no `?` labels |
| Posts 4495, 7781, 11171, 11700, 11358 | Restored text present. There are no `M?ori`, `S?wx` or ` ? ` chains. The one in-word `?` left in 11358 is a real question mark (`mind?Because`). |

## Still open

These need Kris:

- the spelling for the Nation names on page 3899 and post 3084
- the homepage description, which must be set in wp-admin
- the privacy page rewrite
- confirming the certificate expiry and renewal with Pagely

These are recommended, each as its own pass:

- the 105 legacy mojibake posts
- `/events/` image dimensions and the hero lazy-load
- the raw `→` still in `parts/marquee-current.html` and
  `patterns/marquee-hero.php` (Track B)

## Lessons for the next agent

- Encode any non-cp1252 character as a numeric reference before writing to
  WordPress. The posts table is latin1, and no revision history exists to
  recover from a bad write.
- A saved database template beats the theme file. Check `wp_template` 12661
  (Home) and 12415 (Single) before assuming a theme change is visible.
- After a theme swap, prove the result with cache-busted URLs. Purging the
  page cache needs a signed-in wp-admin session.

# Canonical sitemap handoff for #1371

Draft only. Keep the PR in draft and unmerged. Production apply requires Kris's explicit
approval through [#1114](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1114)
and the rollback steps below.

## December 1 readback

- The [page sitemap](https://kriskrug.co/wp-sitemap-posts-page-1.xml) included
  both `/` and `/home/` among 48 entries. The authenticated settings readback
  found page 3930 selected as the static front page. Page 2315 (`home`) is
  published and redirects to `/` through the active Redirection rule.
  A read-only HEAD pass without following redirects returned 47 HTTP 200
  responses and the single `/home/` 301. This covered the page child only.
- The [live robots file](https://kriskrug.co/robots.txt) declared
  `https://kriskrug.co/sitemap.xml`, the redirect alias. The
  [provider inventory](README.md#table-b-served-root-files) identifies the
  physical file as the source. The WordPress filter cannot change that file.
- [#1131](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1131) closed
  with a [prepared sitemap filter](issue-1131-apply.md). The snippet inventory
  records it as prep only. A read-only inventory of live Code Snippets found
  neither the #1131 filter nor a matching #1025 home exclusion. This draft
  skips the exclusion if a future configuration chooses page 2315 as the
  actual static front page.

## December 2 public baseline

The draft's default public verifier found 1,001 posts and 48 pages across
the two sitemap children. It reported two failures. The robots declaration
still pointed to the redirect alias, and the page child still listed
`/home/`. The default run checks the sitemap index, children and representative
routes. The full retained-URL crawl remains a post-apply check. Capture
fresh before-and-after child inventories because publishing can change the
counts. Given stable content, only `/home/` should leave the inventory.

## Disposable WordPress verification

WordPress 7.0.9 in Playground with PHP 8.2 served `/home/` in its core page
sitemap before the exact candidate PHP was loaded. Afterwards it removed
only that alias, kept `/` in the page sitemap and left the test redirect and
published page in place. A walk of all four fixture sitemap children found
six retained URLs, each returning HTTP 200 without a redirect.

When the fixture selected `home` as its actual static front page, the same
filter kept its canonical `/` URL exactly once. Serving the draft robots file
from the fixture document root with a loopback sitemap URL confirmed that the
declaration leads straight to HTTP 200. The fixture used synthetic versions of
the existing `/home/` and `/sitemap.xml` redirects. The approved release still
requires the live route, cache and full-crawl checks below.

## Prepare and verify

1. Confirm page 2315, its redirect and the WordPress front-page setting with
   read-only access. Take private snapshots of the existing snippets and the
   freshly read physical `robots.txt` from the Pagely document root. Confirm
   the authorized operator and file path before starting.
2. For the approved snippet apply, use the [#1131 snippet mechanics](issue-1131-apply.md#sitemap-apply-human-gated-do-not-run-from-this-pr)
   to stage, diff, lint and activate the narrow filter. Follow this handoff
   for the robots edit and cache decisions. Keep the archived rules and current
   redirects in place.
3. Have the authorized operator patch the fresh physical file in place. Use
   `fixes/robots.txt` as a reference for the Sitemap line. Require exactly one
   existing `Sitemap: https://kriskrug.co/sitemap.xml` line and change it to
   `Sitemap: https://kriskrug.co/wp-sitemap.xml`. Compare the edited file against
   the fresh snapshot before applying it. Require a diff of exactly that line,
   preserving all other bytes, including comments and the original review date.
   Stop if the live file changed after capture or the exact diff check fails.
4. Read back the physical file and recheck the exact diff. Verify the logged-out
   normal and cache-busted robots, sitemap index and children. The page child
   must retain `/` and omit `/home/`. Confirm the 301 from `/home/` still works and
   the single robots declaration reaches the sitemap index directly. If the
   normal public URL still serves stale content, record the affected cache layer
   and obtain separate approval before purging it.
5. Run `python3 scripts/sitemap_followthrough.py --full-crawl` from this branch
   after the approved apply to verify every retained URL. Record any remaining
   redirect, non-200 or canonical mismatch separately.

## Rollback

Deactivate the added snippet and restore the exact prior physical robots file
under the approved rollback plan. Check for intervening changes before
restoring the file. Read back the snippet state, the robots file and the
`/home/` redirect. Obtain separate cache approval if needed.

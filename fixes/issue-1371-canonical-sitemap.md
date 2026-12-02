# Canonical sitemap handoff for #1371

Draft only. Keep the PR in draft. Production apply requires Kris's explicit
approval through [#1114](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1114)
and the rollback steps below.

## December 1 readback

- The [page sitemap](https://kriskrug.co/wp-sitemap-posts-page-1.xml) included
  both `/` and `/home/`. The public REST lookup identified the latter as
  published page 2315 with slug `home`. `/home/` returned a 301 to `/`.
- The [live robots file](https://kriskrug.co/robots.txt) declared
  `https://kriskrug.co/sitemap.xml`, the redirect alias. The
  [provider inventory](README.md#table-b-served-root-files) identifies the
  physical file as the source. The WordPress filter cannot change that file.
- [#1131](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1131) closed
  with a [prepared sitemap filter](issue-1131-apply.md). The snippet inventory
  records it as prep only and the live sitemap still shows the alias. This draft
  reuses that filter and skips the exclusion if a future site configuration
  uses the same page as the actual static front page.

## Prepare and verify

Confirm page 2315, its redirect, and the WordPress front-page setting with
read-only access. Take private snapshots of the existing snippets and physical
robots file. Review the narrow sitemap filter and the change to the robots
declaration against those snapshots. Keep the archived rules and current
redirects in place.

For an approved apply, use the existing [#1131 snippet steps](issue-1131-apply.md#sitemap-apply-human-gated-do-not-run-from-this-pr)
and have the authorized operator patch the physical robots file. Verify the
logged-out normal and cache-busted sitemap children. The page child must retain
`/` and omit `/home/`. Confirm the 301 from `/home/` still works and the
single robots declaration reaches the sitemap index directly.

Run `python3 scripts/sitemap_followthrough.py --full-crawl` from this branch
after the approved apply to verify every retained URL. Record any remaining
redirect or non-200 separately.

## Rollback

Deactivate the added snippet and restore the exact prior physical robots file.
Use the approved cache procedure, then read back both files and the unchanged
`/home/` redirect.

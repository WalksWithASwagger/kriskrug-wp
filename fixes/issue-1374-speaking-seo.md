# Speaking search and booking draft

Draft for [#1374](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1374).
The target is page `1887`, slug `speaking`. The [page body](../content/source-packs/content-architecture-2026/wp-payloads/speaking.html)
and [search metadata](issue-1374-speaking-seo.json) are reviewed together.
The SEO title and description are separate from the WordPress page title.

## Editorial handoff

- Content Desk reviews the Vancouver and worldwide positioning, the six
  organizer answers and the metadata. Keep the visible H1 unless Content Desk
  approves a change. Keep any approved FAQ edits in sync with `FAQPage`.
- The issue names `content/people/kris-krug/bio-master.md` as the source for
  two separate stage and press lists. It is outside this repository. Add
  the lists after checking each credit and its exact role in that source.
  The checked-in [PopTech ledger](../content/drafts/2026-07-26-futureproof-festival-announcement/network-receipts.md)
  and [COP15 proof inventory](../content/drafts/2026-07-26-about-bio-payload/modules.md)
  document photography roles. The draft links to existing recordings and
  adds no new credits. Coordinate stage additions with [#1379](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1379).
- The [homepage](https://kriskrug.co/) and [About](https://kriskrug.co/about/)
  already link to Speaking in their body copy. Review booking wording in
  those placements and any contextual blog links with Content Desk. Start
  with the linked companion essay, [Your Taste Is Your Moat](https://kriskrug.co/2026/05/15/your-taste-is-your-moat/).

## Preview and release checks

1. Use WordPress staging once the copy is approved. Re-read page `1887`,
   verify its slug and compare the current raw body with the base revision.
   Capture the current body and both metadata values for a scoped rollback.
2. Apply the metadata through the approved page SEO editor or a confirmed
   page meta route. Verify both fields in rendered `<title>` and meta
   description. Check the H1, organizer headings, and `/contact/#inquiries`
   booking link at mobile and desktop widths.
3. Check rendered source and [Schema Markup Validator](https://validator.schema.org/).
   Expect one existing Person with its current `sameAs`, one existing
   breadcrumb, the two existing videos, one Service referencing the Person,
   and one FAQPage whose answers match the visible copy. Check the videos
   separately in Google's Rich Results Test for parse errors. Google
   [retired the FAQ rich result](https://developers.google.com/search/updates#june-2026).
   Video date changes belong to [#1370](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1370).
4. Get separate approval before any production write. After an approved
   write, repeat the source and booking checks against the public page. If a
   check fails, use the captured body and metadata for an approved rollback.

# Speaking search and booking draft

Draft for [#1374](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1374).
The target is page `1887`, slug `speaking`. The [page body](../content/source-packs/content-architecture-2026/wp-payloads/speaking.html)
and [search metadata](issue-1374-speaking-seo.json) are reviewed together.
The SEO title and description are separate from the WordPress page title.

## Editorial handoff

- The positioning, organizer answers and metadata have had an editorial
  pass against `VOICE-CANON.md`, the writing style guide and the anti-glossary.
  Content Desk still needs to review the candidate. Keep the visible H1 and
  keep approved FAQ edits in sync with `FAQPage`.
- The stage and press lists use the canonical “Press list and stages” section
  of the bio master at `content/people/kris-krug/bio-master.md`. The stage list
  describes rooms and acknowledges photography roles. The [PopTech ledger](../content/drafts/2026-07-26-futureproof-festival-announcement/network-receipts.md)
  and [COP15 proof inventory](../content/drafts/archive/2026-07-26-about-bio-payload/modules.md)
  document two of those roles. The FAQ points to the CreativeMornings and
  LaSalle talks already on the page. Recent appearance evidence stays with
  [#1379](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1379).
- The [homepage](https://kriskrug.co/) and [About](https://kriskrug.co/about/)
  already link to Speaking in their body copy. Review booking wording in
  those placements with Content Desk. For a contextual link in
  [Your Taste Is Your Moat](https://kriskrug.co/2026/05/15/your-taste-is-your-moat/),
  propose “See my AI keynotes and workshops.” after the LaSalle recording
  caption, linking to `/speaking/` and keeping the existing YouTube link.
  Include that one-sentence change in editorial review before any live edit.

## Preview and release checks

The December 1 disposable WordPress 7.0.9 preview used Aurora 1.7.4 and the
tracked schema snippet. After administrator REST save, the raw body matched
the candidate exactly. The fixture wrote the SEO fields through WordPress
post meta and rendered one exact search title and description. The existing
Person, breadcrumb and two video records matched the fixture baseline. The
Person profile links and both video records also matched public page source.
At 375 and 1440 px, Brave showed the separate credits, six matching FAQ
answers, the booking link, both recordings and six talk cards without
horizontal overflow.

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

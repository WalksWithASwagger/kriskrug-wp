# The Cotton Underwear Problem

The December 2 review packet for #1378 proposes **Thursday, December 3, 2026,
at 9:00 a.m. Vancouver time** (17:00 UTC), subject to Kris’s approval.

The December 2 read-only queue check returned 0 scheduled posts, 75 draft
posts and 5 draft pages. The BC + AI year-one article still has the fact
and editorial decisions recorded in its [publish gate](../2026-11-12-bc-ai-year-one/publish-gate.md)
and [#967 closeout](https://github.com/WalksWithASwagger/kriskrug-wp/issues/967).
The [draft triage](../../../docs/current-state/reports/draft-triage-2026-05-24-batch-20260815.md)
identified this essay as the fourth piece in the protest series.

## Review evidence

- The signed-in WordPress editor confirmed post `12081`, slug
  `cotton-underwear-paradox`, status Draft, byline Kris Krüg and the existing
  featured image. Public post and page slug searches both returned zero matches.
- The candidate dates the protest reference to May 2026 and refreshes the
  paragraph on BC Hydro’s closed intake and the proposed TELUS project.
  [Kris’s May 23 protest account](https://kriskrug.co/2026/05/23/you-cant-drink-data/) ·
  [BC Hydro intake](https://app.bchydro.com/accounts-billing/electrical-connections/large-load/emerging-industries-connections.html) ·
  [B.C. allocation framework](https://www2.gov.bc.ca/gov/content/industry/electricity-alternative-energy/electricity/industrial-electricity-allocation-framework) ·
  [May 11 federal announcement](https://www.canada.ca/en/innovation-science-economic-development/news/2026/05/government-of-canada-and-telus-advance-work-to-build-sovereign-ai-infrastructure.html)
- All twelve article links and all four JPEGs returned HTTP 200 after
  redirects. Both BC + AI links resolve to their equivalent canonical paths.
- The package dry-run passed offline. The bulk REST queue audit returned
  HTTP 400 and the scoped edit-context GET returned HTTP 401. The queue count
  came from `make status-readonly`. The signed-in editor supplied the saved
  body for a local dry-run of the two replacements. The diff retains all six
  page breaks and four image tags, including alt text. It changes only the
  two paragraphs and switches the BC Hydro link to the current intake page.
- The local HTML preview showed all seven sections, twelve links and four
  loaded images at 390 px and 1440 px without overflow. The private
  receipt contains the saved body, candidate body, exact diff and link results.
  Saved body SHA-256
  `856fb89a4490783f6a0c7b08f06421ded0bcfc0b42db44446ec681c76ee6325f`.
  Candidate SHA-256
  `8adea9cfcc009784873678b7e26d403c5f6bfd8c7385f7bc2fe76b3a94aa0def`.

## Photo review

The package identifies the four files as editorial crops of protest photographs
already in WordPress. Their media records and URLs establish identity and
availability. Reuse permission and final credit need Kris’s confirmation.

| Media ID | Image and existing alt-text subject |
| --- | --- |
| `12098` | Featured and first body image. Kris and the crowd with Water Not Slop and UBI Before AI signs. |
| `12099` | Clean Water Matters More Than Data Centres sign with city towers. |
| `12100` | Software Engineers and SREs Against AI Data Centres in the City sign. |
| `12101` | Stop Giving Billionaires More Money and Say No to AI Data Centres signs. |

## Before scheduling

- Kris confirms reuse and credit for the selected crops, reviews their full
  alt text in the preview, and approves the exact edits and the proposed slot.
- For a separately approved WordPress update, recheck the queue, post ID,
  slug, status and source hash. Save the then-current body and scheduling
  state privately. Apply the two verified replacements. If the slot has
  passed, agree a new time and refresh the source checks.
- After an approved apply, read back the saved body, featured image and UTC
  schedule. Restore the private snapshot if a write misapplies.

## Pinned repo copy

| File | SHA-256 |
| --- | --- |
| `post.md` | `6a5c942012909dd1ac53a851c9910540f7e1181829d1e8dab59148a32d694624` |
| `post.html` | `fcdb28e04e091f95992ffe9d7791f90c0469584ff0cb52656270fe5539c3e7ac` |

# The Cotton Underwear Problem

Kris approved the reviewed edits and directed that photo credits were unnecessary.
WordPress post `12081` is scheduled for **Thursday, December 3, 2026, at
9:00 a.m. Vancouver time** (16:00 UTC). Authenticated readback confirmed the
exact body, status Scheduled, and featured media `12098`. WordPress displays
8:00 a.m. using its UTC−8 site offset. Vancouver uses UTC−7.
[B.C. time change](https://news.gov.bc.ca/releases/2026AG0013-000209)

The initial December 2 read-only queue check returned 0 scheduled posts, 75 draft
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
availability. Kris approved retaining these crops and directed that credit lines were unnecessary.

| Media ID | Image and existing alt-text subject |
| --- | --- |
| `12098` | Featured and first body image. Kris and the crowd with Water Not Slop and UBI Before AI signs. |
| `12099` | Clean Water Matters More Than Data Centres sign with city towers. |
| `12100` | Software Engineers and SREs Against AI Data Centres in the City sign. |
| `12101` | Stop Giving Billionaires More Money and Say No to AI Data Centres signs. |

## Scheduling and recovery

- The authenticated preflight confirmed the empty queue, exact draft ID,
  slug and body. The private rollback contains the previous body, status
  and date. The approved update changed the two paragraphs and scheduling
  fields. The attachment IDs and alt text were preserved.
- A separate authenticated GET confirmed the new body, status and UTC slot.
  A public slug lookup returned zero posts before the scheduled time.
- If an authorized rollback is needed, use the private pre-write snapshot
  after verifying current post 12081 and its schedule.

## Pinned repo copy

| File | SHA-256 |
| --- | --- |
| `post.md` | `6a5c942012909dd1ac53a851c9910540f7e1181829d1e8dab59148a32d694624` |
| `post.html` | `fcdb28e04e091f95992ffe9d7791f90c0469584ff0cb52656270fe5539c3e7ac` |

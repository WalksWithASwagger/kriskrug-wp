# The Cotton Underwear Problem

## December 2026 rewrite

KK called the published post weak on December 7, 2026. The review found it
repeated [You Can't Drink Data](https://kriskrug.co/2026/05/23/you-cant-drink-data/)
without new evidence, set an underwear joke a few paragraphs after slavery,
named none of B.C.'s actual power-allocation facts, and was split into seven
pages by six `<!--nextpage-->` breaks. Page 1 ended before the protest began.

The rewrite keeps the title, slug, date, terms and featured image `12098`.
It changes the body, excerpt and SEO description only.

- One page, about 1,200 words, five sections, no page breaks.
- Photos: the four editorial crops (`12098` to `12101`) plus two images reused
  from the May 23 post: `11918` (an AI-made sign, captioned as AI-made) and
  `11964` (documentary photo of KK on the Granville Bridge).
- Video: DeSmog's *Cry Wolf: An Unethical Oil Story* (2012), which KK made
  with the DeSmog crew.
- Facts link to their sources: the B.C. call for AI and data-centre power
  (January 30, 2026, up to 400 MW), BC Hydro's intake page (15 applications,
  close to 800 MW, no outcome announced as of December 7), the May 13, 2026
  wind awards (each project 51 per cent First Nations owned), and the
  free-produce history (Holcomb, *Moral Commerce*; Fox's 1791 pamphlet).
- The "AI guy" question appears only in the December 3 version. KK's May 23
  dispatch, reconstructed from his audio, records no heckle, and KK doesn't
  recall one. The rewrite frames it as the question his sign invites.
- KK isn't sure who first gave him "the cotton underwear paradox" (around
  COP15), so the rewrite credits it loosely.

**Approval.** On December 8, 2026, KK wrote that the post can be updated "as
long as it's better and has links and videos and photos." The full diagnosis,
fact sheet and review copy are in the thread's Claude Doc.

**Apply.** From a worktree of the reviewed branch, with WordPress credentials:

```
python3 scripts/notion-to-wp/apply_cotton_underwear_rewrite.py --check
python3 scripts/notion-to-wp/apply_cotton_underwear_rewrite.py --apply
```

`--check` is read-only. `--apply` checks the post's id, slug, status and
title and all six media ids. It writes a 0600 `context=edit` snapshot under
`backup/cotton-underwear-rewrite/` (this site keeps no revisions), updates
through the slug-verified client and verifies the result with a fresh read.

**Applied.** The rewrite went live on December 8, 2026, at 11:42 a.m.
Vancouver time (WordPress `modified_gmt` 2026-12-08T18:42:56). The preflight
found the live body still matched the December 2 baseline hash. The
pre-write snapshot is
[`backup/cotton-underwear-rewrite/rest-post-12081-before-20261208T184253Z.json`](../../../backup/cotton-underwear-rewrite/rest-post-12081-before-20261208T184253Z.json).
The excerpt, SEO description, slug, status, date and featured image read back
as expected. The body read back 9 characters shorter: WordPress saved the
YouTube embed's block attributes without spaces. The script now renders them
the same way, so `post.html` equals the live body and `--restore` accepts it.

**Rollback.** `--restore backup/cotton-underwear-rewrite/<snapshot>.json --apply`
restores the snapshot's body, excerpt and SEO description. It refuses to run
unless the live body is still the rewrite.

## December 3 publication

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
| `post.md` | `ae766bce1de171205764b4ab66891bf77cef9e2a4ef508a9b1dd699d047a3525` |
| `post.html` | `f886745e73e16b59bc1ca2a36fa7d4196f7d8820b3c060af708ab9a5893057bc` |

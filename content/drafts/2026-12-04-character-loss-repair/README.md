# Character-loss repair packet (2026-12-04)

**Status:** APPLIED on 2026-12-04 with Kris's approval for template 12661 and
posts 4495, 7781, 11171, 11700 and 11358. A logged-out re-read on 2026-12-06
still matched. Still prep only: page 3899 and post 3084 wait on Kris to confirm
a spelling, and the seven `needs_revision_lookup` posts cannot be recovered
because the site keeps no revisions. See the
[December 5 receipt](../../../docs/current-state/reports/site-audit-aurora-176-2026-12-05.md).

Any further live write needs Kris's explicit approval, fresh `context=edit`
snapshots and a dry run against current `content.raw`.

## What is wrong

The WordPress posts table stores text as `latin1` (really cp1252). Any character
outside that set that reached the database raw was saved as a literal `?`
(see `scripts/notion-to-wp/cp1252_text.py`, #606, #1225). The writers have
encoded those characters as numeric references since November, so new writes are
safe. The damage from earlier writes is still live.

A logged-out read of the homepage and a public REST scan of all 1,002 posts and
48 pages on 2026-12-04 found:

| Where | What a visitor sees | Should read |
|---|---|---|
| Homepage, saved template `kk-aurora//front-page` (12661) | `CURRENT WORK ?` on the hero button, plus `All speaking ?`, `Photography ?`, `Join ?`, `Enter ?`, `Watch ?`, `Visit ?`, `Work with me ?` (twice), `Full index ?`, `Full work index ?`, `Full quote archive ?`, `See past stages ?` (13 in all) | the same labels with `→` |
| Reconciliation page (3899) | `x?m??kw?y??m (Musqueam), Skwxwú7mesh (Squamish), and S?l?ílw?ta? (Tsleil-Waututh)` | the three Nations' own names |
| Post 3084 (2023 ESG panel) | `x?m??k??y??m`, `S?wx?wú7mesh`, `s?lilw?ta?` | as above |
| Post 4495 (first Vancouver AI meetup) | `S?wx?wú7mesh Nation` | `Sḵwx̱wú7mesh` |
| Post 7781 (December 2024 meetups) | `M?ori` three times | `Māori` |
| Post 11171 (Both Hands Full) | `Research ? Synthesis ? Briefing` and one more chain | arrows |
| Post 11700 (Punk Rock AI) | `Dada ? Punks ? DJs ? Hip Hop ? AI` | arrows |
| Post 11358 (Spa at the End of Time) | `multi?year`, `late?19th?century`, `non?human` and six more | hyphens |
| Seven more posts (2023 to 2025) | a `?` where an emoji or `≠` used to be | recover from revisions |

The homepage `?` has been live since at least August 1: the August 1 snapshots
in `backup/20260801-portrait-hero-redo/page-snapshots/`, including
`front-page-after-utf8-fix.html`, already contain it. The
December 3 release (#1400) built its candidate from the live saved template, so
it kept the 13 broken labels. Its new `Book a keynote` link was written as
`&#8594;` and renders correctly, which confirms the cause.

The Reconciliation page and the two meetup posts misspell the host Nations'
names on the page meant to honour them. Fix those first, together with the
homepage.

## The packet

`repairs.json` lists every item with its object type, ID, exact `find` string
as stored, the `replace` value, the expected match count and a confidence level.
Every replacement is either a numeric character reference or plain cp1252 text
and passes `cp1252_text.is_storable`.

- **Certain:** homepage template, post 4495, post 7781.
- **High:** posts 11171, 11700 and 11358, where the context makes the original
  character obvious.
- **Kris confirms the spelling:** page 3899 and post 3084. The original spelling
  cannot be read from the public page. Recover it from the revision history
  first. If no clean revision exists, use the orthography already recorded in
  `content/drafts/2026-07-26-land-acknowledgment/nation-links.md`:
  xʷməθkʷəy̓əm, Sḵwx̱wú7mesh and səl̓ilw̓ətaʔɬ.
- **Needs revision lookup:** seven posts listed under `needs_revision_lookup`.
  The lost character was probably an emoji or `≠`. Restore whatever the newest
  revision without the `?` shows, as a numeric reference.

## Apply (after approval)

1. Snapshot `context=edit` for template 12661, page 3899 and every post ID in
   the packet into a private `backup/` directory.
2. For each item, count each `find` string in fresh `content.raw`. Stop if a
   count differs from `expected_count`.
3. Write through `WPClient` so the storage guard runs. For template 12661, save
   the full repaired body through the same signed-in path used in #1400, then
   confirm the editor returns it byte for byte.
4. Read back logged out. The homepage should show 14 `→` labels and no `?` label.
   Purge only the affected URLs if the page cache still serves the old copy.

Rollback: restore the saved `content.raw` (and the template body) from step 1.

## Not in this packet

- 105 posts from 2004 to 2013 carry older double-encoding mojibake such as
  `â€™` and `Ã¼`. That is a separate, mechanical repair. It needs its own packet.
- Aurora 1.7.6 (#1404) stores the arrows in `templates/front-page.html` as
  `&#8594;`. `parts/marquee-current.html` and `patterns/marquee-hero.php` still
  carry one raw `→` each, which is a Track B change for a separate PR.

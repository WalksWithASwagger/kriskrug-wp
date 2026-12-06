# SEO title and description follow-up (2026-12-04)

**Status:** APPLIED on 2026-12-04 with Kris's approval, together with the #1368
page meta. The `/blog/` title took effect with Aurora 1.7.6 on 2026-12-05,
because the theme had ignored custom titles on the posts page. A logged-out
re-read on 2026-12-06 matched every value. See the
[December 5 receipt](../../../docs/current-state/reports/site-audit-aurora-176-2026-12-05.md).

This extends the [#1368 packet](../2026-11-28-site-audit-clanker-cleanup/README.md),
which fixed `/subscribe/`, the `/work/` and `/generative-ai-services/`
descriptions and the homepage description. That packet waited on Aurora 1.7.5
registering page meta over REST. 1.7.5 has been live since December 3, so both
packets can go out together.

## Live readback, 2026-12-04 (logged out)

| Page | ID | Problem | Change |
|---|---:|---|---|
| `/contact/` | 2418 | Title reads `Contact Kris Krüg \| Kris Krüg` | Title `Book a Keynote or Get in Touch \| Kris Krüg` |
| `/blog/` | 2316 | Title says Blog while the nav and H1 say Writing; description uses stock "field notes" | New title and description |
| `/work/` | 2672 | Title is `Work \| Kris Krüg` | Title `Work: BC + AI, Futureproof and the Labs \| Kris Krüg` |
| `/photography/` | 12013 | Description is a 179-character run-on cut from the page body | New description |
| `/events/` | 2250 | Description is a 200-character run-on with a missing full stop | New description |
| `/testimonials/` | 2409 | Description is one truncated 2000s photo-fan quote | New description |
| `/the-kk-worldview/` | 3948 | Description is truncated body text | New description |

Every value is plain cp1252 text with no em dash, titles are 60 characters or
fewer and descriptions 160 or fewer. The exact values, with the live text they
replace, are in `seo-meta-updates.json`. Each description uses only facts already
on that page.

## Apply and rollback

Follow the [#1368 verification and rollback plan](../2026-11-28-site-audit-clanker-cleanup/README.md#verification--rollback-plan-for-future-live-apply):
snapshot each page's `meta`, write only the keys listed here, read back through
`context=edit` and logged-out HTML, and restore the saved values to roll back.

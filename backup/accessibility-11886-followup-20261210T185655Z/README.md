# Accessibility page follow-up receipt

| | |
|---|---|
| Page | 11886, https://kriskrug.co/accessibility/ |
| Updated | 2026-12-10 20:49:19 UTC |
| Payload | `content/drafts/2026-12-09-accessibility-statement/payload.html` and `page-meta.json` (merged in #1423) |
| Raw SHA-256 before | `16b924fcd7b9e1c2ce9b759cba4be6c48c86692e1ad930743fab1305d6e8090a` (6,719 bytes) |
| Raw SHA-256 after | `f962d9a173aaa9e9b2a821ddd19768c4e1f69b53e7d0fe3b8465c903fd48a4a8` (6,720 bytes) |
| Approval | Kris, "yes", 2026-12-10 20:48:45 UTC, to the page update, the Aurora 1.7.7 SFTP deploy and the branch deletion below |

## What changed

- The review date reads "December 10, 2026" instead of "December 9, 2026". Nothing else in the content changed.
- The excerpt and the SEO description now both read "How accessible kriskrug.co is today, the problems I know about, how to report a barrier, and what I'm fixing next." They replace the May 2026 text.
- Title, SEO title, slug, status, parent and template are unchanged.

## Write

One `POST /wp-json/wp/v2/pages/11886` with `content`, `excerpt` and `meta.advanced_seo_description`. Returned 200. Right before it, slug `accessibility` resolved only to 11886, and the live content and modified time still matched `page-11886-context-edit.json`.

## Readback

- `context=edit` (`page-11886-after-context-edit.json`): `content.raw` has the payload's SHA-256, and the excerpt and SEO description match `page-meta.json`.
- Logged out, with and without a cache buster: 200, no redirects, the December 10 date, and the new text in `description` and `og:description`.

## Same approval

- Aurora 1.7.7 went live over SFTP from `82abfb8`, finished by 2026-12-10 20:50:06 UTC. Rollback seat: `kk-aurora.bak-1796935779`. Details are in `theme/kk-aurora/CHANGELOG.md`.
- Remote branch `claude/accessibility-publish-2026-12-09` (`838484a`) was deleted by 2026-12-10 20:50:49 UTC. Both of its files were already on main through #1419.

## Rollback

POST `content.raw`, `excerpt.raw` and `meta.advanced_seo_description` from `page-11886-context-edit.json` back to page 11886.

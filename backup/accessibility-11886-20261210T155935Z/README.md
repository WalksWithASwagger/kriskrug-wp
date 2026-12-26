# Accessibility page publish receipt

| | |
|---|---|
| Page | 11886, https://kriskrug.co/accessibility/ |
| Published | 2026-12-10 15:59:52 UTC |
| Status | `draft` before, `publish` after |
| Payload | `content/drafts/2026-12-09-accessibility-statement/payload.html` (merged in #1417) |
| Raw SHA-256 | `16b924fcd7b9e1c2ce9b759cba4be6c48c86692e1ad930743fab1305d6e8090a` (6,719 bytes) |
| Approval | Kris, "publish", 2026-12-10 15:59:21 UTC |

## Before

`page-11886-context-edit.json` is the full `context=edit` record taken right before the write. Page 11886 was the only page with slug `accessibility` (`status=any`), a draft last modified 2026-05-22 01:08:20 UTC, and `/accessibility/` returned 404.

## Write

One `POST /wp-json/wp/v2/pages/11886` with title, slug, status, content, parent 0 and the default template. Returned 200. The excerpt and SEO meta were not sent.

## Readback

- `context=edit`: `content.raw` is byte for byte the payload (same SHA-256), status `publish`, slug `accessibility`, link `https://kriskrug.co/accessibility/`.
- Logged out with a cache buster: 200, no redirects, exactly one H1 reading "Accessibility", contains "partially conformant with WCAG 2.1 Level AA", not `noindex`.
- Logged out at the bare URL: 200.

## Left as it was

The May 2026 excerpt, SEO title and SEO description are still on the page. The public meta description mentions "accommodation requests" and "planned improvements".

## Rollback

POST the `content.raw`, `title.raw` and `status` values from the snapshot back to page 11886.

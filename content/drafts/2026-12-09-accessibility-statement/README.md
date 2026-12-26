# Accessibility statement, December 2026

The page copy for `https://kriskrug.co/accessibility/`, refreshed from the best of the five 2026 drafts (`../archive/2026-07-26-accessibility-statement/statement.md`). The other four drafts and the July 26 packet are in `../archive/`.

| | |
|---|---|
| Copy | `statement.md` (the source of truth for every word on the page) |
| Payload | `payload.html`, one `wp:html` block, body only. The `# Accessibility` line becomes the WordPress title, so the body starts at H2. SHA-256 `f962d9a173aaa9e9b2a821ddd19768c4e1f69b53e7d0fe3b8465c903fd48a4a8` (December 10 date fix; the December 10 publish wrote `16b924fc...8090a`, which said December 9) |
| Target | WordPress page, slug `accessibility`. Draft page 11886 may already hold that slug: reuse it, do not create a second page |
| Issues | #48 (publish umbrella), #288 (draft), #46 (full audit). All closed in July without a page going live |
| Status | **Live** since 2026-12-10 15:59:52 UTC as page 11886 (Kris: "publish"). Receipt and pre-write snapshot: [`backup/accessibility-11886-20261210T155935Z/`](../../../backup/accessibility-11886-20261210T155935Z/README.md) |

## Decisions (Kris: "Go with your recommendations", 2026-12-09)

The July packet left seven calls for Kris. These are the recommended answers, applied:

1. **Contact route.** The page sends people to `/contact/` with "Accessibility" in the subject. It does not repeat the email address; the contact page already carries it.
2. **Reply time.** No promised window. The page says "I read every accessibility report."
3. **Escalation.** Informal: write again and it becomes a priority. No outside body is named.
4. **Standard.** WCAG 2.1 Level AA, the standard the site's automated checks use.
5. **Conformance.** "Partially conformant" until an independent audit says otherwise.
6. **Last reviewed.** December 9, 2026. Change it to the real publish date if the page goes live later.
7. **Page itself.** Plain structure (one H1, H2 sections, paragraphs and lists, no images or embeds) instead of the AAA target in #48.

Also: no Aurora version numbers in the public copy (they go stale), and an AI-assistance line at the end, because the [AI policy](../../source-packs/ai-policy-2026/policy.md) discloses material full-draft help.

## Live readback, 2026-12-09 (logged out)

- `/accessibility/` returns 404. The public REST API has no page with slug `accessibility`.
- Live Aurora is 1.7.6. The homepage carries `<a class="skip-link" href="#aurora-main">Skip to content</a>` and `#aurora-main`. The live `style.css` has 14 `:focus-visible` rules.
- `/contact/` returns 200, has no form, and routes through `mailto:` links with a subject.
- The footer has Privacy and Contact links but no Accessibility link.
- The earliest public post is dated 2003-10-14, which backs "publishing since 2003".

## Publish steps (Kris's explicit yes first, every time)

1. Authenticated read of page 11886 and any other page with slug `accessibility` (`status=any`). Record ID, status and slug. If more than one exists, stop and ask.
2. Snapshot the current state of that page to `backup/` before writing.
3. Write `payload.html` as the content of that page, title "Accessibility", slug `accessibility`, and publish it.
4. Read back: the public page returns 200 at `/accessibility/`, has one H1, and the body hash matches the SHA-256 above.
5. Record the publish time and readback here.

## After it is live

- Follow-up write (Kris: "cleanup and ship it", 2026-12-10): "Last reviewed" becomes December 10, 2026, and `page-meta.json` replaces the May excerpt and SEO description, which promised "accommodation requests" and a roadmap. The SEO title stays "Accessibility | Kris Krug".
- A footer link to `/accessibility/` is a theme change (`theme/kk-aurora/parts/footer.html`, Track B) and needs its own PR and deploy approval.
- A full audit (#46) is still the real fix behind "partially conformant".

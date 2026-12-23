# Unsent Pagely support request: certificate renewal and robots.txt

> **Superseded December 22, 2026. Do not send this draft.** The served
> certificate now expires February 26, 2027 UTC. See the [current
> readback](ROADMAP-2026-11-12.md#december-22-decisions). Keep the separate
> robots.txt question with #1371 and #1385. The text below records the
> December 12 evidence and original proposal.

Why now: the only live kriskrug.co certificate expires on **Saturday,
December 26 at 08:15 UTC** (1:15 AM that Saturday in Vancouver), and
it has not renewed. The robots.txt question rides along because the same
operator access answers it, and it is the last open step on
[#1371](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1371) /
[#1385](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1385).

## Evidence (public, logged-out reads on 2026-12-12)

| Check | Result |
|---|---|
| Certificate Transparency, [crt.sh](https://crt.sh/?q=kriskrug.co&exclude=expired&deduplicate=Y), unexpired only | One certificate: crt.sh ID 29684246794, Let's Encrypt (issuer YR1), names `kriskrug.co` and `www.kriskrug.co`, valid 2026-09-27 to 2026-12-26. Nothing newer logged. |
| Same check on December 8 | Same single certificate. Expiry time 08:15 UTC from that read ([December 8 readback](ROADMAP-2026-11-12.md#december-8-readback)). |
| `https://kriskrug.co/robots.txt` | 39 lines. Its one Sitemap line names `https://kriskrug.co/sitemap.xml`. |
| `https://kriskrug.co/sitemap.xml` | Redirects to `/wp-sitemap.xml`, which returns 200. |
| WordPress's own robots renderer (`/?robots=1`) | 6 lines, Sitemap line names `/wp-sitemap.xml`. So the served robots.txt is not WordPress output. |
| Page sitemap (`/wp-sitemap-posts-page-1.xml`) | 48 entries, `/home/` no longer listed. Of #1371's two findings, only the robots line is left. |
| Pagely SFTP root (Dec 3 note on #1371) | Shows neither `robots.txt` nor `wp-login.php`, so the file lives outside what that account can see. |

Let's Encrypt certificates normally renew about 30 days before expiry. A
certificate issued September 27 should have renewed around November 26, so
renewal has been failing or stopped for at least two weeks.

## The request (paste into the portal)

**Subject:** kriskrug.co: SSL certificate expires Dec 26 and hasn't renewed, plus where /robots.txt is served from

Hi Pagely team,

Two things for kriskrug.co. The first is time-sensitive.

**1. The SSL certificate hasn't renewed.**
The only valid certificate for kriskrug.co and www.kriskrug.co is a Let's
Encrypt certificate issued September 27 that expires December 26 at 08:15 UTC.
Certificate Transparency logs (crt.sh ID 29684246794) show no newer
certificate for either name as of December 12, so it looks like auto-renewal
stopped around late November.

Could you please:

- confirm Pagely manages this certificate, and find out why renewal hasn't
  happened (failed validation, a DNS or CAA change, an ARES or CDN setting,
  anything else);
- renew it before December 26, covering both kriskrug.co and www.kriskrug.co;
- check that any separate CDN or edge layer serves the renewed certificate too;
- reply with the new expiry date and what caused the miss, so we know whether
  it will happen again in March.

**2. Which file or layer serves /robots.txt?**
https://kriskrug.co/robots.txt returns a 39-line file whose Sitemap line
points at https://kriskrug.co/sitemap.xml, which redirects. WordPress's own
robots output already points at /wp-sitemap.xml, so the served file isn't
coming from WordPress. Our SFTP account can't see a robots.txt in its root.

Could you tell us where that file lives (document root path, an ARES rule,
the CDN or somewhere else) and how we can edit it ourselves?

[OPTIONAL, keep only if Kris approves the live change now:] If it's quicker
for you to make the change: please replace exactly one line,
`Sitemap: https://kriskrug.co/sitemap.xml`, with
`Sitemap: https://kriskrug.co/wp-sitemap.xml`, and change nothing else in the
file. Please send us the file as it was before and after, and clear the cache
for /robots.txt only.

Please don't change anything else on the site or account for this ticket.

Thanks,
Kris Krüg

## Kris's calls before sending

1. **Send it.** Nothing goes out until you post it in the Pagely portal.
2. **The optional robots paragraph.** Keep it to have Pagely make the one-line
   change (that counts as your approval of the live robots edit under #1385's
   handoff). Delete it to ask only where the file lives, and we make the change
   later with a before-and-after snapshot.
3. **Pagely's reply.** Paste it into the thread. If the certificate still
   hasn't renewed by Monday, December 21, call Pagely support rather than
   waiting on the ticket.

## After Pagely replies

- Re-run the crt.sh check above and confirm a new certificate with a 2027
  expiry for both names. A browser check of the padlock date on
  `https://kriskrug.co/` and `https://www.kriskrug.co/` confirms the edge is
  serving it.
- For robots.txt, follow the [#1385 handoff](https://github.com/WalksWithASwagger/kriskrug-wp/blob/codex/issue-1371-canonical-sitemap/fixes/issue-1371-canonical-sitemap.md):
  snapshot the file, require a one-line diff, read it back logged out, then
  close #1371 and #1385. The `/home/` sitemap filter in #1385 is no longer
  needed, since the page sitemap has already dropped `/home/`.

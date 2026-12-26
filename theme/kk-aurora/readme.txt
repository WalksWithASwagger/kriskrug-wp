=== KK Aurora ===
Contributors: kriskrug
Requires at least: 6.4
Tested up to: 7.0
Requires PHP: 8.0
License: GPLv2 or later
License URI: http://www.gnu.org/licenses/gpl-2.0.html

== Description ==

KK Aurora is a WordPress FSE theme for Kris Krug. Version 1.7.1 introduces compact writing lists and a calm, responsive article layout. Includes the production inline-style ordering correction.

Built for Full Site Editing with WCAG 2.1 AA accessibility.

== Features ==

* Full Site Editing (FSE) block theme
* Cream / ink Revive brand layer (1.4.0)
* Woven marquee chrome + scroll progress
* CSS/JS scroll reveals (no GSAP dependency on main; GSAP removed in 1.3.15)
* High contrast accessibility
* Mobile-first responsive design
* Custom block patterns

== Installation ==

1. Upload the theme folder to `/wp-content/themes/`
2. Activate the theme through the 'Themes' menu in WordPress
3. Start customizing with the Site Editor

== Color Palette ==

* Cream surface: #efe6d2
* Ink text: #171310
* Burnt orange accent (text/AA): #9a2f14
* Burnt orange control fill: #c03f18
* Burnt orange decorative: #d94a1f
* Riso yellow: #e8b53a
* Rainbow accents: teal / cyan / cobalt / violet / magenta

== Changelog ==

Deploy status for every version lives in `CHANGELOG.md`, the deploy ledger.

= 1.7.9 =
* Home: link to the LaSalle keynote at 4:05 and add the accompanying essay (#1436).

= 1.7.8 =
* The mobile Menu shows all seven links at widths up to 768 px. Both navigation layouts support the arrow keys, Home and End (#1435).
* Both homepage “Book a keynote” links open the talk or workshop inquiry on Contact (#1435).

= 1.7.7 =
* footer: link the new `/accessibility/` statement (page 11886, live 2026-12-10) in the Utility column, between Privacy and Contact (#48).
* journal-footer: add the same `/accessibility/` link at the end of the writing footer nav, so the blog, posts and search pages carry it too (#48).

= 1.7.6 =
* seo (#1404): the Writing posts page (`/blog/`, first page only) uses its approved `jetpack_seo_html_title` in `inc/seo-title.php`, as singular pages already did. Paged archives and a latest-posts front page keep the fallback title. `tests/seo-title-smoke.php` covers all three cases.
* fix (#1404): `templates/front-page.html` stores its 14 arrows as `&#8594;` so the latin1 production database cannot turn them into `?` when the template is saved.

= 1.7.5 =
* Brand voice, keynote-first conversion, and runtime hygiene pass: first-person hero and keynote-led CTAs on front-page, named Brittney Ashley testimonial, removal of duplicate recent-writing query loop, keynote + monthly letter closeout on single posts, `/ai-policy/` footer link, removal of duplicate scroll-reveal/blur logic in `micro-interactions.js`, and `page` SEO meta REST registration in `inc/seo-meta-rest.php`.

= 1.7.4 =
* Link the Data Centres & Public Compute reading guide after Worldview in the footer (#1361).

= 1.7.3 =
* copy (#1278): the footer newsletter tile, the homepage newsletter band and the /blog/ eyebrow promise a monthly letter instead of a weekly email. Wording only; no links, classes or block markup changed. 1.7.2 went live on 2026-11-12.

= 1.7.2 =
* perf (#1237): load `marquee.js` only when the rendered front page contains a marquee board.
* seo (#1228): archive, taxonomy, date, author, post type and search routes emit their canonical URL as `og:url`, built from the query rather than the request path.
* seo (#1228): routes without a description fall back to the Writing archive description on journal routes and to the theme's `homepage_meta_description()` text (the RSS channel description, not the live homepage meta description) elsewhere, instead of the retired site tagline.
* test (#1228, #1237): `tests/functions-smoke.php` covers the marquee enqueue, route social metadata, and the `/writing` and `/projects` redirects.
* docs (#1243): reconcile readme and changelog deploy markers; Tested up to 7.0.
* theme.json (#1239): remove the `blank` and `no-title` custom templates, which never had template files; `tests/theme-json-smoke.php` keeps declared custom templates matched to files.

= 1.7.1 =
* Scope journal components above WordPress inline global/block defaults; preserve the template back arrow through database normalization.

= 1.7.0 =
* Compact thumbnails, titles and descriptions across Writing, archives and search.
* Readable article typography and responsive contents navigation without reveal animations.
* Retire superseded blog styles; preserve published content and native WordPress navigation.
* Deployed via SFTP on 2026-11-03 with the saved single template synchronized, then superseded the same day by 1.7.1.

= 1.6.13 =
* seo (#1131): header, footer, and homepage CTAs use `/generative-ai-services/` and `https://www.futureproof.website/` so chrome stops hopping through 301/308s.

= 1.6.12 =
* footer: add The Sky Smoked Back to the sitewide Projects network (#1042).

= 1.6.11 =
* revert (PR #970): remove the 1.6.10 event-artboard CSS; `/events/` already ships page-scoped styles from its renderer.

= 1.6.10 =
* events (#943, PR #958): event artboard and editorial-mark CSS. Reverted in 1.6.11.

= 1.6.9 =
* footer: add Dark Crystal and unofficial.city to Projects; drop the vancouver-made.vercel.app alias.

= 1.6.8 =
* homepage (#411): rewrite Join BC / Futureproof work-band copy; shared-grid alignment; quiet card numerals; hover and focus-visible states.
* homepage (#412): restore Creative Labs (Vancouver AI, Punk Rock AI, Both Hands Full, AI Garden) with text below the photo.
* homepage (#413): monochrome interactive client logo soup.
* homepage (#414–#416): stages proof reel, What People Say, newsletter CTA. Stacks after 1.6.7.

= 1.6.7 =
* content (#756): sitewide `<title>` separator is a pipe; inner pages take a short `Kris Krüg` tail; front page keeps the full descriptor.
* content (#735): live chrome uses `BC + AI` (spaces) and `Kris Krüg` in header, footer, patterns, and `public_site_name()`.

= 1.6.6 =
* content (#733, PR #751): rewrite the five listed user-visible em dashes in the homepage, marquee archive, and photo-gallery pattern copy.
* cleanup (#743, PR #751): remove the unplaced speaking proof-grid template part and its theme.json registration.

= 1.6.5 =
* footer: add AI Garden to the Projects network and release the merged Creative AI Human Lab links.

= 1.6.4 =
* perf (#701, PR #717): critical-geometry header guard and JS-owned reveal hide during the stale Boost critical CSS window.

= 1.6.3 =
* perf (PRs #711 to #715): right-sized WebP assets, display-sized Photon variants, self-hosted Futureproof key art, composited-only transitions, and five homepage contrast fixes.

= 1.6.2 =
* css (#479, PR #703): collapse 12 width breakpoints to the 480/768/1200 token scale.

= 1.6.1 =
* css (#698, PR #699): detach form error/success selectors from the footer rule and restore their colors.

= 1.6.0 =
* css (#478, PR #681): delete 97 dead CSS classes and 9 dead `@keyframes`.

= 1.5.11 =
* css (#476, PR #680): primitives layer and block-editor parity so the editor canvas renders cream/ink.

= 1.5.10 =
* a11y (PR #676): focus-visible states on work and service cards; `KK_AURORA_VERSION` catch-up missed in 1.5.9.

= 1.5.9 =
* typography (#475, PR #672): retire the drop cap.

= 1.5.8 =
* css (#596, PR #629): `aurora-tstm` testimonials showpiece styles.

= 1.5.7 =
* homepage (PR #618): full-bleed `krug-1` portrait hero on Home and About.

= 1.5.1 to 1.5.6 =
* Never released. Numbers reserved by the stylesheet rebuild plan and skipped when the hero shipped as 1.5.7.

= 1.5.0 =
* css (#474, PR #493): cascade `@layer` scaffold and `--kk-*` tokens.

= 1.4.9 =
* content/ux (#416): homepage newsletter band rewritten in Dark Crystal voice; one honest email CTA; three recent-post thumbnails via query loop.
* content (#416): blog-index newsletter band drops dispatch/field-notes chrome; class renamed to `.aurora-writing-newsletter`.

= 1.4.8 =
* content (#410): replace the "authored judgment" copy on the homepage.

= 1.4.7 =
* perf (#407): responsive `srcset` for the homepage hero image.

= 1.4.6 =
* a11y (#485): `.aurora-writing-card` — the blog index card — still painted the pre-cream `#050708` under cream-era ink. Titles measured 1.00–1.06:1 and meta 1.00–1.03:1, i.e. the archive listing for every post on the site was effectively blank. The card is declared in six places; all six are reconciled to `--aurora-panel-solid`. Titles are now 12.95–13.53:1 and meta 5.48–5.73:1.
* a11y (#485): converted the card's chrome with the surface, not just its background — borders and the meta rule moved from white tints to `--aurora-line`, the `::after` wash from a white sheen to an ink wash (it paints below the card body, so it is part of the measured backdrop), the four `::before` placeholder tiles from near-black textures to darkest-cream ones, and the shadows from black to ink.
* a11y (#485): the archive excerpt was the one rule the dark card was still serving (near-white at 7.91:1). It has specificity (0,3,1) and does not inherit revive-port's cream fix, so it was converted with the surface rather than left to invert; now 7.40–7.62:1.
* a11y (#485): `--aurora-ink-muted` was `rgba(23, 19, 16, 0.55)` (3.84:1 on cream) while theme.json's `text-muted`, the palette entry it aliases, was raised to `#5c5044` (6.30:1) back in 1.4.4. The CSS alias never followed. Both `:root` blocks now carry `#5c5044`, which lifts roughly 30 foreground declarations across ~15 components in one change.
* a11y (#485): `.aurora-featured-media` kept a dark panel, which put its caption at 2.06:1 — and the caption's own colour declaration always lost the cascade to revive-port.css, so retuning it could never have helped. The panel is cream and the losing literal is deleted; the declaration that actually paints is 7.62:1.
* a11y (#485): the card's `:focus-within` outline was `rgba(229, 70, 46, 0.7)` — 2.35:1 on cream, under the 3:1 floor for a focus indicator. Now `--aurora-readable-accent` (6.06:1).
* a11y (#485): the blog index's pagination chips, RSS category chips and dispatch band were pre-cream dark surfaces on the same template; all three are cream, and the category pill's invisible white fill and border are ink tints.
* test: `test_aurora_css_literal_contrast.py` gains five #485 regressions — every `.aurora-writing-card` rule is walked for dark surfaces so a fix to one declaration site cannot mask the other five, the token alias is pinned to theme.json, and the featured-media caption is measured on the declaration that wins rather than the one that is written.

= 1.4.5 =
* a11y: `.aurora-inline-link:hover` was #ff735d — 2.15:1 on cream, i.e. hovering made the link less legible than its 6.06:1 resting state. Now ink (14.88:1).
* a11y: form validation errors were #ffb4b4 (1.36:1 on cream) and are now a new `--aurora-error-text` token, #8a1f1f (7.37:1).
* a11y: search and form submit labels were #041013 on the signal fill (2.56:1) and now use the control-label token (7.29:1).
* a11y: homepage work-card copy raised from 78% to 84% cream, so it clears 4.5:1 over the worst-case scrim (4.36:1 -> 4.78:1).
* tokens: `--aurora-signal-control-label` is now the single definition site for control label text; revive-port.css aliases it instead of repeating #fffaf6.
* cleanup: dropped dead pre-cream literals from `.aurora-meta-divider` and `.aurora-single-2026 .aurora-article-dek` (both lost the cascade, so neither was rendering).
* test: `scripts/tests/test_aurora_css_literal_contrast.py` now requires every hardcoded foreground colour in the front-end CSS to be registered with the surface it renders against and to clear its contrast floor.
* Note: section-head links ("Photography →", "Full index →") were already ink at 14.88:1 — see #470 for the corrected diagnosis.

= 1.4.4 =
* a11y: darken the accent orange to #9a2f14 so accent text clears 4.5:1 on every cream surface (was 2.69:1 on #d9cdb0).
* a11y: darken `Ink Muted` to #5c5044 (3.93:1 -> 4.96:1 on the darkest cream surface).
* a11y: primary control fill #c03f18 / hover #a52918 with #fffaf6 labels (was 4.09:1, now 5.11:1 / 6.91:1).
* a11y: restore the theme skip link to #aurora-main and suppress the duplicate core skip link.

= 1.4.3 =
* R5: full-bleed header shell so brand pins left of the viewport, not mid-column on ultrawide.
* R6: larger italic rainbow “message” word + riso gradient rule under homepage section heads.

= 1.4.2 =
* Fix leftover dark meta: `color-scheme: light` + cream `theme-color`.
* Preload Space Grotesk / DM Sans instead of unused Inter / Clash Display.

= 1.4.1 =
* Cream a11y polish: AA-safe accent text for kickers, visible focus rings on paper.
* Remove duplicate theme skip link (keep WordPress core `#wp-skip-link`).
* Tighter header nav tracking + horizontal scroll instead of awkward wrap.

= 1.4.0 =
* Port Revive cream/ink visual system into kk-aurora (Track B).
* Retokenize theme.json + style.css; Space Grotesk / DM Sans / JetBrains Mono.
* Rebuild sticky header (woven marquee, scroll progress), footer, and homepage section order.
* Global page CSS bridge so Track A packs inherit cream/ink.
* CTA remains Work with me → `/services/`; newsletter remains Beehiiv; no Field notes/Dispatch chrome labels.

= 1.3.41 =
* Primary CTA becomes "Work with me" → `/services/` (#422).
* Includes footer bento (#417/#449) and Wave 1 homepage theme fixes already on main.

= 1.3.40 =
* Render approved `jetpack_seo_html_title` values as exact singular document titles while preserving existing fallbacks (#357).

= 1.3.39 =
* Preserve the keynote-first homepage Open Graph title when the front-page object title is empty (#346).
* Give every Blog archive page a clean self-canonical and matching Open Graph URL (#347).

= 1.3.38 =
* Restore one standard search description from the existing Jetpack SEO fields and align social descriptions to the same source.

= 1.3.37 =
* Add direct Open Graph and Twitter Card metadata with a safe handoff from the temporary production snippet.

= 1.3.36 =
* Extended the homepage creative-lab contrast floor to customized FSE templates that still render the live section without the newer contrast class, using plain selectors for cache and audit compatibility.

= 1.3.34 =
* Added an opaque contrast floor for the homepage creative-lab feature band after the 1.3.33 pa11y closeout.

= 1.3.22 =
* Darkened Aurora primary CTA colors to meet WCAG AA contrast with off-white button text.

= 1.3.21 =
* Added late Twitter Card fallbacks so missing title, description, image, and site fields mirror available Open Graph metadata.

= 1.3.20 =
* Forced Writing archive Jetpack metadata overrides to late priority so archive Open Graph descriptions cannot inherit a post excerpt.

= 1.3.19 =
* Added Writing archive category feed discovery links and search accessibility regression coverage (PR #231).
* Aligned Writing archive Jetpack standard, Open Graph, and Twitter descriptions to the posts-page SEO description.

= 1.3.18 =
* Fixed stagger-reveal sections rendering invisible (found in visual QA).

= 1.3.17 =
* QA cleanup: un-chained stylesheets and pruned dead CSS/presets.

= 1.3.16 =
* Synthetic.ai restraint pass (PR #185): dialed back ambient red glow, added soft SVG film-grain overlay, increased section rhythm, self-hosted Inter + JetBrains Mono (Google Fonts removed).

= 1.3.15 =
* GSAP CDN removed; one-accent signal/wildcard color scheme refactor (PR #184).
* Self-hosted Clash Display; micro-interactions use native IntersectionObserver reveals.

= 1.3.14 =
* Global footer social links (PR #164).
* Aurora prose rhythm on generic pages (PR #166).

= 1.3.13 =
* Photography showcase gallery pattern (PR #162).
* Mobile QA pass and dead mobile-menu JS removal (PR #163).
* Shopify Buy Button pattern for Shop page (PR #159).

= 1.3.12 =
* Stabilized Article Map active-section tracking during mobile and scripted scroll.

= 1.3.11 =
* Wrapped long Article Modules bookmark/source-trail links at narrow widths.
* Softened the GSAP/ScrollTrigger boot guard so optimized script timing does not emit a false warning.

= 1.3.10 =
* Rebalanced single-post and writing-archive composition for a calmer premium editorial read.
* Added Article Modules patterns and styles for Short Version, Field Note, Source Trail, Pull Quote, callouts, bookmarks, and lead paragraphs.
* Replaced generic no-image blog fallbacks with varied CSS-generated editorial image plates.
* Softened article module surfaces, hover depth, reveal timing, card sheen, and featured-media glow.

= 1.0.0 =
* Initial release

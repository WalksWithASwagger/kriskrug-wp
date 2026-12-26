# Approved professional bio and CV

Kris approved publishing these materials on kriskrug.co and adding a link to his LinkedIn Featured section on November 9, 2026. He renewed the request to ship and wind down on December 7. Publication remains pending authenticated access.

## Assets

- `Kris_Krug_Professional_Bio_Public.pdf` is the approved one-page bio.
- `Kris_Krug_Executive_CV_Public.pdf` is the approved three-page CV.

Both public copies use `kk@bc-ai.ca` as the direct contact. The PDF layouts were rendered and reviewed. A text and pixel comparison with the approved originals verified that only the direct-contact footer changed. These are the November 2026 versions. Preserve that date unless the content is substantively refreshed.

## Website change

Add a section titled **Professional bio & CV** below the introductory section of https://kriskrug.co/about/. Use the current page's typography, spacing and buttons.

Approved short biography

> Kris Krüg is the founder and Executive Director of the BC + AI Ecosystem Association and founder and curator of Futureproof Festival. A technology executive, entrepreneur and educator with more than 30 years in digital innovation, he works on AI safety, ethical technology and digital literacy.

Upload both public PDFs to WordPress media and add two links using the returned URLs.

- **Download bio (PDF)**
- **Download executive CV (PDF)**

Use `professional-bio-cv` as the section anchor. Add a link to `/about/#professional-bio-cv` from the existing media kit at https://kriskrug.co/podcast-guesting-page-epk/.

## Prepared payloads

The section and the media kit link are in the tracked page payloads.

| Page | Payload in `content/source-packs/content-architecture-2026/wp-payloads/` | Deployer key |
|---|---|---|
| About, ID **1208**, slug **about** | `about.html` | `about` |
| Media kit, ID **3609**, slug **podcast-guesting-page-epk** | `podcast-guesting-page-epk.html` | `podcast_epk` |

The PDF URLs do not exist until the files are uploaded, so the two About buttons currently hold `PENDING-UPLOAD:` and the file name. After the upload, replace each whole `href` value with the URL WordPress returns. `scripts/content_architecture_deploy.py` stops before any WordPress request while a `PENDING-UPLOAD:` link remains, or when a kriskrug.co PDF link does not return a PDF. This applies to dry runs too.

Only the deployer has these checks. Do not paste the payload into WordPress by hand.

The About payload matches the live page read on December 24 (SHA-256 `e3cdb810b91a66da254ed92868c119700f310dbbb83d5d25c778d1109a09a44d`), including Portraits, except for this section, the workshop links from #1451 and one space in the introduction heading. Read `content.raw` again right before writing. If its hash has changed, bring the live edit into the payload first.

## Authenticated publication

Use the existing Mac workspace and Varlock sources documented in the repository's `.env.schema` and `docs/current-state/AGENT-RUNTIME-REFERENCE.md`.

```sh
make varlock-run CMD='make doctor'
make varlock-run CMD='make status-readonly'
```

The accepted credential names are `WP_USER` with `WP_APP_PASSWORD`, or `WP_API_USERNAME` with `WP_API_PASSWORD`. Validate through Varlock. Keep values out of logs, chat and tracked files.

The December 7 cloud runner had no Varlock executable, credential variables or imported local value files. The WordPress browser was signed out. Windsor.ai had Analytics and Search Console connections but no connected WordPress account. No live WordPress write or PDF upload was made in this session.

## LinkedIn

After the website link works, add it to Kris's personal LinkedIn Featured section.

- Title **Executive bio and CV | Kris Krüg**
- Destination `https://kriskrug.co/about/#professional-bio-cv`

The available LinkedIn browser was signed out on December 7. A company-page post is outside this change.

## Completion checks

- Both PDFs open from the About page and contain the approved email contact.
- The bio section appears once, has a working anchor and remains readable on mobile.
- The media kit points to that same section.
- LinkedIn Featured points to the verified public section.
- Record the actual live URLs and completion evidence in the tracking issue.

Merging this asset package records the approved material. The website and LinkedIn steps above still need to be executed and verified.

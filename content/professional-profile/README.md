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

The December 7 public REST read identified About page **1208**, slug **about**, last modified **2026-11-28T09:59:28**. The requested download section was absent. The page has been redesigned since the November preparation. Its current introduction uses `wrap about-hero`, followed by `about-current`. Fetch its authenticated `content.raw` immediately before editing and snapshot it for rollback. Insert into the current source. The old November full-page preview is superseded.

The media kit is page **3609**, slug **podcast-guesting-page-epk**. Verify both slug and ID before writing. Fetch its current raw source and preserve unrelated content. Check whether either change has already landed before applying it.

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

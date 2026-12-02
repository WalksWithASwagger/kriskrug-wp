# Speaking video upload times

Draft-only candidate for [#1370](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1370).
The [live Speaking page](https://kriskrug.co/speaking/) still emitted date-only
values on December 1. The YouTube watch pages published these values in the
player microformat's `uploadDate` and `publishDate` fields.

| Public recording | Verified timestamp |
| --- | --- |
| [CreativeMornings](https://www.youtube.com/watch?v=hYT-hsml_ds) | `2026-07-08T11:36:38-07:00` |
| [Both Hands Full](https://www.youtube.com/watch?v=-c7mgY2aSgM) | `2026-03-05T09:50:31-08:00` |

Run `git apply --check fixes/issue-1370-speaking-video-upload-times.patch`.
The existing Speaking schema harness applies the patch to a temporary copy
and renders the two VideoObjects. Paste those candidate JSON-LD blocks into
the [Rich Results Test](https://search.google.com/test/rich-results) in Code mode
to check for datetime warnings.

After separate [live approval](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1114),
snapshot the actual Code Snippet 5 body privately and confirm both existing
dates and video IDs. Review the two-value edit against that snapshot. Verify
the saved code and the two logged-out Speaking nodes after apply. If rollback
is required, restore the captured snippet body and check the logged-out nodes.

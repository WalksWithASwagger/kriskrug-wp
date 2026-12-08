# Archived one-off publisher scripts

These scripts ran once against a specific post or page. The matching live URLs
are recorded in the #742 PR. **Do not re-run them against production.**

Convention: spent per-article publishers live here (`scripts/archive/`), not
under `scripts/notion-to-wp/` or mixed in with reusable `scripts/` tooling.

Shared publisher code stays in `scripts/notion-to-wp/`: `publish_common.py`,
`wp_blocks.py`, `wp_client.py`, `create_local_wp_draft.py`,
`prepare_review_draft.py`, and the other tested generic entry points.

## Archived 2026-11-12 (#1219)

KK ruled on 2026-11-12 to archive these rather than harden them. Both could
overwrite their live post without `--update`, so they must not be re-run.

- `publish_breaker_460_recap.py`: post 12747,
  https://kriskrug.co/2026/09/07/ai-already-campaign-issue-vancouver/
- `publish_jspaint_portrait.py`: post 12870,
  https://kriskrug.co/2026/09/27/claude-painted-my-portrait-ms-paint/

## Root fossils (deleted 2026-08-22)

`customize-for-kriskrug.sh` (spent bc-ai → kk tree rewrite) and
`monitor-agents.sh` (decommissioned auto-implement swarm poller) were deleted
from the repo root after KK approved. Recover from git history if needed:
`21e9463`.

## Left in place on purpose

- `scripts/notion-to-wp/publish_context_creators.py` — public readback is 404;
  repo evidence is WP draft 12404 with an open fact-check, not a live post.
- `scripts/notion-to-wp/sync_futureproof_polish_v2.py` and
  `verify_futureproof_polish_v2.py` — imported by
  `scripts/notion-to-wp/tests/test_sync_futureproof_polish_v2.py`.

## SEO backfill one-offs (archived 2026-11-12, #1226)

KK ruled on 2026-11-12 to archive these rather than port them to
`common.WPClient`. Both ran once in June 2026 against live posts and read
credentials straight from `scripts/notion-to-wp/.env`. Do not re-run them.

- `purge_meta_emdashes.py`: site-wide em dash purge of Jetpack SEO meta.
- `reassign_categories.py`: the #223 Misc category classifier.

The changed-file Ruff ratchet lints moved files, so the move also split their
one-line imports and statements and dropped two unused imports. The rest of
the AST is unchanged.

## Deleted 2026-12-08 (KK approved)

Ten spent one-shot writers and unreferenced helpers were deleted outright,
with the tests that imported them. Each one's job is done, and the old
`--restore` commands recorded under `backup/` would put July to September page
versions back over later redesigns, so they are no longer safe rollback paths.
The September stale-file scouts (now `docs/archive/audits/`) had listed most
of them as "verify-with-human".

- `og_snippet_deploy.py` (temporary OG snippet 12, now inactive) and its case in
  `test_machine_local_defaults.py`
- `body_h1_migration.py` (#353, closed 2026-07-24), its unit test and its two
  cases in `test_writer_safety_contract.py`
- `apply_north_house_journey.py`, `preview_north_house_journey.py` (#978,
  closed 2026-09-08), `test_north_house_journey.py` and
  `north_house_journey_browser.cjs`
- `add_sky_smoked_back_work_card.py` (#1042, applied 2026-09-20) and its test
- `stage_both_hands_power_cord.py`, `update_both_hands_power_cord.py`
  (post 12656, August) and their tests
- `update_publications_media_link.py` (page 1895, July) and its test
- `update_wp_draft_categories.py` (no callers since July)
- `category_coverage_audit.py` (no callers since June) and its test

Kept: `deploy_publications_tearsheet.py`, which is still the documented deploy
path for the Publications payload; `verify_wp_draft.py`, which a theme comment
cites; and the `apply_issue_*` writers, as decided on 2026-12-06.

Recover any of them with `git log --diff-filter=D -1 -- scripts/<file>` to find
the deletion commit, then `git show <commit>^:scripts/<file>`.

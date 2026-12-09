# Draft Post Staging (`content/drafts/`)

This directory is the Track A staging area for post and page draft packages before live WordPress writes.

## What goes here

Each draft folder is date-and-slug scoped:

- `YYYY-MM-DD-<slug>/`
- Typical artifacts:
  - `post.md`
  - `post.html`
  - `seo-meta.md`
  - `alt-text.md`
  - `internal-links.md`
  - `owned-distribution.md` (copy from [`docs/current-state/templates/owned-distribution-backlink-checklist.md`](../../docs/current-state/templates/owned-distribution-backlink-checklist.md) for substantial essays; fill after the canonical URL exists)
  - `images/` (when media exists)

This structure is created by the Notion publisher and then edited/reviewed by humans before publication.

Some published packages retain relative image references after their binaries were removed from the checkout. For those packages, consult the removal PR for the original Git paths before reusing an image. [First removal](https://github.com/WalksWithASwagger/kriskrug-wp/pull/558) · [Second removal](https://github.com/WalksWithASwagger/kriskrug-wp/pull/679)

## What does not count as published

Files in this directory are draft artifacts only. A folder existing here does not mean the post is live.

For live status, verify against WordPress directly:

```bash
curl -ILs https://kriskrug.co/<path>/ | sed -n '1,8p'
```

## Archive

Once a package's post or page is live and nothing still reads it, or it was superseded, move it to [`archive/`](archive/README.md) with `git mv` and add a row to that README. Publishing scripts never read `archive/`. The last sweep was December 9, 2026.

## Minimum safety steps before private WP draft creation

1. Run connector/local publisher `--dry-run` first.
2. Confirm the slug is a create-only target and the title is intentional.
3. Review excerpt/meta, categories/tags, and internal links.
4. Keep status as `draft`; do not publish from the first live run.
5. Confirm image rights + alt text quality, or keep the draft image-free.
6. Record the WP post ID and edit URL in the draft package.

## Minimum safety steps before live publish or update

1. KK has reviewed the WordPress draft.
2. Slug, title, excerpt/meta, categories/tags, links, and media are final.
3. Rollback/page-snapshot discipline from `docs/current-state/BACKUP_PLAN.md` is satisfied for the blast radius.

## Quick readiness checklist (per draft)

- [ ] No placeholder values (`TBD`, draft-status notes, editorial TODO blocks).
- [ ] `seo-meta.md` reflects final title/description intent.
- [ ] `internal-links.md` has intentional internal links (not empty by accident).
- [ ] Images are approved and suitable for live upload.
- [ ] Category mapping is intentional (not silent fallback to `Misc` unless deliberate).

## After a substantial essay is public

Copy [`docs/current-state/templates/owned-distribution-backlink-checklist.md`](../../docs/current-state/templates/owned-distribution-backlink-checklist.md) to `owned-distribution.md` in that draft folder. Record owned-channel posts (LinkedIn, newsletter, topic-relevant BC + AI / Futureproof), UTM URLs, partner asks, and 7 / 28 / 90 day GSC rows. Drafting the record is agent-safe. Posting, sending, outreach, and Search Console submission stay KK-gated. Do not treat a filled checklist as a live publish.

## Related docs

- [Notion publisher guide](../../scripts/notion-to-wp/README.md) and [local draft creation script](../../scripts/notion-to-wp/create_local_wp_draft.py)
- [SEO and indexing runbook](../../docs/current-state/SEO-INDEXING-RUNBOOK.md)
- Historical [May publishing plan](../../docs/current-state/archive/NEXT-PUBLISHING-PLAN-2026-05-18.md) and [draft backlog audit](../../docs/current-state/archive/POST-DRAFT-BACKLOG-AUDIT-2026-05-18.md)

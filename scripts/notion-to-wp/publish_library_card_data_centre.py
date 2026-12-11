#!/usr/bin/env python3
"""Stage "Deal Us In" (community compute, 2026-12-10)
as a WordPress post on kriskrug.co.

Dry-run by default. --execute creates the DRAFT; --update refreshes the
existing post's title, body, terms, excerpt and featured image without touching
its status. --publish flips the slug-verified post to publish (KK's explicit
go only). --offline skips the read-only media lookups so the block render can
be checked with no network.

Marker syntax in post.md (an image caption is the block's 2nd line, wrapped in
*...*):
  ## X / >>> X / ---     -> heading / pullquote / separator
  ![alt](media:ID)       -> reuse existing kriskrug.co media
  ![alt](file:NAME)      -> upload images/NAME (idempotent by stem)
  <!-- ... -->           -> dropped (editor notes)

images/ is gitignored. Before --execute it must hold the header image and the
two in-body uploads named in post.md; see the package README.
"""

import json
import pathlib
import re
import sys

from kk_notion_to_wp import WordPress, load_config
from wp_blocks import image, inline
from publish_common import (
    build_seo_meta,
    category_id,
    find_existing_post_by_slug,
    find_or_upload_media,
    parse_publish_argv,
    render_marker_blocks,
    standard_text_handlers,
    strip_frontmatter,
    verify_seo_meta_landed,
)

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
STAGE = (
    SCRIPT_DIR.parents[1]
    / "content"
    / "drafts"
    / "2026-12-10-a-library-card-for-the-data-centre"
)
IMAGES = STAGE / "images"
FLAGS = parse_publish_argv()
PUBLISH = "--publish" in sys.argv[1:]
OFFLINE = "--offline" in sys.argv[1:]
WRITE = FLAGS.write or PUBLISH

TITLE = "Deal Us In"
SLUG = "a-library-card-for-the-data-centre"
CATEGORY_IDS = [category_id("responsible-ai-policy")]
TAG_IDS = [
    1683,
    1704,
    289,
    1703,
    1731,
]  # both-hands-full, data-centres, vancouver, sovereign-ai, ai-policy
EXCERPT = (
    "What should BC get back from an AI data centre? My starting number is 20% of the "
    "compute, with a community compute centre in the building, open like a library. "
    "Whoever goes first gets the story."
)
SEO_META = build_seo_meta(
    "Deal Us In: What BC Should Get Back From AI Data Centres | Kris Krüg",
    "Kris Krüg on what BC should get back from AI data centres: a share of the compute, "
    "and a community compute centre with a front door, open like a library.",
)
HERO = (
    "deal-us-in-data-centre-hero.jpg",
    "Collage with the words Deal Us In, built from a real photograph of Kris Krüg "
    "speaking into a microphone and pointing up, with illustrated hands holding cards "
    "that show a lightning bolt, a salmon, a key, a computer chip, a house and a fist.",
)
EXPECTED_IMAGES = 4
EXPECTED_PULLQUOTES = 4
MIME_BY_SUFFIX = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".webp": "image/webp",
}

EM_DASH = "\u2014"

MEDIA_RE = re.compile(r"^!\[(.+?)\]\(media:(\d+)\)(?:\n\*(.+)\*)?$", re.S)
FILE_RE = re.compile(r"^!\[(.+?)\]\(file:([\w.-]+)\)(?:\n\*(.+)\*)?$", re.S)

raw = (STAGE / "post.md").read_text(encoding="utf-8")
body = strip_frontmatter(raw)
assert EM_DASH not in raw, "em dash in post.md"

cfg = load_config()
wp = WordPress(cfg.wp_base_url, cfg.wp_user, cfg.wp_app_password)
media_log = []


def existing_media(mid):
    if OFFLINE:
        return f"OFFLINE/media-{mid}"
    r = wp.s.get(
        f"{wp.base}/wp-json/wp/v2/media/{mid}",
        params={"_fields": "id,source_url"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["source_url"]


def upload(name, alt):
    path = IMAGES / name
    if WRITE and not path.is_file():
        sys.exit(f"[ABORT] missing image {path}. See the package README.")
    return find_or_upload_media(
        wp,
        path,
        alt,
        mime=MIME_BY_SUFFIX[path.suffix.lower()],
        write=WRITE,
        label=name,
        log=media_log,
    )


def image_block(_block, m, url_for):
    alt, ref, cap = m.group(1), m.group(2), m.group(3)
    assert '"' not in alt, f"double quote in alt text: {alt}"
    mid, url = url_for(ref, alt)
    return image(mid, url, alt, caption=inline(cap) if cap else None)


hero_id, hero_url = upload(*HERO)
out = render_marker_blocks(
    body,
    standard_text_handlers(h3=False, pullquote_marker=True)
    + [
        (lambda b: b.startswith("<!--"), lambda b, m: None),
        (
            MEDIA_RE,
            lambda b, m: image_block(
                b, m, lambda ref, alt: (int(ref), existing_media(ref))
            ),
        ),
        (FILE_RE, lambda b, m: image_block(b, m, lambda ref, alt: upload(ref, alt))),
    ],
)
content = "\n\n".join(out)
# inline() opens every non-kriskrug.co link in a new tab; an email link should not.
content = re.sub(
    r'(<a href="mailto:[^"]+") target="_blank" rel="noopener noreferrer"',
    r"\1",
    content,
)
(STAGE / "post.html").write_text(content, encoding="utf-8")

n_img = content.count("<!-- wp:image ")
n_pq = content.count("<!-- wp:pullquote -->")
assert (
    EM_DASH not in content
    and "media:" not in content
    and "file:" not in content
    and "](" not in content
)
assert "KK approved" not in content, "editor note leaked"
assert n_img == EXPECTED_IMAGES, (
    f"expected {EXPECTED_IMAGES} in-body images, got {n_img}"
)
assert n_pq == EXPECTED_PULLQUOTES, (
    f"expected {EXPECTED_PULLQUOTES} pullquotes, got {n_pq}"
)
print(
    f"[blocks] {len(out)} blocks | images={n_img} pullquotes={n_pq} "
    f"h2={content.count('<h2')} links={content.count('<a href=')}"
)
for line in media_log:
    print("   " + line)

if not WRITE:
    print(
        "\nDRY-RUN complete. --execute creates the draft; --update refreshes it; --publish goes live."
    )
    sys.exit(0)

existing = find_existing_post_by_slug(wp, SLUG)
if PUBLISH:
    if not existing:
        sys.exit(f"[ABORT] --publish but no post with slug {SLUG}.")
    post = wp.update_post(existing["id"], {"status": "publish"}, expected_slug=SLUG)
    pid = post["id"]
    expected_status = "publish"
    print(f"[post] PUBLISHED id={pid} link={post['link']}")
else:
    fields = {
        "title": TITLE,
        "content": content,
        "excerpt": EXCERPT,
        "categories": CATEGORY_IDS,
        "tags": TAG_IDS,
        "featured_media": hero_id,
        "meta": SEO_META,
    }
    if FLAGS.update:
        if not existing:
            sys.exit(
                f"[ABORT] --update but no post with slug {SLUG}. Run --execute first."
            )
        post = wp.update_post(existing["id"], fields, expected_slug=SLUG)
        expected_status = existing["status"]
        print(f"[post] UPDATED id={post['id']} status={post['status']}")
    else:
        if existing:
            sys.exit(
                f"[ABORT] slug {SLUG} already exists (id={existing['id']}). Use --update."
            )
        post = wp.create_post(
            {
                "slug": SLUG,
                "status": "draft",
                "author": cfg.wp_author_id,
                **fields,
            }
        )
        expected_status = "draft"
        print(f"[post] CREATED draft id={post['id']}")
    pid = post["id"]

v = wp.get_post(pid)
vc = v["content"]["raw"]
checks = {
    "slug": v["slug"] == SLUG,
    "status": v["status"] == expected_status,
    "featured": v.get("featured_media") == hero_id,
    "images": vc.count("<!-- wp:image ") == EXPECTED_IMAGES,
    "pullquotes": vc.count("<!-- wp:pullquote -->") == EXPECTED_PULLQUOTES,
    "no_em_dash": EM_DASH not in vc,
    "categories": sorted(v.get("categories") or []) == sorted(CATEGORY_IDS),
    "tags": sorted(v.get("tags") or []) == sorted(TAG_IDS),
}
# SEO meta is reported, not gated: WordPress drops these keys without an error
# whenever the plugin that registers them is off (see verify_seo_meta_landed).
seo_dropped = verify_seo_meta_landed(v.get("meta"), SEO_META)
(STAGE / "publish.log").write_text(
    f"id={pid} status={v['status']} link={v.get('link')}\nfeatured={hero_id} {hero_url}\n\nMEDIA:\n"
    + "\n".join(media_log)
    + "\n\nVERIFY:\n"
    + json.dumps(checks, indent=2)
    + f"\n\nSEO meta not stored: {seo_dropped or 'none'}\n",
    encoding="utf-8",
)
for k, ok in checks.items():
    print(f"  {'OK ' if ok else 'FAIL'} {k}")
if seo_dropped:
    print(f"  NOTE SEO meta not stored by WordPress: {seo_dropped}")
print(
    f"\nLINK:    {v.get('link')}\nPREVIEW: {wp.base}/?p={pid}&preview=true\n"
    f"EDIT:    {wp.base}/wp-admin/post.php?post={pid}&action=edit"
)
if not all(checks.values()):
    sys.exit(1)

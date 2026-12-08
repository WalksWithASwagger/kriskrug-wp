#!/usr/bin/env python3
"""Replace live post 12081, "The Cotton Underwear Problem", with the December 2026 rewrite.

KK called the December 3 post weak and approved a rewrite on 2026-12-08, on the
condition that it keeps links, photos and video. The package lives in
content/drafts/2026-05-25-cotton-underwear-paradox/.

The default run is offline: it renders post.md to post.html and prints the
payload summary. --check adds an authenticated, read-only preflight. --apply
writes, and needs KK's explicit go:

  python3 scripts/notion-to-wp/apply_cotton_underwear_rewrite.py
  python3 scripts/notion-to-wp/apply_cotton_underwear_rewrite.py --check
  python3 scripts/notion-to-wp/apply_cotton_underwear_rewrite.py --apply
  python3 scripts/notion-to-wp/apply_cotton_underwear_rewrite.py \
      --restore backup/cotton-underwear-rewrite/<snapshot>.json --apply

The write follows the 2026-05-15 incident rules. It checks the post id, slug,
status and title, and checks every reused media id against its expected file.
It writes a 0600 context=edit snapshot before the update (this site keeps no
revisions). It sends the update through WordPress.update_post, which verifies
the slug and encodes text for the cp1252 database. A fresh context=edit read
then verifies the result. Only the body, excerpt and SEO description change.
The slug, date, status, title, terms and featured image stay as they are.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

from cp1252_text import plain_meta_text, storable_payload  # noqa: E402
from publish_common import (  # noqa: E402
    render_marker_blocks,
    standard_text_handlers,
    strip_frontmatter,
)
from wp_blocks import image, inline  # noqa: E402

POST_ID = 12081
SLUG = "cotton-underwear-paradox"
TITLE = "The Cotton Underwear Problem"
PACKAGE = REPO_ROOT / "content" / "drafts" / "2026-05-25-cotton-underwear-paradox"
SNAPSHOT_DIR = REPO_ROOT / "backup" / "cotton-underwear-rewrite"

# Body approved and scheduled on 2026-12-02 (publish-gate.md, candidate SHA-256).
BASELINE_SHA256 = "8adea9cfcc009784873678b7e26d403c5f6bfd8c7385f7bc2fe76b3a94aa0def"
# Phrases only the old seven-page body carries; used if the live hash drifted.
BASELINE_MARKERS = ("<!--nextpage-->", "The tinsmith move", "cotton underwear paradox")

EXCERPT = (
    "Yes, I build with AI. Yes, I marched against AI data centres. The gotcha says "
    "I have to pick one. Here's why I won't, and where B.C.'s real fight over "
    "compute is happening right now."
)
SEO_DESCRIPTION = (
    "Kris Krüg on the hypocrisy gotcha, what abolitionists argued about cotton, "
    "and B.C.'s 800 MW fight over power for AI data centres."
)

# Every image the body reuses, with the file its media id must point at.
MEDIA = {
    12098: "https://kriskrug.co/wp-content/uploads/2026/05/01-vancouver-ai-data-centre-protest-editorial.jpg",
    12099: "https://kriskrug.co/wp-content/uploads/2026/05/02-clean-water-city-protest-editorial.jpg",
    12100: "https://kriskrug.co/wp-content/uploads/2026/05/03-engineers-against-data-centres-editorial.jpg",
    12101: "https://kriskrug.co/wp-content/uploads/2026/05/04-public-benefit-not-private-extraction-editorial.jpg",
    11918: "https://kriskrug.co/wp-content/uploads/2026/05/04-water-the-servers-last.png",
    11964: "https://kriskrug.co/wp-content/uploads/2026/05/7717-kk-on-the-bridge.jpg",
}

IMAGE_RE = re.compile(r"^!\[([^\]]*)\]\(media:(\d+)\)(?:\n\*(.+)\*)?$", re.S)
YOUTUBE_RE = re.compile(r"^(https://www\.youtube\.com/watch\?v=[\w-]+)(?:\n\*(.+)\*)?$", re.S)


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def image_block(_block: str, match: re.Match) -> str:
    alt, media_id, caption = match.group(1), int(match.group(2)), match.group(3)
    if media_id not in MEDIA:
        raise ValueError(f"media:{media_id} is not in the reviewed MEDIA allowlist")
    return image(
        media_id,
        MEDIA[media_id],
        html.escape(alt, quote=True),
        caption=inline(caption) if caption else None,
    )


def youtube_block(_block: str, match: re.Match) -> str:
    url, caption = match.group(1), match.group(2)
    figcap = (
        f'<figcaption class="wp-element-caption">{inline(caption)}</figcaption>'
        if caption
        else ""
    )
    attrs = json.dumps(
        {
            "url": url,
            "type": "video",
            "providerNameSlug": "youtube",
            "responsive": True,
            "className": "wp-embed-aspect-16-9 wp-has-aspect-ratio",
        },
        # WordPress re-serializes block attributes without spaces on save, so
        # anything else reads back as a mismatch and blocks --restore.
        separators=(",", ":"),
    )
    return (
        f"<!-- wp:embed {attrs} -->\n"
        '<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube '
        'wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">\n'
        f"{url}\n</div>{figcap}</figure>\n<!-- /wp:embed -->"
    )


def list_block(block: str, _match: object) -> str:
    items = "".join(
        f"<!-- wp:list-item -->\n<li>{inline(line[2:].strip())}</li>\n<!-- /wp:list-item -->"
        for line in block.split("\n")
    )
    return f'<!-- wp:list -->\n<ul class="wp-block-list">{items}</ul>\n<!-- /wp:list -->'


def is_list(block: str) -> bool:
    return all(line.startswith("- ") for line in block.split("\n"))


def render_body(post_md: Path = PACKAGE / "post.md") -> str:
    body = strip_frontmatter(post_md.read_text(encoding="utf-8"))
    handlers = [
        (IMAGE_RE, image_block),
        (YOUTUBE_RE, youtube_block),
        (is_list, list_block),
        *standard_text_handlers(h3=True),
    ]
    return "\n\n".join(render_marker_blocks(body, handlers)) + "\n"


def build_payload(content: str) -> dict:
    return {
        "content": content,
        "excerpt": EXCERPT,
        "meta": {
            "advanced_seo_description": plain_meta_text(SEO_DESCRIPTION, "SEO description")
        },
    }


def body_problems(content: str) -> list[str]:
    problems = []
    if "nextpage" in content:
        problems.append("body still has a page break")
    if "—" in content:
        problems.append("body has an em dash")
    if "[KK:" in content:
        problems.append("body has an unresolved [KK: ...] placeholder")
    ids = [int(m) for m in re.findall(r'class="wp-image-(\d+)"', content)]
    if sorted(ids) != sorted(MEDIA):
        problems.append(f"body images {ids} do not match MEDIA {sorted(MEDIA)}")
    if content.count("wp-block-embed-youtube") != 1:
        problems.append("body must carry exactly one YouTube embed")
    return problems


# --- live side -------------------------------------------------------------


def connect():
    from kk_notion_to_wp import WordPress, load_config

    cfg = load_config()
    if not cfg.has_wp_credentials:
        sys.exit("[ABORT] WordPress credentials unresolved.")
    return WordPress(cfg.wp_base_url, cfg.wp_user, cfg.wp_app_password)


def raw(field: object) -> str:
    return field.get("raw", "") if isinstance(field, dict) else (field or "")


def check_identity(live: dict) -> None:
    problems = []
    if live.get("id") != POST_ID:
        problems.append(f"id is {live.get('id')!r}")
    if live.get("slug") != SLUG:
        problems.append(f"slug is {live.get('slug')!r}")
    if live.get("status") != "publish":
        problems.append(f"status is {live.get('status')!r}")
    if html.unescape(raw(live.get("title"))).strip() != TITLE:
        problems.append(f"title is {raw(live.get('title'))!r}")
    if problems:
        sys.exit(f"[ABORT] post {POST_ID}: " + "; ".join(problems))


def check_media(wp) -> None:
    for media_id, expected in MEDIA.items():
        source = wp.get_media(media_id).get("source_url")
        if source != expected:
            sys.exit(f"[ABORT] media {media_id} is {source!r}, expected {expected!r}")
    print(f"[MEDIA] all {len(MEDIA)} media ids point at their expected files")


def live_state(live: dict, encoded: dict) -> str:
    """'applied', 'baseline' or 'drift' for the live body."""
    body = raw(live.get("content"))
    if body == encoded["content"]:
        return "applied"
    if sha256(body) == BASELINE_SHA256 or all(m in body for m in BASELINE_MARKERS):
        return "baseline"
    return "drift"


def write_snapshot(post: dict, label: str, stamp: str) -> Path:
    SNAPSHOT_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = SNAPSHOT_DIR / f"rest-post-{POST_ID}-{label}-{stamp}.json"
    serialized = json.dumps(post, indent=2, ensure_ascii=False) + "\n"
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
        handle.write(serialized)
        handle.flush()
        os.fsync(handle.fileno())
    if json.loads(path.read_text(encoding="utf-8")) != post:
        sys.exit(f"[ABORT] snapshot readback differs: {path}")
    print(f"[SNAPSHOT] {path}")
    return path


def verify(wp, expected: dict, before: dict) -> bool:
    after = wp.get_post(POST_ID)
    checks = {
        "content": raw(after.get("content")) == expected["content"],
        "excerpt": raw(after.get("excerpt")) == expected["excerpt"],
        "seo description": (after.get("meta") or {}).get("advanced_seo_description")
        == expected["meta"]["advanced_seo_description"],
        "slug": after.get("slug") == before.get("slug"),
        "status": after.get("status") == before.get("status"),
        "date": after.get("date_gmt") == before.get("date_gmt"),
        "featured image": after.get("featured_media") == before.get("featured_media"),
    }
    for name, ok in checks.items():
        print(f"[READBACK] {name}: {'ok' if ok else 'MISMATCH'}")
    return all(checks.values())


def apply(wp, encoded: dict, payload: dict, stamp: str) -> bool:
    live = wp.get_post(POST_ID)
    check_identity(live)
    state = live_state(live, encoded)
    if state == "applied":
        print("[SKIP] live body already equals the rewrite")
        return True
    if state == "drift":
        sys.exit("[ABORT] live body matches neither the Dec 2 baseline nor the rewrite")
    snapshot = write_snapshot(live, "before", stamp)
    again = wp.get_post(POST_ID)
    if again.get("modified_gmt") != live.get("modified_gmt"):
        sys.exit("[ABORT] post changed while the snapshot was written")
    wp.update_post(POST_ID, payload, expected_slug=SLUG)
    ok = verify(wp, encoded, live)
    print(
        "[ROLLBACK] python3 scripts/notion-to-wp/apply_cotton_underwear_rewrite.py "
        f"--restore {snapshot.relative_to(REPO_ROOT)} --apply"
    )
    return ok


def restore(wp, path: Path, encoded: dict, apply_it: bool, stamp: str) -> bool:
    snapshot = json.loads(path.read_text(encoding="utf-8"))
    if snapshot.get("id") != POST_ID or snapshot.get("slug") != SLUG:
        sys.exit(f"[ABORT] {path} is not a snapshot of post {POST_ID}")
    live = wp.get_post(POST_ID)
    check_identity(live)
    old = {
        "content": raw(snapshot.get("content")),
        "excerpt": raw(snapshot.get("excerpt")),
        "meta": {
            "advanced_seo_description": (snapshot.get("meta") or {}).get(
                "advanced_seo_description", ""
            )
        },
    }
    if raw(live.get("content")) == old["content"]:
        print("[SKIP] live body already equals the snapshot")
        return True
    if live_state(live, encoded) != "applied":
        sys.exit("[ABORT] live body is not the rewrite; refusing to overwrite drift")
    if not apply_it:
        print("[DRY RUN] restore validated; pass --apply to write")
        return True
    write_snapshot(live, "before-restore", stamp)
    wp.update_post(POST_ID, old, expected_slug=SLUG)
    return verify(wp, storable_payload(old), live)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="authenticated read-only preflight")
    parser.add_argument("--apply", action="store_true", help="write to WordPress (KK's go only)")
    parser.add_argument("--restore", type=Path, help="restore from a snapshot JSON")
    args = parser.parse_args()

    content = render_body()
    (PACKAGE / "post.html").write_text(content, encoding="utf-8")
    problems = body_problems(content)
    if problems:
        sys.exit("[ABORT] " + "; ".join(problems))
    payload = build_payload(content)
    encoded = storable_payload(payload)
    words = len(re.findall(r"[A-Za-z][\w'’-]*", re.sub(r"<[^>]+>", " ", content)))
    print(
        f"[RENDER] post.html: {len(content)} chars, about {words} words, "
        f"{len(MEDIA)} images, 1 video, sha256 {sha256(encoded['content'])}"
    )

    if not (args.check or args.apply or args.restore):
        print("[OFFLINE] no WordPress read or write. Use --check, then --apply after KK's go.")
        return 0

    wp = connect()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    if args.restore:
        return 0 if restore(wp, args.restore, encoded, args.apply, stamp) else 1

    live = wp.get_post(POST_ID)
    check_identity(live)
    check_media(wp)
    state = live_state(live, encoded)
    body = raw(live.get("content"))
    print(
        f"[LIVE] post {POST_ID} '{SLUG}' is {state}; body sha256 {sha256(body)} "
        f"({'matches' if sha256(body) == BASELINE_SHA256 else 'differs from'} the Dec 2 baseline), "
        f"modified {live.get('modified_gmt')}"
    )
    if not args.apply:
        print("[DRY RUN] preflight passed; no write. Pass --apply after KK's go.")
        return 0 if state != "drift" else 1
    return 0 if apply(wp, encoded, payload, stamp) else 1


if __name__ == "__main__":
    raise SystemExit(main())

from __future__ import annotations

import copy
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

import apply_cotton_underwear_rewrite as rewrite  # noqa: E402
from cp1252_text import storable_payload  # noqa: E402


def live_post(content: str, **overrides) -> dict:
    post = {
        "id": rewrite.POST_ID,
        "slug": rewrite.SLUG,
        "status": "publish",
        "title": {"raw": rewrite.TITLE},
        "content": {"raw": content},
        "excerpt": {"raw": "old excerpt"},
        "meta": {"advanced_seo_description": "old description"},
        "date_gmt": "2026-12-03T16:00:00",
        "modified_gmt": "2026-12-02T17:33:14",
        "featured_media": 12098,
    }
    post.update(overrides)
    return post


class FakeWordPress:
    """Holds one post; update_post applies the encoded payload like WordPress."""

    def __init__(self, post: dict):
        self.post = post
        self.updates: list[tuple[dict, str]] = []

    def get_post(self, post_id: int) -> dict:
        assert post_id == rewrite.POST_ID
        return copy.deepcopy(self.post)

    def get_media(self, media_id: int) -> dict:
        return {"source_url": rewrite.MEDIA[media_id]}

    def update_post(self, post_id: int, payload: dict, *, expected_slug: str) -> dict:
        assert post_id == rewrite.POST_ID
        body = storable_payload(payload)
        self.updates.append((body, expected_slug))
        self.post["content"] = {"raw": body["content"]}
        self.post["excerpt"] = {"raw": body["excerpt"]}
        self.post["meta"] = dict(body["meta"])
        self.post["modified_gmt"] = "2026-12-08T01:00:00"
        return copy.deepcopy(self.post)


OLD_BODY = "<!--nextpage-->\n<h2>The tinsmith move</h2>\n<p>the cotton underwear paradox</p>"


class RenderTests(unittest.TestCase):
    def test_body_renders_clean(self) -> None:
        content = rewrite.render_body()
        self.assertEqual(rewrite.body_problems(content), [])
        self.assertNotIn("nextpage", content)
        self.assertEqual(content.count("wp-block-embed-youtube"), 1)
        self.assertEqual(content.count("<!-- wp:heading -->"), 5)
        for media_id in rewrite.MEDIA:
            self.assertIn(f'class="wp-image-{media_id}"', content)

    def test_embed_attributes_match_wordpress_serialization(self) -> None:
        # WordPress saves block attributes as compact JSON. The live readback of
        # 2026-12-08 differed only by the spaces in this line.
        content = rewrite.render_body()
        self.assertIn('<!-- wp:embed {"url":"https://www.youtube.com/watch?v=Rh577CMmf60",', content)
        self.assertNotIn('{"url": ', content)

    def test_payload_is_storable_and_meta_fits(self) -> None:
        payload = rewrite.build_payload(rewrite.render_body())
        storable_payload(payload)
        self.assertLessEqual(len(rewrite.SEO_DESCRIPTION), 160)
        self.assertNotIn("—", rewrite.EXCERPT + rewrite.SEO_DESCRIPTION)

    def test_unknown_media_is_refused(self) -> None:
        match = rewrite.IMAGE_RE.match("![alt](media:1)")
        with self.assertRaises(ValueError):
            rewrite.image_block("", match)

    def test_body_problems_catch_page_breaks_and_placeholders(self) -> None:
        problems = rewrite.body_problems("<!--nextpage--> [KK: who?]")
        self.assertTrue(any("page break" in p for p in problems))
        self.assertTrue(any("placeholder" in p for p in problems))


class LiveTests(unittest.TestCase):
    def setUp(self) -> None:
        self.payload = rewrite.build_payload(rewrite.render_body())
        self.encoded = storable_payload(self.payload)
        self.tmp = tempfile.TemporaryDirectory()
        patcher = mock.patch.object(rewrite, "SNAPSHOT_DIR", Path(self.tmp.name) / "snaps")
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(self.tmp.cleanup)

    def test_live_state(self) -> None:
        self.assertEqual(rewrite.live_state(live_post(OLD_BODY), self.encoded), "baseline")
        self.assertEqual(
            rewrite.live_state(live_post(self.encoded["content"]), self.encoded), "applied"
        )
        self.assertEqual(rewrite.live_state(live_post("something else"), self.encoded), "drift")

    def test_identity_guard_refuses_wrong_slug(self) -> None:
        with self.assertRaises(SystemExit):
            rewrite.check_identity(live_post(OLD_BODY, slug="another-post"))
        with self.assertRaises(SystemExit):
            rewrite.check_identity(live_post(OLD_BODY, status="draft"))

    def test_apply_snapshots_then_updates_and_verifies(self) -> None:
        wp = FakeWordPress(live_post(OLD_BODY))
        with mock.patch.object(rewrite, "REPO_ROOT", Path(self.tmp.name)):
            ok = rewrite.apply(wp, self.encoded, self.payload, "20261208T000000Z")
        self.assertTrue(ok)
        self.assertEqual(len(wp.updates), 1)
        self.assertEqual(wp.updates[0][1], rewrite.SLUG)
        snaps = list((Path(self.tmp.name) / "snaps").glob("*.json"))
        self.assertEqual(len(snaps), 1)
        self.assertEqual(stat.S_IMODE(snaps[0].stat().st_mode), 0o600)
        self.assertIn("nextpage", snaps[0].read_text(encoding="utf-8"))

    def test_apply_refuses_drift(self) -> None:
        wp = FakeWordPress(live_post("unexpected body"))
        with self.assertRaises(SystemExit):
            rewrite.apply(wp, self.encoded, self.payload, "20261208T000000Z")
        self.assertEqual(wp.updates, [])

    def test_restore_round_trip(self) -> None:
        wp = FakeWordPress(live_post(OLD_BODY))
        with mock.patch.object(rewrite, "REPO_ROOT", Path(self.tmp.name)):
            rewrite.apply(wp, self.encoded, self.payload, "20261208T000000Z")
        snapshot = next((Path(self.tmp.name) / "snaps").glob("*before-2*.json"))
        ok = rewrite.restore(wp, snapshot, self.encoded, True, "20261208T010000Z")
        self.assertTrue(ok)
        self.assertEqual(wp.post["content"]["raw"], OLD_BODY)
        self.assertEqual(wp.post["meta"]["advanced_seo_description"], "old description")


if __name__ == "__main__":
    unittest.main()

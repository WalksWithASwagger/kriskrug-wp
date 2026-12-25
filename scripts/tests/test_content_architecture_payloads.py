import json
import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PACK = ROOT / "content/source-packs/content-architecture-2026"
PAYLOADS = PACK / "wp-payloads"

sys.path.insert(0, str(ROOT / "scripts"))
from content_architecture_deploy import retired_class_tokens, verify_public_markers  # noqa: E402


class ContentArchitecturePayloadTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.maps = [
            path for path in sorted(PAYLOADS.rglob("page-map.json")) if path.is_file()
        ]
        cls.mapped_pages = []
        for path in cls.maps:
            page_map = json.loads(path.read_text(encoding="utf-8"))
            for name, page in page_map.items():
                cls.mapped_pages.append((path.parent, name, page))

    def test_all_mapped_payloads_exist(self):
        self.assertTrue(self.maps, "no content architecture page maps found")
        for payload_dir, _name, page in self.mapped_pages:
            self.assertTrue((payload_dir / page["payload"]).exists(), page["payload"])
            self.assertNotIn("title", page)

    def test_payloads_have_required_readback_markers(self):
        for payload_dir, name, page in self.mapped_pages:
            html = (payload_dir / page["payload"]).read_text(encoding="utf-8")
            for marker in page["markers"]:
                self.assertIn(marker, html, f"{name} missing marker {marker!r}")

    def test_payloads_do_not_reintroduce_retired_page_css_systems(self):
        page_ids = {
            directory / page["payload"]: page["id"]
            for directory, _name, page in self.mapped_pages
        }
        for path in PAYLOADS.rglob("*.html"):
            html = path.read_text(encoding="utf-8")
            bad = retired_class_tokens(html, page_id=page_ids.get(path))
            self.assertEqual([], bad, f"{path.name} retired classes: {bad}")

    def test_public_check_accepts_the_cdn_copy_of_an_upload_only(self):
        brief = "https://kriskrug.co/wp-content/uploads/2026/11/brief.pdf"
        markers = ["Both things are true.", brief]
        page = '<p>Both things are true.</p><a href="{}">Brief</a>'.format

        self.assertEqual([], verify_public_markers(page(brief), markers))
        self.assertEqual(
            [], verify_public_markers(page(brief.replace("kriskrug.co", "s5102.pcdn.co")), markers)
        )
        for wrong in (
            "https://example.com/wp-content/uploads/2026/11/brief.pdf",
            "https://s5102.pcdn.co/wp-content/uploads/2026/11/other.pdf",
        ):
            self.assertEqual([brief], verify_public_markers(page(wrong), markers))
        self.assertEqual(["Both things are true."], verify_public_markers(f'<a href="{brief}">', markers))

    def test_testimonials_class_allowance_is_limited_to_page_2409(self):
        html = '<div class="kk-testimonials kk-test-reader kk-publications-card"></div>'
        self.assertEqual(["kk-publications-card"], retired_class_tokens(html, page_id=2409))
        self.assertEqual(
            ["kk-testimonials", "kk-test-reader", "kk-publications-card"],
            retired_class_tokens(html, page_id=2250),
        )

    # These page payloads use inline CSS scoped to their own markup.
    STYLE_ALLOWED = {"speaking.html", "testimonials.html", "work.html"}

    def test_work_inline_css_is_scoped_to_work_page(self):
        html = (PAYLOADS / "work.html").read_text(encoding="utf-8")
        styles = re.findall(r"<style>(.*?)</style>", html, re.DOTALL)
        self.assertEqual(1, len(styles))
        selectors = re.findall(r"([^{}]+)\{[^{}]*\}", styles[0])
        self.assertTrue(selectors)
        for selector_list in selectors:
            for selector in selector_list.split(","):
                self.assertRegex(
                    selector.strip(),
                    r"^(?:\.work-editorial|body\.aurora-theme\.page-id-2672 #aurora-main)(?:\s|:|$)",
                )

    def test_about_offers_the_keynote_excerpt_and_a_text_alternative(self):
        about = (PAYLOADS / "about.html").read_text(encoding="utf-8")
        workshop = next(
            article
            for article in re.findall(r"<article>.*?</article>", about, re.DOTALL)
            if "Keynotes &amp; workshops" in article
        )
        self.assertEqual(
            re.findall(r'href="([^"]+)"', workshop),
            [
                "https://kriskrug.co/speaking/",
                "https://www.youtube.com/watch?v=-c7mgY2aSgM&amp;t=245s",
                "https://kriskrug.co/2026/11/24/both-things-are-true/",
            ],
        )
        self.assertIn("4:05", workshop)
        self.assertIn("LaSalle", workshop)
        self.assertNotIn("<iframe", workshop)

    def test_speaking_preserves_direct_recordings_without_eager_player(self):
        html = (PAYLOADS / "speaking.html").read_text(encoding="utf-8")
        self.assertNotIn("<iframe", html)
        self.assertIn('href="https://www.youtube.com/watch?v=hYT-hsml_ds"', html)
        self.assertIn('href="https://www.youtube.com/watch?v=-c7mgY2aSgM&amp;t=11s"', html)
        self.assertEqual(6, html.count('<article class="speaking-talk"'))

    def test_speaking_recent_appearances_are_dated_text_links(self):
        html = (PAYLOADS / "speaking.html").read_text(encoding="utf-8")
        appearances = re.findall(
            r'<article class="speaking-november-proof">.*?</article>', html, re.DOTALL
        )
        self.assertEqual(
            [
                (
                    re.search(r'<p class="speaking-label">([^<]+)</p>', article).group(1),
                    *re.findall(r'href="([^"]+)"', article),
                )
                for article in appearances
            ],
            [
                (
                    "Prompt Victoria · November 5, 2026",
                    "https://promptvictoria.ca/session/field-notes-from-the-rooms-where-ai-gets-real/",
                ),
                (
                    "Alberta Magazine Publishers Association · November 23, 2026",
                    "https://kriskrug.co/2026/11/23/ai-for-magazines-without-losing-the-plot/",
                ),
                (
                    "Vancouver AI · November 25, 2026",
                    "https://bc-ai.ca/events/2026-11-25-vancouver-ai-community-meetup#i-spent-the-afternoon-at-city-hall",
                ),
                (
                    "Vancouver AI · December 16, 2026",
                    "https://bc-ai.ca/events/2026-12-16-vancouver-ai-community-meetup",
                ),
            ],
        )
        for article in appearances:
            self.assertNotRegex(article, r"<(?:img|video|iframe|figure)\b")
        for article in appearances[2:]:
            self.assertIn("I hosted", article)

    def test_speaking_booking_actions_open_the_talk_inquiry(self):
        speaking = (PAYLOADS / "speaking.html").read_text(encoding="utf-8")
        contact = (PAYLOADS / "contact.html").read_text(encoding="utf-8")
        fragment = "talk-workshop-inquiry"
        self.assertEqual(1, contact.count(f'<summary id="{fragment}">'))
        self.assertIn("subject=Talk%20or%20workshop", contact)
        self.assertIn("subject=Keynote+or+workshop+inquiry", speaking)

        links = re.findall(r'<a\b[^>]*\bhref="(/contact/#[^"]+)"[^>]*>\s*([^<]+)', speaking)
        direct = f"/contact/#{fragment}"
        self.assertCountEqual(
            [(href, label.strip()) for href, label in links],
            [
                (direct, "Send a booking inquiry"),
                (direct, "Send a booking inquiry"),
                (direct, "Send a booking inquiry"),
                (direct, "Ask about Both Hands Full"),
                (direct, "Ask about this talk"),
                (direct, "Ask about this talk"),
                (direct, "Ask about this talk"),
                (direct, "Start a booking conversation"),
                ("/contact/#inquiries", "More ways to get in touch"),
            ],
        )

    def test_payloads_are_body_only_and_public_safe(self):
        forbidden_fragments = (
            "<h1",
            "</h1>",
            "<style",
            "notion.so",
            "notionusercontent",
            "wp-json/wp/v2",
            "authorization",
            "bearer ",
            "wp_app_password",
            "wp_user",
        )
        for path in PAYLOADS.rglob("*.html"):
            html = path.read_text(encoding="utf-8")
            lowered = html.lower()
            for fragment in forbidden_fragments:
                if fragment == "<style" and (
                    path.name in self.STYLE_ALLOWED
                    or path.parent == PAYLOADS and path.name in self.SCOPED_PAGE_STYLES
                ):
                    continue
                self.assertNotIn(fragment, lowered, f"{path.name} contains {fragment}")

    SCOPED_PAGE_STYLES = {
        "about.html": 1208,
        "contact.html": 2418,
        "motleykrug-podcast.html": 2828,
        "photography.html": 12013,
        "services.html": 2666,
    }

    def test_inline_styles_are_scoped_to_their_wordpress_pages(self):
        page_ids = {
            directory / page["payload"]: page["id"]
            for directory, _name, page in self.mapped_pages
        }
        for filename, page_id in self.SCOPED_PAGE_STYLES.items():
            path = PAYLOADS / filename
            self.assertEqual(page_id, page_ids[path])
            html = path.read_text(encoding="utf-8")
            styles = re.findall(r"<style>(.*?)</style>", html, re.DOTALL)
            self.assertEqual(1, len(styles), filename)
            self.assertNotIn("/wp-content/uploads/showpiece-review/", html)
            css = re.sub(r"/\*.*?\*/", "", styles[0], flags=re.DOTALL)
            if filename == "photography.html":
                css = re.sub(
                    r"@keyframes photo-enter\s*\{\s*from\s*\{[^{}]+\}\s*to\s*\{[^{}]+\}\s*\}",
                    "",
                    css,
                )
            self.assertNotIn("@import", css)
            selectors = re.findall(r"(?:^|(?<=[{}]))\s*([^{}]+?)\s*\{", css)
            self.assertTrue(selectors, filename)
            scope = f"body.aurora-theme.page-id-{page_id} #aurora-main"
            for selector_list in selectors:
                if selector_list.startswith("@media "):
                    continue
                for selector in re.split(r",\s*(?![^()]*\))", selector_list):
                    self.assertRegex(selector.strip(), rf"^{re.escape(scope)}(?:[\s.:]|$)", filename)

    def test_contact_preserves_existing_email_path(self):
        html = (PAYLOADS / "contact.html").read_text(encoding="utf-8")
        self.assertIn("mailto:feelmoreplants@gmail.com", html)
        self.assertIn('href="mailto:feelmoreplants@gmail.com">Email Kris</a>', html)

    def test_work_payloads_include_the_sky_smoked_back(self):
        paths = (
            PAYLOADS / "work.html",
            ROOT / "content/source-packs/keynotes-2026/wp-payloads/work.html",
        )
        for path in paths:
            html = path.read_text(encoding="utf-8")
            self.assertEqual(1, html.count('href="https://lightningstrike.org/"'), path)
            self.assertIn("The Sky Smoked Back", html, path)

    def test_work_index_lists_tidepool_and_supercluster_after_unofficial_city(self):
        # Only the content-architecture payload deploys to page 2672; the
        # keynotes-2026 copy diverges on purpose (#1212).
        html = (PAYLOADS / "work.html").read_text(encoding="utf-8")
        hrefs = (
            'href="https://unofficial.city/"',
            'href="https://tidepool.ing/"',
            'href="https://littlesupercluster.com/"',
        )
        for href in hrefs:
            self.assertEqual(1, html.count(href), href)
        positions = [html.index(href) for href in hrefs]
        self.assertEqual(sorted(positions), positions)


if __name__ == "__main__":
    unittest.main()

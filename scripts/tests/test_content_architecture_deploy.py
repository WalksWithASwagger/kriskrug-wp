"""Offline tests for the write path of scripts/content_architecture_deploy.py.

WordPress and its public page are one in-memory fake. No network, no credentials.
"""

import http.client
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import content_architecture_deploy as cad  # noqa: E402

URL = "https://kriskrug.co/speaking/"
BRIEF = "https://kriskrug.co/wp-content/uploads/2026/11/brief.pdf"
CDN_BRIEF = BRIEF.replace("kriskrug.co", "s5102.pcdn.co")
MARKERS = ["Both things are true.", BRIEF]
OLD = f'<p>Both things are true.</p><a href="{BRIEF}">Old brief link</a>\n'
NEW = f'<p>Both things are true.</p><a href="{BRIEF}">New brief link</a>\n'


class FakeSite:
    """Caches each public address on first request, and rewrites upload links to the CDN."""

    def __init__(self):
        self.raw = OLD
        self.writes = []
        self.write_attempts = 0
        self.cache = {URL: self.render()}
        self.save = lambda content: content
        self.status = "publish"
        self.write_error = None
        self.restore_error = None
        self.public_error = None
        self.readback_error = None
        self.public_change = lambda html: html

    def render(self):
        return self.raw.replace(BRIEF, CDN_BRIEF)

    def get(self, path, *, params=None):
        if self.readback_error and len(self.writes) == 1:
            raise self.readback_error
        status = self.status if len(self.writes) == 1 else "publish"
        return {"id": 1887, "slug": "speaking", "status": status, "content": {"raw": self.raw}}

    def post(self, path, payload):
        self.write_attempts += 1
        error = self.restore_error if self.writes else self.write_error
        if error:
            raise error
        self.writes.append(payload["content"])
        self.raw = self.save(payload["content"])

    def urlopen(self, request, timeout):
        if request.full_url.endswith(".pdf"):
            return io.BytesIO(b"%PDF-1.7")
        if self.writes and self.public_error:
            raise self.public_error
        html = self.cache.setdefault(request.full_url, self.render())
        return io.BytesIO((self.public_change(html) if self.writes else html).encode("utf-8"))


class DeployWriteTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.site = FakeSite()
        self.stderr = io.StringIO()
        page = {
            "id": 1887,
            "slug": "speaking",
            "url": URL,
            "payload": "speaking.html",
            "markers": MARKERS,
        }
        (self.root / "speaking.html").write_text(NEW, encoding="utf-8")
        (self.root / "page-map.json").write_text(json.dumps({"speaking": page}), encoding="utf-8")

    def deploy(self, *options):
        argv = ["content_architecture_deploy.py", *(options or ("--execute", "--snapshot-dir", "run/snapshots"))]
        with (
            mock.patch.object(cad, "REPO_ROOT", self.root),
            mock.patch.object(cad, "PAGE_MAP_PATH", self.root / "page-map.json"),
            mock.patch.object(cad.WPClient, "from_env", return_value=self.site),
            mock.patch.object(cad.urllib.request, "urlopen", self.site.urlopen),
            mock.patch.object(sys, "argv", argv),
            redirect_stdout(io.StringIO()),
            redirect_stderr(self.stderr),
        ):
            cad.main()

    def assert_rolled_back(self, reason):
        with self.assertRaisesRegex(SystemExit, f"restored: .*{reason}"):
            self.deploy()
        self.assertEqual([NEW, OLD], self.site.writes)
        self.assertEqual(OLD, self.site.raw)
        self.assertFalse((self.root / "run/deploy-report.json").exists())

    def test_good_write_stays_live_and_snapshots_show_it(self):
        self.deploy()
        self.assertEqual([NEW], self.site.writes)
        snapshots = self.root / "run/snapshots"
        before = (snapshots / "page-1887-speaking-before.html").read_text(encoding="utf-8")
        after = (snapshots / "page-1887-speaking-after.html").read_text(encoding="utf-8")
        self.assertIn("Old brief link", before)
        self.assertIn("New brief link", after)
        self.assertIn(CDN_BRIEF, after)
        self.assertEqual({URL}, {address.split("?")[0] for address in self.site.cache})

    def test_public_page_without_a_marker_rolls_back(self):
        self.site.public_change = lambda html: html.replace("Both things are true.", "")
        self.assert_rolled_back("public HTML missing markers")

    def test_public_page_with_the_wrong_file_rolls_back(self):
        self.site.public_change = lambda html: html.replace("brief.pdf", "other.pdf")
        self.assert_rolled_back("public HTML missing markers")

    def test_public_page_error_rolls_back(self):
        for error in (
            HTTPError(URL, 500, "Server Error", {}, None),
            TimeoutError("timed out"),
            http.client.IncompleteRead(b""),
            KeyboardInterrupt(),
        ):
            with self.subTest(error=error):
                self.site = FakeSite()
                self.site.public_error = error
                self.assert_rolled_back(type(error).__name__)

    def test_readback_error_rolls_back(self):
        self.site.readback_error = RuntimeError("readback refused")
        self.assert_rolled_back("readback refused")

    def test_page_that_is_no_longer_published_rolls_back(self):
        self.site.status = "draft"
        self.assert_rolled_back("got 'draft'")

    def test_saved_content_that_differs_from_the_payload_rolls_back(self):
        changes = {
            "write ignored": lambda content: OLD,
            "upload address changed": lambda content: content.replace(BRIEF, CDN_BRIEF),
            "text dropped": lambda content: content.replace("New brief link", ""),
        }
        for name, change in changes.items():
            with self.subTest(name):
                self.site = FakeSite()
                self.site.save = lambda content, change=change: change(content) if content == NEW else content
                self.assert_rolled_back("saved content differs")

    def test_failed_restore_prints_a_command_that_restores_the_old_version(self):
        self.site.public_error = TimeoutError("timed out")
        self.site.restore_error = RuntimeError("site down")
        with self.assertRaisesRegex(RuntimeError, "site down"):
            self.deploy()
        self.assertEqual(NEW, self.site.raw)
        message = self.stderr.getvalue()
        self.assertIn("timed out", message)
        self.assertIn("may still be live", message)

        self.site.restore_error = None
        self.deploy(*message.splitlines()[-1].split())
        self.assertEqual(OLD, self.site.raw)

    def test_failed_write_is_not_followed_by_another_write(self):
        self.site.write_error = RuntimeError("write refused")
        with self.assertRaisesRegex(RuntimeError, "write refused"):
            self.deploy()
        self.assertEqual(1, self.site.write_attempts)


class PublicMarkerTests(unittest.TestCase):
    def test_only_the_cdn_copy_of_the_same_upload_counts(self):
        page = '<p>Both things are true.</p><a href="{}">Brief</a>'.format
        for link in (BRIEF, CDN_BRIEF):
            self.assertEqual([], cad.verify_public_markers(page(link), MARKERS))
        for wrong in (
            BRIEF.replace("kriskrug.co", "example.com"),
            CDN_BRIEF.replace("brief.pdf", "other.pdf"),
        ):
            self.assertEqual([BRIEF], cad.verify_public_markers(page(wrong), MARKERS))


if __name__ == "__main__":
    unittest.main()

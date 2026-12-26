#!/usr/bin/env python3
"""Snapshot-gated WordPress page deploy for the content architecture source pack."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import http.client
import json
import re
import sys
import time
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import urldefrag, urljoin, urlsplit

from common import REPO_ROOT, WPClient


PACK_DIR = REPO_ROOT / "content/source-packs/content-architecture-2026"
PAYLOAD_DIR = PACK_DIR / "wp-payloads"
PAGE_MAP_PATH = PAYLOAD_DIR / "page-map.json"
SUPERSEDED_PACK = PACK_DIR / "issue-480-retire-inline-css"
SNAPSHOT_FIELDS = "id,slug,status,title,content,excerpt,meta,modified,link"
SITE_UPLOADS = "https://kriskrug.co/wp-content/uploads/"
CDN_UPLOADS = "https://s5102.pcdn.co/wp-content/uploads/"
RETIRED_CLASS_PREFIXES = ("kk-", "kkp-", "kkx-", "kk-services-", "kk-publications-")
# Stands in for the URL of a file that is not in the media library yet.
PENDING_UPLOAD = "PENDING-UPLOAD:"
OWN_HOSTS = {"kriskrug.co", "www.kriskrug.co"}


def repo_path(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else REPO_ROOT / path


def is_superseded(map_path: Path) -> bool:
    return SUPERSEDED_PACK.resolve() in map_path.resolve().parents


def load_page_map(path: Path) -> dict[str, dict[str, Any]]:
    return json.loads(path.read_text(encoding="utf-8"))


def normalize_body(value: str) -> str:
    return value.strip() + "\n"


def read_payload(page: dict[str, Any], payload_dir: Path) -> str:
    return normalize_body((payload_dir / page["payload"]).read_text(encoding="utf-8"))


def safe_name(value: str) -> str:
    return re.sub(r"[^a-z0-9-]+", "-", value.lower()).strip("-")


def fetch_public_html(url: str) -> str:
    # The host caches each address, so a plain request can return the page from before the write.
    uncached = f"{url}?deploycheck={time.time_ns()}"
    req = urllib.request.Request(uncached, headers={"User-Agent": "kriskrug-content-architecture/1.0"})
    with urllib.request.urlopen(req, timeout=40) as resp:
        return resp.read().decode("utf-8", errors="replace")


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def parity_verdict(live_raw: str, payload: str) -> dict[str, Any]:
    """Compare live content.raw with a payload after the deploy's own normalization.

    Deltas are payload minus live: what a deploy of this payload would change.
    """
    live = normalize_body(live_raw)
    verdict: dict[str, Any] = {
        "verdict": "match" if live == payload else "DRIFT",
        "live_sha256": sha256_text(live),
        "payload_sha256": sha256_text(payload),
        "live_bytes": len(live.encode("utf-8")),
        "payload_bytes": len(payload.encode("utf-8")),
    }
    if verdict["verdict"] == "DRIFT":
        live_lines = live.splitlines()
        payload_lines = payload.splitlines()
        first_diff = next(
            (n for n, (a, b) in enumerate(zip(live_lines, payload_lines), start=1) if a != b),
            min(len(live_lines), len(payload_lines)) + 1,
        )
        verdict.update(
            byte_delta=verdict["payload_bytes"] - verdict["live_bytes"],
            line_delta=len(payload_lines) - len(live_lines),
            first_diff_line=first_diff,
        )
    return verdict


def describe_verdict(verdict: dict[str, Any]) -> str:
    if verdict["verdict"] == "match":
        return f"match sha256={verdict['live_sha256'][:12]}"
    return (
        f"DRIFT bytes={verdict['byte_delta']:+d} lines={verdict['line_delta']:+d} "
        f"first_diff_line={verdict['first_diff_line']} "
        f"live_sha256={verdict['live_sha256'][:12]} payload_sha256={verdict['payload_sha256'][:12]}"
    )


def write_text(path: Path, value: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value, encoding="utf-8")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def verify_target(actual: dict[str, Any], expected: dict[str, Any]) -> None:
    failures = []
    for field in ("id", "slug"):
        if actual.get(field) != expected[field]:
            failures.append(f"{field}: expected {expected[field]!r}, got {actual.get(field)!r}")
    if actual.get("status") != "publish":
        failures.append(f"status: expected 'publish', got {actual.get('status')!r}")
    if failures:
        raise RuntimeError("; ".join(failures))


def verify_markers(raw: str, markers: list[str]) -> list[str]:
    return [marker for marker in markers if marker not in raw]


def verify_public_markers(public_html: str, markers: list[str]) -> list[str]:
    # The host rewrites upload URLs to its CDN on public pages but not in content.raw.
    return verify_markers(public_html.replace(CDN_UPLOADS, SITE_UPLOADS), markers)


def retired_class_tokens(raw: str, *, page_id: int | None = None) -> list[str]:
    bad: list[str] = []
    for class_attr in re.findall(r'class=["\']([^"\']+)["\']', raw):
        bad.extend(
            token
            for token in class_attr.split()
            if token.startswith(RETIRED_CLASS_PREFIXES)
            and not (page_id == 2409 and (token == "kk-testimonials" or token.startswith("kk-test-")))
        )
    return bad


def verify_safe_raw(raw: str, markers: list[str], *, page_id: int | None = None) -> list[str]:
    failures = []
    missing = verify_markers(raw, markers)
    if missing:
        failures.append(f"missing markers: {missing}")
    legacy = retired_class_tokens(raw, page_id=page_id)
    if legacy:
        failures.append(f"retired classes: {legacy}")
    if re.search(r"<h1\b", raw, flags=re.IGNORECASE):
        failures.append("body h1 detected")
    pending = re.findall(rf"{PENDING_UPLOAD}[^\s\"'<]*", raw)
    if pending:
        failures.append(f"links to files not uploaded yet: {pending}")
    return failures


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.links.extend(value for name, value in attrs if name in {"href", "src"} and value)


def own_pdf_urls(raw: str, page_url: str) -> list[str]:
    collector = LinkCollector()
    collector.feed(raw)
    urls = set()
    for link in collector.links:
        try:
            url = urldefrag(urljoin(page_url, link.strip())).url
            parts = urlsplit(url)
        except ValueError as exc:
            raise SystemExit(f"{page_url} payload has a malformed link {link!r}: {exc}") from None
        if parts.hostname in OWN_HOSTS and parts.path.lower().endswith(".pdf"):
            urls.add(url)
    return sorted(urls)


def dead_pdf_links(raw: str, page_url: str) -> list[str]:
    """Own-site PDF links that do not serve a PDF to a logged-out visitor."""
    dead = []
    for url in own_pdf_urls(raw, page_url):
        req = urllib.request.Request(url, headers={"User-Agent": "kriskrug-content-architecture/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=40) as resp:
                is_pdf = resp.read(5) == b"%PDF-"
        except (OSError, http.client.HTTPException, ValueError):
            is_pdf = False
        if not is_pdf:
            dead.append(url)
    return dead


def snapshot_page(
    wp: WPClient,
    page_key: str,
    page: dict[str, Any],
    snapshot_dir: Path,
    suffix: str,
) -> dict[str, str]:
    slug = safe_name(page["slug"])
    page_json = wp.get(
        f"pages/{page['id']}",
        params={"context": "edit", "_fields": SNAPSHOT_FIELDS},
    )
    verify_target(page_json, page)
    public_html = fetch_public_html(page["url"])

    json_path = snapshot_dir / f"page-{page['id']}-{slug}-{suffix}.json"
    html_path = snapshot_dir / f"page-{page['id']}-{slug}-{suffix}.html"
    write_json(json_path, page_json)
    write_text(html_path, public_html)
    return {
        "page": page_key,
        "json": str(json_path.relative_to(REPO_ROOT)),
        "html": str(html_path.relative_to(REPO_ROOT)),
        "json_sha256": sha256_text(json.dumps(page_json, sort_keys=True, ensure_ascii=False)),
        "html_sha256": sha256_text(public_html),
    }


def write_sha_file(snapshot_dir: Path, records: list[dict[str, str]]) -> None:
    lines = []
    for record in records:
        lines.append(f"{record['json_sha256']}  {record['json']}")
        lines.append(f"{record['html_sha256']}  {record['html']}")
    write_text(snapshot_dir / "sha256sums.txt", "\n".join(lines).rstrip() + "\n")


def selected_page_items(page_map: dict[str, dict[str, Any]], names: list[str]) -> list[tuple[str, dict[str, Any]]]:
    if not names:
        return list(page_map.items())
    unknown = [name for name in names if name not in page_map]
    if unknown:
        raise SystemExit(f"Unknown page key(s): {', '.join(unknown)}")
    return [(name, page_map[name]) for name in names]


def restore_page(wp: WPClient, page_key: str, page: dict[str, Any], snapshot_dir: Path) -> None:
    slug = safe_name(page["slug"])
    snapshot_path = snapshot_dir / f"page-{page['id']}-{slug}-before.json"
    if not snapshot_path.exists():
        raise SystemExit(f"Missing snapshot: {snapshot_path}")
    snapshot = json.loads(snapshot_path.read_text(encoding="utf-8"))
    verify_target(snapshot, page)
    raw = snapshot.get("content", {}).get("raw", "")
    if not raw:
        raise SystemExit(f"Snapshot has no content.raw: {snapshot_path}")
    wp.post(f"pages/{page['id']}", {"content": raw})
    readback = wp.get(f"pages/{page['id']}", params={"context": "edit", "_fields": SNAPSHOT_FIELDS})
    verify_target(readback, page)
    print(f"restored {page_key} page_id={page['id']} from {snapshot_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--map",
        default=str(PAGE_MAP_PATH.relative_to(REPO_ROOT)),
        help="Page map JSON path, relative to repo root or absolute.",
    )
    parser.add_argument("--execute", action="store_true", help="Apply payloads to live WordPress.")
    parser.add_argument("--page", action="append", default=[], help="Page key from page-map.json; repeatable.")
    parser.add_argument("--snapshot-dir", default="", help="Override snapshot output directory.")
    parser.add_argument("--restore", action="store_true", help="Restore selected page(s) from --snapshot-dir before snapshots.")
    args = parser.parse_args()

    map_path = repo_path(args.map)
    if is_superseded(map_path):
        raise SystemExit(f"refusing --map {args.map}: the issue-480 pack is superseded, do not apply (#1223)")
    payload_dir = map_path.parent
    page_map = load_page_map(map_path)
    items = selected_page_items(page_map, args.page)
    wp = WPClient.from_env()

    ts = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    snapshot_dir = (
        Path(args.snapshot_dir)
        if args.snapshot_dir
        else REPO_ROOT / "backup" / f"{ts}-content-architecture" / "page-snapshots"
    )
    if not snapshot_dir.is_absolute():
        snapshot_dir = REPO_ROOT / snapshot_dir

    if args.restore:
        if not args.snapshot_dir:
            raise SystemExit("--restore requires --snapshot-dir")
        for page_key, page in items:
            restore_page(wp, page_key, page, snapshot_dir)
        return

    # Check every selected payload first, so one that is not ready stops a multi-page run before any write.
    payloads: dict[str, str] = {}
    for page_key, page in items:
        payload = read_payload(page, payload_dir)
        failures = verify_safe_raw(payload, page["markers"], page_id=page["id"])
        dead = dead_pdf_links(payload, page["url"])
        if dead:
            failures.append(f"PDF links that do not serve a PDF: {dead}")
        if failures:
            raise SystemExit(f"{page_key} payload unsafe: {'; '.join(failures)}")
        payloads[page_key] = payload

    records: list[dict[str, str]] = []
    report: dict[str, Any] = {"snapshot_dir": str(snapshot_dir.relative_to(REPO_ROOT)), "pages": []}

    for page_key, page in items:
        payload = payloads[page_key]
        current = wp.get(
            f"pages/{page['id']}",
            params={"context": "edit", "_fields": SNAPSHOT_FIELDS},
        )
        verify_target(current, page)

        print(f"target ok: {page_key} id={page['id']} slug={page['slug']} payload={page['payload']}")
        parity = parity_verdict(current["content"]["raw"], payload)
        print(f"parity: {page_key} id={page['id']} {describe_verdict(parity)}")
        if not args.execute:
            report["pages"].append(
                {"page": page_key, "id": page["id"], "action": "dry-run", "parity": parity["verdict"]}
            )
            continue

        before = snapshot_page(wp, page_key, page, snapshot_dir, "before")
        records.append(before)

        wp.post(f"pages/{page['id']}", {"content": payload})
        try:
            readback = wp.get(
                f"pages/{page['id']}",
                params={"context": "edit", "_fields": SNAPSHOT_FIELDS},
            )
            verify_target(readback, page)
            saved = parity_verdict(readback["content"]["raw"], payload)
            if saved["verdict"] != "match":
                raise RuntimeError(f"saved content differs from the payload: {describe_verdict(saved)}")

            after = snapshot_page(wp, page_key, page, snapshot_dir, "after")
            after_html = (REPO_ROOT / after["html"]).read_text(encoding="utf-8")
            public_missing = verify_public_markers(after_html, page["markers"])
            if public_missing:
                raise RuntimeError(f"public HTML missing markers: {public_missing}")
        except (Exception, KeyboardInterrupt) as exc:
            print(
                f"{page_key} check failed after write: {exc!r}\n"
                "restoring the old version; if that fails too, the new one may still be live, so rerun with:\n"
                f"--restore --map {map_path} --snapshot-dir {snapshot_dir} --page {page_key}",
                file=sys.stderr,
            )
            restore_page(wp, page_key, page, snapshot_dir)
            raise SystemExit(f"{page_key} check failed after write; restored: {exc!r}") from exc
        records.append(after)
        report["pages"].append(
            {
                "page": page_key,
                "id": page["id"],
                "slug": page["slug"],
                "url": page["url"],
                "payload": page["payload"],
                "before": before,
                "after": after,
                "modified": readback.get("modified"),
            }
        )
        print(f"updated: {page_key} id={page['id']} url={page['url']}")

    if args.execute:
        write_sha_file(snapshot_dir, records)
        report_path = snapshot_dir.parent / "deploy-report.json"
        write_json(report_path, report)
        print(f"snapshot_dir={snapshot_dir.relative_to(REPO_ROOT)}")
        print(f"deploy_report={report_path.relative_to(REPO_ROOT)}")
    else:
        print(f"[dry-run] planned pages={len(items)}; no snapshots or writes created")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise

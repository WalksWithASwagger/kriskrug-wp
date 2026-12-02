#!/usr/bin/env python3
"""Shared env loading + WordPress REST client for kriskrug.co ops scripts.

Stdlib-only (urllib) so the standalone audit/publish scripts gain one consistent
client with zero new dependencies. The notion-to-wp package keeps its own
requests-based WordPress client (it does media upload and other package-specific
work); this module is for the urllib-based scripts under scripts/ that currently
hand-roll env loading and Basic-auth requests.
"""

from __future__ import annotations

import base64
import http.cookiejar
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from email.message import Message
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qsl, urlencode, urlsplit

try:  # optional; falls back to the simple parser when absent
    from dotenv import dotenv_values
except Exception:  # pragma: no cover - local fallback
    dotenv_values = None

REPO_ROOT = Path(__file__).resolve().parents[1]


def _optional_env_paths() -> tuple[Path, ...]:
    """Extra .env search paths. Prefer KKAI_ENV_PATH / NOTION_ENV_PATH over a hardcoded home dir."""
    paths: list[Path] = []
    for key in ("KKAI_ENV_PATH", "NOTION_ENV_PATH"):
        raw = os.environ.get(key)
        if raw:
            paths.append(Path(raw).expanduser())
    # Optional local-machine fallback; ignored when absent (cloud / other checkouts).
    paths.append(Path.home() / "Code" / "notion-local" / "kk-ai-ecosystem" / ".env")
    return tuple(paths)


DEFAULT_ENV_PATHS = (
    REPO_ROOT / "scripts" / "notion-to-wp" / ".env",
    *_optional_env_paths(),
)
DEFAULT_BASE_URL = "https://kriskrug.co"
_OVERRIDE_KEYS = (
    "WP_USER",
    "WP_APP_PASSWORD",
    "WP_API_USERNAME",
    "WP_API_PASSWORD",
    "WP_BASE_URL",
    "WP_AUTH_MODE",
)
# (user key, password key) per name family, in resolution order.
# ~/.agents/env/wordpress uses MCP names; REST scripts historically use WP_USER.
_WP_CREDENTIAL_PAIRS = (
    ("WP_USER", "WP_APP_PASSWORD"),
    ("WP_API_USERNAME", "WP_API_PASSWORD"),
)


def parse_simple_env(path: Path) -> dict[str, str]:
    """Parse a KEY=VALUE .env file, skipping comments/blanks and stripping quotes."""
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def load_env(
    path: Path | str | None = None, *, overlay_os: bool = True
) -> dict[str, str]:
    """Load .env values, preferring python-dotenv when installed.

    With no path, searches DEFAULT_ENV_PATHS and uses the first that exists.
    The WordPress settings in _OVERRIDE_KEYS are resolved as one unit by
    _resolve_wp_settings and returned under WP_USER / WP_APP_PASSWORD /
    WP_BASE_URL / WP_AUTH_MODE; every other key is returned as the file holds it.
    When overlay_os is True the process env is the first source and the file the
    second (so `varlock run --inject vars -- …` / Cursor Cloud secrets work
    without rewriting gitignored `.env` files). The pair resolves in this order:
    process WP_USER pair, process WP_API_* pair, file WP_USER pair, file
    WP_API_* pair, then nothing.
    """
    candidates = [Path(path)] if path else list(DEFAULT_ENV_PATHS)
    file_values: dict[str, str] = {}
    for candidate in candidates:
        if not candidate.exists():
            continue
        if dotenv_values is not None:
            file_values = {
                str(k): str(v)
                for k, v in dotenv_values(candidate).items()
                if k and v is not None
            }
        else:
            file_values = parse_simple_env(candidate)
        break
    sources = [file_values]
    if overlay_os:
        sources.insert(
            0, {key: os.environ[key] for key in _OVERRIDE_KEYS if key in os.environ}
        )
    values = {k: v for k, v in file_values.items() if k not in _OVERRIDE_KEYS}
    values.update(_resolve_wp_settings(sources))
    return values


def _setting(source: dict[str, str], key: str) -> str:
    """The stripped value of key; "" when it is missing or whitespace-only."""
    return (source.get(key) or "").strip()


def _wp_pair(source: dict[str, str]) -> tuple[str, str] | None:
    """(user, password) from the first name family holding both, else None."""
    for user_key, password_key in _WP_CREDENTIAL_PAIRS:
        user, password = _setting(source, user_key), _setting(source, password_key)
        if user and password:
            return user, password
    return None


def _resolve_wp_settings(sources: list[dict[str, str]]) -> dict[str, str]:
    """Resolve the WordPress credential as one unit from ordered sources.

    The first source and name family holding both a user and a password wins,
    and WP_BASE_URL comes from that same source or is left to the default.
    Halves are never combined across sources or families: a spliced pair can
    send one site's password to another site's URL. To aim a process pair at
    another site, set WP_BASE_URL in the process env too.

    WP_AUTH_MODE is the first one set. When it is "login", only the source that
    set it may supply the pair, because a wp-admin pair and an application
    password are not interchangeable.
    """
    resolved: dict[str, str] = {}
    candidates = sources
    for source in sources:
        auth_mode = _setting(source, "WP_AUTH_MODE")
        if auth_mode:
            resolved["WP_AUTH_MODE"] = auth_mode
            if auth_mode.lower() == "login":
                candidates = [source]
            break
    for source in candidates:
        pair = _wp_pair(source)
        if pair is None:
            continue
        resolved["WP_USER"], resolved["WP_APP_PASSWORD"] = pair
        base_url = _setting(source, "WP_BASE_URL")
        if base_url:
            resolved["WP_BASE_URL"] = base_url
        break
    return resolved


def apply_wp_credential_aliases(env: dict[str, str]) -> dict[str, str]:
    """Set WP_USER / WP_APP_PASSWORD from the first name family that holds both.

    A half pair is dropped, never completed from the other family.
    """
    values = dict(env)
    pair = _wp_pair(values)
    values.pop("WP_USER", None)
    values.pop("WP_APP_PASSWORD", None)
    if pair is not None:
        values["WP_USER"], values["WP_APP_PASSWORD"] = pair
    return values


def wp_process_credentials() -> tuple[str, str]:
    """Return (user, app_password) from process env, honouring the WP_API_* aliases.

    Returns ("", "") when neither name pair is complete. Callers that only gate on
    WP_USER miss credentials supplied under the MCP names, which is the common case
    for Varlock-resolved sessions.
    """
    user, app_password = _wp_pair(dict(os.environ)) or ("", "")
    return user, app_password.replace(" ", "")


def has_wp_process_credentials() -> bool:
    user, app_password = wp_process_credentials()
    return bool(user and app_password)


def wp_credentials(env: dict[str, str] | None = None) -> tuple[str, str, str]:
    """Return (base_url, user, normalized app_password). Raises if missing.

    env is treated as one source: the pair must be complete within one name family.
    """
    env = env if env is not None else load_env()
    pair = _wp_pair(env)
    if pair is None:
        message = (
            "WP_USER/WP_APP_PASSWORD (or WP_API_USERNAME/WP_API_PASSWORD) required, "
            "both halves from one source and one name pair"
        )
        if _setting(env, "WP_AUTH_MODE").lower() == "login":
            message += (
                "; with WP_AUTH_MODE=login they must be set in the same place "
                "as WP_AUTH_MODE (process env or the .env file)"
            )
        raise RuntimeError(message)
    user, app_password = pair
    base_url = _setting(env, "WP_BASE_URL") or DEFAULT_BASE_URL
    return base_url.rstrip("/"), user, app_password.replace(" ", "")


# cp1252_text lives in the publisher's directory. Appended, not inserted, so
# no module there can shadow one an importer of this file expects.
_PUBLISHER_DIR = str(REPO_ROOT / "scripts" / "notion-to-wp")
if _PUBLISHER_DIR not in sys.path:
    sys.path.append(_PUBLISHER_DIR)
from cp1252_text import UnstorableText, assert_storable  # noqa: E402

# HTTP methods that are safe to replay after a 5xx or lost response (#1036).
SAFE_METHODS = frozenset({"GET", "HEAD", "OPTIONS"})
# Methods whose body and query params WordPress can store as text (#1225).
STORING_METHODS = frozenset({"POST", "PUT", "PATCH"})


def _refuse_unstorable(method: str, url: str, payload: Any) -> None:
    """Raise UnstorableText if a write holds text kriskrug.co would store as "?".

    The database is cp1252 (#1225). This refuses rather than sending numeric
    references, because the deploy tools compare their readback with the
    payload file exactly.
    """
    target = urlsplit(url)
    try:
        assert_storable(payload)
        for name, value in parse_qsl(target.query, keep_blank_values=True):
            assert_storable(name, "query parameter name")
            assert_storable(value, f"query.{name}")
    except UnstorableText as exc:
        endpoint = target._replace(query="", fragment="").geturl()
        raise UnstorableText(
            f"WPClient refused to send {method} {endpoint}: {exc}. Fix the source text; see "
            "'Characters outside cp1252' in scripts/notion-to-wp/README.md."
        ) from None


class WPClient:
    """Minimal stdlib WordPress REST client with Basic or login-cookie auth."""

    def __init__(
        self,
        base_url: str,
        user: str,
        app_password: str,
        *,
        auth_mode: str = "basic",
        timeout: int = 40,
        retries: int = 2,
    ):
        self.base = base_url.rstrip("/")
        self.api = f"{self.base}/wp-json/wp/v2"
        self.user = user
        self.app_password = app_password
        self.auth_mode = auth_mode.lower()
        if self.auth_mode not in {"basic", "login"}:
            raise ValueError("WP_AUTH_MODE must be 'basic' or 'login'")
        token = base64.b64encode(f"{user}:{app_password}".encode()).decode()
        self._auth = f"Basic {token}"
        self._cookie_opener: urllib.request.OpenerDirector | None = None
        self._rest_nonce: str | None = None
        self.timeout = timeout
        self.retries = retries

    @classmethod
    def from_env(cls, path: Path | str | None = None, **kwargs) -> "WPClient":
        env = load_env(path)
        base_url, user, app_password = wp_credentials(env)
        auth_mode = env.get("WP_AUTH_MODE", "basic")
        return cls(base_url, user, app_password, auth_mode=auth_mode, **kwargs)

    def _url(self, path: str, params: dict | None) -> str:
        url = path if path.startswith("http") else f"{self.api}/{path.lstrip('/')}"
        if params:
            url = f"{url}{'&' if '?' in url else '?'}{urlencode(params)}"
        return url

    def _ensure_cookie_auth(self) -> str:
        if self._cookie_opener and self._rest_nonce:
            return self._rest_nonce

        jar = http.cookiejar.CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
        login_payload = urllib.parse.urlencode(
            {
                "log": self.user,
                "pwd": self.app_password,
                "wp-submit": "Log In",
                "redirect_to": f"{self.base}/wp-admin/profile.php",
                "testcookie": "1",
            }
        ).encode()
        login_req = urllib.request.Request(
            f"{self.base}/wp-login.php",
            data=login_payload,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            method="POST",
        )
        opener.open(login_req, timeout=self.timeout).read()
        profile_req = urllib.request.Request(f"{self.base}/wp-admin/profile.php")
        with opener.open(profile_req, timeout=self.timeout) as resp:
            profile_html = resp.read().decode(errors="replace")
        if "wp-login.php?action=logout" not in profile_html:
            raise RuntimeError("WordPress login did not produce an admin session")
        match = re.search(
            r"var\s+wpApiSettings\s*=\s*(\{.*?\});", profile_html, flags=re.S
        )
        if not match:
            raise RuntimeError("WordPress admin session did not expose wpApiSettings")
        settings = json.loads(match.group(1))
        nonce = settings.get("nonce")
        if not nonce:
            raise RuntimeError("WordPress admin session did not expose a REST nonce")
        self._cookie_opener = opener
        self._rest_nonce = str(nonce)
        return self._rest_nonce

    def _open(self, req: urllib.request.Request):
        if self.auth_mode == "login":
            assert self._cookie_opener is not None
            return self._cookie_opener.open(req, timeout=self.timeout)
        return urllib.request.urlopen(req, timeout=self.timeout)

    def request(
        self,
        method: str,
        path: str,
        payload: Any | None = None,
        *,
        params: dict | None = None,
    ) -> Any:
        """Issue a REST call; returns parsed JSON (or None for an empty body)."""
        return self._exchange(method, path, payload, params=params)[0]

    def _exchange(
        self,
        method: str,
        path: str,
        payload: Any | None = None,
        *,
        params: dict | None = None,
    ) -> tuple[Any, Message]:
        """Issue a REST call; returns (parsed JSON or None, response headers).

        4xx errors raise immediately (deterministic). For safe read methods
        (GET/HEAD/OPTIONS), 5xx and transient network errors are retried up to
        ``retries`` times before re-raising.

        Writes (POST/PUT/PATCH/DELETE) are attempted exactly once (#1036). A 5xx
        or lost response after a write is ambiguous: the server may already
        have applied it, so replaying could duplicate a create or overwrite a
        newer edit. The original error is re-raised with a note; the caller
        must read back and reconcile before deciding to write again. There is
        deliberately no replay opt-in here: a caller that needs one must own
        its own idempotency/identity check around a fresh request.

        A POST, PUT or PATCH whose body or query holds text the cp1252
        database cannot store raises UnstorableText before anything is sent,
        the cookie login included (#1225).
        """
        url = self._url(path, params)
        if method.upper() in STORING_METHODS:
            _refuse_unstorable(method.upper(), url, payload)
        data = json.dumps(payload).encode() if payload is not None else None
        headers = (
            {"X-WP-Nonce": self._ensure_cookie_auth()}
            if self.auth_mode == "login"
            else {"Authorization": self._auth}
        )
        if data is not None:
            headers["Content-Type"] = "application/json"
        safe = method.upper() in SAFE_METHODS
        attempts = self.retries + 1 if safe else 1
        last_err: Exception | None = None
        for attempt in range(attempts):
            req = urllib.request.Request(url, data=data, headers=headers, method=method)
            try:
                with self._open(req) as resp:
                    body = resp.read().decode()
                    return (json.loads(body) if body else None), resp.headers
            except HTTPError as err:
                if err.code < 500:
                    raise
                last_err = err
            except URLError as err:
                last_err = err
            if attempt < attempts - 1:
                time.sleep(0.5 * (attempt + 1))
        assert last_err is not None
        if not safe:
            last_err.add_note(
                f"WPClient: {method.upper()} {url} outcome is ambiguous and was "
                "not replayed; read back the target and reconcile before "
                "writing again."
            )
        raise last_err

    def get(self, path: str, *, params: dict | None = None) -> Any:
        return self.request("GET", path, params=params)

    def post(
        self, path: str, payload: Any | None = None, *, params: dict | None = None
    ) -> Any:
        return self.request("POST", path, payload=payload, params=params)

    def delete(self, path: str, *, params: dict | None = None) -> Any:
        return self.request("DELETE", path, params=params)

    def get_all(
        self,
        path: str,
        *,
        params: dict | None = None,
        per_page: int = 100,
        max_pages: int = 100,
    ) -> list:
        """Paginate a list endpoint, returning all items concatenated.

        Stops on WordPress's X-WP-TotalPages header, so a collection holding an
        exact multiple of ``per_page`` never asks for the page past the end
        (#1224). Without the header, the 400 *_invalid_page_number that core
        returns for that page ends the list, but only from page 2 on.
        """
        merged = dict(params or {})
        merged["per_page"] = per_page
        items: list = []
        for page in range(1, max_pages + 1):
            merged["page"] = page
            try:
                batch, headers = self._exchange("GET", path, params=merged)
            except HTTPError as err:
                if page > 1 and _is_past_last_page(err):
                    err.close()
                    break
                raise
            if not isinstance(batch, list) or not batch:
                break
            items.extend(batch)
            total_pages = headers.get("X-WP-TotalPages", "")
            if total_pages.isdigit() and page >= int(total_pages):
                break
            if len(batch) < per_page:
                break
        return items


def _is_past_last_page(err: HTTPError) -> bool:
    """WordPress core answers a page past the end with 400 *_invalid_page_number."""
    if err.code != 400:
        return False
    try:
        body = json.loads(err.read() or b"{}")
    except ValueError:
        return False
    return isinstance(body, dict) and str(body.get("code", "")).endswith(
        "_invalid_page_number"
    )


def wp_queue_counts(client: WPClient | None = None) -> dict[str, int]:
    """Return read-only counts for the queue surfaces used in startup truth."""
    wp = client or WPClient.from_env()

    def count(kind: str, status: str) -> int:
        return len(
            wp.get_all(
                kind,
                params={"status": status, "context": "edit", "_fields": "id"},
                per_page=100,
            )
        )

    return {
        "future_posts": count("posts", "future"),
        "draft_posts": count("posts", "draft"),
        "draft_pages": count("pages", "draft"),
    }

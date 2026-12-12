"""HTTP client for the Epic Developer Community documentation API.

Includes a thread-safe global request pacer with a shared HTTP 429 cooldown,
``Retry-After`` parsing, and exponential backoff with jitter.
"""

from __future__ import annotations

import email.utils
import random
import threading
import time
from datetime import datetime, timezone
from typing import Any, Protocol

from ue5_docs_mcp.scraper.deps import require_scrape_deps

BASE_DOC_URL = "https://dev.epicgames.com/documentation"
BASE_API_URL = "https://dev.epicgames.com/community/api/documentation"

_RETRYABLE_STATUS = {429, 500, 502, 503, 504}

JsonResult = tuple[dict[str, Any] | None, str | None, int]


class HttpResponse(Protocol):
    status_code: int
    headers: Any

    def json(self) -> Any: ...


class HttpSession(Protocol):
    def get(self, url: str, *, params: dict[str, str], timeout: float) -> HttpResponse: ...


def make_scraper() -> HttpSession:
    """Create a Cloudflare-aware HTTP session (requires the ``scrape`` extra)."""
    require_scrape_deps()
    import cloudscraper

    session: HttpSession = cloudscraper.create_scraper(
        browser={"browser": "chrome", "platform": "windows", "mobile": False}
    )
    return session


def parse_retry_after(value: str | None) -> float | None:
    """Parse an HTTP ``Retry-After`` header (seconds or HTTP-date) into delay seconds."""
    if not value:
        return None
    raw = value.strip()
    try:
        return max(0.0, float(raw))
    except ValueError:
        pass
    try:
        dt = email.utils.parsedate_to_datetime(raw)
    except (TypeError, ValueError, IndexError):
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return max(0.0, (dt - datetime.now(timezone.utc)).total_seconds())


class RateLimiter:
    """Thread-safe global request pacer with a shared 429 cooldown."""

    def __init__(self, min_interval: float = 0.0) -> None:
        self._min_interval = max(0.0, min_interval)
        self._lock = threading.Lock()
        self._next_allowed = 0.0
        self._cooldown_until = 0.0

    def wait(self) -> None:
        while True:
            with self._lock:
                now = time.monotonic()
                target = max(self._next_allowed, self._cooldown_until)
                if now >= target:
                    self._next_allowed = now + self._min_interval
                    return
                sleep_for = target - now
            time.sleep(sleep_for)

    def trigger_cooldown(self, seconds: float) -> None:
        if seconds <= 0:
            return
        with self._lock:
            until = time.monotonic() + seconds
            self._cooldown_until = max(self._cooldown_until, until)


def _backoff(retry_backoff: float, attempt: int, max_backoff: float) -> float:
    return float(min(max_backoff, max(0.5, retry_backoff) * (2 ** (attempt - 1))))


def fetch_json_with_retries(
    *,
    scraper: HttpSession,
    url: str,
    params: dict[str, str],
    rate_limiter: RateLimiter,
    retries: int,
    retry_backoff: float,
    max_backoff: float = 120.0,
    label: str = "",
) -> JsonResult:
    """GET ``url`` as JSON, retrying 429/5xx with backoff. Returns ``(json, error, attempts)``."""
    attempts = 0
    while True:
        attempts += 1
        rate_limiter.wait()
        try:
            resp = scraper.get(url, params=params, timeout=90)
            if resp.status_code == 200:
                data = resp.json()
                return (data if isinstance(data, dict) else {"data": data}), None, attempts
            # 404 usually means a removed/invalid slug; avoid wasting retries.
            if resp.status_code == 404:
                return None, "HTTP 404", attempts

            is_rate_limited = resp.status_code == 429
            if resp.status_code in _RETRYABLE_STATUS and attempts <= retries:
                retry_after = parse_retry_after(resp.headers.get("Retry-After")) or 0.0
                exp_delay = _backoff(retry_backoff, attempts, max_backoff)
                base_wait = max(retry_after, max(5.0, exp_delay) if is_rate_limited else exp_delay)
                wait_for = min(max_backoff, base_wait) + random.uniform(0.25, 1.25)
                if is_rate_limited:
                    rate_limiter.trigger_cooldown(wait_for)
                    print(
                        f"Rate limited (HTTP 429) on {label or url}; "
                        f"cooling down for {wait_for:.1f}s (attempt {attempts}/{retries + 1})"
                    )
                else:
                    time.sleep(wait_for)
                continue
            return None, f"HTTP {resp.status_code}", attempts
        except Exception as exc:
            if attempts <= retries:
                time.sleep(
                    _backoff(retry_backoff, attempts, max_backoff) + random.uniform(0.1, 0.75)
                )
                continue
            return None, str(exc), attempts


def fetch_document_with_retries(
    *,
    scraper: HttpSession,
    page_path: str,
    app_version: str,
    retries: int,
    retry_backoff: float,
    rate_limiter: RateLimiter,
    max_backoff: float = 120.0,
) -> JsonResult:
    params = {"path": page_path}
    if app_version:
        params["application_version"] = app_version
    return fetch_json_with_retries(
        scraper=scraper,
        url=f"{BASE_API_URL}/document.json",
        params=params,
        rate_limiter=rate_limiter,
        retries=retries,
        retry_backoff=retry_backoff,
        max_backoff=max_backoff,
        label=page_path,
    )

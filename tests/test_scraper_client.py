from __future__ import annotations

import time
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from typing import Any

import pytest

from ue5_docs_mcp.scraper import client
from ue5_docs_mcp.scraper.client import RateLimiter, fetch_json_with_retries, parse_retry_after


def test_parse_retry_after_seconds_and_garbage() -> None:
    assert parse_retry_after("15") == 15.0
    assert parse_retry_after("-3") == 0.0
    assert parse_retry_after(None) is None
    assert parse_retry_after("") is None
    assert parse_retry_after("not a date") is None


def test_parse_retry_after_http_date() -> None:
    future = datetime.now(timezone.utc) + timedelta(seconds=30)
    parsed = parse_retry_after(format_datetime(future, usegmt=True))
    assert parsed is not None
    assert 25 <= parsed <= 31


def test_rate_limiter_pacing_and_cooldown() -> None:
    rl = RateLimiter(0.05)
    t0 = time.monotonic()
    rl.wait()
    rl.wait()
    assert time.monotonic() - t0 >= 0.04

    rl.trigger_cooldown(0.1)
    t1 = time.monotonic()
    rl.wait()
    assert time.monotonic() - t1 >= 0.08


class _Resp:
    def __init__(self, status: int, payload: Any = None, headers: dict[str, str] | None = None):
        self.status_code = status
        self._payload = payload
        self.headers = headers or {}

    def json(self) -> Any:
        return self._payload


class _Session:
    def __init__(self, responses: list[_Resp]) -> None:
        self.responses = responses
        self.calls = 0

    def get(self, url: str, *, params: dict[str, str], timeout: float) -> _Resp:
        self.calls += 1
        return self.responses.pop(0)


@pytest.fixture
def no_sleep(monkeypatch: pytest.MonkeyPatch) -> list[float]:
    slept: list[float] = []
    monkeypatch.setattr(client.time, "sleep", lambda s: slept.append(s))
    monkeypatch.setattr(client.random, "uniform", lambda a, b: 0.0)
    return slept


def test_429_triggers_shared_cooldown_then_succeeds(
    no_sleep: list[float], monkeypatch: pytest.MonkeyPatch
) -> None:
    session = _Session([_Resp(429, headers={"Retry-After": "7"}), _Resp(200, {"ok": True})])
    cooldowns: list[float] = []
    rl = RateLimiter(0.0)
    monkeypatch.setattr(rl, "trigger_cooldown", cooldowns.append)

    data, err, attempts = fetch_json_with_retries(
        scraper=session, url="u", params={}, rate_limiter=rl, retries=2, retry_backoff=1.0
    )
    assert data == {"ok": True}
    assert err is None
    assert attempts == 2
    assert cooldowns == [7.0]


def test_404_is_not_retried(no_sleep: list[float]) -> None:
    session = _Session([_Resp(404)])
    data, err, attempts = fetch_json_with_retries(
        scraper=session, url="u", params={}, rate_limiter=RateLimiter(), retries=3,
        retry_backoff=1.0,
    )  # fmt: skip
    assert (data, err, attempts) == (None, "HTTP 404", 1)


def test_5xx_retries_exhausted(no_sleep: list[float]) -> None:
    session = _Session([_Resp(503), _Resp(503), _Resp(503)])
    data, err, attempts = fetch_json_with_retries(
        scraper=session, url="u", params={}, rate_limiter=RateLimiter(), retries=2,
        retry_backoff=1.0, max_backoff=4.0,
    )  # fmt: skip
    assert data is None
    assert err == "HTTP 503"
    assert attempts == 3
    assert no_sleep == [1.0, 2.0]

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from ue5_docs_mcp.scraper import client, scrape
from ue5_docs_mcp.scraper.scrape import ScrapeOptions, run_scrape


class _FakeResp:
    def __init__(self, status: int, payload: Any) -> None:
        self.status_code = status
        self._payload = payload
        self.headers: dict[str, str] = {}

    def json(self) -> Any:
        return self._payload


class _FakeSession:
    def __init__(self, responses: dict[str, Any]) -> None:
        self._responses = responses
        self.calls: list[str] = []

    def get(self, url: str, *, params: dict[str, str], timeout: float) -> _FakeResp:
        self.calls.append(url)
        if url.endswith("table_of_content.json"):
            return _FakeResp(200, self._responses["toc"])
        return _FakeResp(200, self._responses[params["path"]])


def test_raw_only_writes_json_without_markdown(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    toc_payload = {
        "application_version": "5.8",
        "entries": [
            {
                "title": "Page One",
                "slug": "page-one",
                "page_path": "en-us/unreal-engine/page-one",
                "sub_entries": [],
            }
        ],
    }
    doc_payload = {
        "title": "Page One",
        "blocks": [{"type": "paragraph", "content": "Hello raw cache"}],
    }
    session = _FakeSession({"toc": toc_payload, "en-us/unreal-engine/page-one": doc_payload})
    monkeypatch.setattr(scrape, "require_scrape_deps", lambda: None)
    monkeypatch.setattr(scrape, "make_scraper", lambda: session)
    monkeypatch.setattr(client, "require_scrape_deps", lambda: None)

    out_dir = tmp_path / "docs" / "5.8"
    res = run_scrape(ScrapeOptions(out_dir=out_dir, application_version="5.8", raw_only=True))
    assert res.exported == 1
    raw_file = out_dir / "raw" / "page-one.json"
    assert raw_file.is_file()
    assert json.loads(raw_file.read_text(encoding="utf-8")) == doc_payload
    assert not (out_dir / "en-us" / "unreal-engine" / "page-one.md").exists()
    assert not (out_dir / "INDEX.md").exists()

    # Second run skips existing raw file without calling document.json again
    calls_before = len(session.calls)
    run_scrape(ScrapeOptions(out_dir=out_dir, application_version="5.8", raw_only=True))
    assert len(session.calls) == calls_before

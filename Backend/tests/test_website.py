from datetime import timedelta
from types import SimpleNamespace

import httpx
from app.checkers import website


def fake_response(status_code):
    return SimpleNamespace(status_code=status_code, elapsed=timedelta(milliseconds=50))


def test_website_up(monkeypatch):
    monkeypatch.setattr(website.httpx, "get", lambda *a, **k: fake_response(200))
    result = website.check_website("https://example.com")
    assert result.is_up is True
    assert result.latency_ms == 50


def test_website_server_error(monkeypatch):
    monkeypatch.setattr(website.httpx, "get", lambda *a, **k: fake_response(500))
    result = website.check_website("https://example.com")
    assert result.is_up is False


def test_website_no_response(monkeypatch):
    def fake_get(*args, **kwargs):
        raise httpx.ConnectError("boom")

    monkeypatch.setattr(website.httpx, "get", fake_get)
    result = website.check_website("https://example.com")
    assert result.is_up is False
    assert result.latency_ms is None
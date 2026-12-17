from datetime import timedelta
from types import SimpleNamespace

from app.checkers import steam


def test_steam_game_up(monkeypatch):
    response = SimpleNamespace(
        raise_for_status=lambda: None,
        json=lambda: {"response": {"player_count": 500}},
        elapsed=timedelta(milliseconds=50),
    )
    monkeypatch.setattr(steam.httpx, "get", lambda *a, **k: response)
    result = steam.check_steam_game(730)
    assert result.is_up is True
    assert result.player_count == 500


def test_steam_server_down(monkeypatch):
    def fake_info(*args, **kwargs):
        raise TimeoutError("boom")

    monkeypatch.setattr(steam.a2s, "info", fake_info)
    result = steam.check_steam_server("127.0.0.1", 27015)
    assert result.is_up is False
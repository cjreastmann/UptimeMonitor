from types import SimpleNamespace

from app.checkers import minecraft


def test_minecraft_up(monkeypatch):
    status = SimpleNamespace(latency=40, players=SimpleNamespace(online=10))
    server = SimpleNamespace(status=lambda: status)
    monkeypatch.setattr(minecraft.JavaServer, "lookup", lambda address: server)
    result = minecraft.check_minecraft("example.com")
    assert result.is_up is True
    assert result.player_count == 10


def test_minecraft_down(monkeypatch):
    def fake_lookup(address):
        raise OSError("boom")

    monkeypatch.setattr(minecraft.JavaServer, "lookup", fake_lookup)
    result = minecraft.check_minecraft("example.com")
    assert result.is_up is False
    assert result.player_count is None
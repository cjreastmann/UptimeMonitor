from datetime import datetime, timezone

import a2s
import httpx

from app.models import CheckResult

PLAYERS_URL = "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/"


def check_steam_game(app_id: int) -> CheckResult:
    checked_at = datetime.now(timezone.utc)

    try:
        response = httpx.get(PLAYERS_URL, params={"appid": app_id}, timeout=5)
        response.raise_for_status()
        players = response.json()["response"]["player_count"]
        return CheckResult(
            name=str(app_id),
            target_type="steam",
            is_up=True,
            last_checked=checked_at,
            latency_ms=response.elapsed.total_seconds() * 1000,
            player_count=players,
        )
    except Exception as error:
        print(f"Check failed for app {app_id}: {error}")
        return CheckResult(
            name=str(app_id),
            target_type="steam",
            is_up=False,
            last_checked=checked_at,
        )


def check_steam_server(host: str, port: int) -> CheckResult:
    checked_at = datetime.now(timezone.utc)

    try:
        info = a2s.info((host, port), timeout=5)
        return CheckResult(
            name=f"{host}:{port}",
            target_type="steam",
            is_up=True,
            last_checked=checked_at,
            latency_ms=info.ping * 1000,  # ping is in seconds
            player_count=info.player_count,
        )
    except Exception as error:
        print(f"Check failed for {host}:{port}: {error}")
        return CheckResult(
            name=f"{host}:{port}",
            target_type="steam",
            is_up=False,
            last_checked=checked_at,
        )


if __name__ == "__main__":
    print(check_steam_game(730))  # Counter-Strike 2
    print(check_steam_game(999999999))  # made-up ID
    # add a real server's IP and query port here:
    # print(check_steam_server("IP_ADDRESS", 27015))
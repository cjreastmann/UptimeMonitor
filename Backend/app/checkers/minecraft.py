from datetime import datetime, timezone

from mcstatus import JavaServer

from app.models import CheckResult


def check_minecraft(address: str) -> CheckResult:
    checked_at = datetime.now(timezone.utc)

    try:
        server = JavaServer.lookup(address)
        status = server.status()
        return CheckResult(
            name = address,
            target_type = "minecraft",
            is_up = True,
            last_checked = checked_at,
            latency_ms= status.latency,
            player_count= status.players.online,
        )
    except Exception as error:
        print(f"Checked fail for {address}: {error}:")
        return CheckResult(
            name = address,
            target_type = "minecraft",
            is_up = False,
            last_checked = checked_at,
        )


if __name__ == "__main__":
    print(check_minecraft("mc.hypixel.net"))
    print(check_minecraft("not-a-real-server.invalid"))
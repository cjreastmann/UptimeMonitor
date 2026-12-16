from datetime import datetime, timezone

from mcstatus import JavaServer

from app.models import CheckResult


def check_minecraft(address: str) -> CheckResult:
    checked_at = datetime.now(timezone.utc)

    try:
        # TODO: look up the server
        # TODO: ask for its status
        # TODO: return an "up" result with latency and players
        ...
    except Exception:
        # TODO: return a "down" result
        ...


if __name__ == "__main__":
    print(check_minecraft("mc.hypixel.net"))
    print(check_minecraft("not-a-real-server.invalid"))
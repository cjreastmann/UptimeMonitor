from dataclasses import dataclass
from datetime import datetime


@dataclass
class CheckResult:
    name: str
    # TODO: type of target ("minecraft", "website", "steam")
    # TODO: whether it's up
    # TODO: when it was checked
    # TODO: latency, may be None (put defaults last)
    # TODO: player count, may be None
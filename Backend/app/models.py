from dataclasses import dataclass
from datetime import datetime
from typing import Literal


@dataclass
class CheckResult:
    name: str
    target_type: Literal["minecraft", "steam", "website"]
    is_up: bool
    last_checked: datetime
    latency_ms: float | None = None
    player_count: int | None = None
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, time
from enum import Enum
from typing import Optional


class Direction(str, Enum):
    CALL = "call"
    PUT = "put"


class AccountType(str, Enum):
    DEMO = "DEMO"
    REAL = "REAL"


class TradeResult(str, Enum):
    WIN = "WIN"
    LOSS = "LOSS"
    DRAW = "DRAW"
    FAILED = "FAILED"


@dataclass(slots=True)
class Signal:
    timeframe: str
    asset: str
    signal_time: time
    direction: Direction
    raw: str
    scheduled_for: datetime
    executed: bool = False


@dataclass(slots=True)
class TradeRecord:
    opened_at: datetime
    asset: str
    direction: Direction
    amount: float
    expiration_seconds: int
    martingale_level: int
    order_id: Optional[str] = None
    result: Optional[TradeResult] = None
    profit_loss: float = 0.0
    message: str = ""


@dataclass(slots=True)
class BotStats:
    wins: int = 0
    losses: int = 0
    draws: int = 0
    total_profit_loss: float = 0.0
    history: list[TradeRecord] = field(default_factory=list)

    @property
    def win_rate(self) -> float:
        settled = self.wins + self.losses
        return (self.wins / settled * 100.0) if settled else 0.0

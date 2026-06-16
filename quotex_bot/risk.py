from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class RiskManager:
    daily_profit_target: float = 25.0
    daily_loss_limit: float = 10.0
    emergency_stopped: bool = False

    def should_stop(self, total_profit_loss: float) -> tuple[bool, str]:
        if self.emergency_stopped:
            return True, "Emergency stop is active"
        if total_profit_loss >= self.daily_profit_target:
            return True, "Daily profit target reached"
        if total_profit_loss <= -abs(self.daily_loss_limit):
            return True, "Daily loss limit reached"
        return False, ""


def calculate_martingale_amount(previous_loss: float, payout_percent: float, target_profit: float) -> float:
    """Return amount needed to recover loss and earn target profit at payout %."""
    payout_rate = payout_percent / 100.0
    if payout_rate <= 0:
        raise ValueError("Payout percent must be greater than zero")
    return round((abs(previous_loss) + target_profit) / payout_rate, 2)

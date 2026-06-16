from datetime import datetime

from quotex_bot.models import Direction
from quotex_bot.risk import calculate_martingale_amount
from quotex_bot.signals import parse_signals


def test_parse_signals_rolls_past_time_to_next_day():
    signals = parse_signals("M1;USDMXN-OTC;09:25;CALL\nM1;USDIDR-OTC;09:35;PUT", now=datetime(2026, 6, 16, 10, 0))

    assert signals[0].asset == "USDMXN-OTC"
    assert signals[0].direction is Direction.CALL
    assert signals[0].scheduled_for.day == 17
    assert signals[1].direction is Direction.PUT


def test_martingale_amount_recovers_loss_and_targets_profit():
    assert calculate_martingale_amount(previous_loss=1.0, payout_percent=80.0, target_profit=1.0) == 2.5

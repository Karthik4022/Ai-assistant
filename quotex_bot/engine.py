from __future__ import annotations

import asyncio
import logging
from datetime import datetime
from typing import Callable, Optional

from .models import BotStats, Signal, TradeRecord, TradeResult
from .pyquotex_client import PyQuotexClient
from .risk import RiskManager, calculate_martingale_amount

LOGGER = logging.getLogger(__name__)

StatusCallback = Callable[[str], None]
TradeCallback = Callable[[TradeRecord], None]


class TradingEngine:
    """Schedule signals, execute trades, apply one-step Martingale, and track risk."""

    def __init__(self, client: PyQuotexClient, risk: RiskManager, base_amount: float = 1.0) -> None:
        self.client = client
        self.risk = risk
        self.base_amount = base_amount
        self.stats = BotStats()
        self.signals: list[Signal] = []
        self.active_trade: Optional[TradeRecord] = None
        self.running = False
        self.paused = False
        self.on_status: StatusCallback = lambda message: None
        self.on_trade: TradeCallback = lambda trade: None

    def load_signals(self, signals: list[Signal]) -> None:
        self.signals = signals

    async def start(self) -> None:
        self.running = True
        self.paused = False
        self.on_status("Bot started")
        while self.running:
            should_stop, reason = self.risk.should_stop(self.stats.total_profit_loss)
            if should_stop:
                self.on_status(reason)
                self.running = False
                break
            if self.paused:
                await asyncio.sleep(0.5)
                continue
            next_signal = self._next_signal()
            if next_signal is None:
                await asyncio.sleep(0.5)
                continue
            seconds_left = (next_signal.scheduled_for - datetime.now()).total_seconds()
            if seconds_left > 0:
                self.on_status(f"Next trade in {int(seconds_left)}s: {next_signal.raw}")
                await asyncio.sleep(min(1.0, seconds_left))
                continue
            await self._execute_signal(next_signal)

    def pause(self) -> None:
        self.paused = True
        self.on_status("Bot paused")

    def resume(self) -> None:
        self.paused = False
        self.on_status("Bot resumed")

    def stop(self) -> None:
        self.running = False
        self.on_status("Bot stopped")

    def _next_signal(self) -> Optional[Signal]:
        return next((signal for signal in self.signals if not signal.executed), None)

    async def _execute_signal(self, signal: Signal) -> None:
        signal.executed = True
        original = await self._place_and_settle(signal, amount=self.base_amount, martingale_level=0)
        if original.result is TradeResult.LOSS:
            payout = await self.client.get_payout(signal.asset)
            recovery_amount = calculate_martingale_amount(abs(original.amount), payout, self.base_amount)
            recovery = await self._place_and_settle(signal, amount=recovery_amount, martingale_level=1)
            if recovery.result is TradeResult.LOSS:
                self.on_status("Martingale level 1 lost; waiting for next signal")

    async def _place_and_settle(self, signal: Signal, amount: float, martingale_level: int) -> TradeRecord:
        trade = TradeRecord(
            opened_at=datetime.now(),
            asset=signal.asset,
            direction=signal.direction,
            amount=amount,
            expiration_seconds=60,
            martingale_level=martingale_level,
        )
        self.active_trade = trade
        try:
            trade.order_id = await self.client.buy(signal.asset, amount, signal.direction, 60)
            self.on_status(f"Order opened: {trade.order_id}")
            await asyncio.sleep(62)
            result, reported_profit = await self.client.check_result(trade.order_id)
            trade.result = result
            if result is TradeResult.WIN:
                payout = await self.client.get_payout(signal.asset)
                trade.profit_loss = reported_profit or round(amount * payout / 100.0, 2)
                self.stats.wins += 1
            elif result is TradeResult.DRAW:
                trade.profit_loss = 0.0
                self.stats.draws += 1
            else:
                trade.profit_loss = -amount
                self.stats.losses += 1
        except Exception as exc:  # keep scheduler alive after unavailable assets/order failures
            LOGGER.exception("Trade failed")
            trade.result = TradeResult.FAILED
            trade.profit_loss = 0.0
            trade.message = str(exc)
            self.on_status(f"Trade failed: {exc}")
        finally:
            self.stats.total_profit_loss += trade.profit_loss
            self.stats.history.append(trade)
            self.active_trade = None
            self.on_trade(trade)
        return trade

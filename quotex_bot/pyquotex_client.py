from __future__ import annotations

import asyncio
import inspect
import logging
from datetime import datetime
from typing import Any, Optional

from .models import AccountType, Direction, TradeResult
from .session_store import LoginSession

LOGGER = logging.getLogger(__name__)


class PyQuotexClient:
    """Compatibility adapter around common unofficial PyQuotex APIs."""

    def __init__(self) -> None:
        self.client: Any = None
        self.account_type = AccountType.DEMO

    async def restore_session(self, session: LoginSession) -> bool:
        self.client = self._build_client(email=session.email, password=None, session=session.session_payload)
        return await self._connect()

    async def login(self, email: str, password: str) -> LoginSession:
        self.client = self._build_client(email=email, password=password, session=None)
        if not await self._connect():
            raise ConnectionError("PyQuotex login failed")
        return LoginSession(email=email, session_payload=self._extract_session_payload())

    async def reconnect(self) -> bool:
        return await self._connect()

    async def switch_account(self, account_type: AccountType) -> None:
        self.account_type = account_type
        target = "PRACTICE" if account_type is AccountType.DEMO else "REAL"
        await self._call_first(["change_balance", "set_account_type", "set_balance"], target)

    async def get_balance(self) -> float:
        value = await self._call_first(["get_balance", "balance"])
        return float(value or 0.0)

    async def get_server_time(self) -> datetime:
        value = await self._call_first(["get_server_timestamp", "get_server_time", "server_time"], required=False)
        if isinstance(value, (int, float)):
            return datetime.fromtimestamp(value)
        return datetime.now()

    async def get_payout(self, asset: str) -> float:
        value = await self._call_first(["get_payout_by_asset", "get_payment", "get_profit"], asset, required=False)
        if isinstance(value, dict):
            value = value.get(asset) or value.get("profit") or value.get("payout")
        payout = float(value or 80.0)
        return payout if payout > 1 else payout * 100.0

    async def buy(self, asset: str, amount: float, direction: Direction, expiration_seconds: int) -> str:
        action = "call" if direction is Direction.CALL else "put"
        result = await self._call_first(["buy"], asset, amount, action, expiration_seconds)
        if isinstance(result, tuple):
            success, order_id = result[0], result[1] if len(result) > 1 else None
            if not success:
                raise RuntimeError(f"Order rejected: {result}")
            return str(order_id)
        return str(result)

    async def check_result(self, order_id: str) -> tuple[TradeResult, float]:
        result = await self._call_first(["check_win", "check_result", "get_order_result"], order_id)
        text = str(result).upper()
        if "WIN" in text or result is True:
            return TradeResult.WIN, 0.0
        if "DRAW" in text:
            return TradeResult.DRAW, 0.0
        return TradeResult.LOSS, 0.0

    def _build_client(self, email: Optional[str], password: Optional[str], session: Optional[str]) -> Any:
        try:
            from pyquotex.stable_api import Quotex  # type: ignore
        except ImportError:
            try:
                from quotexapi.stable_api import Quotex  # type: ignore
            except ImportError as exc:
                raise ImportError("Install a supported PyQuotex package before running live trades") from exc

        if session:
            for kwargs in ({"set_ssid": session}, {"ssid": session}):
                try:
                    return Quotex(**kwargs)
                except TypeError:
                    continue
        return Quotex(email=email, password=password)

    async def _connect(self) -> bool:
        result = await self._call_first(["connect"])
        if isinstance(result, tuple):
            return bool(result[0])
        return bool(result)

    def _extract_session_payload(self) -> str:
        for name in ("ssid", "session", "session_data", "auth_token"):
            value = getattr(self.client, name, None)
            if value:
                return str(value)
        raise RuntimeError("Could not extract reusable PyQuotex session payload")

    async def _call_first(self, names: list[str], *args: Any, required: bool = True) -> Any:
        for name in names:
            member = getattr(self.client, name, None)
            if member is None:
                continue
            if callable(member):
                value = member(*args)
                if inspect.isawaitable(value):
                    return await value
                return value
            return member
        if required:
            raise AttributeError(f"PyQuotex client is missing one of: {', '.join(names)}")
        return None

from __future__ import annotations

from datetime import datetime, time, timedelta

from .models import Direction, Signal


class SignalParseError(ValueError):
    """Raised when a signal line does not match the supported format."""


def parse_signal_line(line: str, now: datetime | None = None) -> Signal:
    """Parse `M1;ASSET;HH:MM;CALL|PUT` into a schedulable signal."""
    raw = line.strip()
    parts = [part.strip() for part in raw.split(";")]
    if len(parts) != 4:
        raise SignalParseError(f"Expected 4 semicolon-separated fields: {raw!r}")

    timeframe, asset, clock_text, direction_text = parts
    if timeframe.upper() != "M1":
        raise SignalParseError(f"Only M1 signals are supported: {raw!r}")
    if not asset:
        raise SignalParseError(f"Asset is required: {raw!r}")

    try:
        hour, minute = [int(value) for value in clock_text.split(":", 1)]
        signal_time = time(hour=hour, minute=minute)
    except Exception as exc:
        raise SignalParseError(f"Invalid signal time {clock_text!r}; expected HH:MM") from exc

    try:
        direction = Direction[direction_text.upper()]
    except KeyError as exc:
        raise SignalParseError(f"Direction must be CALL or PUT: {raw!r}") from exc

    reference = now or datetime.now()
    scheduled_for = reference.replace(hour=signal_time.hour, minute=signal_time.minute, second=0, microsecond=0)
    if scheduled_for < reference:
        scheduled_for += timedelta(days=1)

    return Signal(timeframe="M1", asset=asset, signal_time=signal_time, direction=direction, raw=raw, scheduled_for=scheduled_for)


def parse_signals(text: str, now: datetime | None = None) -> list[Signal]:
    """Parse multiple non-empty signal lines."""
    signals = [parse_signal_line(line, now=now) for line in text.splitlines() if line.strip()]
    return sorted(signals, key=lambda signal: signal.scheduled_for)

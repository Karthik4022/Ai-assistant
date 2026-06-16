from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from platformdirs import user_log_dir


def configure_logging() -> Path:
    log_dir = Path(user_log_dir("pyquotex-trading-bot", appauthor=False))
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "bot.log"
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
        handlers=[RotatingFileHandler(log_file, maxBytes=1_000_000, backupCount=5), logging.StreamHandler()],
    )
    return log_file

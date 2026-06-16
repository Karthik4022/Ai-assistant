# PyQuotex Trading Bot

A modular Python desktop trading bot for Quotex/PyQuotex signals with session reuse, demo/real switching, one-step Martingale recovery, risk controls, and a Tkinter dashboard.

> Trading binary options is risky. This project is automation scaffolding only; test in DEMO mode first and verify PyQuotex compatibility with your installed package version.

## Features

- Secure-ish session persistence with restrictive file permissions and optional keyring-backed credential storage.
- Login once, restore saved session on later launches, and re-authenticate if the session expires.
- DEMO / REAL account toggle with an explicit REAL confirmation dialog.
- Signal parser for `M1;USDMXN-OTC;09:25;CALL` style lines.
- Exact-time scheduler with countdowns and one-minute expiration.
- One Martingale retry only, dynamically sized from asset payout to recover the previous loss and target base profit.
- Dashboard for balance, account type, clocks, upcoming signals, active trade, performance metrics, and history.
- Daily profit/loss limits, emergency stop, reconnect loop, and detailed rotating logs.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Install the PyQuotex package/version you use if it is not published under the import names handled by `quotex_bot/pyquotex_client.py`.

## Run

```bash
python -m quotex_bot
```

On first launch, click **Login** and provide your email/password. The bot stores session data in your user config directory and attempts session restore on future launches.

## Signal format

Paste one signal per line:

```text
M1;USDMXN-OTC;09:25;CALL
M1;NZDJPY-OTC;09:27;CALL
M1;USDIDR-OTC;09:35;PUT
```

## Notes on PyQuotex compatibility

Unofficial Quotex libraries have multiple forks and changing method names. The adapter in `quotex_bot/pyquotex_client.py` centralizes those differences and supports common methods such as `connect`, `change_balance`, `buy`, `check_win`, `get_balance`, and payout helpers. If your package exposes a different API, update only that adapter.

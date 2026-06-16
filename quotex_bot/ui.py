from __future__ import annotations

import asyncio
import logging
import threading
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, simpledialog, ttk

from .engine import TradingEngine
from .logging_config import configure_logging
from .models import AccountType, TradeRecord
from .pyquotex_client import PyQuotexClient
from .risk import RiskManager
from .session_store import SessionStore
from .signals import SignalParseError, parse_signals

LOGGER = logging.getLogger(__name__)


class TradingBotApp(tk.Tk):
    """Modern Tkinter dashboard for the PyQuotex trading engine."""

    def __init__(self) -> None:
        super().__init__()
        self.title("PyQuotex Trading Bot")
        self.geometry("1120x760")
        self.configure(bg="#0f172a")
        self.log_file = configure_logging()
        self.loop = asyncio.new_event_loop()
        threading.Thread(target=self.loop.run_forever, daemon=True).start()

        self.store = SessionStore()
        self.client = PyQuotexClient()
        self.risk = RiskManager()
        self.engine = TradingEngine(self.client, self.risk)
        self.engine.on_status = self.set_status_threadsafe
        self.engine.on_trade = self.add_trade_threadsafe
        self.engine_task: asyncio.Future | None = None

        self.balance_var = tk.StringVar(value="Balance: --")
        self.account_var = tk.StringVar(value="Account: DEMO")
        self.server_time_var = tk.StringVar(value="Server: --")
        self.local_time_var = tk.StringVar(value="Local: --")
        self.status_var = tk.StringVar(value="Ready")
        self.stats_var = tk.StringVar(value="W/L: 0/0 | Win rate: 0.00% | P/L: $0.00")
        self.active_trade_var = tk.StringVar(value="Active trade: none")
        self.account_type = tk.StringVar(value=AccountType.DEMO.value)
        self._build_ui()
        self.after(250, self._tick)
        self.after(500, self.restore_saved_session)

    def _build_ui(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background="#0f172a")
        style.configure("TLabel", background="#0f172a", foreground="#e2e8f0", font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 15, "bold"), foreground="#38bdf8")
        style.configure("TButton", padding=8)

        top = ttk.Frame(self)
        top.pack(fill="x", padx=16, pady=12)
        ttk.Label(top, text="PyQuotex Trading Bot", style="Header.TLabel").pack(side="left")
        ttk.Label(top, textvariable=self.local_time_var).pack(side="right", padx=8)
        ttk.Label(top, textvariable=self.server_time_var).pack(side="right", padx=8)

        cards = ttk.Frame(self)
        cards.pack(fill="x", padx=16)
        for var in (self.balance_var, self.account_var, self.stats_var, self.active_trade_var):
            ttk.Label(cards, textvariable=var, relief="ridge", padding=10).pack(side="left", fill="x", expand=True, padx=4)

        controls = ttk.Frame(self)
        controls.pack(fill="x", padx=16, pady=12)
        ttk.Button(controls, text="Login", command=self.login).pack(side="left", padx=4)
        ttk.Radiobutton(controls, text="DEMO", variable=self.account_type, value="DEMO", command=self.switch_account).pack(side="left", padx=4)
        ttk.Radiobutton(controls, text="REAL", variable=self.account_type, value="REAL", command=self.switch_account).pack(side="left", padx=4)
        ttk.Button(controls, text="Start", command=self.start_bot).pack(side="left", padx=4)
        ttk.Button(controls, text="Pause", command=self.engine.pause).pack(side="left", padx=4)
        ttk.Button(controls, text="Resume", command=self.engine.resume).pack(side="left", padx=4)
        ttk.Button(controls, text="Stop", command=self.engine.stop).pack(side="left", padx=4)
        ttk.Button(controls, text="EMERGENCY STOP", command=self.emergency_stop).pack(side="right", padx=4)

        limits = ttk.Frame(self)
        limits.pack(fill="x", padx=16)
        self.target_entry = self._labeled_entry(limits, "Daily profit target", "25")
        self.loss_entry = self._labeled_entry(limits, "Daily loss limit", "10")

        body = ttk.PanedWindow(self, orient="horizontal")
        body.pack(fill="both", expand=True, padx=16, pady=12)
        left = ttk.Frame(body)
        right = ttk.Frame(body)
        body.add(left, weight=1)
        body.add(right, weight=2)

        ttk.Label(left, text="Signals (M1;ASSET;HH:MM;CALL)").pack(anchor="w")
        self.signal_text = tk.Text(left, height=18, bg="#111827", fg="#e5e7eb", insertbackground="#e5e7eb")
        self.signal_text.pack(fill="both", expand=True)
        ttk.Button(left, text="Parse Signals", command=self.parse_signal_box).pack(fill="x", pady=8)
        self.upcoming = tk.Listbox(left, bg="#111827", fg="#e5e7eb")
        self.upcoming.pack(fill="both", expand=True)

        columns = ("time", "asset", "dir", "amount", "mg", "result", "pl", "msg")
        self.history = ttk.Treeview(right, columns=columns, show="headings")
        for col in columns:
            self.history.heading(col, text=col.upper())
            self.history.column(col, width=95)
        self.history.pack(fill="both", expand=True)
        ttk.Label(self, textvariable=self.status_var).pack(fill="x", padx=16, pady=(0, 8))

    def _labeled_entry(self, parent: ttk.Frame, label: str, default: str) -> ttk.Entry:
        ttk.Label(parent, text=label).pack(side="left", padx=(0, 4))
        entry = ttk.Entry(parent, width=10)
        entry.insert(0, default)
        entry.pack(side="left", padx=(0, 16))
        return entry

    def restore_saved_session(self) -> None:
        session = self.store.load_session()
        if session:
            self.set_status_threadsafe("Restoring saved session...")
            self._submit(self._restore(session))

    async def _restore(self, session) -> None:
        try:
            if await self.client.restore_session(session):
                await self.client.switch_account(AccountType.DEMO)
                self.set_status_threadsafe("Saved session restored")
            else:
                self.store.clear_session()
                self.set_status_threadsafe("Saved session expired; please login")
        except Exception as exc:
            LOGGER.exception("Session restore failed")
            self.set_status_threadsafe(f"Session restore failed: {exc}")

    def login(self) -> None:
        email = simpledialog.askstring("Login", "Quotex email:", parent=self)
        password = simpledialog.askstring("Login", "Quotex password:", parent=self, show="*")
        if email and password:
            self._submit(self._login(email, password))

    async def _login(self, email: str, password: str) -> None:
        try:
            session = await self.client.login(email, password)
            self.store.save_session(session)
            self.store.save_password(email, password)
            await self.client.switch_account(AccountType.DEMO)
            self.set_status_threadsafe("Login successful; session saved")
        except Exception as exc:
            LOGGER.exception("Login failed")
            self.set_status_threadsafe(f"Login failed: {exc}")

    def switch_account(self) -> None:
        requested = AccountType(self.account_type.get())
        if requested is AccountType.REAL and not messagebox.askyesno("REAL account warning", "REAL mode uses live funds. Continue?"):
            self.account_type.set(AccountType.DEMO.value)
            return
        self._submit(self.client.switch_account(requested))
        self.account_var.set(f"Account: {requested.value}")

    def parse_signal_box(self) -> None:
        try:
            signals = parse_signals(self.signal_text.get("1.0", "end"))
        except SignalParseError as exc:
            messagebox.showerror("Invalid signal", str(exc))
            return
        self.engine.load_signals(signals)
        self.upcoming.delete(0, "end")
        for signal in signals:
            self.upcoming.insert("end", f"{signal.scheduled_for:%Y-%m-%d %H:%M:%S} | {signal.asset} | {signal.direction.name}")
        self.set_status_threadsafe(f"Loaded {len(signals)} signals")

    def start_bot(self) -> None:
        self.risk.daily_profit_target = float(self.target_entry.get())
        self.risk.daily_loss_limit = float(self.loss_entry.get())
        self.risk.emergency_stopped = False
        if self.engine_task is None or self.engine_task.done():
            self.engine_task = self._submit(self.engine.start())

    def emergency_stop(self) -> None:
        self.risk.emergency_stopped = True
        self.engine.stop()

    def _tick(self) -> None:
        self.local_time_var.set(f"Local: {datetime.now():%Y-%m-%d %H:%M:%S}")
        self.stats_var.set(
            f"W/L: {self.engine.stats.wins}/{self.engine.stats.losses} | "
            f"Win rate: {self.engine.stats.win_rate:.2f}% | P/L: ${self.engine.stats.total_profit_loss:.2f}"
        )
        if self.engine.active_trade:
            t = self.engine.active_trade
            self.active_trade_var.set(f"Active: {t.asset} {t.direction.name} ${t.amount:.2f} MG{t.martingale_level}")
        else:
            self.active_trade_var.set("Active trade: none")
        self._submit(self._refresh_account())
        self.after(1000, self._tick)

    async def _refresh_account(self) -> None:
        try:
            self.balance_var.set(f"Balance: ${await self.client.get_balance():.2f}")
            self.server_time_var.set(f"Server: {(await self.client.get_server_time()):%Y-%m-%d %H:%M:%S}")
        except Exception:
            pass

    def add_trade_threadsafe(self, trade: TradeRecord) -> None:
        self.after(0, self._add_trade, trade)

    def _add_trade(self, trade: TradeRecord) -> None:
        self.history.insert("", "end", values=(
            trade.opened_at.strftime("%H:%M:%S"), trade.asset, trade.direction.name, f"{trade.amount:.2f}",
            trade.martingale_level, trade.result.value if trade.result else "", f"{trade.profit_loss:.2f}", trade.message,
        ))

    def set_status_threadsafe(self, message: str) -> None:
        self.after(0, self.status_var.set, message)
        LOGGER.info(message)

    def _submit(self, coro) -> asyncio.Future:
        return asyncio.run_coroutine_threadsafe(coro, self.loop)


def main() -> None:
    app = TradingBotApp()
    app.mainloop()

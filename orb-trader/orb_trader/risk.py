"""Position sizing, Indian intraday charges and the risk gate."""
from __future__ import annotations

import math
import os
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, Tuple

from .strategy import Plan, _t


def charges(buy_value: float, sell_value: float, c: dict) -> float:
    """Approximate NSE intraday equity charges for one round trip (both legs).
    Rates are configurable because they change; check your broker's sheet."""
    def brok(v):
        return min(c["brokerage_flat"], v * c["brokerage_pct"] / 100)
    b = brok(buy_value) + brok(sell_value)
    stt = sell_value * c["stt_sell_pct"] / 100
    txn = (buy_value + sell_value) * c["exchange_txn_pct"] / 100
    sebi = (buy_value + sell_value) * 10 / 1e7
    stamp = buy_value * c["stamp_buy_pct"] / 100
    gst = (b + txn + sebi) * 0.18
    return round(b + stt + txn + sebi + stamp + gst, 2)


def size(plan: Plan, r: dict, cash: float) -> Tuple[int, str]:
    """Whole shares that fit every limit, and which limit decided it."""
    per_share = plan.risk
    limits = {
        "max loss per trade": math.floor(r["max_loss_per_trade"] / per_share),
        "position cap": math.floor(r["capital"] * r["max_position_pct"] / 100 / plan.entry),
        "cash": math.floor(max(0.0, cash - r["cash_buffer"]) / plan.entry),
    }
    name = min(limits, key=limits.get)
    return max(0, limits[name]), name


@dataclass
class DayState:
    date: str
    realized_pnl: float = 0.0
    trades: int = 0
    traded_symbols: set = field(default_factory=set)
    open_risk: Dict[str, float] = field(default_factory=dict)  # symbol -> rupees at risk
    halted: str = ""


def check(plan: Plan, qty: int, st: DayState, r: dict, now: datetime, kill_file: str) -> Tuple[bool, str]:
    """PASS/BLOCK for a NEW entry. Exits are never blocked."""
    if os.path.exists(kill_file):
        return False, "kill switch is on"
    if st.halted:
        return False, f"halted: {st.halted}"
    if qty < 1:
        return False, "size is 0 shares (stop too far for max loss, or no cash)"
    if not (_t(r["entry_start"]) <= now.time() < _t(r["entry_cutoff"])):
        return False, "outside entry window"
    if plan.symbol in st.traded_symbols:
        return False, "already traded this symbol today"
    if st.trades >= r["max_trades_per_day"]:
        return False, "max trades per day reached"
    if len(st.open_risk) >= r["max_open_positions"]:
        return False, "max open positions reached"
    if plan.risk <= 0:
        return False, "no stop below entry"
    if (plan.target - plan.entry) / plan.risk < r["min_reward_risk"] - 1e-9:
        return False, "reward:risk below minimum"
    new_risk = qty * plan.risk
    worst = st.realized_pnl - sum(st.open_risk.values()) - new_risk
    if worst < -r["daily_loss_limit"]:
        return False, f"would breach daily loss limit (worst case {worst:.0f})"
    return True, "PASS"

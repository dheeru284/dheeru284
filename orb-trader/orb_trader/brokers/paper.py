"""Paper broker: real prices from a data broker, simulated fills. Sends nothing."""
from __future__ import annotations

import itertools
from typing import Dict, Optional, Tuple

from .base import Broker


class PaperBroker(Broker):
    name = "paper"

    def __init__(self, data: Broker, cash: float, slippage_pct: float = 0.05):
        self.data = data
        self._cash = cash
        self.slip = slippage_pct / 100
        self._ids = itertools.count(1)
        self.orders: Dict[str, dict] = {}

    def candles(self, *a, **k):
        return self.data.candles(*a, **k)

    def ltp(self, symbol):
        return self.data.ltp(symbol)

    def cash(self):
        return self._cash

    def _fill(self, oid, px):
        o = self.orders[oid]
        o.update(status="complete", price=round(px, 2))
        v = px * o["qty"]
        self._cash += v if o["side"] == "SELL" else -v

    def market(self, symbol, side, qty):
        oid = f"P{next(self._ids)}"
        self.orders[oid] = dict(symbol=symbol, side=side, qty=qty, kind="MKT", status="open")
        px = self.ltp(symbol)
        self._fill(oid, px * (1 + self.slip) if side == "BUY" else px * (1 - self.slip))
        return oid

    def stop_market(self, symbol, side, qty, trigger):
        oid = f"P{next(self._ids)}"
        self.orders[oid] = dict(symbol=symbol, side=side, qty=qty, kind="SLM",
                                trigger=trigger, status="open")
        return oid

    def cancel(self, oid):
        if self.orders[oid]["status"] == "open":
            self.orders[oid]["status"] = "cancelled"

    def status(self, oid) -> Tuple[str, Optional[float]]:
        o = self.orders[oid]
        if o["status"] == "open" and o["kind"] == "SLM":
            px = self.ltp(o["symbol"])
            if o["side"] == "SELL" and px <= o["trigger"]:
                self._fill(oid, min(px, o["trigger"]) * (1 - self.slip))
        return o["status"], o.get("price")

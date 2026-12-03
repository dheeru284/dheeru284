"""Angel One SmartAPI adapter (pip install smartapi-python pyotp).

Credentials come only from environment variables / .env:
ANGEL_API_KEY, ANGEL_CLIENT_CODE, ANGEL_PIN, ANGEL_TOTP_SECRET
"""
from __future__ import annotations

import json
import logging
import os
import time
import urllib.request
from datetime import date, datetime
from typing import Dict, List, Optional, Tuple

from ..strategy import Bar
from .base import Broker

log = logging.getLogger(__name__)
SCRIP_MASTER = "https://margincalculator.angelbroking.com/OpenAPI_File/files/OpenAPIScripMaster.json"
INTERVALS = {1: "ONE_MINUTE", 3: "THREE_MINUTE", 5: "FIVE_MINUTE", 15: "FIFTEEN_MINUTE"}


def _need(name: str) -> str:
    v = os.environ.get(name)
    if not v:
        raise SystemExit(f"Missing {name}. Put it in orb-trader/.env (see .env.example).")
    return v


class AngelBroker(Broker):
    name = "angel"

    def __init__(self, data_dir: str, exchange: str = "NSE"):
        from SmartApi import SmartConnect  # imported lazily so tests don't need it
        import pyotp

        self.exchange = exchange
        self.client = _need("ANGEL_CLIENT_CODE")
        self.api = SmartConnect(api_key=_need("ANGEL_API_KEY"))
        r = self.api.generateSession(self.client, _need("ANGEL_PIN"),
                                     pyotp.TOTP(_need("ANGEL_TOTP_SECRET")).now())
        if not r or not r.get("status"):
            raise SystemExit(f"Angel login failed: {r.get('message') if r else r}")
        self.data_dir = data_dir
        self._tokens: Dict[str, str] = {}
        self._last_call = 0.0

    # ---- helpers -------------------------------------------------------
    def _throttle(self, gap=0.35):
        wait = self._last_call + gap - time.time()
        if wait > 0:
            time.sleep(wait)
        self._last_call = time.time()

    def _call(self, fn, *a, retries=3):
        for i in range(retries):
            self._throttle()
            try:
                r = fn(*a)
                if r is not None and (not isinstance(r, dict) or r.get("status") is not False):
                    return r
                log.warning("Angel %s failed: %s", fn.__name__, r)
            except Exception as e:  # network blips
                log.warning("Angel %s error: %s", fn.__name__, e)
            time.sleep(1 + i)
        raise RuntimeError(f"Angel {fn.__name__} failed after {retries} tries")

    def _master(self) -> list:
        path = os.path.join(self.data_dir, f"scripmaster-{date.today()}.json")
        if not os.path.exists(path):
            os.makedirs(self.data_dir, exist_ok=True)
            log.info("Downloading Angel scrip master...")
            urllib.request.urlretrieve(SCRIP_MASTER, path)
        with open(path) as f:
            return json.load(f)

    def token(self, symbol: str) -> str:
        if not self._tokens:
            for s in self._master():
                if s.get("exch_seg") == self.exchange and s.get("symbol", "").endswith("-EQ"):
                    self._tokens[s["symbol"][:-3]] = s["token"]
        if symbol not in self._tokens:
            raise KeyError(f"{symbol} not found on {self.exchange} (EQ series)")
        return self._tokens[symbol]

    # ---- data ----------------------------------------------------------
    def candles(self, symbol, start, end, minutes) -> List[Bar]:
        r = self._call(self.api.getCandleData, {
            "exchange": self.exchange, "symboltoken": self.token(symbol),
            "interval": INTERVALS[minutes],
            "fromdate": start.strftime("%Y-%m-%d %H:%M"),
            "todate": end.strftime("%Y-%m-%d %H:%M"),
        })
        out = []
        for ts, o, h, l, c, v in r.get("data") or []:
            t = datetime.fromisoformat(ts).replace(tzinfo=None)
            out.append(Bar(t, float(o), float(h), float(l), float(c), float(v)))
        return out

    def ltp(self, symbol) -> float:
        r = self._call(self.api.ltpData, self.exchange, f"{symbol}-EQ", self.token(symbol))
        return float(r["data"]["ltp"])

    def cash(self) -> float:
        r = self._call(self.api.rmsLimit)
        return float(r["data"].get("availablecash") or r["data"].get("net") or 0)

    def open_positions(self) -> Dict[str, int]:
        r = self._call(self.api.position)
        return {p["tradingsymbol"]: int(p["netqty"]) for p in (r.get("data") or [])
                if int(p.get("netqty") or 0) != 0}

    # ---- orders --------------------------------------------------------
    def _place(self, params: dict) -> str:
        self._throttle()
        oid = self.api.placeOrder(params)
        if not oid:
            raise RuntimeError(f"order rejected by API: {params}")
        log.info("Angel order %s %s", oid, params)
        return str(oid)

    def _base(self, symbol, side, qty):
        return {"tradingsymbol": f"{symbol}-EQ", "symboltoken": self.token(symbol),
                "transactiontype": side, "exchange": self.exchange,
                "producttype": "INTRADAY", "duration": "DAY", "quantity": str(qty)}

    def market(self, symbol, side, qty):
        return self._place({**self._base(symbol, side, qty), "variety": "NORMAL",
                            "ordertype": "MARKET", "price": "0"})

    def stop_market(self, symbol, side, qty, trigger):
        return self._place({**self._base(symbol, side, qty), "variety": "STOPLOSS",
                            "ordertype": "STOPLOSS_MARKET", "triggerprice": f"{trigger:.2f}",
                            "price": "0"})

    def cancel(self, oid):
        st, _ = self.status(oid)
        if st == "open":
            self._call(self.api.cancelOrder, oid, "STOPLOSS")

    def status(self, oid) -> Tuple[str, Optional[float]]:
        r = self._call(self.api.orderBook)
        for o in r.get("data") or []:
            if str(o.get("orderid")) == str(oid):
                s = (o.get("status") or "").lower()
                px = float(o.get("averageprice") or 0) or None
                if s == "complete":
                    return "complete", px
                if s in ("rejected", "cancelled"):
                    return s, None
                return "open", None
        return "open", None

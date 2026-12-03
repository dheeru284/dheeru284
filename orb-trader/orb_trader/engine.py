"""The day loop: build the range, take breakouts, manage stops/targets,
square off, journal. Runs one session and exits."""
from __future__ import annotations

import json
import logging
import os
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta
from typing import Dict
from zoneinfo import ZoneInfo

from .journal import Journal
from .risk import DayState, charges, check, size
from .strategy import Plan, _t, find_signal

IST = ZoneInfo("Asia/Kolkata")
log = logging.getLogger("engine")


def now_ist() -> datetime:
    return datetime.now(IST).replace(tzinfo=None)


@dataclass
class Position:
    plan: Plan
    qty: int
    entry_fill: float
    entry_oid: str
    stop_oid: str
    entry_ts: str


class Engine:
    def __init__(self, cfg: dict, broker, journal: Journal, clock=now_ist, sleep=time.sleep):
        self.cfg, self.b, self.j = cfg, broker, journal
        self.s, self.r = cfg["strategy"], cfg["risk"]
        self.mode = cfg["mode"]
        self.clock, self.sleep = clock, sleep
        self.kill_file = os.path.join(cfg["data_dir"], "KILL")
        self.state_file = os.path.join(cfg["data_dir"], "state.json")
        self.st = DayState(date=self.clock().date().isoformat())
        self.pos: Dict[str, Position] = {}
        self.events = []
        self.last_bar_scanned = None
        self.errors = 0

    # ---------------------------------------------------------------- utils
    def event(self, msg, level=logging.INFO):
        log.log(level, msg)
        self.events.append(f"{self.clock():%H:%M:%S} {msg}")
        self.events = self.events[-200:]

    def save_state(self):
        data = {
            "mode": self.mode, "time": self.clock().isoformat(timespec="seconds"),
            "realized_pnl": round(self.st.realized_pnl, 2), "trades": self.st.trades,
            "halted": self.st.halted, "kill": os.path.exists(self.kill_file),
            "positions": [{**asdict(p.plan), "qty": p.qty, "fill": p.entry_fill}
                          for p in self.pos.values()],
            "events": self.events[-50:],
        }
        tmp = self.state_file + ".tmp"
        with open(tmp, "w") as f:
            json.dump(data, f, default=str, indent=1)
        os.replace(tmp, self.state_file)

    # ---------------------------------------------------------------- entries
    def scan(self, now: datetime):
        bm = self.s["bar_minutes"]
        # last completed bar start
        mins = (now.hour * 60 + now.minute) // bm * bm - bm
        last_bar = now.replace(hour=mins // 60, minute=mins % 60, second=0, microsecond=0)
        if last_bar == self.last_bar_scanned:
            return
        self.last_bar_scanned = last_bar
        start = now.replace(hour=9, minute=0, second=0, microsecond=0)
        for sym in self.cfg["watchlist"]:
            if sym in self.pos or sym in self.st.traded_symbols:
                continue
            bars = [b for b in self.b.candles(sym, start, now, bm) if b.ts <= last_bar]
            plan, why = find_signal(sym, bars, self.s)
            if not plan or plan.signal_ts != last_bar:
                continue  # only act on a FRESH breakout bar, never chase old ones
            self.try_enter(plan, now)

    def try_enter(self, plan: Plan, now: datetime):
        ltp = self.b.ltp(plan.symbol)
        if ltp > plan.entry + plan.risk * self.r["max_chase_R"]:
            self.event(f"SKIP {plan.symbol}: price {ltp} ran too far past signal {plan.entry}")
            return
        if ltp <= plan.stop:
            self.event(f"SKIP {plan.symbol}: already at/below stop")
            return
        plan.entry = ltp  # size off the real price
        qty, limiter = size(plan, self.r, self.b.cash())
        ok, why = check(plan, qty, self.st, self.r, now, self.kill_file)
        if not ok:
            self.event(f"BLOCK {plan.symbol}: {why}")
            return
        self.event(f"ENTER {plan.symbol} x{qty} @~{ltp} stop {plan.stop} target {plan.target} "
                   f"(size limited by {limiter})")
        oid = self.b.market(plan.symbol, "BUY", qty)
        fill = self.b.wait_fill(oid)
        try:
            soid = self.b.stop_market(plan.symbol, "SELL", qty, plan.stop)
        except Exception as e:
            self.event(f"STOP ORDER FAILED for {plan.symbol}: {e}; exiting now", logging.ERROR)
            self.b.wait_fill(self.b.market(plan.symbol, "SELL", qty))
            raise
        self.st.trades += 1
        self.st.traded_symbols.add(plan.symbol)
        self.st.open_risk[plan.symbol] = qty * max(0.0, fill - plan.stop)
        self.pos[plan.symbol] = Position(plan, qty, fill, oid, soid, now.isoformat())

    # ---------------------------------------------------------------- exits
    def close(self, p: Position, reason: str, now: datetime, fill: float = None):
        if fill is None:
            self.b.cancel(p.stop_oid)
            st, px = self.b.status(p.stop_oid)
            if st == "complete":  # stop filled while we were cancelling
                fill, reason = px, "stop"
            else:
                fill = self.b.wait_fill(self.b.market(p.plan.symbol, "SELL", p.qty))
        gross = (fill - p.entry_fill) * p.qty
        ch = charges(p.entry_fill * p.qty, fill * p.qty, self.cfg["charges"])
        net = gross - ch
        risk = (p.entry_fill - p.plan.stop) * p.qty
        self.j.record(day=self.st.date, mode=self.mode, symbol=p.plan.symbol, qty=p.qty,
                      entry=p.entry_fill, stop=p.plan.stop, target=p.plan.target, exit=fill,
                      reason=reason, entry_ts=p.entry_ts, exit_ts=now.isoformat(),
                      gross=round(gross, 2), charges=ch, net=round(net, 2),
                      r=round(net / risk, 3) if risk > 0 else 0)
        self.st.realized_pnl += net
        self.st.open_risk.pop(p.plan.symbol, None)
        del self.pos[p.plan.symbol]
        self.event(f"EXIT {p.plan.symbol} {reason} @ {fill} net {net:+.2f}")
        if self.st.realized_pnl <= -self.r["daily_loss_limit"]:
            self.st.halted = "daily loss limit hit"
            self.event("HALT: daily loss limit hit; no new trades today", logging.WARNING)

    def manage(self, now: datetime, squareoff: bool):
        for p in list(self.pos.values()):
            st, px = self.b.status(p.stop_oid)
            if st == "complete":
                self.close(p, "stop", now, fill=px)
            elif squareoff:
                self.close(p, "squareoff", now)
            elif self.b.ltp(p.plan.symbol) >= p.plan.target:
                self.close(p, "target", now)
            elif st in ("rejected", "cancelled"):
                self.event(f"{p.plan.symbol} stop order {st}! exiting", logging.ERROR)
                self.close(p, "stop-missing", now)

    def flatten_all(self, why: str):
        self.event(f"FLATTEN ALL: {why}", logging.WARNING)
        for p in list(self.pos.values()):
            try:
                self.close(p, "emergency", self.clock())
            except Exception as e:
                self.event(f"COULD NOT CLOSE {p.plan.symbol}: {e}. CLOSE IT IN THE ANGEL APP NOW.",
                           logging.CRITICAL)

    # ---------------------------------------------------------------- loop
    def run(self):
        s = self.s
        day = self.clock().date()
        if day.weekday() >= 5 or day.isoformat() in self.cfg.get("holidays", []):
            self.event("Market closed today (weekend/holiday). Exiting.")
            return
        or_end = (datetime.combine(day, _t(s["market_open"])) + timedelta(minutes=s["or_minutes"]))
        sq = datetime.combine(day, _t(s["squareoff"]))
        if hasattr(self.b, "open_positions"):
            stray = self.b.open_positions()
            if stray:
                self.st.halted = f"unmanaged open positions at startup: {stray}"
                self.event(f"HALT: {self.st.halted}. Close them in the Angel app; "
                           "the bot will not trade today.", logging.CRITICAL)
        self.event(f"Session start, mode={self.mode.upper()}, watchlist={len(self.cfg['watchlist'])}")
        while True:
            now = self.clock()
            try:
                if os.path.exists(self.kill_file) and self.pos:
                    self.flatten_all("kill switch")
                self.manage(now, squareoff=now >= sq)
                if (or_end + timedelta(seconds=5) <= now and now.time() < _t(self.r["entry_cutoff"])
                        and not self.st.halted and not os.path.exists(self.kill_file)):
                    self.scan(now)
                self.errors = 0
            except Exception as e:
                self.errors += 1
                self.event(f"ERROR ({self.errors}): {e!r}", logging.ERROR)
                if self.errors >= self.cfg["max_consecutive_errors"]:
                    self.st.halted = "too many errors"
                    self.flatten_all("too many consecutive errors")
            self.save_state()
            if now >= sq and not self.pos:
                self.event(f"Session done. Realized net P&L {self.st.realized_pnl:+.2f}")
                self.save_state()
                return
            self.sleep(self.cfg["poll_seconds"])

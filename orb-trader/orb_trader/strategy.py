"""Opening-range breakout (long only), as pure functions so live, paper and
backtest all run exactly the same rules."""
from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import datetime, time, timedelta
from typing import List, Optional


@dataclass
class Bar:
    ts: datetime  # bar START time, IST
    o: float
    h: float
    l: float
    c: float
    v: float


@dataclass
class Plan:
    symbol: str
    entry: float
    stop: float
    target: float
    or_high: float
    or_low: float
    signal_ts: datetime

    @property
    def risk(self) -> float:
        return self.entry - self.stop


def tick_down(p: float, tick: float = 0.05) -> float:
    return round(math.floor(round(p / tick, 6)) * tick, 2)


def tick_up(p: float, tick: float = 0.05) -> float:
    return round(math.ceil(round(p / tick, 6)) * tick, 2)


def _t(s: str) -> time:
    h, m = s.split(":")
    return time(int(h), int(m))


def opening_range(bars: List[Bar], cfg: dict):
    """(high, low) of the first `or_minutes`, or None if bars are missing."""
    start = _t(cfg["market_open"])
    end_dt = datetime.combine(datetime.today(), start) + timedelta(minutes=cfg["or_minutes"])
    end = end_dt.time()
    rng = [b for b in bars if start <= b.ts.time() < end]
    expected = cfg["or_minutes"] // cfg["bar_minutes"]
    if len(rng) < expected:
        return None
    return max(b.h for b in rng), min(b.l for b in rng)


def find_signal(symbol: str, bars: List[Bar], cfg: dict):
    """First completed bar after the opening range that CLOSES above the range
    high, before the entry cutoff. Returns (Plan|None, reason)."""
    orr = opening_range(bars, cfg)
    if orr is None:
        return None, "opening range incomplete"
    hi, lo = orr
    mid = (hi + lo) / 2
    width_pct = (hi - lo) / mid * 100
    if width_pct < cfg["min_range_pct"]:
        return None, f"range too narrow ({width_pct:.2f}%)"
    if width_pct > cfg["max_range_pct"]:
        return None, f"range too wide ({width_pct:.2f}%)"

    or_end = (datetime.combine(datetime.today(), _t(cfg["market_open"]))
              + timedelta(minutes=cfg["or_minutes"])).time()
    cutoff = _t(cfg["entry_cutoff"])
    for b in bars:
        t = b.ts.time()
        if t < or_end:
            continue
        bar_end = (b.ts + timedelta(minutes=cfg["bar_minutes"])).time()
        if bar_end > cutoff:
            break
        if cfg.get("min_volume") and b.v < cfg["min_volume"]:
            continue
        if b.c > hi:
            entry = b.c
            stop = tick_down(mid if cfg["stop_mode"] == "mid" else lo)
            risk = entry - stop
            if risk <= 0 or risk < entry * cfg["min_risk_pct"] / 100:
                return None, "stop too tight"
            target = tick_up(entry + risk * cfg["reward_risk"])
            return Plan(symbol, entry, stop, target, hi, lo, b.ts), "breakout"
    return None, "no breakout"


@dataclass
class SimResult:
    exit: float
    reason: str  # stop | target | squareoff
    exit_ts: datetime


def simulate_exit(plan: Plan, bars_after: List[Bar], cfg: dict) -> Optional[SimResult]:
    """Walk bars after the signal bar. If one bar touches both stop and target,
    assume the stop hit first (conservative)."""
    sq = _t(cfg["squareoff"])
    last = None
    for b in bars_after:
        if b.ts.time() >= sq:
            return SimResult(b.o, "squareoff", b.ts)
        if b.l <= plan.stop:
            return SimResult(min(plan.stop, b.o), "stop", b.ts)
        if b.h >= plan.target:
            return SimResult(max(plan.target, b.o), "target", b.ts)
        last = b
    if last is None:
        return None
    return SimResult(last.c, "squareoff", last.ts)

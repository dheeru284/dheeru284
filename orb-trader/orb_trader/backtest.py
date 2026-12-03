"""Replay the exact strategy + sizing + charges over past days."""
from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timedelta
from typing import Dict, List

from .risk import charges, size
from .strategy import Bar, find_signal, simulate_exit


def run_backtest(data: Dict[str, List[Bar]], cfg: dict) -> List[dict]:
    s, r = cfg["strategy"], cfg["risk"]
    by_day = defaultdict(dict)
    for sym, bars in data.items():
        for b in bars:
            by_day[b.ts.date()].setdefault(sym, []).append(b)

    trades = []
    for day in sorted(by_day):
        cands = []
        for sym, bars in by_day[day].items():
            bars.sort(key=lambda b: b.ts)
            plan, _ = find_signal(sym, bars, s)
            if plan:
                cands.append((plan, bars))
        cands.sort(key=lambda x: x[0].signal_ts)  # first signals get taken first
        day_pnl, taken = 0.0, 0
        open_until = []  # exit times of open trades
        for plan, bars in cands:
            if taken >= r["max_trades_per_day"] or day_pnl <= -r["daily_loss_limit"]:
                break
            open_until = [t for t in open_until if t > plan.signal_ts]
            if len(open_until) >= r["max_open_positions"]:
                continue
            if (plan.target - plan.entry) / plan.risk < r["min_reward_risk"]:
                continue
            qty, _ = size(plan, r, r["capital"])
            if qty < 1:
                continue
            after = [b for b in bars if b.ts > plan.signal_ts]
            res = simulate_exit(plan, after, s)
            if res is None:
                continue
            slip = cfg["paper"]["slippage_pct"] / 100
            ent, ex = plan.entry * (1 + slip), res.exit * (1 - slip)
            gross = (ex - ent) * qty
            ch = charges(ent * qty, ex * qty, cfg["charges"])
            net = gross - ch
            risk = (ent - plan.stop) * qty
            trades.append(dict(day=str(day), mode="backtest", symbol=plan.symbol, qty=qty,
                               entry=round(ent, 2), stop=plan.stop, target=plan.target,
                               exit=round(ex, 2), reason=res.reason,
                               entry_ts=plan.signal_ts.isoformat(), exit_ts=res.exit_ts.isoformat(),
                               gross=round(gross, 2), charges=ch, net=round(net, 2),
                               r=round(net / risk, 3) if risk > 0 else 0))
            day_pnl += net
            taken += 1
            open_until.append(res.exit_ts)
    return trades


def fetch_history(broker, symbols, days: int, minutes: int):
    """Angel limits 5-minute history per request, so pull 25-day chunks."""
    end = datetime.now().replace(second=0, microsecond=0)
    start = end - timedelta(days=days)
    out = {}
    for sym in symbols:
        bars, t = [], start
        while t < end:
            t2 = min(t + timedelta(days=25), end)
            bars += broker.candles(sym, t, t2, minutes)
            t = t2
        seen, uniq = set(), []
        for b in bars:
            if b.ts not in seen:
                seen.add(b.ts)
                uniq.append(b)
        out[sym] = uniq
        print(f"  {sym}: {len(uniq)} bars")
    return out

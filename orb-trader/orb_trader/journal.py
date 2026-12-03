"""SQLite trade journal and the stats that tell you whether the edge is real."""
from __future__ import annotations

import math
import sqlite3
from typing import Optional

SCHEMA = """CREATE TABLE IF NOT EXISTS trades(
 id INTEGER PRIMARY KEY, day TEXT, mode TEXT, symbol TEXT, qty INTEGER,
 entry REAL, stop REAL, target REAL, exit REAL, reason TEXT,
 entry_ts TEXT, exit_ts TEXT, gross REAL, charges REAL, net REAL, r REAL)"""


class Journal:
    def __init__(self, path: str):
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.execute(SCHEMA)
        self.db.commit()

    def record(self, **t):
        cols = ",".join(t)
        self.db.execute(f"INSERT INTO trades({cols}) VALUES({','.join('?' * len(t))})",
                        tuple(t.values()))
        self.db.commit()

    def rows(self, mode: Optional[str] = None):
        q = "SELECT * FROM trades" + (" WHERE mode=?" if mode else "") + " ORDER BY id"
        cur = self.db.execute(q, (mode,) if mode else ())
        names = [d[0] for d in cur.description]
        return [dict(zip(names, r)) for r in cur.fetchall()]


def stats(rows) -> dict:
    n = len(rows)
    if not n:
        return {"trades": 0}
    nets = [r["net"] for r in rows]
    rs = [r["r"] for r in rows]
    wins = [x for x in nets if x > 0]
    losses = [x for x in nets if x <= 0]
    eq, peak, dd = 0.0, 0.0, 0.0
    for x in nets:
        eq += x
        peak = max(peak, eq)
        dd = min(dd, eq - peak)
    mean_r = sum(rs) / n
    sd = math.sqrt(sum((x - mean_r) ** 2 for x in rs) / (n - 1)) if n > 1 else 0.0
    t = mean_r / (sd / math.sqrt(n)) if sd else 0.0
    return {
        "trades": n,
        "win_rate_pct": round(100 * len(wins) / n, 1),
        "net_pnl": round(sum(nets), 2),
        "charges": round(sum(r["charges"] for r in rows), 2),
        "avg_win": round(sum(wins) / len(wins), 2) if wins else 0,
        "avg_loss": round(sum(losses) / len(losses), 2) if losses else 0,
        "expectancy_R": round(mean_r, 3),
        "profit_factor": round(sum(wins) / -sum(losses), 2) if losses and sum(losses) else None,
        "max_drawdown": round(dd, 2),
        "t_stat": round(t, 2),
        "verdict": verdict(n, mean_r, t),
    }


def verdict(n, mean_r, t) -> str:
    if n < 50:
        return f"NOT ENOUGH TRADES ({n}/50 minimum). Keep paper trading."
    if mean_r <= 0:
        return "NEGATIVE EDGE after costs. Do not go live."
    if t < 2:
        return "Positive but not statistically convincing (t<2). Keep paper trading."
    return "Positive, statistically meaningful edge so far. Consider going live SMALL."

import copy, os, tempfile
from datetime import datetime, timedelta

import yaml

from orb_trader.backtest import run_backtest
from orb_trader.brokers.paper import PaperBroker
from orb_trader.engine import Engine
from orb_trader.journal import Journal, stats
from orb_trader.risk import DayState, charges, check, size
from orb_trader.strategy import Bar, find_signal, simulate_exit, tick_down

HERE = os.path.dirname(__file__)
CFG = yaml.safe_load(open(os.path.join(HERE, "..", "config.example.yaml")))
CFG["strategy"]["entry_cutoff"] = CFG["risk"]["entry_cutoff"]
DAY = datetime(2026, 12, 2)  # a Wednesday


def bars(closes_after_or, or_hi=101.0, or_lo=99.0, day=DAY):
    """3 opening-range bars, then 5-min bars closing at the given prices."""
    out, t = [], day.replace(hour=9, minute=15)
    for _ in range(3):
        out.append(Bar(t, 100, or_hi, or_lo, 100, 1000)); t += timedelta(minutes=5)
    prev = 100.0
    for c in closes_after_or:
        out.append(Bar(t, prev, max(prev, c) + 0.1, min(prev, c) - 0.1, c, 1000))
        prev = c; t += timedelta(minutes=5)
    return out


def test_signal_plan():
    plan, why = find_signal("X", bars([100.5, 101.5, 102]), CFG["strategy"])
    assert why == "breakout" and plan.entry == 101.5
    assert plan.stop == 100.0 and plan.target == 104.5
    assert plan.signal_ts == DAY.replace(hour=9, minute=35)


def test_no_signal_and_filters():
    assert find_signal("X", bars([100.5, 100.8]), CFG["strategy"])[0] is None
    assert "narrow" in find_signal("X", bars([101], 100.1, 99.95), CFG["strategy"])[1]
    assert "wide" in find_signal("X", bars([120], 110, 95), CFG["strategy"])[1]


def test_tick_and_charges():
    assert tick_down(100.07) == 100.05 and tick_down(100.05) == 100.05
    c = charges(50000, 50500, CFG["charges"])
    assert 40 < c < 90  # ~₹60 on a ₹50k round trip


def test_size_and_gate():
    plan, _ = find_signal("X", bars([101.5]), CFG["strategy"])
    qty, lim = size(plan, CFG["risk"], 100000)
    assert qty == 333 and lim == "max loss per trade"
    st = DayState("d")
    now = DAY.replace(hour=9, minute=40)
    assert check(plan, qty, st, CFG["risk"], now, "/nonexistent")[0]
    assert not check(plan, qty, st, CFG["risk"], DAY.replace(hour=11, minute=5), "/x")[0]
    st.realized_pnl = -1200
    ok, why = check(plan, qty, st, CFG["risk"], now, "/nonexistent")
    assert not ok and "daily loss" in why


def test_simulate_exit_stop_first():
    plan, _ = find_signal("X", bars([101.5]), CFG["strategy"])
    t = plan.signal_ts + timedelta(minutes=5)
    both = Bar(t, 101.5, 105, 99.5, 102, 1)
    assert simulate_exit(plan, [both], CFG["strategy"]).reason == "stop"
    tgt = Bar(t, 101.5, 105, 101, 104, 1)
    assert simulate_exit(plan, [tgt], CFG["strategy"]).exit == 104.5


def test_backtest_runs():
    data = {"X": bars([101.5, 102, 103, 104, 105]), "Y": bars([100.2, 100.4])}
    tr = run_backtest(data, CFG)
    assert len(tr) == 1 and tr[0]["reason"] == "target" and tr[0]["net"] > 0
    s = stats(tr)
    assert s["trades"] == 1 and "NOT ENOUGH" in s["verdict"]


class FakeData:
    """Replays bars against a simulated clock."""
    def __init__(self, path, clock):
        self.path, self.clock = path, clock
    def candles(self, sym, start, end, m):
        return [b for b in self.path[sym] if b.ts + timedelta(minutes=5) <= self.clock()]
    def ltp(self, sym):
        done = self.candles(sym, None, None, 5)
        return done[-1].c if done else 100.0


def run_day(path, cfg_over=None):
    cfg = copy.deepcopy(CFG); cfg.update(cfg_over or {})
    cfg["data_dir"] = tempfile.mkdtemp(); cfg["watchlist"] = list(path)
    t = [DAY.replace(hour=9, minute=10)]
    clock = lambda: t[0]
    def sleep(s): t[0] += timedelta(seconds=60)
    broker = PaperBroker(FakeData(path, clock), 100000, 0)
    j = Journal(os.path.join(cfg["data_dir"], "j.db"))
    Engine(cfg, broker, j, clock=clock, sleep=sleep).run()
    return j.rows("paper")


def test_engine_target_day():
    closes = [101.5, 102.5, 103.5, 104.6] + [104] * 70
    rows = run_day({"X": bars(closes)})
    assert len(rows) == 1 and rows[0]["reason"] == "target" and rows[0]["net"] > 0


def test_engine_stop_day():
    closes = [101.5, 100.5, 99.8] + [99] * 70
    rows = run_day({"X": bars(closes)})
    assert len(rows) == 1 and rows[0]["reason"] == "stop" and rows[0]["net"] < 0


def test_engine_squareoff_day():
    closes = [101.5] + [102] * 75  # goes to the close
    rows = run_day({"X": bars(closes)})
    assert len(rows) == 1 and rows[0]["reason"] == "squareoff"
    assert rows[0]["exit_ts"] >= DAY.replace(hour=15, minute=10).isoformat()


def test_engine_holiday():
    assert run_day({"X": bars([101.5])}, {"holidays": [DAY.date().isoformat()]}) == []

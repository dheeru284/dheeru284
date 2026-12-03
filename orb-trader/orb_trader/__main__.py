"""python -m orb_trader {check|backtest|run|stats|dashboard}"""
from __future__ import annotations

import argparse
import json
import logging
import os
import sys


def load_env(path=".env"):
    if os.path.exists(path):
        for line in open(path):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def load_cfg(path):
    import yaml
    if not os.path.exists(path):
        sys.exit(f"{path} not found. Copy config.example.yaml to config.yaml first.")
    cfg = yaml.safe_load(open(path))
    cfg["strategy"]["entry_cutoff"] = cfg["risk"]["entry_cutoff"]
    os.makedirs(cfg["data_dir"], exist_ok=True)
    cfg["holidays"] = [str(h) for h in cfg.get("holidays") or []]
    return cfg


def main():
    ap = argparse.ArgumentParser(prog="orb_trader")
    ap.add_argument("cmd", choices=["check", "backtest", "run", "stats", "dashboard"])
    ap.add_argument("--config", default="config.yaml")
    ap.add_argument("--days", type=int, default=90, help="backtest lookback")
    a = ap.parse_args()

    load_env()
    cfg = load_cfg(a.config)
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        handlers=[logging.StreamHandler(),
                  logging.FileHandler(os.path.join(cfg["data_dir"], "orb.log"))])
    from .journal import Journal, stats
    journal = Journal(os.path.join(cfg["data_dir"], "journal.db"))

    if a.cmd == "stats":
        for m in ("paper", "live"):
            print(m.upper(), json.dumps(stats(journal.rows(m)), indent=1))
        return

    if a.cmd == "dashboard":
        from .dashboard import serve
        serve(cfg)
        print("Dashboard on http://127.0.0.1:8765  (Ctrl+C to stop)")
        import time
        while True:
            time.sleep(3600)

    from .brokers.angel import AngelBroker
    angel = AngelBroker(cfg["data_dir"])

    if a.cmd == "check":
        print("Login OK. Available cash:", angel.cash())
        for s in cfg["watchlist"]:
            print(f"  {s}: token {angel.token(s)} ltp {angel.ltp(s)}")
        print("Open positions:", angel.open_positions() or "none")
        return

    if a.cmd == "backtest":
        from .backtest import fetch_history, run_backtest
        print(f"Fetching {a.days} days of {cfg['strategy']['bar_minutes']}-min bars...")
        data = fetch_history(angel, cfg["watchlist"], a.days, cfg["strategy"]["bar_minutes"])
        trades = run_backtest(data, cfg)
        out = os.path.join(cfg["data_dir"], "backtest.json")
        json.dump(trades, open(out, "w"), indent=1)
        print(json.dumps(stats(trades), indent=1))
        print(f"{len(trades)} trades written to {out}")
        return

    # run
    if cfg["mode"] == "live":
        if os.environ.get("ORB_CONFIRM_LIVE") != "yes":
            sys.exit("mode is live but ORB_CONFIRM_LIVE=yes is not set. Refusing to trade real money.")
        broker = angel
    else:
        from .brokers.paper import PaperBroker
        broker = PaperBroker(angel, cfg["paper"]["starting_cash"], cfg["paper"]["slippage_pct"])
    from .dashboard import serve
    from .engine import Engine
    serve(cfg)
    print(f"Dashboard on http://127.0.0.1:8765  mode={cfg['mode'].upper()}")
    eng = Engine(cfg, broker, journal)
    try:
        eng.run()
    except KeyboardInterrupt:
        eng.flatten_all("Ctrl+C")
        eng.save_state()


if __name__ == "__main__":
    main()

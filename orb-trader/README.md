# ORB Trader: automatic opening-range breakout bot for NSE (Angel One)

A fully automatic intraday bot that trades one rule on liquid NSE stocks, with
hard risk limits, a paper mode, a journal, a backtester and a local dashboard
with a kill switch.

> **Read this first.** This is software, not a money machine and not financial
> advice. Most intraday traders lose money, and a simple public strategy like
> this one has no guaranteed edge. Losses can exceed what you expect (gaps,
> slippage, outages, bugs). Only trade money you can afford to lose.

## The strategy

1. **Opening range**: high and low of 09:15–09:30.
2. **Entry**: the first 5-minute bar that **closes above** the range high,
   between 09:30 and 11:00. Buy at market only if the price hasn't run more than
   0.25R past the signal. Long only.
3. **Stop**: the range midpoint, placed immediately at Angel as a real
   SL-M order, so it protects you even if your PC dies.
4. **Target**: entry + 2× risk. The bot watches the price and exits at market.
5. **Square-off**: everything is closed at 15:10.
6. Ranges narrower than 0.3% or wider than 2.5% are skipped.

All numbers live in `config.yaml`.

## Risk limits (enforced in code before every entry)

Max loss per trade, daily loss limit (including open risk), max trades per
day, max open positions, position cap, cash buffer, minimum reward:risk, one
trade per symbol per day, and an entry time window. Exits are never blocked.
The bot also:
- halts for the day after the daily loss limit or 5 consecutive errors, and
  closes everything.
- refuses to start trading if your account already has open positions it
  didn't open.
- exits at once if a stop order can't be placed or gets rejected.
- has a **kill switch**: the dashboard button (or creating the file `data/KILL`)
  closes everything and stops new trades.

## Setup (Windows/Mac/Linux, Python 3.9+)

```bash
cd orb-trader
python -m venv .venv
.venv\Scripts\activate          # Windows   (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
copy config.example.yaml config.yaml   # Mac/Linux: cp
copy .env.example .env
```

1. Create a SmartAPI app at <https://smartapi.angelbroking.com> to get an API key.
2. Enable TOTP on your Angel account and keep the **base32 secret** (the text
   behind the QR code).
3. Fill `.env`. Never share it or commit it. `.gitignore` already excludes it,
   along with `config.yaml`, `data/` and `logs/` (SmartAPI's own logger can
   write request details there).
4. `python -m orb_trader check` logs in and prints cash, tokens and prices.

## The path to real money

| Step | Command | Move on when |
|---|---|---|
| 1. Backtest | `python -m orb_trader backtest --days 90` | Expectancy R > 0 after charges. If it's negative, change the setup or stop here. |
| 2. Paper trade | `python -m orb_trader run` with `mode: paper` | The `stats` verdict says the edge is meaningful (50+ trades, t ≥ 2). |
| 3. Live, small | `mode: live` **and** `ORB_CONFIRM_LIVE=yes` in `.env` | Start with `max_loss_per_trade: 100–200` for a month. |

**About testing for only 1–2 weeks:** with at most 3 trades a day that's about
10–30 trades, which can't tell skill from luck. `python -m orb_trader stats`
gives an honest verdict and says "NOT ENOUGH TRADES" until there are 50.
Backtesting 90+ days first gives you far more evidence, faster.

Paper mode uses Angel's real live prices but simulated fills with 0.05%
slippage. Live fills will be somewhat worse.

## Daily running

- `run_bot.bat` (Windows Task Scheduler, weekdays at 09:05) or `run_bot.sh` (cron).
  The PC must be awake from 09:05 to 15:15, so turn off sleep.
- Dashboard: <http://127.0.0.1:8765>. It refreshes every 10 s and has the KILL button.
- `python -m orb_trader stats` prints paper and live stats.
- Logs: `data/orb.log`. Trades: `data/journal.db` (SQLite).
- Add the NSE holiday list for the year to `holidays:` in `config.yaml`.

## Compliance

SEBI's retail algo-trading framework (2025) requires API orders to come
through broker-approved channels, with registration, static-IP and order-rate
rules for API users. **Confirm with Angel One what your account needs before
you go live.** Keep order rates low; this bot places only a few orders a day.

## Code map

```
orb_trader/strategy.py   ORB rules (pure functions, shared by live/paper/backtest)
orb_trader/risk.py       sizing, charges, risk gate
orb_trader/engine.py     the day loop
orb_trader/brokers/      angel.py (SmartAPI), paper.py (simulated fills)
orb_trader/backtest.py   historical replay
orb_trader/journal.py    SQLite journal + stats/verdict
orb_trader/dashboard.py  local status page + kill switch
tests/                   unit tests and full simulated sessions (pytest)
```

## Known limits

- **Long only**: no short selling.
- **Target exits use polling**: the bot checks the price every 10 s, so a target
  exit can slip a little.
- **Stop fills are worse than shown**: stops are SL-M orders, so they fill at
  market, worse in fast moves or gaps.
- **Single-PC design**: if the PC goes down, the stop still sits at Angel. The
  target and square-off depend on the bot, but Angel's own auto square-off
  (~15:15–15:20, with a fee) is the backstop.
- **Restart mid-day**: positions from before the restart are not adopted, and
  the bot halts trading for that day.

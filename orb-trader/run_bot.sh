#!/usr/bin/env bash
# cron (Mon-Fri 09:05 IST):  5 9 * * 1-5  /path/to/orb-trader/run_bot.sh
cd "$(dirname "$0")" && source .venv/bin/activate && exec python -m orb_trader run

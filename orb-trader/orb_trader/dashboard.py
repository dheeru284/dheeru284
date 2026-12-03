"""Local status page at http://127.0.0.1:8765 with a KILL button."""
from __future__ import annotations

import html
import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .journal import Journal, stats

PAGE = """<!doctype html><meta charset=utf-8><meta http-equiv=refresh content=10>
<meta name=viewport content="width=device-width,initial-scale=1">
<title>ORB Trader</title><style>
body{{font:14px system-ui;margin:16px;max-width:900px;background:#fff;color:#111}}
@media(prefers-color-scheme:dark){{body{{background:#111;color:#eee}}}}
.b{{display:inline-block;padding:2px 8px;border-radius:4px;background:{mc};color:#fff}}
table{{border-collapse:collapse;width:100%}}td,th{{border-bottom:1px solid #8884;padding:4px;text-align:left}}
button{{font-size:16px;padding:8px 16px;background:#c00;color:#fff;border:0;border-radius:6px}}
pre{{white-space:pre-wrap;font-size:12px}}</style>
<h2>ORB Trader <span class=b>{mode}</span></h2>
<p>{time} &middot; today net P&amp;L <b>{pnl}</b> &middot; trades {trades} {halt}</p>
<form method=post action=/{kact}><button>{klabel}</button></form>
<h3>Open positions</h3>{pos}
<h3>All-time ({mode}) stats</h3><pre>{stats}</pre>
<h3>Log</h3><pre>{events}</pre>"""


def serve(cfg: dict, port: int = 8765):
    d = cfg["data_dir"]
    kill = os.path.join(d, "KILL")
    jr = Journal(os.path.join(d, "journal.db"))

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            try:
                with open(os.path.join(d, "state.json")) as f:
                    s = json.load(f)
            except Exception:
                s = {"mode": cfg["mode"], "events": ["engine not running yet"], "positions": []}
            pos = "".join(f"<tr><td>{p['symbol']}</td><td>{p['qty']}</td><td>{p['fill']}</td>"
                          f"<td>{p['stop']}</td><td>{p['target']}</td></tr>" for p in s["positions"])
            k = os.path.exists(kill)
            body = PAGE.format(
                mode=html.escape(s["mode"]).upper(), mc="#c00" if s["mode"] == "live" else "#06c",
                time=s.get("time", "-"), pnl=s.get("realized_pnl", 0), trades=s.get("trades", 0),
                halt=f"&middot; <b>HALTED: {html.escape(s['halted'])}</b>" if s.get("halted") else "",
                kact="unkill" if k else "kill",
                klabel="Kill switch ON: click to allow new trades again" if k
                else "KILL: flatten everything and stop",
                pos=f"<table><tr><th>Symbol<th>Qty<th>Fill<th>Stop<th>Target</tr>{pos}</table>"
                if pos else "<p>none</p>",
                stats=html.escape(json.dumps(stats(jr.rows(s["mode"])), indent=1)),
                events=html.escape("\n".join(reversed(s.get("events", [])))))
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(body.encode())

        def do_POST(self):
            if self.path == "/kill":
                open(kill, "w").write("killed from dashboard")
            elif self.path == "/unkill" and os.path.exists(kill):
                os.remove(kill)
            self.send_response(303)
            self.send_header("Location", "/")
            self.end_headers()

    srv = ThreadingHTTPServer(("127.0.0.1", port), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv

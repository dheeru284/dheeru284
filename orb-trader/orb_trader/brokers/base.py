from __future__ import annotations

from datetime import datetime
from typing import List, Optional, Tuple

from ..strategy import Bar


class Broker:
    """Minimal interface the engine needs. Order methods return an order id."""
    name = "base"

    # market data
    def candles(self, symbol: str, start: datetime, end: datetime, minutes: int) -> List[Bar]: ...
    def ltp(self, symbol: str) -> float: ...

    # account
    def cash(self) -> float: ...

    # orders (intraday product, NSE)
    def market(self, symbol: str, side: str, qty: int) -> str: ...
    def stop_market(self, symbol: str, side: str, qty: int, trigger: float) -> str: ...
    def cancel(self, order_id: str) -> None: ...
    def status(self, order_id: str) -> Tuple[str, Optional[float]]:
        """('open'|'complete'|'rejected'|'cancelled', average fill price)"""
        ...

    def wait_fill(self, order_id: str, timeout: float = 20.0) -> float:
        import time as _t
        end = _t.time() + timeout
        while _t.time() < end:
            st, px = self.status(order_id)
            if st == "complete" and px:
                return px
            if st in ("rejected", "cancelled"):
                raise RuntimeError(f"order {order_id} {st}")
            _t.sleep(1)
        raise TimeoutError(f"order {order_id} not filled in {timeout}s")

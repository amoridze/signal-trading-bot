from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Position:
    outcome: str
    quantity: float
    entry_price: float
    market_slug: str

    def notional(self, mark_price: float) -> float:
        return abs(self.quantity) * mark_price

    def unrealized_pnl(self, mark_price: float) -> float:
        return (mark_price - self.entry_price) * self.quantity


@dataclass
class Portfolio:
    cash_usd: float
    realized_pnl_usd: float = 0.0
    position: Position | None = None

    def equity(self, mark_price: float) -> float:
        if self.position is None:
            return self.cash_usd
        return self.cash_usd + (self.position.quantity * mark_price)

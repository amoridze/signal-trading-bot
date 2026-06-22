from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Position:
    side: str
    quantity: float
    entry_price: float

    def notional(self, mark_price: float) -> float:
        return abs(self.quantity) * mark_price

    def unrealized_pnl(self, mark_price: float) -> float:
        if self.side == "long":
            return (mark_price - self.entry_price) * self.quantity
        return (self.entry_price - mark_price) * self.quantity


@dataclass
class Portfolio:
    cash_usd: float
    realized_pnl_usd: float = 0.0
    position: Position | None = None

    def equity(self, mark_price: float) -> float:
        if self.position is None:
            return self.cash_usd
        if self.position.side == "long":
            return self.cash_usd + (self.position.quantity * mark_price)
        return self.cash_usd + self.position.unrealized_pnl(mark_price)

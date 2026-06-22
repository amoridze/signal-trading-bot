from __future__ import annotations

from dataclasses import dataclass

from .portfolio import Portfolio, Position


@dataclass(frozen=True)
class OrderResult:
    status: str
    side: str
    price: float
    quantity: float
    notional_usd: float
    reason: str


class PaperExecutionClient:
    def enter(self, portfolio: Portfolio, side: str, price: float, size_usd: float, reason: str) -> OrderResult:
        if side != "buy":
            raise ValueError("public paper engine supports long entries only")
        quantity = round(size_usd / price, 8)
        portfolio.cash_usd -= size_usd
        portfolio.position = Position(side="long", quantity=quantity, entry_price=price)
        return OrderResult("filled", side, price, quantity, size_usd, reason)

    def exit(self, portfolio: Portfolio, price: float, reason: str) -> OrderResult | None:
        if portfolio.position is None:
            return None
        position = portfolio.position
        notional = round(position.quantity * price, 2)
        pnl = position.unrealized_pnl(price)
        portfolio.realized_pnl_usd += pnl
        portfolio.cash_usd += notional
        portfolio.position = None
        return OrderResult("filled", "sell", price, position.quantity, notional, reason)

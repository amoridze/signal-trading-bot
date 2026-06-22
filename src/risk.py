from __future__ import annotations

from dataclasses import dataclass

from .portfolio import Portfolio
from .signals import TradingSignal


@dataclass(frozen=True)
class RiskDecision:
    allowed: bool
    size_usd: float
    reason: str


class RiskManager:
    def __init__(
        self,
        max_position_usd: float,
        max_daily_loss_usd: float,
        stop_loss_pct: float,
        take_profit_pct: float,
    ) -> None:
        self.max_position_usd = max_position_usd
        self.max_daily_loss_usd = max_daily_loss_usd
        self.stop_loss_pct = stop_loss_pct
        self.take_profit_pct = take_profit_pct

    def evaluate_entry(self, portfolio: Portfolio, signal: TradingSignal) -> RiskDecision:
        if portfolio.realized_pnl_usd <= -abs(self.max_daily_loss_usd):
            return RiskDecision(False, 0.0, "daily_loss_limit")
        if portfolio.position is not None:
            return RiskDecision(False, 0.0, "position_already_open")
        if signal.side != "buy":
            return RiskDecision(False, 0.0, "short_disabled_public_demo")
        size_usd = min(self.max_position_usd, portfolio.cash_usd * 0.1)
        if size_usd <= 0:
            return RiskDecision(False, 0.0, "insufficient_cash")
        return RiskDecision(True, round(size_usd, 2), "ok")

    def should_exit(self, portfolio: Portfolio, mark_price: float) -> str | None:
        if portfolio.position is None:
            return None
        pnl_pct = portfolio.position.unrealized_pnl(mark_price) / (
            portfolio.position.quantity * portfolio.position.entry_price
        )
        if pnl_pct <= -abs(self.stop_loss_pct):
            return "stop_loss"
        if pnl_pct >= abs(self.take_profit_pct):
            return "take_profit"
        return None

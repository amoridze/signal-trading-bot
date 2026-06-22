from __future__ import annotations

from dataclasses import dataclass

from .indicators import basis_points_change, clamp, ema, rsi
from .market_data import MarketSnapshot


@dataclass(frozen=True)
class TradingSignal:
    action: str
    outcome: str
    confidence: float
    reason: str
    price: float
    market_slug: str


class SignalEngine:
    def __init__(
        self,
        fast_ema: int,
        slow_ema: int,
        rsi_period: int,
        min_confidence: float,
        order_book_depth: int,
    ) -> None:
        self.fast_ema = fast_ema
        self.slow_ema = slow_ema
        self.rsi_period = rsi_period
        self.min_confidence = min_confidence
        self.order_book_depth = order_book_depth
        self.prices: list[float] = []

    def update(self, snapshot: MarketSnapshot) -> TradingSignal | None:
        self.prices.append(snapshot.price)
        self.prices = self.prices[-200:]
        if len(self.prices) < max(self.slow_ema, self.rsi_period) + 2:
            return None

        fast = ema(self.prices[-self.slow_ema :], self.fast_ema)
        slow = ema(self.prices[-self.slow_ema :], self.slow_ema)
        current_rsi = rsi(self.prices, self.rsi_period)
        momentum_bps = basis_points_change(self.prices[-1], self.prices[-6])
        imbalance = snapshot.order_book.depth_imbalance(self.order_book_depth)
        microprice_delta_bps = basis_points_change(snapshot.order_book.microprice(), snapshot.order_book.mid_price)

        trend_score = clamp((fast - slow) / slow / 0.0015)
        momentum_score = clamp(momentum_bps / 25.0)
        rsi_score = clamp((current_rsi - 50.0) / 18.0)
        book_score = clamp((imbalance * 0.75) + (microprice_delta_bps / 10_000.0 * 0.25))

        weighted_score = (
            trend_score * 0.35
            + momentum_score * 0.25
            + rsi_score * 0.20
            + book_score * 0.20
        )
        confidence = 0.5 + abs(weighted_score) * 0.5
        if confidence < self.min_confidence:
            return None

        outcome = "UP" if weighted_score > 0 else "DOWN"
        reason = (
            f"ema={trend_score:.2f}; momentum={momentum_score:.2f}; "
            f"rsi={rsi_score:.2f}; book={book_score:.2f}"
        )
        return TradingSignal(
            action="buy",
            outcome=outcome,
            confidence=round(confidence, 4),
            reason=reason,
            price=snapshot.price,
            market_slug=snapshot.market_slug,
        )

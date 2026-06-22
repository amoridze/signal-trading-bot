from __future__ import annotations

import math
import random
import time
from dataclasses import dataclass


@dataclass(frozen=True)
class OrderBookLevel:
    price: float
    size: float


@dataclass(frozen=True)
class OrderBook:
    bids: list[OrderBookLevel]
    asks: list[OrderBookLevel]

    @property
    def best_bid(self) -> float:
        return self.bids[0].price

    @property
    def best_ask(self) -> float:
        return self.asks[0].price

    @property
    def spread(self) -> float:
        return self.best_ask - self.best_bid

    @property
    def mid_price(self) -> float:
        return (self.best_bid + self.best_ask) / 2.0

    def depth_imbalance(self, depth: int = 10) -> float:
        bid_depth = sum(level.price * level.size for level in self.bids[:depth])
        ask_depth = sum(level.price * level.size for level in self.asks[:depth])
        denominator = bid_depth + ask_depth
        if denominator == 0:
            return 0.0
        return (bid_depth - ask_depth) / denominator

    def microprice(self) -> float:
        top_bid = self.bids[0]
        top_ask = self.asks[0]
        denominator = top_bid.size + top_ask.size
        if denominator == 0:
            return self.mid_price
        return ((top_ask.price * top_bid.size) + (top_bid.price * top_ask.size)) / denominator


@dataclass(frozen=True)
class MarketSnapshot:
    symbol: str
    market_slug: str
    timestamp: float
    price: float
    order_book: OrderBook


class DemoMarketDataFeed:
    """Deterministic-enough demo feed for public portfolio use."""

    def __init__(self, symbol: str, start_price: float = 65_000.0) -> None:
        self.symbol = symbol
        self._tick = 0
        self._price = start_price
        self._rng = random.Random(42)

    def next_snapshot(self) -> MarketSnapshot:
        self._tick += 1
        wave = math.sin(self._tick / 8.0) * 22.0
        noise = self._rng.uniform(-12.0, 12.0)
        self._price = max(1.0, self._price + wave + noise)
        spread = max(2.0, self._price * 0.00008)
        bid = self._price - spread / 2
        ask = self._price + spread / 2
        bids = [
            OrderBookLevel(price=round(bid - i * 3.5, 2), size=round(0.3 + self._rng.random() * 1.4, 4))
            for i in range(10)
        ]
        asks = [
            OrderBookLevel(price=round(ask + i * 3.5, 2), size=round(0.3 + self._rng.random() * 1.4, 4))
            for i in range(10)
        ]
        return MarketSnapshot(
            symbol=self.symbol,
            market_slug=f"{self.symbol.lower().replace('usdt', '')}-updown-5m-demo",
            timestamp=time.time(),
            price=round(self._price, 2),
            order_book=OrderBook(bids=bids, asks=asks),
        )

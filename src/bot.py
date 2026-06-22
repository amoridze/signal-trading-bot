from __future__ import annotations

import time
from pathlib import Path

from .config import BotConfig
from .execution import PaperExecutionClient
from .logger import JsonlEventLogger
from .market_data import DemoMarketDataFeed
from .portfolio import Portfolio
from .risk import RiskManager
from .signals import SignalEngine


class TradingBot:
    def __init__(self, config: BotConfig) -> None:
        if config.bot_mode != "paper":
            raise ValueError("public demo supports paper mode only")
        self.config = config
        self.feed = DemoMarketDataFeed(config.symbol)
        self.signals = SignalEngine(
            fast_ema=config.fast_ema,
            slow_ema=config.slow_ema,
            rsi_period=config.rsi_period,
            min_confidence=config.min_confidence,
            order_book_depth=config.order_book_depth,
        )
        self.risk = RiskManager(
            max_position_usd=config.max_position_usd,
            max_daily_loss_usd=config.max_daily_loss_usd,
            stop_loss_pct=config.stop_loss_pct,
            take_profit_pct=config.take_profit_pct,
        )
        self.execution = PaperExecutionClient()
        self.portfolio = Portfolio(cash_usd=config.starting_balance_usd)
        self.events = JsonlEventLogger(Path("data/events.jsonl"))

    def step(self) -> None:
        snapshot = self.feed.next_snapshot()
        exit_reason = self.risk.should_exit(self.portfolio, snapshot.price)
        if exit_reason:
            result = self.execution.exit(self.portfolio, snapshot.price, exit_reason)
            if result is not None:
                self.events.write("exit", {"result": result, "equity": self.portfolio.equity(snapshot.price)})
                print(f"EXIT {result.side.upper()} {result.quantity} @ {result.price} | {exit_reason}")
            return

        signal = self.signals.update(snapshot)
        if signal is None:
            self.events.write(
                "market_snapshot",
                {
                    "symbol": snapshot.symbol,
                    "price": snapshot.price,
                    "best_bid": snapshot.order_book.best_bid,
                    "best_ask": snapshot.order_book.best_ask,
                    "spread": snapshot.order_book.spread,
                },
            )
            return

        decision = self.risk.evaluate_entry(self.portfolio, signal)
        self.events.write("signal", {"signal": signal, "risk": decision})
        if not decision.allowed:
            print(f"SKIP BUY {signal.outcome} @ {signal.price} | {decision.reason}")
            return

        result = self.execution.enter(
            self.portfolio,
            signal.action,
            signal.outcome,
            signal.market_slug,
            signal.price,
            decision.size_usd,
            signal.reason,
        )
        self.events.write("entry", {"result": result, "equity": self.portfolio.equity(signal.price)})
        print(f"ENTRY BUY {signal.outcome} {result.quantity} @ {result.price} | confidence={signal.confidence}")

    def run(self, max_steps: int | None = None) -> None:
        step = 0
        while max_steps is None or step < max_steps:
            self.step()
            step += 1
            time.sleep(self.config.poll_interval_sec)

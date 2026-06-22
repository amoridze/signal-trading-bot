from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class BotConfig:
    bot_mode: str = "paper"
    exchange: str = "demo"
    symbol: str = "BTCUSDT"
    poll_interval_sec: float = 2.0
    starting_balance_usd: float = 10_000.0
    max_position_usd: float = 1_000.0
    max_daily_loss_usd: float = 250.0
    stop_loss_pct: float = 0.012
    take_profit_pct: float = 0.018
    fast_ema: int = 9
    slow_ema: int = 21
    rsi_period: int = 14
    min_confidence: float = 0.62
    order_book_depth: int = 10


def _get_float(name: str, default: float) -> float:
    raw = os.getenv(name)
    if raw is None or raw.strip() == "":
        return default
    return float(raw)


def _get_int(name: str, default: int) -> int:
    raw = os.getenv(name)
    if raw is None or raw.strip() == "":
        return default
    return int(raw)


def load_config() -> BotConfig:
    load_dotenv()
    return BotConfig(
        bot_mode=os.getenv("BOT_MODE", "paper").strip().lower(),
        exchange=os.getenv("EXCHANGE", "demo").strip().lower(),
        symbol=os.getenv("SYMBOL", "BTCUSDT").strip().upper(),
        poll_interval_sec=_get_float("POLL_INTERVAL_SEC", 2.0),
        starting_balance_usd=_get_float("STARTING_BALANCE_USD", 10_000.0),
        max_position_usd=_get_float("MAX_POSITION_USD", 1_000.0),
        max_daily_loss_usd=_get_float("MAX_DAILY_LOSS_USD", 250.0),
        stop_loss_pct=_get_float("STOP_LOSS_PCT", 0.012),
        take_profit_pct=_get_float("TAKE_PROFIT_PCT", 0.018),
        fast_ema=_get_int("FAST_EMA", 9),
        slow_ema=_get_int("SLOW_EMA", 21),
        rsi_period=_get_int("RSI_PERIOD", 14),
        min_confidence=_get_float("MIN_CONFIDENCE", 0.62),
        order_book_depth=_get_int("ORDER_BOOK_DEPTH", 10),
    )

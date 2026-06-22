from __future__ import annotations


def ema(values: list[float], period: int) -> float:
    if period <= 0:
        raise ValueError("period must be positive")
    if not values:
        raise ValueError("values must not be empty")
    alpha = 2.0 / (period + 1.0)
    result = values[0]
    for value in values[1:]:
        result = (value * alpha) + (result * (1.0 - alpha))
    return result


def rsi(values: list[float], period: int = 14) -> float:
    if period <= 0:
        raise ValueError("period must be positive")
    if len(values) <= period:
        return 50.0
    gains: list[float] = []
    losses: list[float] = []
    for previous, current in zip(values[-period - 1 : -1], values[-period:]):
        delta = current - previous
        gains.append(max(delta, 0.0))
        losses.append(max(-delta, 0.0))
    average_gain = sum(gains) / period
    average_loss = sum(losses) / period
    if average_loss == 0:
        return 100.0
    relative_strength = average_gain / average_loss
    return 100.0 - (100.0 / (1.0 + relative_strength))


def basis_points_change(current: float, previous: float) -> float:
    if previous == 0:
        return 0.0
    return ((current - previous) / previous) * 10_000.0


def clamp(value: float, low: float = -1.0, high: float = 1.0) -> float:
    return max(low, min(high, value))

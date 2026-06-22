from src.indicators import basis_points_change, ema, rsi


def test_ema_tracks_latest_direction() -> None:
    values = [1, 2, 3, 4, 5]
    assert ema(values, 3) > values[0]


def test_rsi_returns_neutral_for_short_series() -> None:
    assert rsi([1, 2, 3], 14) == 50.0


def test_basis_points_change() -> None:
    assert basis_points_change(101, 100) == 100.0

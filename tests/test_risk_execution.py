from src.execution import PaperExecutionClient
from src.portfolio import Portfolio
from src.risk import RiskManager
from src.signals import TradingSignal


def test_risk_blocks_second_position() -> None:
    portfolio = Portfolio(cash_usd=1000)
    execution = PaperExecutionClient()
    execution.enter(portfolio, "buy", "UP", "btc-updown-5m-demo", 100, 100, "test")

    risk = RiskManager(100, 50, 0.01, 0.02)
    signal = TradingSignal("buy", "UP", 0.8, "test", 101, "btc-updown-5m-demo")
    decision = risk.evaluate_entry(portfolio, signal)

    assert decision.allowed is False
    assert decision.reason == "position_already_open"


def test_paper_execution_realizes_pnl() -> None:
    portfolio = Portfolio(cash_usd=1000)
    execution = PaperExecutionClient()
    execution.enter(portfolio, "buy", "UP", "btc-updown-5m-demo", 100, 100, "entry")
    result = execution.exit(portfolio, 110, "take_profit")

    assert result is not None
    assert portfolio.position is None
    assert portfolio.realized_pnl_usd > 0

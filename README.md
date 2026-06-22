# Signal Trading Bot

Clean public version of a signal-driven trading bot architecture.

The project demonstrates how to build a market data pipeline, generate signals from price and order book features, apply risk management, and execute trades in a safe paper-trading mode.

> This repository is for educational and portfolio purposes. It does not contain private keys, wallet addresses, proprietary strategy parameters, or production trading infrastructure.

## Features

- Real-time style market data loop
- Signal generation from EMA, RSI, momentum, spread, order book imbalance and microprice
- Risk controls: max position, daily loss limit, stop loss and take profit
- Long/flat paper execution engine enabled by default
- Clean adapter boundary for future live exchange integrations
- JSONL event logs for later analysis
- Unit tests for indicators, risk checks and paper execution

## Project Structure

```text
signal-trading-bot/
  src/
    config.py
    bot.py
    indicators.py
    market_data.py
    risk.py
    signals.py
    portfolio.py
    execution.py
    logger.py
    main.py
  tests/
  .env.example
  requirements.txt
```

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python -m src.main
```

Run tests:

```powershell
pytest
```

Run a short demo:

```powershell
python -m src.main --steps 80
```

## How It Works

1. `MarketDataFeed` produces price candles and order book snapshots.
2. `SignalEngine` calculates technical and order book features.
3. `RiskManager` checks capital limits and loss limits.
4. `PaperExecutionClient` simulates fills and updates the portfolio.
5. Events are written to `data/events.jsonl`.

## Portfolio Positioning

This project is intentionally public-safe. It shows architecture and engineering skill without exposing private strategy logic, exchange credentials or sensitive operational data.

Good resume wording:

> Built a signal-driven trading automation prototype in Python: real-time market data processing, order book analytics, technical indicators, risk controls, paper execution and JSONL reporting.

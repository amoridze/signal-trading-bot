# Polymarket V1 Signal Trading Bot

Public-safe archive of a signal-driven trading bot architecture originally built around Polymarket v1-style short-term Up/Down markets.

This is an archived pre-v2 version of the bot. It reflects the architecture and trading logic used before Polymarket's transition to its newer v2 API/exchange flow.

The project demonstrates how to build a market data pipeline, generate UP/DOWN outcome signals from price and order book features, apply risk management, and execute trades in a safe paper-trading mode.

> This repository is for educational and portfolio purposes. It does not contain private keys, wallet addresses, proprietary strategy parameters, production logs, or current live trading infrastructure.

## Compatibility Note

The private version worked with Polymarket v1-era behavior. After Polymarket's transition to v2, the live execution adapter would need to be rebuilt. This public repository keeps the pre-v2 architecture and paper-trading flow, not a current live connector.

## Features

- Real-time style market data loop for BTC-style Up/Down markets
- Signal generation from EMA, RSI, momentum, spread, order book imbalance and microprice
- UP/DOWN outcome-token decision model
- Risk controls: max position, daily loss limit, stop loss and take profit
- Paper execution engine enabled by default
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

1. `MarketDataFeed` produces price candles and order book snapshots for a demo Up/Down market.
2. `SignalEngine` calculates technical and order book features.
3. `SignalEngine` converts the weighted score into a `BUY UP` or `BUY DOWN` outcome signal.
4. `RiskManager` checks capital limits and loss limits.
5. `PaperExecutionClient` simulates fills and updates the portfolio.
6. Events are written to `data/events.jsonl`.

See [Source Alignment](docs/SOURCE_ALIGNMENT.md) for how this public version maps to the private source code.

## Portfolio Positioning

This project is intentionally public-safe. It shows architecture and engineering skill without exposing private strategy logic, exchange credentials or sensitive operational data.

Good resume wording:

> Built a Polymarket v1-style signal trading bot prototype in Python: real-time market data processing, order book analytics, UP/DOWN outcome signals, risk controls, paper execution and JSONL reporting.

# Source Alignment

This repository is a public-safe reconstruction of a private Polymarket v1 signal-trading codebase.

It is an archived pre-v2 version of the bot and documents the architecture used before Polymarket moved to its newer v2 API/exchange flow.

It intentionally keeps the architecture and engineering ideas, while removing:

- private keys and wallet addresses;
- live Polymarket v1 credentials and endpoints;
- proprietary thresholds and strategy parameters;
- production logs and market-specific operational data;
- direct order submission code that depended on the old Polymarket API behavior.

## What It Corresponds To

The original codebase included several related modules:

- `poly_round_monitor.py` - monitored BTC/ETH/XRP short-term Up/Down markets, spot price, best bid/ask, spread, depth, mid-price, microprice and order book imbalance.
- `poly_copytrader.py` - generated directional decisions using EMA, RSI, VWAP, momentum, volatility, order book imbalance, taker ratio and open-interest context.
- `poly_fullset_bot.py` - evaluated entry conditions using best ask, full-set cost, liquidity, time remaining, edge and capital limits.
- `low price bot.py` and `poly_low_price_paper_bot.py` - placed and simulated outcome-token orders, tracked fills/cancels, queue state, paper events and JSON summaries.

The public version maps those ideas into a smaller, reviewable project:

| Original concept | Public module |
| --- | --- |
| BTC/crypto short-term market monitor | `src/market_data.py` |
| best bid/ask, spread, depth, microprice | `src/market_data.py` |
| EMA / RSI / momentum / book imbalance signal | `src/signals.py` |
| buy UP/DOWN outcome-token decision | `src/signals.py`, `src/execution.py` |
| max position, loss limits, stop/take-profit | `src/risk.py` |
| paper execution and portfolio state | `src/execution.py`, `src/portfolio.py` |
| JSONL event logs for analysis | `src/logger.py` |

## API Compatibility Note

The private bot was built around Polymarket v1-era behavior. After Polymarket's transition to v2, the original live execution layer is not expected to work without a new adapter.

This repository therefore defaults to paper mode and demonstrates the archived pre-v2 trading-system architecture rather than claiming current live exchange compatibility.

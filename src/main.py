from __future__ import annotations

import argparse

from .bot import TradingBot
from .config import load_config


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the signal trading bot demo.")
    parser.add_argument("--steps", type=int, default=None, help="Stop after N loop iterations.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    config = load_config()
    bot = TradingBot(config)
    bot.run(max_steps=args.steps)


if __name__ == "__main__":
    main()

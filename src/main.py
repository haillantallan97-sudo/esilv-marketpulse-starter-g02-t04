import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.analytics import (
    align_series,
    calculate_period_return,
    normalize_base_100,
)
from src.providers.bloomberg_provider import fetch_bloomberg_prices


from pathlib import Path
import csv
import json


DATA_DIR = Path("data/sample")

# These starter values mirror config/settings.yml.
# settings.yml is a human-readable configuration contract in the CORE.
# Parsing YAML is optional and is not required by the 18-hour lab sequence.
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]

def get_first_close(prices):
    return float(prices[0]["close"])


def get_last_close(prices):
    return float(prices[-1]["close"])

def get_first_date(prices):
    return prices[0]["date"]


def get_last_date(prices):
    return prices[-1]["date"]

def display_market_summary(asset, prices, show_currency=True):
    print("--- Market summary ---")
    print(asset["ticker"], "-", asset["name"])
    print("Market :", asset["market"])
    print("Observations :", len(prices))
    print("First date :", get_first_date(prices))
    print("Last date  :", get_last_date(prices))

    first_close = get_first_close(prices)
    last_close = get_last_close(prices)

    if show_currency:
        currency = " " + asset["currency"]
    else:
        currency = ""

    print("First close :", f"{first_close:.2f}" + currency)
    print("Last close  :", f"{last_close:.2f}" + currency)
    print()

def _closing_prices(ticker, mode):
    rows = fetch_bloomberg_prices(ticker, mode=mode)
    return pd.Series(
        [row["close"] for row in rows],
        index=[row["date"] for row in rows],
        dtype=float,
    )


def _base_100_rows(prices, ticker):
    return [
        {"date": str(date), "ticker": ticker, "value": float(value)}
        for date, value in normalize_base_100(prices).items()
    ]


def build_market_snapshot(mode="APPROVED_SAMPLE"):
    instruments = load_instruments()
    instrument, benchmark = instruments["instrument"], instruments["benchmark"]
    a_ticker, b_ticker = instrument["ticker"], benchmark["ticker"]
    a, b = align_series(
        _closing_prices(a_ticker, mode), _closing_prices(b_ticker, mode)
    )
    if len(a) < 2:
        raise ValueError("At least two common observations are required.")

    a_return = calculate_period_return(a) * 100
    b_return = calculate_period_return(b) * 100
    a_rows = _base_100_rows(a, a_ticker)
    return {
        "provider": mode,
        "period": f'{a_rows[0]["date"]} to {a_rows[-1]["date"]}',
        "frequency": "Daily",
        "instrument": instrument,
        "benchmark": benchmark,
        "instrument_return": a_return,
        "benchmark_return": b_return,
        "relative_performance": a_return - b_return,
        "instrument_base_100": a_rows,
        "benchmark_base_100": _base_100_rows(b, b_ticker),
    }


def print_market_snapshot(snapshot):
    print("=== MarketPulse ===")
    print(f'Provider: {snapshot["provider"]}')
    print(f'Period: {snapshot["period"]} | {snapshot["frequency"]}')
    print(f'{snapshot["instrument"]["ticker"]}: {snapshot["instrument_return"]:+.2f}%')
    print(f'{snapshot["benchmark"]["ticker"]}: {snapshot["benchmark_return"]:+.2f}%')
    print(f'Relative performance: {snapshot["relative_performance"]:+.2f} pts')
    print(f'Common observations: {len(snapshot["instrument_base_100"])}')


def main():
    print_market_snapshot(build_market_snapshot())


if __name__ == "__main__":
    main()

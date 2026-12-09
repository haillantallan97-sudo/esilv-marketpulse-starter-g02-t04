from math import isclose
from unittest import TestCase
from unittest.mock import patch

from src.main import build_market_snapshot


class SnapshotTests(TestCase):
    def test_minimum_common_dates(self):
        dates = ["2026-09-01", "2026-09-02", "2026-09-03", "2026-09-04"]
        instrument = [{"date": date, "close": close}
                      for date, close in zip(dates[:2], [100, 110])]
        for count in (0, 1, 2):
            benchmark = [{"date": date, "close": close}
                         for date, close in zip(dates[2-count:4-count], [100, 105])]
            with self.subTest(count=count), patch("src.main.fetch_bloomberg_prices",
                                                  side_effect=[instrument, benchmark]):
                if count < 2:
                    with self.assertRaises(ValueError):
                        build_market_snapshot()
                else:
                    snapshot = build_market_snapshot()
                    self.assertTrue(isclose(snapshot["relative_performance"], 5))
                    for key in ("instrument_base_100", "benchmark_base_100"):
                        self.assertEqual([row["date"] for row in snapshot[key]], dates[:2])
                        self.assertEqual(snapshot[key][0]["value"], 100)

    def test_approved_sample(self):
        snapshot = build_market_snapshot()
        self.assertEqual(snapshot["provider"], "APPROVED_SAMPLE")
        self.assertGreaterEqual(len(snapshot["instrument_base_100"]), 2)
        self.assertTrue(isclose(snapshot["instrument_return"] - snapshot["benchmark_return"],
                                snapshot["relative_performance"], abs_tol=1e-9))

from math import isclose
from unittest import TestCase
from unittest.mock import patch

from src.dashboard import create_base_100_figure
from src.main import build_market_snapshot
from src.providers.bloomberg_provider import fetch_bloomberg_prices


class CheckpointC(TestCase):
    def test_common_dates(self):
        dates = ["2026-09-01", "2026-09-02", "2026-09-03", "2026-09-04"]
        a = [{"date": date, "close": close} for date, close in zip(dates[:2], [100, 110])]
        for count in (0, 1, 2):
            b = [{"date": date, "close": close}
                 for date, close in zip(dates[2-count:4-count], [100, 105])]
            with self.subTest(count=count), patch("src.main.fetch_bloomberg_prices",
                                                  side_effect=[a, b]):
                if count < 2:
                    with self.assertRaisesRegex(ValueError, "no common date|two common"):
                        build_market_snapshot()
                else:
                    self.assertTrue(isclose(build_market_snapshot()["relative_performance"], 5))

    def test_figure(self):
        snapshot = build_market_snapshot()
        self.assertEqual(snapshot["provider"], "APPROVED_SAMPLE")
        a, b = snapshot["instrument_base_100"], snapshot["benchmark_base_100"]
        dates = [row["date"] for row in a]
        self.assertGreaterEqual(len(dates), 2)
        self.assertEqual(dates, [row["date"] for row in b])
        self.assertTrue(isclose(a[0]["value"], 100))
        self.assertTrue(isclose(b[0]["value"], 100))
        self.assertTrue(isclose(snapshot["instrument_return"] - snapshot["benchmark_return"],
                                snapshot["relative_performance"], abs_tol=1e-9))
        for theme in ("dark", "light"):
            figure = create_base_100_figure(snapshot, theme)
            self.assertEqual(len(figure.data), 2)
            for trace, rows in zip(figure.data, [a, b]):
                self.assertEqual(list(trace.x), dates)
                self.assertEqual(list(trace.y), [row["value"] for row in rows])
            self.assertEqual(len(create_base_100_figure(snapshot, theme, False).data), 1)

    def test_live_hook(self):
        with self.assertRaises(NotImplementedError):
            fetch_bloomberg_prices("AAPL", mode="LIVE")

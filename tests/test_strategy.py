import math
import unittest

from bot.strategy import generate_signal, linear_regression_predict


class StrategyTests(unittest.TestCase):
    def test_empty_history(self):
        with self.assertRaisesRegex(ValueError, "empty"):
            linear_regression_predict([])
        with self.assertRaisesRegex(ValueError, "empty"):
            generate_signal([], 0.01)

    def test_invalid_price_anywhere_in_history(self):
        for price in (math.nan, math.inf, -math.inf, 0, -1):
            for history in ([price], [10, price, 12]):
                with self.subTest(history=history), self.assertRaisesRegex(
                    ValueError, "finite and positive"
                ):
                    generate_signal(history, 0.01)

    def test_invalid_threshold(self):
        for threshold in (math.nan, math.inf, -math.inf, -0.01):
            with self.subTest(threshold=threshold), self.assertRaisesRegex(
                ValueError, "Threshold"
            ):
                generate_signal([10, 11], threshold)

    def test_single_price(self):
        result = generate_signal([10], 0)
        self.assertEqual(result.predicted_price, 10)
        self.assertEqual(result.action, "hold")

    def test_valid_series(self):
        for history, expected, action in (
            ([10, 11, 12], 13, "buy"),
            ([12, 11, 10], 9, "sell"),
            ([10, 10, 10], 10, "hold"),
        ):
            with self.subTest(history=history):
                result = generate_signal(history, 0.01)
                self.assertAlmostEqual(result.predicted_price, expected)
                self.assertEqual(result.action, action)

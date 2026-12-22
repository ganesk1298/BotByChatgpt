from dataclasses import dataclass
from math import isfinite
from typing import List

import numpy as np


@dataclass
class SignalResult:
    action: str
    predicted_price: float
    last_price: float


def linear_regression_predict(prices: List[float]) -> float:
    if not prices:
        raise ValueError("Price history is empty")
    if any(not isfinite(price) or price <= 0 for price in prices):
        raise ValueError("Prices must be finite and positive")
    if len(prices) == 1:
        return prices[-1]
    x = np.arange(len(prices))
    y = np.array(prices)
    slope, intercept = np.polyfit(x, y, 1)
    next_index = len(prices)
    return float(slope * next_index + intercept)


def generate_signal(prices: List[float], threshold: float) -> SignalResult:
    if not isfinite(threshold) or threshold < 0:
        raise ValueError("Threshold must be finite and nonnegative")
    predicted_price = linear_regression_predict(prices)
    last_price = prices[-1]
    upper = last_price * (1 + threshold)
    lower = last_price * (1 - threshold)

    if predicted_price > upper:
        action = "buy"
    elif predicted_price < lower:
        action = "sell"
    else:
        action = "hold"

    return SignalResult(
        action=action,
        predicted_price=predicted_price,
        last_price=last_price,
    )

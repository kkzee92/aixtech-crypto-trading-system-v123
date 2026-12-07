"""Synthetic data generator for paper-only research (v123)."""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_synthetic_candles(n: int = 200, asset_class: str = "major", seed: int = 42) -> pd.DataFrame:
    np.random.seed(seed)
    start = datetime.utcnow() - timedelta(hours=n)
    timestamps = [start + timedelta(hours=i) for i in range(n)]
    base = {
        "major": 65000,
        "large_alt": 3000,
        "mid_alt": 50,
        "small_alt": 0.5,
        "defi": 120,
        "stable": 1.0,
        "high_vol": 0.05,
        "perp": 65000,
    }.get(asset_class, 100)
    vol_scale = {
        "stable": 0.0005,
        "major": 0.012,
        "large_alt": 0.018,
        "mid_alt": 0.028,
        "small_alt": 0.045,
        "high_vol": 0.055,
        "defi": 0.025,
        "perp": 0.015,
    }.get(asset_class, 0.02)
    returns = np.random.normal(0.00003, vol_scale, n)
    # Multi-regime: mild trend + high-vol burst
    returns[n//4:3*n//4] += 0.0001
    returns[3*n//4:] *= 1.8  # volatility regime shift
    close = base * np.exp(np.cumsum(returns))
    open_ = np.roll(close, 1)
    open_[0] = close[0]
    high = np.maximum(open_, close) * (1 + np.abs(np.random.normal(0, 0.006, n)))
    low = np.minimum(open_, close) * (1 - np.abs(np.random.normal(0, 0.006, n)))
    volume = np.random.lognormal(11, 1.1, n)
    df = pd.DataFrame({
        "timestamp": timestamps,
        "open": open_,
        "high": high,
        "low": low,
        "close": close,
        "volume": volume
    })
    df["onchain_proxy"] = np.random.normal(0, 0.4, n).cumsum()
    df["funding_proxy"] = np.random.normal(0, 0.0004, n)
    df["liquidity_proxy"] = np.random.lognormal(6, 0.4, n)
    return df

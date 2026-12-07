import pandas as pd
from crypto_trading.data import generate_synthetic_candles
from crypto_trading.strategies import generate_signals

def test_generate_signals_major():
    df = generate_synthetic_candles(100, "major")
    sigs = generate_signals(df, "major")
    assert len(sigs) >= 1
    assert "side" in sigs[-1]
    assert sigs[-1]["side"] in ("buy", "sell", "hold")

def test_generate_signals_high_vol():
    df = generate_synthetic_candles(80, "high_vol")
    sigs = generate_signals(df, "high_vol")
    assert len(sigs) >= 1

"""Multi-factor adaptive strategies per asset class (v123)."""
import pandas as pd
import numpy as np
from typing import List, Dict, Any

def _rsi(series: pd.Series, period: int = 14) -> pd.Series:
    delta = series.diff()
    gain = delta.where(delta > 0, 0).rolling(period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(period).mean()
    rs = gain / (loss + 1e-8)
    return 100 - (100 / (1 + rs))

def _macd_hist(series: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.Series:
    ema_fast = series.ewm(span=fast, adjust=False).mean()
    ema_slow = series.ewm(span=slow, adjust=False).mean()
    macd = ema_fast - ema_slow
    signal_line = macd.ewm(span=signal, adjust=False).mean()
    return macd - signal_line

def _bb_percent_b(series: pd.Series, period: int = 20, std_dev: float = 2.0) -> pd.Series:
    ma = series.rolling(period).mean()
    std = series.rolling(period).std()
    upper = ma + std_dev * std
    lower = ma - std_dev * std
    return (series - lower) / (upper - lower + 1e-8)

def _stochastic(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> pd.Series:
    lowest_low = low.rolling(period).min()
    highest_high = high.rolling(period).max()
    return 100 * (close - lowest_low) / (highest_high - lowest_low + 1e-8)

def _williams_r(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> pd.Series:
    highest_high = high.rolling(period).max()
    lowest_low = low.rolling(period).min()
    return -100 * (highest_high - close) / (highest_high - lowest_low + 1e-8)

def _atr(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> pd.Series:
    tr = pd.concat([
        high - low,
        (high - close.shift()).abs(),
        (low - close.shift()).abs()
    ], axis=1).max(axis=1)
    return tr.rolling(period).mean()

def _adx_proxy(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> pd.Series:
    up = high.diff()
    down = -low.diff()
    plus_dm = np.where((up > down) & (up > 0), up, 0)
    minus_dm = np.where((down > up) & (down > 0), down, 0)
    atr = _atr(high, low, close, period)
    plus_di = 100 * pd.Series(plus_dm).rolling(period).mean() / (atr + 1e-8)
    minus_di = 100 * pd.Series(minus_dm).rolling(period).mean() / (atr + 1e-8)
    dx = 100 * (plus_di - minus_di).abs() / (plus_di + minus_di + 1e-8)
    return dx.rolling(period).mean()

def _ichimoku_proxy(high: pd.Series, low: pd.Series, close: pd.Series) -> Dict[str, float]:
    tenkan = (high.rolling(9).max() + low.rolling(9).min()) / 2
    kijun = (high.rolling(26).max() + low.rolling(26).min()) / 2
    senkou_a = ((tenkan + kijun) / 2).shift(26)
    senkou_b = ((high.rolling(52).max() + low.rolling(52).min()) / 2).shift(26)
    return {
        "tenkan": float(tenkan.iloc[-1]),
        "kijun": float(kijun.iloc[-1]),
        "senkou_a": float(senkou_a.iloc[-1]) if not pd.isna(senkou_a.iloc[-1]) else float(close.iloc[-1]),
        "senkou_b": float(senkou_b.iloc[-1]) if not pd.isna(senkou_b.iloc[-1]) else float(close.iloc[-1]),
        "cloud_bullish": float(senkou_a.iloc[-1] > senkou_b.iloc[-1]) if not pd.isna(senkou_a.iloc[-1]) else 0.0
    }

def generate_signals(df: pd.DataFrame, asset_class: str = "major") -> List[Dict[str, Any]]:
    if len(df) < 60:
        return []
    close = df["close"]
    high = df["high"]
    low = df["low"]
    volume = df["volume"]
    vol = close.pct_change().rolling(20).std().iloc[-1] or 0.02
    atr_val = _atr(high, low, close).iloc[-1] or (close.iloc[-1] * 0.01)
    adaptive_thresh = max(1.5, min(3.0, 2.0 + (vol - 0.02) * 20))

    rsi = _rsi(close).iloc[-1]
    macd_h = _macd_hist(close).iloc[-1]
    bb_b = _bb_percent_b(close).iloc[-1]
    stoch = _stochastic(high, low, close).iloc[-1]
    will_r = _williams_r(high, low, close).iloc[-1]
    adx = _adx_proxy(high, low, close).iloc[-1] or 20.0
    ichi = _ichimoku_proxy(high, low, close)
    ema9 = close.ewm(span=9).mean().iloc[-1]
    ema21 = close.ewm(span=21).mean().iloc[-1]
    ema50 = close.ewm(span=50).mean().iloc[-1]
    ema200 = close.ewm(span=200).mean().iloc[-1] if len(close) > 200 else ema50
    trend = 1 if (ema9 > ema21 > ema50 > ema200) else (-1 if (ema9 < ema21 < ema50 < ema200) else 0)

    # Simple OBV proxy slope / volume delta
    obv_proxy = (np.sign(close.diff()) * volume).cumsum()
    vol_slope = (obv_proxy.iloc[-1] - obv_proxy.iloc[-10]) / (obv_proxy.iloc[-10] + 1e-8) if len(obv_proxy) > 10 else 0
    vol_delta = volume.iloc[-1] / (volume.rolling(20).mean().iloc[-1] + 1e-8)

    # Asset-class specific weighting + regime adaptation
    if asset_class in ("high_vol", "small_alt"):
        rsi_w, bb_w, macd_w, stoch_w, atr_w = 0.25, 0.20, 0.10, 0.25, 0.20
        thresh_mult = 1.25
    elif asset_class == "stable":
        rsi_w, bb_w, macd_w, stoch_w, atr_w = 0.20, 0.40, 0.15, 0.10, 0.15
        thresh_mult = 0.65
    elif asset_class == "perp":
        rsi_w, bb_w, macd_w, stoch_w, atr_w = 0.25, 0.20, 0.25, 0.10, 0.20
        thresh_mult = 1.0
    else:
        rsi_w, bb_w, macd_w, stoch_w, atr_w = 0.25, 0.20, 0.20, 0.15, 0.20
        thresh_mult = 1.0

    # Regime boost for strong multi-horizon trend or high ADX
    if abs(trend) == 1 or adx > 25:
        thresh_mult *= 0.82

    atr_norm = atr_val / (close.iloc[-1] + 1e-8)
    score = (
        (50 - rsi) / 50 * rsi_w +
        (0.5 - bb_b) * 2 * bb_w +
        np.tanh(macd_h / (close.iloc[-1] * 0.001 + 1e-8)) * macd_w +
        (50 - stoch) / 50 * stoch_w +
        np.tanh(vol_slope) * 0.08 +
        np.tanh((vol_delta - 1) * 2) * 0.05 +
        (adx - 25) / 50 * atr_w * 0.5 +
        (1 if ichi["cloud_bullish"] else -1) * 0.05 +
        np.tanh((close.iloc[-1] - ichi["kijun"]) / (atr_val + 1e-8)) * 0.05
    ) * (1 if trend >= 0 else -1)

    signals = []
    last_close = float(close.iloc[-1])
    if score > adaptive_thresh * thresh_mult * 0.26:
        signals.append({
            "side": "buy",
            "asset_class": asset_class,
            "price": last_close,
            "score": float(score),
            "rsi": float(rsi),
            "bb_percent_b": float(bb_b),
            "macd_hist": float(macd_h),
            "stochastic": float(stoch),
            "williams_r": float(will_r),
            "atr": float(atr_val),
            "adx_proxy": float(adx),
            "ichimoku": ichi,
            "reason": "multi_factor_bullish_v123"
        })
    elif score < -adaptive_thresh * thresh_mult * 0.26:
        signals.append({
            "side": "sell",
            "asset_class": asset_class,
            "price": last_close,
            "score": float(score),
            "rsi": float(rsi),
            "bb_percent_b": float(bb_b),
            "macd_hist": float(macd_h),
            "stochastic": float(stoch),
            "williams_r": float(will_r),
            "atr": float(atr_val),
            "adx_proxy": float(adx),
            "ichimoku": ichi,
            "reason": "multi_factor_bearish_v123"
        })
    else:
        signals.append({
            "side": "hold",
            "asset_class": asset_class,
            "price": last_close,
            "score": float(score),
            "reason": "neutral"
        })
    return signals

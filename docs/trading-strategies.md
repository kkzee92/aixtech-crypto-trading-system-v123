# Trading Strategies (v123)

## Multi-Factor Adaptive Framework
Each asset class receives a weighted combination of:
- RSI (relative strength)
- Bollinger %B (mean-reversion / breakout)
- MACD histogram (momentum)
- Stochastic Oscillator
- Williams %R (supplementary)
- ATR (volatility normalization)
- ADX proxy (trend strength)
- Ichimoku cloud proxy (tenkan/kijun/senkou spans)
- Multi-horizon EMA (9/21/50/200) trend filter
- OBV-style volume proxy slope / volume delta
- Adaptive threshold scaled by recent realized volatility, ATR, and regime

### Asset-Class Weights (illustrative)
| Asset Class | RSI | BB | MACD | Stoch | ATR/ADX Weight | Threshold Multiplier |
|-------------|-----|----|------|-------|----------------|----------------------|
| major       | 0.25|0.20| 0.20 | 0.15  | 0.20           | 1.0                  |
| mid_alt     | 0.25|0.20| 0.20 | 0.15  | 0.20           | 1.0                  |
| small_alt / high_vol | 0.25 | 0.20 | 0.10 | 0.25 | 0.20      | 1.25         |
| stable      | 0.20|0.40| 0.15 | 0.10  | 0.15           | 0.65                 |
| perp        | 0.25|0.20| 0.25 | 0.10  | 0.20           | 1.0                  |
| defi        | 0.25|0.20| 0.20 | 0.15  | 0.20           | 1.0                  |

Strong multi-horizon trend and high ADX reduce threshold. Signals are generated only when the composite score exceeds an adaptive threshold. All outputs are paper signals only.

## Risk Gates
- Volatility-scaled / ATR-normalized position sizing stubs
- Anomaly veto (residual, autocorrelation, entropy, spectral, ATR extremes)
- Rate limiter + circuit breaker on generation
- Audit of every demo run

# AIxTech Crypto Trading System v123

> Enhanced paper-only automated cryptocurrency trading information system with advanced multi-factor adaptive strategies per asset class (RSI, MACD, Bollinger %B, Stochastic, Williams %R, ATR, ADX proxy, Ichimoku cloud proxy, multi-horizon EMA confirmation, OBV-style volume proxies, adaptive volatility and regime thresholds), advanced anomaly detection, and strengthened zero-trust cyber and data security architecture. Research and educational purposes only.

**Disclaimer:** No live order execution, no withdrawal permissions, no financial advice. Cryptocurrency trading involves substantial risk of loss. This is a paper-only information and signal system.

## Overview
Builds on previous versions (v11–v122) and AI coding-agent harness patterns from zeekiankok92. v123 enhancements include:

- Refined asset-class strategies with ATR, ADX proxy, Ichimoku cloud proxy (tenkan/kijun/senkou), enhanced multi-horizon (9/21/50/200 EMA), volume delta, adaptive regime detection (vol + trend persistence + multi-scale), liquidity weighting
- Advanced risk gates with multi-stat, residual, correlation, autocorrelation, entropy, spectral, and ATR-normalized anomaly vetoes + circuit-breaker stubs
- Strengthened zero-trust security: expanded secret redaction (API keys, tokens, private keys, 0x patterns, mnemonics), HMAC-signed Merkle audit logs, adaptive token-bucket rate limiting with burst, input validation, optional encryption stubs, key rotation stubs, and circuit-breaker patterns
- Synthetic data mode by default for CI and safe agent development
- CI gates (tests, basic security checks)

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m crypto_trading demo
PYTHONPATH=src python -m crypto_trading demo --asset-class mid_alt
PYTHONPATH=src python -m crypto_trading demo --asset-class perp
PYTHONPATH=src python -m crypto_trading demo --asset-class high_vol
```

## Architecture
See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Strategies
See [docs/trading-strategies.md](docs/trading-strategies.md).

## Security
See [SECURITY.md](SECURITY.md).

## Licence
MIT

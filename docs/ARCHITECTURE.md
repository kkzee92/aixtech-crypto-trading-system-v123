# Cyber and Data Security Architecture (v123 Zero-Trust)

## Threat Model
- API key or credential leakage
- Data exfiltration of signals, positions, or strategies
- Market data manipulation or anomalous regimes
- Strategy reverse engineering
- Supply-chain / dependency risks
- Insider or process-level privilege escalation

## Security Layers

### 1. Identity & Access
- No hard-coded secrets. Environment or encrypted vault only.
- Scoped, short-lived credentials (read-only for research).
- Principle of least privilege per module.
- Key rotation stubs for research credentials.

### 2. Data Protection
- Redaction of secrets in all logs and outputs (including 0x patterns, mnemonics).
- HMAC-signed audit entries.
- Merkle tree integrity for the audit log.
- Optional encryption stubs for sensitive research data.
- No plaintext sensitive data persisted beyond necessity.

### 3. Runtime Protection
- Adaptive token-bucket rate limiting with burst capacity.
- Multi-stat anomaly detection (volatility, residual, autocorrelation, entropy, spectral, ATR-normalized proxies).
- Circuit-breaker pattern on extreme scores or data quality failures.
- Strict input validation on synthetic and external feeds.

### 4. Monitoring & Response
- Immutable append-only audit log with hash chaining.
- Merkle root for integrity verification.
- Alerting stubs on rate-limit hits, anomaly vetoes, or circuit-breaker trips.

### 5. Secure Development
- Paper-only by default.
- CI includes basic secret scanning and unit tests.
- Dependency pinning recommended.

## Asset Class Considerations
- **Major / Large-alt**: Balanced multi-factor (RSI + BB + MACD + Stochastic + ATR/ADX) with multi-horizon confirmation.
- **Mid / Small / High-vol**: Higher oscillator weight, wider adaptive thresholds, volume proxy and ATR emphasis.
- **Stable**: Tighter thresholds, mean-reversion bias, lower volatility sensitivity.
- **Perp**: Funding-aware proxies, moderate leverage awareness in sizing (paper only), ATR-normalized.
- **DeFi**: Liquidity and on-chain proxy weighting.

All strategies remain paper-only. No live execution path is implemented.

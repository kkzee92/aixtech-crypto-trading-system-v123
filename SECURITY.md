# Security Policy

This is a research-only paper trading information system. No live trading, no real keys, no order execution.

- All secrets must be redacted in logs and outputs.
- Audit logs are append-only with Merkle roots and HMAC signatures.
- Rate limiting, anomaly detection, and circuit breakers are enforced on signal generation.
- Key rotation stubs and enhanced redaction patterns are included.
- Report issues via GitHub issues or private channels.

See docs/ARCHITECTURE.md for full zero-trust design.

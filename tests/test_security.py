from crypto_trading.security import redact_secrets, AuditLog, RateLimiter, CircuitBreaker, rotate_key_stub

def test_redact():
    text = "key=sk-abcdefghijklmnopqrstuvwxyz secret=xyz 0x1234567890abcdef1234567890abcdef12345678"
    redacted = redact_secrets(text)
    assert "***REDACTED***" in redacted
    assert "abcdefghijklmnopqrstuvwxyz" not in redacted

def test_audit_merkle():
    audit = AuditLog()
    audit.log({"action": "test"})
    audit.log({"action": "test2"})
    root = audit.merkle_root()
    assert len(root) == 64

def test_rate_limiter():
    lim = RateLimiter(capacity=2, refill_rate=0.1)
    assert lim.allow()
    assert lim.allow()
    assert not lim.allow()

def test_circuit_breaker():
    cb = CircuitBreaker(failure_threshold=2)
    assert cb.allow()
    cb.record_failure()
    cb.record_failure()
    assert not cb.allow()

def test_key_rotation_stub():
    new_key = rotate_key_stub(b"demo-key")
    assert isinstance(new_key, bytes)
    assert len(new_key) == 32

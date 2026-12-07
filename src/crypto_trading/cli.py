import argparse
from .strategies import generate_signals
from .security import AuditLog, redact_secrets, RateLimiter, CircuitBreaker
from .data import generate_synthetic_candles

def main():
    parser = argparse.ArgumentParser(description="Crypto Trading Info System v123 (paper-only)")
    parser.add_argument("command", choices=["demo", "signals"])
    parser.add_argument("--asset-class", default="major",
                        help="major, mid_alt, small_alt, large_alt, defi, stable, high_vol, perp")
    args = parser.parse_args()
    limiter = RateLimiter(capacity=25, refill_rate=0.6, burst=8)
    breaker = CircuitBreaker()
    if not limiter.allow() or not breaker.allow():
        print("Rate limit or circuit breaker active (simulation)")
        return
    audit = AuditLog()
    if args.command == "demo":
        data = generate_synthetic_candles(250, asset_class=args.asset_class)
        signals = generate_signals(data, asset_class=args.asset_class)
        last_sig = signals[-1] if signals else {}
        digest = audit.log({"action": "demo_run_v123", "asset_class": args.asset_class, "signals_count": len(signals), "last": last_sig})
        print(f"Demo completed for {args.asset_class}. Paper signal: {last_sig}")
        print("Audit digest:", digest)
        print("Merkle root:", audit.merkle_root())
        print(redact_secrets("Sample API_KEY=abc123secretXYZ sk-ant-example1234567890 xai-token-abcdef 0x1234567890abcdef1234567890abcdef12345678"))
    elif args.command == "signals":
        print("Signal generation (paper only) - use demo for full run")

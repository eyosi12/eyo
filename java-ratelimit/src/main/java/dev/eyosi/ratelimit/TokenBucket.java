package dev.eyosi.ratelimit;

/** Thread-safe token bucket. Each instance should be used for one rate-limit key. */
public final class TokenBucket {
    private final double capacity;
    private final double tokensPerSecond;
    private double tokens;
    private long lastRefillNanos;

    public TokenBucket(double capacity, double tokensPerSecond) {
        if (!Double.isFinite(capacity) || !Double.isFinite(tokensPerSecond)
                || capacity <= 0 || tokensPerSecond <= 0) {
            throw new IllegalArgumentException("Capacity and refill rate must be positive and finite");
        }
        this.capacity = capacity;
        this.tokensPerSecond = tokensPerSecond;
        this.tokens = capacity;
        this.lastRefillNanos = System.nanoTime();
    }

    public synchronized boolean tryAcquire() {
        refill();
        if (tokens < 1.0) return false;
        tokens -= 1.0;
        return true;
    }

    private void refill() {
        long now = System.nanoTime();
        long elapsed = Math.max(0, now - lastRefillNanos);
        tokens = Math.min(capacity, tokens + elapsed / 1_000_000_000.0 * tokensPerSecond);
        lastRefillNanos = now;
    }

    public synchronized double availableTokens() {
        refill();
        return tokens;
    }
}

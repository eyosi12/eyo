# RateLimit

A dependency-free Java 17 in-memory token-bucket rate limiter with synchronized updates.

## Test
```bash
gradle test
```

## Design
Each key has its own bucket. Tokens refill according to elapsed monotonic time. This is a single-process example, not a distributed rate limiter.

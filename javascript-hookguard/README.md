# HookGuard

A small Node.js utility for verifying webhook HMAC-SHA256 signatures before processing payloads.

## Run tests
```bash
npm test
```

## Security notes
- Keep the webhook secret in an environment variable or secret manager.
- Compare signatures with a timing-safe function.
- Verify the exact raw request bytes; do not parse and re-serialize JSON first.
- This example validates signatures only; it does not implement a public server.

# Engineering Portfolio

A collection of focused software and defensive-security projects demonstrating Python, JavaScript, Java, and offline security-analysis tooling.

## Python
- [LogPilot](python-logpilot/) — CLI log parsing and JSON diagnostics.
- [CSVGuard](python-csvguard/) — read-only CSV schema and required-field validation.

## JavaScript / Node.js
- [PulseAPI](javascript-pulseapi/) — health and readiness HTTP endpoints with integration tests.
- [HookGuard](javascript-hookguard/) — HMAC-SHA256 webhook signature verification using timing-safe comparison.

## Java
- [TaskFlow](java-taskflow/) — immutable task model and thread-safe task store.
- [RateLimit](java-ratelimit/) — synchronized in-memory token-bucket rate limiter.

## Defensive security
- [ReconLens](security-reconlens/) — offline parser for existing Nmap XML assessment artifacts.
- [AuthLog Watch](security-authlog-watch/) — offline summary of failed SSH login events from local authentication logs.

## Engineering principles
- Small, readable modules with explicit responsibilities
- Automated tests alongside implementation
- Clear scope and limitations in each project
- No credentials, exploit code, malware, or unauthorized network activity

## Current status
These are portfolio starter implementations in one repository. Test suites are included but have not yet been executed in this environment. Review and run them before presenting any project as production-ready client work.
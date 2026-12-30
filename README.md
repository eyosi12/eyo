# AI Training & Software Engineering Portfolio

A practical portfolio for AI response evaluation, dataset annotation quality, prompt robustness testing, software development, automation, and defensive security.

## AI training and evaluation
- [AI Response Evaluator](ai-response-evaluator/) — human-in-the-loop rubric scoring, evidence notes, and review summaries.
- [Annotation Quality Lab](ai-annotation-quality-lab/) — paired-annotator agreement, Cohen's kappa, duplicate detection, and disagreement review queues.
- [Prompt Robustness Bench](ai-prompt-robustness-bench/) — requirement checks across prompt/response cases, failure tags, and transparent limitations.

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

## Target work
- AI response evaluation and quality review
- Rubric design and annotation consistency
- Factuality, relevance, completeness, clarity, and safety assessment
- Prompt instruction-following and robustness checks
- Python automation and data validation
- JavaScript / Node.js and Java development
- Defensive security log and scan-artifact analysis

## Engineering principles
- Small, readable modules with explicit responsibilities
- Automated tests alongside implementation
- Evidence-based evaluation and clear project limitations
- Human review for semantic, factual, and safety judgments
- No credentials, exploit code, malware, or unauthorized network activity

## Transparency
Projects in this repository are portfolio demonstrations, not production services. Test suites are included but have not all been executed in a verified CI environment. The AI evaluation tools do not train or fine-tune models, and literal phrase checks are not semantic proof of correctness. No client work, paid experience, accredited AI-training qualification, or professional certification is claimed here.

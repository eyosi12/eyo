# AI Prompt Robustness Bench

A lightweight evaluation harness for checking whether an AI response meets task requirements across ordinary, ambiguous, and adversarial prompt variants.

## What it demonstrates
- Test-case design with explicit expected criteria
- Requirement-based scoring rather than vague "good/bad" judgments
- Failure tagging: missed instruction, unsupported claim, format error, unsafe compliance, or ambiguity handling
- JSON report output for repeatable review

## Run
```bash
python -m pip install -e ".[test]"
python -m prompt_robustness_bench evaluate examples/cases.json
pytest
```

The input file contains a prompt, response, required criteria, and optional prohibited criteria. The evaluator performs transparent string/phrase checks only; it is not a semantic judge and cannot establish factual truth. Human review is required for meaning, safety, and context.

All examples are synthetic. This is a portfolio project, not a production model benchmark or certification.

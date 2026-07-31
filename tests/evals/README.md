# Skill-versus-baseline evaluations

This suite gives every skill one fixture-backed output-quality case. Task skills are compared with `devplan-product-context` alone; the foundation is compared with no installed skill. Candidate runs explicitly invoke the target skill because implicit selection is measured separately by `tests/trigger/`.

```bash
python3 tests/evals/validate.py
python3 tests/evals/run.py --client all
```

For iteration:

```bash
python3 tests/evals/run.py --client codex --skill product-answer-verifier
```

The runner retries transient connection failures twice, records duration, grades objective assertions, and creates randomized A/B files for blind human review. Authentication, usage-limit, and exhausted connection failures are reported as blocked evidence rather than skill failures. A release candidate must pass every candidate assertion, avoid a mechanical regression versus baseline, and receive human review for customer-facing, availability, security, or prioritization outputs.

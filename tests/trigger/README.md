# Trigger-selection tests

This suite measures whether each of the 20 skills is selected for realistic requests and avoided for nearby but different requests. It installs the complete pack into a clean temporary project and adds markers only to those temporary copies. Source skills are never modified.

Each skill has at least two positive and two near-miss negative prompts. Run every prompt three times because selection is nondeterministic:

```bash
python3 tests/trigger/validate.py
python3 tests/trigger/run.py --client all --repeats 3
```

During iteration, narrow the run:

```bash
python3 tests/trigger/run.py --client codex --skill product-answer-verifier --repeats 1
```

The runner retries transient connection failures twice. Authentication, usage-limit, and exhausted connection failures block the affected row instead of being counted as missed triggers. The default release threshold is a positive trigger rate of at least 67% and a negative false-trigger rate of no more than 33% for every skill and client. Before a public release, expand high-risk and overlapping skills to 8–10 positive and 8–10 negative prompts and keep a held-out validation split.

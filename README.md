# F116 | Agentic Lean Manufacturing | L3 Gold Standard | v1.0

A governed multi-agent reference system for lean manufacturing analysis, including value-stream mapping, waste identification, flow analysis, standard-work review, and controlled improvement planning.

## Five-agent architecture

- Value Stream Agent
- Waste Agent
- Flow Agent
- Standard Work Agent
- Improvement Agent

## Gold-standard lean governance

F116 is fail closed and improvement-support only. Release requires reviewed value streams, waste analysis, flow and capacity, standard work, quality controls, ergonomics and safety, measurement plans, and explicit qualified-human approval.

Release is blocked for invalid baseline or outcome measurements, takt or capacity mismatches, degraded quality controls, unresolved ergonomic or safety risks, unvalidated standard-work changes, unreviewed staffing impacts, uncontrolled improvement experiments, or evidence-traceability gaps.

The reference system cannot autonomously change standard work, remove controls, change staffing, release experiments, alter line balance, or override safety requirements.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

The behavioral verification layer includes eight direct governance tests and a 10-scenario held-out lean-manufacturing governance suite.

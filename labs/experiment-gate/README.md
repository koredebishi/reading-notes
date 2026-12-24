# Experiment gate

A minimal prototype of a deterministic check before an AI-planned numerical experiment. It validates a method allowlist, positive integer parameters and a simple work budget. It does not execute a solver, verify solver correctness, enforce actual runtime limits or connect to an LLM.

From this directory:

```bash
python3 gate.py
python3 -m unittest -v
```

Questions to explore: What happens with malformed JSON, missing parameters or different per-method costs? How should a production executor enforce a separate runtime limit?

Relevant notes: [AI Engineering](../../books/ai-engineering.md).

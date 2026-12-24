# Numerical reduction

A CPU-only baseline for studying floating-point cancellation. The constructed input has an exact mathematical sum of one per triplet; sequential floating-point addition can discard those units. Compare the result with Python's `math.fsum`; measure repeated timing rather than a one-off run.

From this directory:

```bash
python3 reduction.py
python3 -m unittest -v
```

This is not a GPU speedup result. Future work: pairwise/tree reductions, C++ and CUDA implementations, input-size sweeps, warm-up, precision and hardware reporting.

Relevant notes: [Programming Massively Parallel Processors](../../books/programming-massively-parallel-processors.md).

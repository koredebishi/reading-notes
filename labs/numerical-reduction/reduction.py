"""Compare a sequential sum with a compensated-library reference."""
import math
import time
from statistics import median


def naive_sum(values):
    total = 0.0
    for value in values:
        total += value
    return total


def benchmark(n=10_000, trials=7):
    if n < 1 or trials < 1:
        raise ValueError("n and trials must be positive")
    values = [1e16, 1.0, -1e16] * n
    expected = float(n)
    for name, fn in [("sequential", naive_sum), ("math.fsum", math.fsum)]:
        times = []
        for _ in range(trials):
            start = time.perf_counter()
            result = fn(values)
            times.append(time.perf_counter() - start)
        print(f"{name:12s} result={result:g} abs_error={abs(result-expected):g} median_ms={median(times)*1000:.3f}")


if __name__ == "__main__":
    benchmark()

"""Validate a small bounded computational experiment before execution."""
from dataclasses import dataclass

ALLOWED_METHODS = frozenset({"euler", "heun", "rk4"})


@dataclass(frozen=True)
class Experiment:
    method: str
    steps: int
    repeats: int


def validate(spec: Experiment, budget: int = 100_000) -> list[str]:
    errors = []
    if not isinstance(spec.method, str) or spec.method not in ALLOWED_METHODS:
        errors.append("unsupported method")
    if type(spec.steps) is not int or spec.steps < 1:
        errors.append("steps must be a positive integer")
    if type(spec.repeats) is not int or spec.repeats < 1:
        errors.append("repeats must be a positive integer")
    if not errors and spec.steps * spec.repeats > budget:
        errors.append("experiment exceeds work budget")
    return errors


if __name__ == "__main__":
    for case in [Experiment("rk4", 1000, 5), Experiment("rk4", 100_000, 5)]:
        print(case, validate(case) or ["accepted"])

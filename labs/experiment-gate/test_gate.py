import unittest
from gate import Experiment, validate


class GateTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate(Experiment("heun", 100, 3)), [])

    def test_unknown(self):
        self.assertIn("unsupported method", validate(Experiment("unknown", 10, 1)))

    def test_nonpositive(self):
        self.assertIn("steps must be a positive integer", validate(Experiment("euler", 0, 1)))

    def test_bool_not_int(self):
        self.assertIn("repeats must be a positive integer", validate(Experiment("euler", 10, True)))

    def test_budget(self):
        self.assertIn("experiment exceeds work budget", validate(Experiment("rk4", 100_000, 2)))

    def test_exact_budget(self):
        self.assertEqual(validate(Experiment("rk4", 1000, 100)), [])


if __name__ == "__main__":
    unittest.main()

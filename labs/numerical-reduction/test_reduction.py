import math
import unittest
from reduction import naive_sum


class ReductionTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(naive_sum([]), 0.0)

    def test_exact_small(self):
        self.assertEqual(naive_sum([1.0, 2.0, 3.0]), 6.0)

    def test_cancellation(self):
        values = [1e16, 1.0, -1e16] * 10
        self.assertEqual(naive_sum(values), 0.0)
        self.assertEqual(math.fsum(values), 10.0)


if __name__ == "__main__":
    unittest.main()

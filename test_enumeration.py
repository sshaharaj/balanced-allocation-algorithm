"""Independent brute-force oracle for the small synthetic state space."""
from decimal import Decimal
from itertools import combinations, product
import unittest

from balanced_allocation import allocate

RATES = {0: Decimal(0), 160: Decimal(7), 320: Decimal(13)}


def brute_force_key(values):
    """Enumerate job-level assignments rather than compressed category counts."""
    n = len(values)
    q = n // 2
    zero_count = values.count(0)
    split_indices = [-1] if n % 2 == 0 else [
        i for i, v in enumerate(values)
        if (v == 0 if zero_count > q else v > 0)
    ]
    all_indices = set(range(n))
    scores = []
    for split_index in split_indices:
        available = sorted(all_indices - ({split_index} if split_index >= 0 else set()))
        for commissionable in combinations(available, q):
            t_indices = set(commissionable)
            if sum(values[i] == 0 for i in t_indices) != min(zero_count, q):
                continue
            b_indices = all_indices - t_indices - ({split_index} if split_index >= 0 else set())
            m = values[split_index] if split_index >= 0 else 0
            t_value = sum(values[i] for i in t_indices) + Decimal(m) / 2
            b_value = sum(values[i] for i in b_indices) + Decimal(m) / 2
            reward = sum(RATES[values[i]] for i in t_indices) + RATES[m] / 2
            scores.append((abs(t_value - b_value), -t_value, -reward))
    if not scores:
        raise AssertionError(f'No feasible job assignment for {values}')
    return min(scores)


class ExhaustiveEquivalenceTest(unittest.TestCase):
    def test_all_sequences_of_up_to_eight_jobs(self):
        cases = 0
        for n in range(1, 9):
            for values in product((0, 160, 320), repeat=n):
                result = allocate(values, [True] * n, {160: 7, 320: 13})
                actual = (result.imbalance, -result.commissionable_value, -result.calculated_commission)
                expected = brute_force_key(values)
                self.assertEqual(actual, expected, f'Failed for {values}')
                cases += 1
        self.assertEqual(cases, 9840)


if __name__ == '__main__':
    unittest.main()

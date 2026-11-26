"""Synthetic reference tests corresponding to the methodology examples."""
import unittest
from decimal import Decimal

from balanced_allocation import allocate, distribute_equally

RATES = {160: 7, 320: 13}


class BalancedAllocationTests(unittest.TestCase):
    def test_five_job_exact_balance(self):
        result = allocate([160, 320, 320, 320, 160], [1 == 1] * 3 + [False] * 2, RATES)
        self.assertEqual(result.imbalance, Decimal('0'))
        self.assertEqual(result.commissionable_value, Decimal('640'))
        self.assertEqual(result.business_value, Decimal('640'))
        self.assertEqual(result.split_value, Decimal('320'))
        self.assertEqual(result.payable_commission, Decimal('26.5'))
        self.assertEqual(result.feasible_candidates, 5)

    def test_two_job_technician_side_tie_break(self):
        result = allocate([160, 320], [True, False], RATES)
        self.assertEqual(result.payable_commission, Decimal('13'))

    def test_zero_value_priority(self):
        result = allocate([160, 320, 0, 320], [True, True, False, False], RATES)
        self.assertEqual(result.payable_commission, Decimal('13'))

    def test_odd_with_zero(self):
        result = allocate([160, 320, 0], [True, True, False], RATES)
        self.assertEqual(result.payable_commission, Decimal('6.5'))

    def test_qa_ineligible(self):
        result = allocate([160, 320, 320, 320, 160], [True, True, False, False, False], RATES)
        self.assertEqual(result.calculated_commission, Decimal('26.5'))
        self.assertEqual(result.payable_commission, Decimal('0'))

    def test_all_zero(self):
        result = allocate([0, 0, 0, 0], [True, True, False, False], RATES)
        self.assertEqual(result.payable_commission, Decimal('0'))

    def test_distribution_and_deduplication(self):
        self.assertEqual(distribute_equally(Decimal('26.50'), ['Alex', 'Jordan', 'Alex']),
                         {'Alex': Decimal('13.25'), 'Jordan': Decimal('13.25')})

    def test_rejects_unknown_values(self):
        with self.assertRaises(ValueError):
            allocate([160, 200], [True, True], RATES)

    def test_rejects_non_boolean_flags(self):
        with self.assertRaises(ValueError):
            allocate([160], ['Y'], RATES)


if __name__ == '__main__':
    unittest.main()

"""Reference implementation of a restricted balanced-allocation model.

All inputs are synthetic. This implementation is separate from, and does not
reproduce, any operational workbook. See methodology.md for assumptions.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from decimal import Decimal
from typing import Iterable, Mapping


def money(value: object) -> Decimal:
    """Convert numeric input without introducing binary-floating-point drift."""
    return Decimal(str(value))


@dataclass(frozen=True)
class Allocation:
    split_value: Decimal
    high_count: int
    low_count: int
    commissionable_value: Decimal
    business_value: Decimal
    imbalance: Decimal
    calculated_commission: Decimal
    eligible: bool
    payable_commission: Decimal
    feasible_candidates: int


def allocate(
    amounts: Iterable[object],
    qa_pass: Iterable[bool],
    rates: Mapping[object, object],
) -> Allocation:
    """Choose the lexicographically preferred feasible allocation.

    Inputs:
        amounts: Each job's value, from {0, low, high}.
        qa_pass: One boolean eligibility flag per job.
        rates: Mapping of exactly two positive job values to commission amounts.

    Policy:
        * Maximize full zero-valued jobs on the commissionable side.
        * Equal number of full assignments on each side; split exactly one
          job in half for odd n. If odd n and zero jobs remain after assigning
          zeros to full commissionable positions, split one remaining zero.
        * Minimize absolute value imbalance; then maximize the commissionable
          side's value; then maximize commission.
        * Pay only if at least half the jobs pass QA.
    """
    values = tuple(money(x) for x in amounts)
    passes = tuple(qa_pass)
    if not values or len(values) != len(passes):
        raise ValueError('Nonempty amounts and equally many QA flags required')
    if any(type(p) is not bool for p in passes):
        raise ValueError('QA flags must be booleans')
    if len(rates) != 2:
        raise ValueError('Exactly two positive service-value categories required')
    rate_table = {money(k): money(v) for k, v in rates.items()}
    if len(rate_table) != 2 or any(k <= 0 or v < 0 for k, v in rate_table.items()):
        raise ValueError('Require two distinct positive service values and nonnegative commissions')
    low, high = sorted(rate_table)
    if any(v not in (Decimal('0'), low, high) for v in values):
        raise ValueError('Unsupported service value; expected 0, low or high category')

    counts = Counter(values)
    n = len(values)
    q = n // 2
    full_zeros = min(counts[Decimal('0')], q)
    positive_slots = q - full_zeros
    if n % 2 and counts[Decimal('0')] <= q:
        split_options = (low, high)
    else:
        split_options = (Decimal('0'),)

    candidates = []
    for split in split_options:
        remaining_low = counts[low] - int(split == low)
        remaining_high = counts[high] - int(split == high)
        for full_high in range(positive_slots + 1):
            full_low = positive_slots - full_high
            if full_high > remaining_high or full_low > remaining_low:
                continue
            tech_value = full_high * high + full_low * low + split / 2
            business_value = (remaining_high - full_high) * high + (remaining_low - full_low) * low + split / 2
            split_rate = rate_table[split] / 2 if split else Decimal('0')
            commission = full_high * rate_table[high] + full_low * rate_table[low] + split_rate
            candidates.append((
                (abs(tech_value - business_value), -tech_value, -commission),
                split, full_high, full_low, tech_value, business_value, commission,
            ))

    if not candidates:
        raise ValueError('No feasible allocation under the specified policy')
    _, split, full_high, full_low, tech, business, commission = min(candidates, key=lambda c: c[0])
    eligible = sum(passes) * 2 >= n
    return Allocation(
        split_value=split,
        high_count=full_high,
        low_count=full_low,
        commissionable_value=tech,
        business_value=business,
        imbalance=abs(tech - business),
        calculated_commission=commission,
        eligible=eligible,
        payable_commission=commission if eligible else Decimal('0'),
        feasible_candidates=len(candidates),
    )


def distribute_equally(pool: Decimal, names: Iterable[str]) -> dict[str, Decimal]:
    """Unrounded equal shares for unique participant names, in input order."""
    unique = list(dict.fromkeys(s.strip() for s in names if s and s.strip()))
    if not unique:
        raise ValueError('At least one participant required')
    return {name: pool / len(unique) for name in unique}

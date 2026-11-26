# Methodology and assumptions

This technical note describes a **fictional** commission-allocation problem and a restricted solution. All data and labels in this repository are synthetic.

## Decision problem

For each date there are `n` jobs, with values `a_i` drawn from `{0, low, high}` for two positive values `0 < low < high`. Each job is allocated to a commissionable side or a business side. An odd-sized set permits exactly one 50/50 split; an even-sized set permits none.

Set `q = floor(n/2)`. Each side receives exactly `q` *whole job positions*. When `n` is odd, one additional job occupies a half-position on each side. Full zero-value jobs must be assigned to the commissionable side before any other full assignments, up to `min(z, q)` where `z` is the number of zeros. For an odd number of jobs, if a zero remains after these full positions are filled, the half-split job is zero. Otherwise a positive job is split. **This is an explicit policy convention, not a consequence of minimizing imbalance.**

Each positive category has an independent commission rate. The optimization compares *service value* on the two sides; commission is a separate, lower-priority quantity.

The priority order, after satisfying structural constraints, is:

1. **Minimize** absolute imbalance `D = |T - C|` between commissionable-side value `T` and business-side value `C`.
2. Among equal `D`, **maximize** `T`.
3. Among equal `D` and `T`, **maximize** commission `R`.

Equivalently, select the lexicographic minimum of `(D, -T, -R)` across feasible allocations. Zero-valued full-position priority and the permitted split are imposed before this ranking.

## Count compression

Because jobs within the same value category are interchangeable *for the model's financial outcomes*, searching individual job permutations is unnecessary. After assigning zero-value positions, let `p = q - min(z,q)` be the number of positive full positions on the commissionable side. Let `u` be the number assigned from the high-value category, so the low-value count is `v = p - u`.

For each allowed split category `m`, enumerate `u` in `0 ... p`, reject combinations requiring more jobs of a category than remain, and compute:

- `T = u*high + v*low + m/2`
- `C = (H_remaining - u)*high + (L_remaining - v)*low + m/2`
- `R = u*rate_high + v*rate_low + rate(m)/2` when `m > 0`

At most `2(p+1)` candidate count combinations are generated, before filtering. This is a restricted exact search, **not a general-purpose allocator for arbitrary job values**.

## Eligibility and shared payment

The allocation is selected irrespective of quality-assurance pass rate. Payment is zero if fewer than half the jobs passed QA; exactly half qualifies. When eligible, the pool equals the selected candidate's commission. The pool may be divided equally among unique participants, without intermediate rounding. Currency-cent reconciliation requires an explicit separate policy.

## Synthetic worked example

Jobs: `[160, 320, 320, 320, 160]`, rates `{160: 7, 320: 13}`, three QA passes out of five. Five feasible count combinations survive filtering. The preferred candidate splits a 320-value job, assigns one full 320-value job and one full 160-value job to the commissionable side, and yields:

| Measure | Value |
| --- | ---: |
| Commissionable-side service value | 640 |
| Business-side service value | 640 |
| Absolute imbalance | 0 |
| Payable commission | 26.50 |
| Two equal unrounded shares | 13.25 each |

An alternative candidate would pay 32.50, but it loses because it has a 320-value imbalance; balance takes precedence over payout size.

## Boundaries and limitations

- Exactly two positive service-value categories; adding a third requires a different search structure.
- Interchangeability within each category; cannot model individual job or participant effects.
- Special treatment of zero values is a chosen policy, not a universal fairness rule.
- Eligibility and commission allocation are separate decisions.
- No real-workbook integration or production deployment is established by these examples.
- Monetary fractions of cents are preserved by the Python reference; a real payout system requires a reconciliation policy.
- The Python implementation validates the model for the included synthetic cases. It does not verify compatibility of a particular Excel installation or workbook.

## Reproducibility

Run `python demo.py` and `python -m unittest discover -p "test_*.py" -v` from the repository root. The Python code uses only the standard library and provides an independently inspectable reference implementation of the mathematical decision rule.

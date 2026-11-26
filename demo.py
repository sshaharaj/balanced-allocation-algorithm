"""Reproduce the fictional five-job example from the technical note."""

from balanced_allocation import allocate, distribute_equally

result = allocate(
    amounts=[160, 320, 320, 320, 160],
    qa_pass=[True, True, True, False, False],
    rates={160: 7, 320: 13},
)
print(f'Feasible candidates: {result.feasible_candidates}')
print(f'Split job value: ${result.split_value}')
print(f'Commissionable value: ${result.commissionable_value}')
print(f'Business value: ${result.business_value}')
print(f'Imbalance: ${result.imbalance}')
print(f'Payable commission pool: ${result.payable_commission:.2f}')
for name, share in distribute_equally(result.payable_commission, ['Alex', 'Jordan']).items():
    print(f'{name}: ${share:.2f}')

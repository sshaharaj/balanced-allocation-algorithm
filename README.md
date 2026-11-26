# Balanced-Allocation Algorithm — Automated Commission Tracker

**A constrained allocation model using count-compressed exhaustive search and lexicographic optimization.**

Author: **Samit Shaharaj**  
Project date: **September 2026**  
Focus: discrete optimization · algorithm design · computational modelling · spreadsheet automation

## Overview

This repository documents a mathematical allocation problem motivated by commission-policy design. Rather than sorting jobs by price or maximizing the payout directly, the algorithm constructs feasible category-count allocations and chooses according to an explicit sequence of priorities:

1. Satisfy eligibility-independent assignment constraints and place zero-value jobs in designated positions.
2. Minimize the difference between two sides' allocated service values.
3. Break balance ties in favour of the commissionable side's value.
4. Break any remaining ties in favour of higher commission.

The model is **exact only under its stated two-positive-value-category assumptions**. Candidate compression replaces permutations of interchangeable jobs with a much smaller set of count combinations.

**Read the complete paper:** [Balanced-Allocation Algorithm — Automated Commission Tracker (PDF)](Balanced_Allocation_Technical_Note.pdf). The [LaTeX source](Balanced_Allocation_Technical_Note.tex) is provided for inspection and revision.

## Reproduce the synthetic example

```bash
python demo.py
python -m unittest discover -p "test_*.py" -v
```

No third-party Python packages are required.

**Expected result:** Five feasible candidates; a 320-value job is split; service value is balanced at **640 / 640**; the selected payable pool is **26.50**, or **13.25** for each of two participants.

## Repository files

All files are stored in the repository root so they can be uploaded through GitHub's **Upload files** button without folders.

| File | Contents |
| --- | --- |
| `balanced_allocation.py` | Python reference implementation |
| `demo.py` | Five-job reproducible example |
| `test_balanced_allocation.py`, `test_enumeration.py` | Synthetic tests and direct-enumeration oracle |
| `synthetic_jobs.csv`, `synthetic_rates.csv` | Fictional input records |
| `methodology.md` | Model, assumptions and limitations |
| `Balanced_Allocation_Technical_Note.pdf` | Full mathematical paper |
| `Balanced_Allocation_Technical_Note.tex` | LaTeX source for the paper |
| `excel_notes.md` | Excel 365 implementation background |
| `.gitignore` | Ignore generated Python/LaTeX and system files (the PDF and source are retained) |

## Mathematical idea

Let `T` and `C` denote the values allocated to the commissionable and business sides, and `R` the commission calculated from an allocation. Conditional on structural rules, candidates are ranked lexicographically by:

`(|T - C|, -T, -R)`

See [methodology](methodology.md) for constraints, count compression, QA eligibility, zero-value policy, and the worked example.

## Verification

The included independent job-level enumeration test compares the compressed algorithm with direct assignments for **all 9,840 sequences of 1–8 jobs** drawn from the three synthetic value categories. The current 10-test suite passes in the local Python environment. These tests verify the restricted model, not any production workbook.

## Scope and provenance

This is a **standalone fictional case study using exclusively synthetic records, service values, rates, and participant names**. It is not an identifiable company's policy, does not contain real operational data, and makes no claim of measured business impact or live implementation. The Python implementation was drafted with AI assistance from the mathematical description and checked against synthetic tests. It is a reproducibility companion, not a claim of an independently authored Python implementation or a production workbook. The original Excel approach has not been independently validated in an installed workbook.

No reuse or redistribution license is granted in this draft pending an ownership/permission review.

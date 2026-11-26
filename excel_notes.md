# Excel 365 implementation

The original project paper describes an implementation using dynamic-array functions including `LET`, `MAP`, `REDUCE`, `SEQUENCE`, `FILTER`, `SORTBY`, `HSTACK`, `VSTACK`, and `XLOOKUP`.

A production Excel workbook is **not provided**: it could contain operational data or employer-owned logic, and the formula has not been tested against a live Excel installation. The Python code in `balanced_allocation.py` is a standalone, reproducible reference implementation of the mathematical model, not a claim that the original workbook is public or that it was deployed in production.

To build a self-contained spreadsheet demo, create an Excel 365 workbook using only the synthetic CSVs in `synthetic_jobs.csv` and `synthetic_rates.csv`, implement the documented constraints, and compare its output with the examples and tests. Do not upload workbooks from an employer environment.

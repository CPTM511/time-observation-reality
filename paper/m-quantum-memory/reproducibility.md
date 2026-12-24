# Reproduction instructions

Read [Experimental review](superconducting-qubits.md), [Exact distance](classical-realization.md), [Conditioned rank and statistical](hidden-dimension.md). The preservation of the supplementary order is in [Analysis plan](analysis-plan.md). Data is from Christina Giarmatzi, [Quantum 9, 1952 (2025)](https://quantum-journal.org/papers/q-2025-12-18-1952/), and [NMN-tomo](https://github.com/Christina-Giar/NMN-tomo), and [Original Project MIT License](raw/LICENSE) is preserved. The original author should be distinguished from the responsibility for the present recombination.

## Origin and Input

- [UQ Data](raw/NMN_lab_rslts.json) and [IBM Data](raw/NMN_tomog_rerun.json) maintain the byte sequence of the author's file. Git objects are 07fd4759631e40d3002aa01d6c563b0bacd98724 and feaf45fdb64d404acedd5a7acb7fa8c4e6b508b9 respectively. program.py checks the SHA-256 and counting type of the two items.
- [Two reported values](raw/paired-reports.csv) is derived from the storage of [All codes.ipynb](https://github.com/Christina-Giar/NMN-tomo/blob/main/All%20codes.ipynb) 's Python output and the Julia sequence. Original file Git object 44861f44f58356f52fe72c9ef95792aad1b1f5dd. The unit is counted as 25 and 38 from zero. Checks across versions with objects and listings. Only extract the corresponding numerical values, without executing the author's notebook.
- Numerical environment: Python 3.12.16, NumPy 2.3.5, SciPy 1.16.3, python-flint 0.8.0, Clarabel 0.11.1, SCS 3.2.9. Recompute does not require a network. Run the code in the copy, preserve the assertions. The results are written into the "results" directory of each program. Prohibit the use of Python, -O, or -OO for validation checks.

## Review of the frozen certificate

```sh
python3 -B program.py
python3 -B estimate.py
python3 -B tests.py
python3 -B certify_e.py
python3 -B exact.py
python3 -B classical.py
python3 -B rank.py
python3 -B latent.py
python3 -B combined.py
python3 -B rms.py
python3 -B predict.py
python3 -B simulate.py
```

In accordance with this order, 47 result tables can be further generated. program: Check the group and permutation. estimate Re-calculate eight estimates. tests designates the direction of testing, certify_e involves the independent integer design and interval arithmetic verification of 40 selected directions. exact, classical, and rms are respectively verified for maximum total variance, classical realization, and all-cell squared error, and only the accompanying certificate is read. rank, latent, and combined are checked for rank, potential, anchor points, and combination comparisons. predict uses only training for semi-supervised prediction, and simulate distinguishes between fixed product and error-related potential terms. The two subsequent items are not to be used for selecting the true model of this instance.

## From the top, looking for candidates.

Create a separate working copy containing only the programs and the folder named “raw”. Articles II, III and IV are to be included in the certificate. Before running classical, an integer certificate must be generated. Two solvers each have a table of solution states.

```sh
python3 -B minimax.py c
python3 -B exact.py --build
python3 -B rms.py --build
python3 -B make_classical.py --search
python3 -B classical.py
python3 -B minimax.py s
```

The candidate matrix of minimax is packed using two different triangular storage conventions. Clarabel 20 5 to approximate resolution state. SCS 20 iterations are limited to 2 iterations. [Clarabel](results/tv_c.csv) and [SCS](results/tv_s.csv) tables only record the results of numerical solutions. The conclusion depends on independent rational upper and lower bounds. search and make_classical simultaneously parameterize the positive channel factors, and fix one side to reposition, ensuring the optimal linear equation is satisfied precisely. factor retains the initial alternating feasibility exploration and common matrix. Previously, only single-branch non-ghost constraint components were allowed; now, in group 8, the adjustment is made to allow the sum of different branch ghost components to be zero. Candidate gradient has direction differential self-check. Solver version and linear algebra library affect which decomposition is found, but do not influence the verification of the given equality independently.

## Verification records

On 2026 date, 12 month, 23 year, recompute using two independent directories. The first one is a copy of the input, code and 55 freezing certificates, and the regenerated 47 CSV is byte identical. The second solution, derived from the input and code, satisfies 20 total variation, 20 mean square, and 15 classical decomposition certificate bytes, and the two additional solution state tables are consistent. Two paths are verified against 49 records and 94,340 data rows, including the simulated and verification internal tables. The validation of the check ensures reproducibility without including an additional independent experimental case and without undergoing external review.

The indexing starts at 0 and is described in [Table of numbers](results/program.csv). Event mask is arranged in the order of 00, 01, 10, and 11. D is dimensionless and negative in natural units, with 0.01 representing a percentage point in the error table. The iid assumption in the file refers to the same program being repeated independently and with the same distribution, while different programs may have different distributions. The data structure issues, measurement system deviations, and analytical choices must be retained in the explanation.

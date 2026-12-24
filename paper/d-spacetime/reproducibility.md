# Reproduction instructions

This directory contains theoretical derivation, calculation certificates, synthesis examples, and numerical verification. Without experimental data from the universe. Use Python 3.12, python-flint 0.8.0, SciPy 1.16.3, NumPy, and spectrum.py from the "Geometric and Observation" section of the same level. Recomputations will rewrite the results table in this directory, and it is recommended to perform them in a copy. Enter this directory and execute the following commands using an interpreter that has installed these libraries.

```sh
export PYTHONPATH="../a-geometry:$PYTHONPATH"
python3 lattice_entropy.py
python3 dimension_bound.py
python3 independent_dimension.py
```

Main program checks the sign changes, the number of roots, and the precision of the interval. Success occurs when the four-line row has a span of 256, and the upper bound is less than 0.078171. The last item in the failure table is 15 positive and 3 negative. The second check is read from the main entropy table only after the calculations are completed. The upper bound calculated separately must be less than 0.1, and 256 intervals are displayed that have overlapping regions. Recomputing the floating-point eigenvectors may alter the upper bound of the second set of errors. If the interval sign is uncertain, increasing the precision of real numbers or improving the trial basis cannot be used to force a sign determination.

## Exterior clock rate and optical path length

Version is the same as [Same-level dependency table](../a-geometry/requirements.txt). The following program is executed in this directory. Six-point linear certificate is included, with the final step defaulting to verification using rational number equations, and no further floating-point optimization is performed. If a new basis is required, `python3 clock_bounds.py --generate` can be executed in the replica, potentially selecting a different but equally effective basis. The project did not rely on network services to generate the simulation data.

```sh
python3 clock_tests.py
python3 robust_clocks.py
python3 high_precision.py
python3 clock_bounds.py
```

- [jet_clocks.py](jet_clocks.py) is a four-point nonlinear solution and a five-point linear solution. Solve (8) according to $k^2$, and if the dimensionless residual at $k=0$ is less than or equal to $2\times10^{-10}$, use zero as the boundary. All solutions with invalid symbols are reported as errors. If the second smallest eigenvalue is less than or equal to the maximum eigenvalue multiplied by $10^{-13}$, report as pathological. This double-precision rule is not a mathematical boundary. The internal residual of the four-point solution was not considered as a success criterion, and inconsistent results were retained in the noised diagnosis.
- [clock_tests.py](clock_tests.py) generates stationary, controls, sensitivity, and noisy four tables. The spatial transformation of point $l$ is $x=l+p\sin(0.76l)/0.76$. bare is only the coordinate factor, clean includes the smooth endpoint terms, moving modifies the coordinates of the thermal branch to $x+0.19\sin(1.4x+0.15)$, and when the two branches are equal, both branches are simultaneously altered. The inverse of the isothermal four-point method is not applicable at the points of equal weight, and equal is directly marked. The relative error is the maximum value for all the point points, with four points of success requiring both round trip time and clock-rate ratio to qualify. Five to six o'clock linear method only provides the clock-rate ratio.
- [robust_clocks.py](robust_clocks.py) generates held_out and comparison. Noise applies to each component of the derivative. all_raw and all_unit, in each group of four, are taken as two independent differences. projected is equivalent to an equal-weighted triple difference. Each case is verified against the matrix identity. Internal error upper bound checks are applied to the current synthesis truth value, and real experimental control must be independent of the error.
- [high_precision.py](high_precision.py) uses 66 decimal working precision, and the results are verified through numerical differentiation, linear equations, and integration to generate high_precision table. wrong_cutoff_K records the unintentional errors during point-by-point calibration. The last digit and operating speed are affected by the platform.
- [clock_bounds.py](clock_bounds.py) and [linear_bounds.tsv](results/linear_bounds.tsv) are used for precise linear optimization validation. Input is independent of the previous floating-point calculations. Call the default options on the result copy to verify the exact dual proof with 93 instances.

All tables are separated by UTF-8 tab characters. Missing fields in conjunction with status column. Noise results are only suitable for comparison with the specified generation rules. No evidence of the required endpoint gradient precision has been observed in external experiments.

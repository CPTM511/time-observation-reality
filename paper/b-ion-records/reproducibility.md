# Reproduction instructions

[Study Body](ion-reanalysis.md) · [Source, License, and Data Dictionary](data/sources-and-licenses.md)

The compiler is designed for environments Python 3.12.16, NumPy 2.3.5, SciPy 1.16.3, and support C++17. Local execution in macOS arm64. The code is only for local computation. Use the compatible environment, enter this directory, and re-calculate in the new reproduction folder. Do not cover the results folder.

```sh
python -m pip install -r requirements.txt
python conditional.py data reproduction
python integer_check.py data reproduction
python forecast.py data reproduction
python settings_check.py data reproduction
python orientation.py data reproduction
c++ -std=c++17 -O3 evolve.cpp -o reproduce_spins
python rates.py data reproduction ./reproduce_spins
python audit_ions.py data reproduction
```

If C++ compiler is not available, copy [Computed theoretical mean YX](results/reference_yx.npy) to reproduction, skip the compilation line, and run python rates.py data and reproduction. Such experimental statistics, unmeasured variables, and compatibility can be verified, and the re-evolution of the 20 ion state is omitted. The compiler supports even-bit operations using Clang and GCC.

## Reextract from the original dataset

The calculations have been accompanied by sufficient materials. To verify 216 complete histograms and seven non-zero time points of 20 ion simulation vectors, [Original data packet codes_and_data.zip](https://zenodo.org/records/7697376) is required. Place it in the same directory. The following two items are written into the separate reimport directory.

```sh
python import_ions.py codes_and_data.zip reimport
python dynamics.py codes_and_data.zip ./reproduce_spins reimport
```

import_ions.py reads only the data bytes from the original experimental table and the array of numbers compiled by the author, and does not execute external programs. dynamics.py compares the vector of the re-evolved state with the vector of the archived state. Record dynamics_check.txt contains a comparison of the first non-zero time with modified parameters, obtained by dynamics.compare entering the dictionary f or b to retrieve −1, scale, 1, and flip, and True. Renaming is only for verification purposes; the model does not rely on parameter fitting. Theoretical vectors, known couplings, and complete sequence origins from the same source and cannot serve as independent calibration for the experimental hardware. Theoretical time points are aligned with experimental indices in the order presented by the author's diagram.

## Output Description

|Table|Lines and units|Main fields|
|---|---|---|
|[triplets.csv](results/triplets.csv)|3888 Zhang table, each containing eight instances of frequency.|time_index multiplied by 0.5 equals milliseconds. row is the setting, and first_bit is the starting point. p_bonf is the original test, block_bonf is the per hundred group, log_odds_lo and hi are the synchronization interval conditions, and k is the negative three-digit product coefficient.|
|[order_checks.csv](results/order_checks.csv)|35424 order comparison|first is the first half of the file, diff is the ratio of two-half to one, p_bonf is the whole group correction|
|[forecast.csv](results/forecast.csv)|15552, four rate of error|q000 and q111 represent theoretical probability, theta is a simulation of three-way logarithmic interaction, residual_p and cell_p_min are conditional likelihood tests without multiplicity denominator, and unsupported denotes the number of times the model falls into the zero probability grid.|
|[overlap.csv](results/overlap.csv)|36288: Compatibility comparison setup|dist is the distance between two positions, and 0 is a single value. diff is the setting for the reduction of other settings. The negative Y label has been unified.|
|[orientation.csv](results/orientation.csv)|216 selected windows|At each moment and setting, one is selected. rule is labeled according to 000 to 111, ideal is the theoretical discrimination score, mean is the measured mean, lo and hi are the endpoints, and direction is the decision.|
|[orientation_all.csv](results/orientation_all.csv)|3888 candidate window|As in the preceding item. The number of all windows is used for correction.|
|[scores.csv](results/scores.csv)|96: Each has a bounded fractional unit, per second.|scale is the upper bound, mean is the measured mean, bet_low and bet_high are the upper and lower bounds based on distribution, and simulated is the independent simulation.|
|[rates.csv](results/rates.csv)|8 nominal moment|low and high are the total bounds of the distribution. row_hoeffding is used in a row-wise manner. independent. Assume that the different configurations are independent. All three are accounted for as unmeasured terms. mixed_state is the upper bound of the weight in the class of feasible examples.|
|[dynamics_check.txt](results/dynamics_check.txt)|The error is measured by the unitless second norm.|The difference between the recalculated and archived vectors, including the results of preserving the overall phase and those that ignore the overall phase.|

The original logarithmic advantage in the grid is left empty when the counting of zeros is without a finite limit, and the condition interval may have infinite endpoints. The model cannot perform a finite logarithmic tilt when the exact zero probability is present, and the support set test is retained. Conditional testing can reject the null model, and this cannot be demonstrated by failing to reject a substitute model.

## The independence of verification.

- conditional.py uses logarithmic factorial, integer_check.py constructs integer hypergeometric coefficients at the middle layer, and 3888 and 3888 are sequentially re-evaluated under the given conditions and block-wise tested. 7429: A finite confidence interval with high-precision decimal representation. The former does not rely on the state reconstruction from the original paper.
- forecast.py is represented by a rotation matrix, and audit_ions.py is projected using Pauli. Both used the author's simulated trace, with the maximum probability difference per grid being less than $10^{-13}$. 20 independently verified these anomalies. The numerical consistency cannot be used to exclude the common measurement label or physical model error.
- rates.py uses a positive integer upper bound on the unknown quantity. audit_ions.py constructs three matrices directly using the original YX, and the sum of the singular values of the diagonalized numerical spectrum is less than an upper bound. 96 fractions are calculated by XOR of bits. All product interval endpoints are directly multiplied and cross-checked.
- Retain the discrepancy in the main calculation. Cross-checking was performed on the same experimental archive and identical theoretical conditions, with no second independent laboratory.

## Extensive calculation

After the above steps have been completed, continue running.

```sh
python sharp_rate.py data reproduction
python one_more.py data reproduction ./reproduce_spins
```

[sharp_rates.csv](results/sharp_rates.csv) provides the boundary condition for the magneticization at each instant after Z is imposed. omega is the coefficient of 2 in the equation a, and the direction of magnetization is determined by the interval provided. eps_sufficient is applicable under the assumption of no additional dynamic errors. neel and inverted are valid weight examples for a mixed state. All for a reanalysis of the same historical experiment.

[new_settings.csv](results/new_settings.csv) is a theoretical prediction of the newly introduced basis. all denotes all keys, and hidden denotes keys that are not covered by the original settings. one and two refer to the reconstruction using a new direction and two opposite new directions, respectively. control incorrectly set the alternating angle as a unified angle. sd represents the standard deviation of a single weighted measurement in the ideal theoretical state. The simulation section consists solely of publicly available coupling numbers, initial conditions, and time evolution calculations, without including any new experimental records.

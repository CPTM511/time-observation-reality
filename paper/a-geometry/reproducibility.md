# Reproduction instructions

The data within the folder are all **Theoretical calculations or numerical simulations**. The program does not read any human body data or experimental records. Two "design" documents outline the expected, historical sequence, and failure conditions. Second batch was designed after reviewing the results of the first batch.

The actual local environment is macOS arm64 and Python 3.12.16, and the dependent version is requirements.txt. Prepare the compatible Python environment and install the required dependencies. Create a new results directory within this folder, without overwriting existing saved data.

```sh
python -m pip install -r requirements.txt
python window_test.py reproduction
python direct.py reproduction/predictions.csv
python extension.py reproduction
python fock.py reproduction
```

- [spectrum.py](spectrum.py) Use a tridiagonal matrix with commutative matrix elements for eigenvalue calculation. Floating-point library only provides initial approximations. The roots with opposite signs are paired in an antisymmetric manner, and all accepted roots are separated. Subsequently, the arithmetic propagation of the sphere. The minimum gap of the spectrum is only a quantitative hint and not a formulation. Single-particle block matrix requires even rows and odd columns.
- [window_test.py](window_test.py) simultaneously provides three ratios: geometric weighting, entropy weighting, and mod response. [Original table](results/predictions.csv) has 56 lines. Columns residual, geometry_error, static_error, respectively $R_K/R_S-1$, $R_K/R_x-1$, $R_S/R_x-1$. first_response_error and second_response_error are the $D/D_{\rm geom}-1$ of each region. first_time and second_time are $D/(2\pi E)$, and they possess the dimension of time according to the model's unit. cmi corresponds to the conditional mutual information of the point pulse. point_error ignores the probe width. quadratic represents the coefficient of the amplitude-phase squared, and pi/2 represents a finite amplitude. measured_ratio is directly obtained from the reduced matrix in the ground state, without any experimental measurement.
- [direct.py](direct.py) Use only mpmath high precision full matrix diagonalization six columns of the first three base lengths for the recovery. Two calculations use the same physical model. When the phase takes finite values, the quadratic term is expressed using the double commutator. [Records](results/direct.log)
- [extension.py](extension.py) calculates [22 position verification test](results/anchors.csv) and [54 Phase Check Group](results/pairs.csv). asymp represents the predicted $L\to\infty$ limit. The error bound of the series is less than $5\times10^{-9}$, and the finite size effect is not covered. The phase difference is of opposite signs, and fraction is the difference divided by the same sign. The program verified that the serialization error is less than $10^{-14}$ for each of the two groups of finite-sized numbers. The first identical threshold is $10^{-15}$, excluding edge_gap, which is only for guidance. The error threshold is only applicable to mathematical operations and writing, and does not guarantee the correctness of the physical model.
- [fock.py](fock.py) uses the determinant of $I-C$ to calculate the vacuum probability, and explicitly constructs an 256 -dimensional Fermi many-body density matrix by block-diagonalization of the successive order terms of $C(I-C)^{-1}$. Calculate the expected value and adjacency energy changes in sequence, and verify against the second batch of 24 items. [Records](results/fock.log)

The counting rules are as follows. For L=16, 24, 32, two windows, two widths, a second and a limited range combined into 24, six groups. For L=8, three spacings, two phase symbols, two ranges of 12 groups, two sets. What is compared is the absolute difference of numerical values, without treating repeated calculations of the same model as independent experiments. If the rounding details of the platform are different, the numerical values and boundaries should be checked, without requiring the file to be byte-for-byte identical.

### Only check the eight counterexamples.

If only the difference is not equal to zero, run python rational_witness.py directly, using Python as the standard library. It begins with four separated terminal points and considers the integer coefficient characteristic polynomial. Using the alternating series formula Machin and $\pi=16\arctan(1/5)-4\arctan(1/239)$ to enclose π. The logarithm is scaled by the power of 2, and then bounded by the inverse hyperbolic tangent series and geometric remainder terms. Each basic operation is rounded outward to integers and rational numbers. It checks that $10^{12}h_{2,5}$ is strictly between −119925001387 and −119925001386, and that $10^{12}(D_{\rm different}-D_{\rm same})$ is strictly between −50897751390 and −50897751389. [Independent certificate](rational_witness.py)

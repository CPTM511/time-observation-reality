# Reproduction instructions

All data in this directory are numerical results of the analytical model. No experimental records have been recorded. Input from [Geometric and Observational Spectral Program](../a-geometry/spectrum.py). Python 3.12.16, NumPy 2.3.5, SciPy 1.16.3, python-flint 0.8.0, and mpmath 1.3.0 are used. Using ordinary CPU, single-use calculable. The table is written in the "Results" folder within the current directory. The simple method to preserve the original table is to copy the entire "Uniformity Research" directory and then run it.

Run the following command in the "From Information to Clock" directory. The program that is executed first provides the subsequent tables needed. Default to all 16 spectral dimensions. Allow normal floating-point rounding differences. Do not disable assertions using the optimization options for Python.

```sh
export PYTHONPATH="../a-geometry:$PYTHONPATH"
python3 -B bridge.py
python3 -B independent.py
python3 -B packet.py
python3 -B corner.py
python3 -B uniform.py
python3 -B smooth.py
```

|Procedures|Output file name, extension CSV|Verification of content|
|---|---|---|
| [bridge](bridge.py) | masks, amplification |240 comparisons of phase readings and 20 extreme error designs, seed 17019|
| [independent](independent.py) | fock, arcs, disk, ring |Multi-body vacuum projection, occupation of the boundary, and finite difference terms 101, seed 531076|
| [packet](packet.py) | packets, motion |N is measured from 64 to 768, 70 is compared with 350 in propagation, and tau is the scaling modulus parameter.|
| [corner](corner.py) | corners, finite_four, minors |13 rectangles, 30 finite window four-point sets, and 8 different order sub-structures.|
| [uniform](uniform.py) | uniform, uniform_all |16 group size, 1,494 positive spectral parameters, first calculate the logarithm via interval computation, then pass it to floating-point integration.|
| [smooth](smooth.py) | smooth, transition |64: smooth, angular, and sharp pulses, 40: transition regions extracted|

**Primary verification points**

1. Each mask in J5 is assigned a scalar value from J1. G is used for generating simulated input, truth value determination, and evolution, and the measurement of linear synthetic functions is not directly obtained from it. masks 's err_full can be very large when the intentional offset term is added. fock 's err_original_float report failed in double precision, and the independent high-precision multi-weight reconstruction used the same 32 instance.
2. Quadrangular error table with the tail included in arithmetic. The independent linear programming uses hypergeometric functions to calculate the grid, and this cannot replace the proof of continuous regions. Most of the other data are recorded with 11 significant figures. uniform_all 's action_a is the corrected factor version, and action is the limiting function. The unadjusted difference is logit minus N multiplied by the corresponding value, and the last column, diff, is the unadjusted difference divided by N. The arithmetic calculus only guarantees the spectral data within the enclosed region, and does not include subsequent ordinary floating-point integrals, finite difference calculations, or data transfer.
3. smooth Adds J14 items to absolute value and λ absolute value is not greater than 0.5 ln N, to 2 ln N and three extra paragraphs. It reads the rounded uniform_all. Same as the first window at [Original pulse table](../a-geometry/results/predictions.csv), N, m, relative, and first_response_error, the angle is compared. 24 is approximately equal to 1.4×10⁻¹¹ in absolute value.
4. All velocities and relative entropy are given by [Appendix J1: Unit](static-readings.md). Check the premises for different limits when examining [Full-scale theory.](spectrum.md), [Common clock rate error](common-rate.md), and [Smooth disturbance](smooth-perturbations.md). No validation has been performed on the extrapolation of real materials or gravity.

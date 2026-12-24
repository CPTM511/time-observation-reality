# Q2 · What does the published graph show?

**The part that can be identified.** defines the vertical axis in Figure 6 as the normalized variance. According to the data provided by the author, second-order moment equations, and the annotation parameters, both theoretical lines better fit the normalized **Standard deviation**. One experimental line can be reconstructed point-by-point after taking the square root of the publicly available drift correction sequence. This distinction will alter the motion speed and dissipation in the graph-based reverse process. Another experimental line is not yet aligned point-by-point with the publicly available results file, and the application shall retain uncertainty.

[First edition.](https://doi.org/10.21468/SciPostPhys.9.5.064), 4, 10, 12, 13, $\sigma$, $\sigma^2$, and the double-indexed second-order moment are described in detail in the following pages. No. 12 The page calibration part does $\sigma^2$ This indicates a location variance, No. 13 Pages also by $\sigma$ This is a standard deviation. This check is intended to clarify the numeric vertical axis and the error of the experiment cannot be judged by words alone.

## 1: Two competing computational models of the theoretical line.

Using [Q1 's dimensionless variance](optical-trap-audit.md) and $a(t)$, the initial state is 1, and the target is $1/k_f$, comparing the two normalizations.

$$
y_p(t)=\frac{a(t)^p-k_f^{-p}}{1-k_f^{-p}},\qquad p=1,\ 1/2 .
$$

Figure 6 specifies $k_f=1.4,\ \Gamma=4.19,\ r=0.49,\ t_f=2.5$ milliseconds. Fix these values. Coupling control is taken as $a=1/A$. The stiffness-driven normal mode $a\pm c$ is solved separately, with the rate multiplied by $1\pm r$. Use an integral factor and integrate using 32 point Gauss–Legendre, separately numerically integrate the original cubic equation, and calculate graphs 2, 6, and 8 within the points used in 0 to 70 milliseconds, with the difference between the two methods being less than $5\times10^{-9}$. In the original time slice, the sampling results are as follows.

|Figure 6: Theoretical Line|Points in 0–70 milliseconds|The worst difference in the way of writing.|Standard deviation maximum|
|---|---:|---:|---:|
|Coupling control| 67 | 0.020969 | 0.00000106 |
|Equal stiffness control| 122 | 0.020956 | 0.0000551 |

If the coupled $r=0.49016035\ldots$ calculated from particle radius and spacing is used to replace the last column with two decimal places, the final column is further reduced to approximately 0.0000242. This scale represents the degree of conformity between the theoretical diagram and equations, and should not be considered as the physical measurement precision of experiments. See [Stepwise error](results/figure_laws.csv). Another [The sensitivity analysis of parameters by theoretical line.](results/inversion.csv) was performed without using real measurement points to calibrate and then fabricate the forecast presented in the paper.

**What is the impact on subsequent inferences?** If the vertical axis is given to $y_{1/2}$, $a=[k_f^{-1/2}+y_{1/2}(1-k_f^{-1/2})]^2$. Let $y=y_{1/2}$ and the variance difference directly linearly reconstructed.

$$
a_{\rm linear}-a_{\rm correct}=y(1-y)(1-k_f^{-1/2})^2 .
$$

Both sides are correct, but the process is incorrect. At $k_f=1.4$, the error is approximately equal to 0.599% times the initial variance at $y=1/2$. If the time derivative or the square of the derivative is integrated, one cannot merely compare the initial and final points to determine whether the error is negligible.

## 2: The experimental line is matched point-by-point with the author's result file.

Reads the Figure_6.fig numeric object of [Zenodo Archive](https://doi.org/10.5281/zenodo.4242922) and two outcome documents, checking the 10,001 points. The following proposed combinations allow only one whole multiple and one whole equalization, without a partial time transformation.

* The results at **Group indep.** satisfy $x=\mathrm{sig2\_drift}$ under $y=4.1414376847(\sqrt x-1)$. With full-precision coefficients, the maximum error at point 10,001 is within $1.12\times10^{-15}$, and the time vector is completely identical. Use $x$ as the linear transformation, with maximum error 0.0260. The ratio of the two variances implied by the vertical axis transformation is approximately 1.54123. This is not directly measured laser stiffness ratio. Temperature, drift, and reference platform selection all affect variance.
* The graphical time vector corresponding to **Group sym3.** is advanced by 0.700 milliseconds. The original order is relinear calibrated using the drift sequence with a square variance of about 0.03253 and a maximum difference of about 0.10589. To exclude simple alignment issues, the full-length cyclic cross-correlation of the sequence's first-order difference was also investigated. The most favourable normalization inner product for smoothing is only about 0.122. These records should not be considered as verified as a single trajectory. The following relationship of versions, normalization window, drift correction, and list of actual adopted files are required to further evaluate.
* **Another scenario where repeated evidence is easily overlooked.**, 2, and 8 are marked with an interval of 0.7 micrometers in the experimental line, with 15,001 equal vertical coordinates and the horizontal axis moving a total of −0.72 milliseconds. The two lines of theory shall be equal in length and coordinates. This conforms to the practice of using the main graph curve as shown in the figure. This is counted once only. Two experimental lines separated by a distance of 5 micrometers are not equal at every point.

[Conversion comparison](results/mapping.csv) · [Repeatability check](results/reused.csv) · [Time window statistics](results/windows.csv) · [Reading and Calculation](figures.py)

## Can the 3 phenomenon be retained?

Compute the arithmetic mean of the experimental ordinate using the source coordinate system, with a fixed time window of 4–6 milliseconds. The coupling and equal stiffness lines are approximated as 0.00684 and 0.10635, respectively. 6–10 milliseconds is 0.02595 and 0.10999. The figure illustrates that deviations from the target are smaller after coupling control. The time correlation between measurement points is very strong, and these averages cannot be attributed to the individual time points as independent samples for significance. The time-stamped, equivalent stiffness curves have not yet been fully reproduced. It cannot be claimed that every physical condition has been matched during the two controls, or that the combined system reached exact equilibrium at a particular moment.

**Additional constraints on Figure 2 and 8.** was recalculated using the nominal parameters provided in the text, and the error in the standard deviation transformation is small. However, several theoretical lines still show a percentage-level difference. Figure 2 's theoretical starting point is set at approximately −150 milliseconds, with the annotation marked at −140 milliseconds. The precise matching of Figure 6 does not automatically generalize to all images. The second-order parameter fitting of the theoretical line cannot replace the calibration of the original records.

## 4: The replicable task for the example script is not feasible.

Author [Public MATLAB example](data/Analyse_data_ESE_protocol.m) has a threshold for triggering and a delay in alignment, and the demonstration window and two archived results are not completely consistent. The file first sets ntot to zero, followed by no visible increase, and the drift is undefined prior to the first reference. Two result files, ntot, are respectively equal to 48,150 and 40,500, and $\mathrm{sig2\_tem}/\mathrm{sig2}$ is equal to the corresponding values at each point. The normalization indices 3000 to 4900 are not adjusted to 1 in the given results, with [Table](results/summary.csv) means approximately equal to 1.5535 and 1.3776. At each 45 level, all 1,080 levels are fully counted as 48,600, and the actual total is equivalent to 1,070 levels. Differences may come from a filter or script version, and cannot be self-identify as which 10 file is missing.

The following is a verifiable constraint. The normalized results published are still directly verifiable, and the complete processing procedure cannot be independently reconstructed from this example. The grouping and use of the original sub-sample are described in [Prepared for verification design](optical-trap-plan.md).

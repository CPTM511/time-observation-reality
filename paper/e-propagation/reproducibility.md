# Reproduction instructions

[Research Subject](entropy-table.md) · [Inference](thermal-geometry.md) · [Stage-wise design records](design.md)

This directory contains only model calculation and re-calculation programs, and does not include experimental samples or human data. The operating environment is macOS arm64, Python 3.12.16, NumPy 2.3.5, and SciPy 1.16.3. Use the jet_clocks.py, robust_clocks.py, and clock_tests.py in the "reverse time" directory of the same level "spacetime". The critical solution uses double-precision numbers, and in the case of near-degeneracy, different numerical libraries may produce different final digits or fail in the process. Suggest first to copy the data and execute the "microscopic propagation" directory in the copy. All output is automatically written into the existing "Results" directory.

```sh
export PYTHONPATH="../d-spacetime:$PYTHONPATH"
python3 microscopic.py
python3 thermal.py
python3 wave.py
python3 channels.py
python3 hidden_segment.py
python3 audit_wire.py
```

A separate copy is established locally, with all six entry points independently re-run, and all output tables are consistent in bytes. This check verifies computational reproducibility. The following principles must be verified for errors in mathematics and physics.

## 1: chain, temperature, incident state

Lattice spacing and $\hbar$ are equal, and the single-particle Hamiltonian is $H_{j,j+1}=H_{j+1,j}=-t_j$, with the rest being zero. $j$ is located at $j/m$, and $j$ is located at $(j-1/2)/m$. Set

$$
2t_j=1-\delta\cos^6(\pi j/6m)\quad (|j|<3m),\qquad
 2t_j=1\quad (|j|\ge3m).
$$

$\delta$ is between 0 and 0.55. External two leads infinitely. Dispersion within the bandwidth $E=-\cos k$ affects the forward velocity $\sin k$. Unbound states without external constraints, because $\|H\|\le\max_j(t_j+t_{j-1})\le1$. The lead line within the tape is oscillation waves with a maximum constant or linear growth multiplier sign, not allowed to sum of squares. Non-zero jumps cause the interior region to be zero point by point. The scattering states are not missing any local eigenstates.

Half-filled, chemical potential zero. Left and right waves each have Fermi occupation $f_\alpha(E)=[1+\exp(E/T_\alpha)]^{-1}$, and the system is in the ground state at zero temperature. The incident state is incoherent and regular high-Gaussian state. Thermal parameters $r=\pi m T_{\rm hot}$, temperature ratio $k=T_{\rm cold}/T_{\rm hot}$. This parameter, $k$, is used only within its respective segment. Main $r=1.2,k=0.4,\delta=0.35$. The temperature is co-heated on both sides. The total state is a product of two chains. Cross-correlation multiplies the uniform chain Hamiltonian by 0.83, equivalent to the ground-state invariant with thermal parameters divided by 0.83, and bidirectional delay multiplied by the inverse factor, while local double grid splitting is multiplied by the same factor.

## 2 Scattering integral and independent nuclear treatment

[scattering.py](scattering.py) retains the central station $-3m,\ldots,3m+1$. The self-energy at each end can be obtained by recursively taking the negative imaginary part of $\Sigma=(1/4)/(E-\Sigma)$ to get $(E-i\sqrt{1-E^2})/2$. $G=(EI-H_{\rm centre}-\Sigma_L-\Sigma_R)^{-1}$, $\Gamma_\alpha=-2\operatorname{Im}\Sigma_\alpha$ only works at the corresponding endpoint. By [Scattering states and Green's function relationship](https://arxiv.org/pdf/2407.16257#page=31),

$$
C_{ij}=\langle c_j^\dagger c_i\rangle
 =\int_{-1}^{1}\frac{dE}{2\pi}
 \Big[G\big(f_L\Gamma_L+f_R\Gamma_R\big)G^\dagger\Big]_{ij}.
$$

A credit order $E=\sin\theta$, equal to the energy zone $\lceil 16(6m+2)/(2\times16)\rceil$, each 16 point Gauss–Legendre for accumulation. Use scattering states for only one end of the reflection, and preserve the different occupation. Alternating symbol matrix $J_{ii}=(-1)^i$ satisfies $JHJ=-H$, so the positive spectral weight is conjugated and multiplied on the right by $J$, and $f_\alpha(-E)=1-f_\alpha(E)$. This technique relies on real jumps, reflection symmetry, and half-filled states, and cannot be directly applied to general chains with a local potential.

Replace the Fermi weight with $1,E$ and check if the system can be restored to $I,H_{\rm centre}$. Independent check flow

$$
-2t_{i-1}t_i\,\operatorname{Im}C_{i+1,i-1}
 =\int_{-1}^1\frac{dE}{2\pi}\ E(f_L-f_R)(1-E^2)|G_{\rm end,start}|^2.
$$

Left from adjacent commutator energy and right from transmittance. 59 complete positivity, first moment, and energy flow deviation per element are all less than $4.9\times10^{-15},4.8\times10^{-15},1.4\times10^{-16}$. In the additional 45 group, double the density parameter, modify each segment by 20 points, and the associated matrix will differ by no more than $3.1\times10^{-15}$. Flat, isothermal, and identical groups are subjected to a Fourier transform of the momentum in the 262144 direction, with an error not exceeding $5.2\times10^{-15}$. The initial 12 point low-density integral exhibits a complete error of approximately $10^{-9}$ in non-uniform edge regions, and thus, the precision was recalculated after improvement. [Scattering inspection](results/scatter_checks.tsv) · [Encryption and Alternative Solver](results/alternative.tsv)

## 3 Monotype and temperature change

The edge of [microscopic.py](microscopic.py) is $j/m=(-2,-1,-1/4,1/2,5/4,9/4)$. Take the master's time between the two incisions eigenvalue $p_i$, using $\sum_i[-p_i\ln p_i-(1-p_i)\ln(1-p_i)]$ Obituary. Terminate when the value exceeds $[0,1]$ by $2\times10^{-9}$, and round the remaining values to the physical interval. Not a strict precision certificate for very small eigenvalue. Grid one as $h=1/m$, central second-order as $[S(a+h,b)-S(a-h,b)]/(2h)$, second-order multiplied by two grids as $4/3$, and twice the second-order as $1/3$. Input is given only for entropy and differential, and the four-point method provides $c=1$. The ratio of the left-hand clock rate to the right-hand clock rate is determined and the reverse is tested. After swapping the heat source, the entropy of the model is direction-independent and the flow is inverted. Check [micro_inputs](results/micro_inputs.tsv) and [micro](results/micro.tsv).

[thermal.py](thermal.py) uses the ground state, thermodynamic state, double temperature state, and temperature changes in both forward and backward directions using the same spatial grid. Each temperature setting is a separate equilibration. The ratio and time are derived. known with known $c$, unscaled with two temperature marks and ground state, scale5 with scale10 with a logarithm $\pm0.005,\pm0.01$, finite difference, warm_pair with a scaling of $2T$ with $T$ and suscept with a low temperature. 48 geometric, scale, and reference frame combinations, each with 30 directed results of two successive spatial differences. If either direction is missing, the maximum error is infinite.

## 4 Frequency-domain Delay and Waveform Acquisition

Near zero energy, write the ratio of transmission amplitude from the left to the adjacent site to $-t_j/z_{j+1}$, where the right lead is removed from the inside of the $z_j=E-t_j^2/z_{j+1}$, the right end of the $z=(E+i\sqrt{1-E^2})/2$. The phase derivative is $-\operatorname{Im}(z'_{j+1}/z_{j+1})$. Reverse symmetry with reflection. The notch is taken by averaging the phase slope of the sites on both sides. Take the two ends and add the opposite. This definition refers to the group delay in narrowband phase propagation, not the first detectable signal arrival time. Solve directly the bidirectional striated matrix, take the derivative with respect to $\pm10^{-4}/m$ and half-step phase difference, and perform a fourth-order extrapolation; the single-key difference is less than $3\times10^{-12}$. The independent double-point split at the starting point, $2t_i$, is converted to macroscopic time by dividing by $m$.

[wave.py](wave.py) is completely calculated in the time domain. The initial state is given by the real Gaussian amplitude $i^j$, with standard deviation $\sigma=wm$, and centered at seven times the width on the left boundary. Substitute the Schrödinger equation, the real envelope satisfies

$$
\dot a_j=t_{j-1}a_{j-1}-t_j a_{j+1},\qquad I_j=2t_j a_j a_{j+1}.
$$

The norm of the operator is not greater than one. Each step $\Delta t\le1/2$ employs 16 Taylor polynomials, with a truncation error not exceeding $e^{1/2}2^{-17}/17!$, and the rounding is performed separately for double precision. Reverse pulses are given by geometric reflection. Interpolate locally around the seven-point six-order maximum, and calculate the time centroid of a signed flow within a fixed observation window. The two exhibit dispersion that does not coincide. 57 group time evolution includes a halved time step and extended leads. The normative drift of the recording time is within $2.23\times10^{-15}$. All cases of encryption and extended testing show a maximum relative change of approximately $1.15\times10^{-6}$ in the peak value and $1.54\times10^{-5}$ in the centroid delay. Observation window truncation, limited bandwidth, and partial reflection are still present in the data. Check [Impulse and integral flow](results/wave_check.tsv), [Schedule](results/wave_times.tsv), and [Forecast error](results/pulse_comparison.tsv).

## 5 Splitting and Obstruction Test

[channels.py](channels.py) adds the entropy of the two regions separately and the spatial derivatives separately. Three temperature levels, nine original numbers, first perform two sets of differences, then solve the quadratic equation; the inversion does not read a single linked original number or propagate the truth value. Checks the order of two temperature differentials, discrimination type, root range and gradient symbol. With shorter optical lengths first, in accordance with the designed global speed order. This ordering is not suitable for velocity crossover; further investigation is required. [Three temperature inputs](results/thermal_sum.tsv) · [Paragraph by paragraph](results/separated.tsv) · [Summary](results/separation_summary.tsv)

[hidden_segment.py](hidden_segment.py) performs 4 of × 3 media combinations × 3 grid types × 2 models over × 15 reserved intervals, total 1,080 fits. Given the remaining 14 lines, each consisting of five strictly positive adjacent optical spans $z_p$. The fitting of two total entropy differences is performed using the following residual, $k=1,2$, and the number of patterns, $n=1,2$.

$$
\frac{2}{n}\sum_{p=1}^n\ln\cosh(k z_p)-3[S(2kT)-S(kT)].
$$

Thus, the total central charge of the two competing models is the same, and there is only one effective optical path for the single channel. Least squares gives the lower limit $10^{-7}$, the upper limit 600, and a tolerance of $10^{-12}$ for each iteration. Two-channel approach attempts three deterministic initial direction differences, retaining the one with smaller training residuals, and does not select the solution based on validation results. Then, using endpoint gradient linear fitting for $q_{pi}=\pi T/N_{pi}$ (macro units), forward forecast for $2z_p/q_{pi}$. Time is not available if optimised failure, slant is positive, singular value is below $10^{-8}$, or the increment is close to the lower boundary. This value does not constitute proof of experimental confidence.

The three shaded temperate stages and gradient are removed before the fit on each round. Different intervals sharing a common endpoint and a microstate have a physical dependence. The overall label of six positions is sorted in accordance with the full path length of the model, and the calculation error is allowed to be exchanged among the entire batch. flip provides the ranking of scores. The absence of the temperature value is $\sqrt2 T,2\sqrt2 T$, neither used for fitting nor involved in the selection of initial values, and the difference is saved separately. Only when delay decomposition fails, the prediction of the total temperature difference may still be effective, with the two indicators ranked separately. [Enter](results/hidden_input.tsv) · [Round](results/hidden.tsv) · [Summary](results/hidden_summary.tsv)

[audit_wire.py](audit_wire.py) has completed the independent integration, phase differentiation, and control group. [Deviation in single-speed model](results/simple_controls.tsv) In medium, poor_clock replace with $(2t_i)^2$ scale, drifted_endpoint insert $0.002\sin(2.5l)$ in entropy space derivative and do not change thermal state local temperature differentials, corresponding to ground state and thermal state the difference between the existence of fixed position dependence readout. Six-point reference is linearly interpolated between adjacent measured positions for the dispersion $1/N$. [Two-channel mixing](results/two_channels.tsv) uses a weighted harmonic mean for a single controlled temperature, with an error less than $10^{-9}$.

## 6: Data boundary

Most conclusions are derived from the identities of the conditions of the precise model or direct verification on the finite grid. The numerical results do not strictly converge with respect to the infinite fine grid. No experimental uncertainty, instrument drift records, or human-reported data. The percentage values in the main text are statistical errors of individual directed pairs in the simulation, and are not real measurement errors, nor are they converted into independent effective samples of different endpoints. Systematic scale deviations, different clock types, scale non-unification, extra modes, and dynamic switching can all potentially alter the conclusion.

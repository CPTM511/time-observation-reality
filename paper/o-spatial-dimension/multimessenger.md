# O1 · Multimessenger distance measurements

**Conclusion is given to non-specialists.** measured the distance to the same galaxy using both light and gravitational waves, and the results are consistent. Several specific models that would significantly weaken the gravitational waves before they reach Earth are therefore restricted. But only if the additional propagation directions become evident at sufficiently large distances, the observations at close distances permit arbitrarily large distant decay exponentials. Even if the same galaxy is measured with high precision, the upper limit of the extra dimensions may still be determined by the assumptions.

This chapter re-calculates the public observational conditions. [O2](single-transition.md) provides the minimum number of measurements required for the rejection of predictions, [O3](multiple-scales.md) checks multiple scales, [O4](catalog.md) rechecks another set of 235 event analysis. $D$ is an effective spacetime dimension label that only represents the geometric dimension under additional physical premises. The dimension of the quantum state space, the information capacity, and the subjective space have not entered this formula.

## 1 Model and Independent Information

Consider a restricted model with isotropic propagation, amplitude rescaling only in the observed band, and the same source and detector response as in the original analysis. Use [Pardo et al., 2018](https://arxiv.org/abs/1801.08160) as the problem and [Chen and Zhang, Type 2.16](https://arxiv.org/pdf/2606.14549) as the turning point, and let $x=d_L^{\rm EM}$, $y=d_L^{\rm GW}$, $R_c$ be represented by Mpc, $n>0$, $A>0$ as the overall calibration or constant distance ratio.

$$
y=f(x)=Ax\{1+[x/((1+z)R_c)]^n\}^{b/n},\qquad b=(D-4)/2\ge0 .
$$

When $D=4$ is present, $R_c,n$ is not identifiable. If the wave energy is approximately conserved in $D-1$ large spatial directions, the wave area grows as the radius raised to the $D-2$ power, and the amplitude decays at a power of $(D-2)/2$ in the far field. In comparison to three-dimensional space, the additional power is $b$. The addition of the turn-around distance, common motion distance, colorless dispersion, and fixed emission is an additional condition. Small-scale extra dimensions, waveguides, leakage, modification of gravitational friction, or calibration can all disrupt this explanation.

- [LIGO P1800061-v11 Archives](https://dcc.ligo.org/LIGO-P1800061/public) and [Annotations](https://dcc.ligo.org/public/0150/P1800061/011/README.md), [Paper, page 5–7](https://arxiv.org/pdf/1805.11579). Two samples with fixed sky position and low-to-high spin assumptions, PhenomPNRT. Original prior with $y^2$ growth and the paper is reweighted by electromagnetic distance in an angle analysis. Original distance and angle distribution verification is shown below. Two samples originate from the same event and are analyzed separately.
- [Cantiello et al., 2018](https://arxiv.org/pdf/1801.06080): The surface brightness fluctuations of the Hubble Space Telescope, original selection $\mu=33.05\pm0.08_{\rm stat}\pm0.10_{\rm sys}$. Modulo normal likelihood, the system term is treated as a single-objective independent Gaussian zero-point integral. In addition, $40.7\pm1.4\pm1.9$ Mpc is approximated as a normal distribution. If multiple galaxies are used, the common zero point must be treated jointly.
- [Jensen, 2021, and NGC 4993 are presented in the table.](https://arxiv.org/pdf/2105.08299) re-calibrated to $33.023\pm0.076$, and [Blakeslee et al., §2.4](https://arxiv.org/pdf/2101.02221) 's 0.09 mag system was accounted for. The basic plane of [Hjorth et al., 2017](https://arxiv.org/pdf/1710.05856), $44\pm7.5$ Mpc is a wider alternative assumption. Each option is calculated separately and multiplied separately. Fixed cosmological redshift of 0.0098, used only for conversion of $R_c$, is approximated by $\delta R_c/R_c=-\delta z/(1+z)$ on the horizontal axis. No fitting of the Hubble constant from the same event and subsequent filling of distance.

## 2: What is being recalculated?

Only inquire how the distance mapping changes, given a fixed host and position, under the prior assumptions of the predetermined waveform and other parameters. Set $\mathcal L_G(y)$ to the likelihood after the remaining parameter integral, original posterior $p_0\propto \mathcal L_G(y)y^2$. Fixed electromagnetic distance weight $\pi(x)\propto(x/40)^\gamma$, main value $\gamma=0$. After the substitution of variable $y=f(x)$, the sample mean is used to estimate the relative integral.

$$
\mathcal R(f;f_0)=\frac{\int\mathcal L_G(f(x))L_E(x)\pi(x)dx}
 {\int\mathcal L_G(f_0(x))L_E(x)\pi(x)dx}
 =\frac{\mathbb E_0 W_f}{\mathbb E_0 W_{f_0}},\quad
 W_f=L_E(x)(x/40)^\gamma (40/y)^2
 \frac{x/y}{1+b\,\sigma(n\log[x/((1+z)R_c)])},
$$

Of which $x=f^{-1}(y)$, $\sigma(v)=1/(1+e^{-v})$. The probability density for a given modulus, with $x$ as the parameter. Only the substitution of variables for gravitational wave samples with distance is considered. With $b=0$ as the reference, the turnstile scan is compared to $A$, and the constant ratio scan is referenced to 1.

**Border.** credits are limited to the original gravitational wave analytical support area, with no experience with likelihood outside support. All models use the same distance weight, eliminating the common proportionality constant, and cannot be interpreted as evidence from different prior models. Only process this single observation, do not normalize it again based on the probability of detection, electromagnetic correspondence, or post-selection host. Do not re-fit the strain or spectral type. No use of detection numbers and non-detection numbers. If the study concerns a batch of celestial bodies selected according to a threshold, a selection function must be included separately. The calculation of the source's emission, polarization, or phase may not be altered arbitrarily with $D$.

## 3 Numbers from Open posterior

|Spin assumption|Sample size|Median distance and 5%–95%, Mpc.|Remove the median of $y^2$|Multiply the median number of angles after the original surface brightness likelihood|
|---|---:|---:|---:|---:|
|Low| 3,952 | 38.73 [24.40,46.15] | 35.08 | 152.55° |
|High| 9,117 | 40.79 [28.51,46.40] | 38.67 | 153.83° |

The magnitude of the distance matches the integer scale of $39^{+7}_{-14}$ and $41^{+6}_{-12}$. The prior is described as a flat measure when considering the distance itself. The angle column multiplies $L_E$ into the prior and retains the original distance prior. The integral is calculated according to the above equation. [Original position, adjacent sample correlation, and weight.](results/posterior.csv).

If $y=1.2x$, the value of $\mathcal R$ is 0.1944 and 0.2181, and the number of valid sample points is 828 and 2,582. Replace prior with range, as follows.

|Selection|Low-spin|High-spin|
|---|---:|---:|
|Electromagnetic distance weight $\gamma=-1$| .209 | .236 |
| $\gamma=2$ | .168 | .185 |
|The center of the original modulus is reduced by 0.10 mag.| .431 | .535 |
|Central modulus plus 0.10 mag| .065 | .066 |
|Distance Gaussian approximation| .214 | .242 |
|Re-read Zero.| .235 | .270 |
|Basic plane| .390 | .417 |

The modulo center deviation is used for pressure testing, while the original width is preserved. Only darkening is allowed, $A$ with 95% partitions of 1.2099 and 1.2103 when [1,1.5] is even. Allowing brightness to be uniform at [0.6,1.5], it is 1.1482 and 1.1663. The left-sided quantile is influenced by prior selection. [Prior and Analytical Integration](results/integral.csv) · [Range sensitivity](results/sensitivity.csv) · [The constant ratio of scanning](results/scales.csv).

At fixed $D=5,A=1$, the horizontal axis takes $R_c$ (Mpc), and the table is for the integral over the four-dimensional reference frame at the specified value. They are curvilinear coordinates, **The concept of confidence level does not exist.**.

| $n$ |Through 0.1, low / high|Through 0.5, low / high|
|---:|---:|---:|
| 0.5 | 693.1 / 664.2 | 2203.6 / 1895.5 |
| 1 | 72.4 / 70.6 | 139.7 / 128.7 |
| 2 | 32.9 / 32.4 | 49.6 / 47.3 |
| 4 | 26.1 / 25.8 | 35.1 / 34.0 |
| 10 | 24.8 / 24.5 | 31.6 / 30.9 |

The transformation shape alone makes the 0.1 intersection about 28 times different. [Grid contains additional ±3% calibration.](results/cosmic.csv) · [Intersection and block Volatile](results/crossing.csv). 50 root-finding iterations with a signed number grid, without assuming global monotonicity, may miss narrow multiple roots. The quantity log10ratio is considered as a small number.
## How many missing 4 will change that judgment?

The stability of the posterior mean depends on the absence of regions not covered by the sample. [Yang et al., 2026](https://arxiv.org/abs/2606.30504) provides the motive for the examination of another waveform weighted Discussion. It is not specifically attributed to the current data. Unknown is posterior yes $(1-p)\widehat P+pQ$, leaving the distribution open at any time $Q$. For constant $A>1$, set $g=W_A-\tau W_1$, $\bar g=\mathbb E_{\widehat P}g$, to take the extreme value of a unique sign as $\bar g$ $d$ ($\bar g<0$ to take supremum, conversely infimum). Change the minimum scale of $\mathcal R$ on which side of $\tau$ is infimum

$$
p_*=\bar g/(\bar g-d).
$$

The reason is that the symbol depends only on $(1-p)\bar g+p\mathbb E_Qg$. At the extremum points, the mass can reach the equality condition. In the original modulus model, $s=\ln(10)\sqrt{0.08^2+0.10^2}/5$, $x_*=10^{(33.05-25)/5}$, $t=\ln(y/x_*)+2s^2$, and $\ell=\ln A$ are defined. $W_A=C A^{-3}\exp[-(t-\ell)^2/(2s^2)]$ after formulation. extremum Satisfactory

$$
(t-\ell)e^{-3\ell+(2\ell t-\ell^2)/(2s^2)}=\tau t .
$$

There is no root in interval $[0,\ell]$. Both $(t-\ell)/t$ and indexes are strictly increasing, each with one. It is not necessary to assume the shape of the missing distribution.

For example, $A=1.25$ is the original integral, and 0.06897 / 0.07554 is the integral. Place the posterior mass of 2.054% / 1.923% near 50.57 Mpc to ensure that the relative integral is raised to 0.1. If the strictness is less than 25 Mpc, even if the mass is half, the maximum value of the two weights in this interval is too small, and the integral ratio does not change by more than $10^{-14}$. The next boundary uses the independent extreme values of its own numerator and denominator, being more conservative. **Two cases represent counterexamples where the actual omission quantity has not been detected.**

- [Extreme omission](results/missing.csv) · [Short-range missfire](results/small.csv) · [Scalar root finding and finite difference Jacobian verification](results/jacobian.csv).
- Use independent scalar root-finding, linear distance central difference for the original logarithmic distance Newton, and iterate with the Jacobian. The truncated prior integral of the constant ratio can be used to evaluate the normal distribution function on $v$, and the square is performed sequentially on $v=\ln A$. The score for each position is determined within $1.5\times10^{-5}$ units of the grid value. 16 blocks in the sequential order and $1/\sum \widetilde w_i^2$ significant sampling sets cannot exclude the possibility of uncovered patterns.

## 5 imposes constraints on the unified hypothesis.

When $R_c$ increases, for any bounded distance interval, $0\le\log(y/Ax)\le(b/n)(x_{\max}/R_c)^n$ ($z\ge0$). Therefore, even considering any large $D$, the propagation and four-dimensional prediction can be made to coincide within any specified precision. Independent verification must identify the shielding scale, frequency dependence, emission mechanism, additional polarization, or other geometric effects. For example, [DGP The frequency condition for wave propagation](https://arxiv.org/abs/2209.04262), [The emission change in the fifth compact dimension.](https://arxiv.org/abs/2004.03051), and [Micrometric gravitational experiments](https://arxiv.org/abs/2002.11761) address different issues. Treating them all uniformly as a single $D$ would lose the conditions of the hypothesis.

[Prior records](distance-plan.md) · [Input Table](results/files.csv) · [Download and verify](inputs_gw.py) · [Recalculation](siren.py) · [Omission boundary](tail.py). The following commands are run in this directory. Original strain and post-processing files have not been re-released via download, and access to the official public archives is default, with storage default to the "input" directory. Alternatively, the environmental variable GW_ORIGINAL can be directed to a locally named folder in the table. Data is read out only after program verification.

~~~sh
python inputs_gw.py --download siren
python siren.py
python tail.py
~~~

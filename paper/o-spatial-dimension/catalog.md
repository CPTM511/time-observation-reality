# O4 · Propagation constraints from the catalog

**The significance of this step.** We can compare the shapes of two propagation curves on the same coordinate, but we cannot directly convert the posterior of one model into parameters of another model. The following includes three items that can be independently verified. Recheck the paper sample to ensure consistency with the prior distribution, and determine the proximity of each published curve to the nearest class-specific turning point model. All calculations are based on the publisher's model and do not reprocess the strain or selection function for 235 observations.

## 1 Data and formulas

LIGO Scientific Collaboration, Virgo Collaboration, and KAGRA Collaboration 's [GWTC-5.0 paper, equation 11, table 4, and appendix.](https://arxiv.org/pdf/2605.27227) and [2026-05-26 data, DOI 10.5281/zenodo.20378418](https://doi.org/10.5281/zenodo.20378418). Using four sets of Xi0 results from 235 candidate events FullPop, two using a mass spectrum to extrapolate distance to redshift (icarogw) and two using an DES Y6 galaxy directory to light weight (gwcosmo). Two pathways using overlapping events, while modifying the code and external information, cannot be considered as four independent verifications. Table 4 does not include the modified gravitational inference GW170817.

Let $x,y$ represent the same two brightness distances as [O1](multimessenger.md). Use $p$ to denote the parameter named n in the directory, to avoid confusion with n of O1. Table of Contents

$$
X(z)=\frac{y}{x}=\Xi_0+(1-\Xi_0)(1+z)^{-p},\quad p>0,\quad \Xi_0>0.
$$

$X(0)=1,\ X'(0)=p(\Xi_0-1),\ X(\infty)=\Xi_0$. When $\Xi_0=1$ is satisfied, regardless of the magnitude of $p$, it is typically propagated. $p$ is close to zero, and the changes within the observation window are negligible. The prior distribution of $\Xi_0$ is uniform over [0.435,10], $p$ is uniform over [0.1,10], and $H_0$ is wide over [10,120] or narrow over [65,77] km/s/Mpc. Let the flat, homogeneous matter plus cosmological constant background be denoted by $\Omega_m=0.3065$. The following $\chi(z)=\int_0^z dz'/\sqrt{\Omega_m(1+z')^3+1-\Omega_m}$ is in $c_{\rm light}/H_0$, so $t=\ln\chi$ and O2 cross-axis are only one step away.

## 2 cannot be directly converted into an analytical expression.

**The title.** sets $0<n\le N<\infty$, $0<B<\infty$ in the above $0<\Omega_m<1$ background formula. [O3](multiple-scales.md) allows any distribution and affine calibration of the positive turning model, and $\log X(z)$ is not equal to any constant on any non-empty open redshift interval. And for any finite set of distance points, the best approximation can be calculated precisely after relaxing the slope upper limit.

**Prove it.** is analyzed in the mixture, and $h'(t)=c+\int \sigma(n(t-r))d\mu$ is analytically solved on the line. Each logistic function on the interval $|\operatorname{Im}t|<\pi/(2N)$ has a uniform upper bound in absolute value, and the integral, under a finite positive measure, retains analyticity. The two curves are the same if they are in the open zone, and they are the same on all $z>0$. $z\downarrow0$ for $t\to-\infty$. By domination of convergence, the turning point tends to zero, and $\log X\to0$, therefore, $a=c=0$. $h$ is strictly increasing and non-decreasing, and only $\Xi_0>1$ needs to be considered.

Attention, **In this cosmological formula, the comoving distance has a finite limit.**. One cannot simply assert different things by assuming that one tends to infinity and the other saturates at infinity. Command $v=(1+z)^{-1/2}$, then

$$
\frac{d\chi}{dv}=-\frac{2}{\sqrt{\Omega_m+(1-\Omega_m)v^6}},\qquad
 X=\Xi_0-(\Xi_0-1)v^{2p}.
$$

At time $v\to0^+$, $t\to t_*=\ln\chi(\infty)$ is finite. A turning $h'(t_*)$ is strict and does not exceed $B$, while $d\log X/dt$ has only a limited positive limit at $2p=1$. In this exceptional case, continue the mathematical function of the above equation along the real axis to $v<0$. When $v\to-\infty$ is positive, and $\chi$ approaches a finite value $2\chi(\infty)$, due to the integrand being an even function and the tail behavior being $|v|^{-3}$. Thus, the turning curve remains finite, and the $X$ line is linearly divergent, contradicting the analytic identity. Negative $v$ is merely a means of proof and does not assume the existence of an unobservable negative root universe. The verification concerns the relationship between the two given formulas, without assuming that the matter plus cosmological constant approximation remains physically valid in the very early stages.

**Boundary counterexample.** If $\Omega_m=1$ is $\chi=2(1-v)$. Let $p=1/2$ be equal to $X=1+(\Xi_0-1)\chi/2$, and the turning distance of $n=b=1$ must be converted into the same unit. The background assumption cannot be omitted.

## 3: The closest propagation within a finite window.

Allows any given redshift point to $h_i=\ln X(z_i)$, $t_i=\ln\chi(z_i)$, arranged in an incremental $t_i$. Definitions

$$
C=\tfrac12\max_{i<j<k}
 \left[h_j-\frac{t_k-t_j}{t_k-t_i}h_i-\frac{t_j-t_i}{t_k-t_i}h_k\right]_+,
 \quad P=\tfrac12\max_{i<j}(h_i-h_j)_+,\quad L=\max_i(-h_i)_+.
$$

For all [O3 §2](multiple-scales.md), allowing any finite and arbitrary slope, the lower bound of the maximum absolute logarithmic distance error is respectively.

$$
\delta_2=C,\qquad\delta_1=\max(C,P),\qquad
        \delta_0=\max(C,P,L).
$$

**Prove it.** convexity, non-decreasingness, and non-negativity provide corresponding lower bounds. The maximum convex lower envelope of the point set $G$, determined at each sampling point by a chord passing through the point or the point itself, is $h_i-2C\le G(t_i)\le h_i$. When the non-reduction condition is met, use $G_+(t)=\min_{u\ge t}G(u)$, and the termination occurs at the endpoint. Keep the left side flat and convex. If the minimum occurs to the right of the current point, the minimum value is attained at some right-hand sample point, and the decrease is at most $2P$. Moves the resulting curve up to the corresponding $\delta_q$, which requires a non-negative time to be larger than zero, i. e. to reach the error margin. Possible equal slopes may occur, and an arbitrary small strict positive increasing perturbation and interpolation of O3 and §2 are used to approximate the boundary from the inside. This proves the lower bound. Use 360 linear programming cross-checks within a maximum numerical difference of $4\times10^{-15}$. [Verification table](results/check_convex.csv).

This provides a direct experimental design value. If a candidate curve is small in $\delta_2$, the multi-turn model with drift can be very close to it under the grid and precision, even if it is different from the parsing. To distinguish ambiguously in the worst-case scenario where errors occur on both sides, the sum of the error radii must be less than the separation distance. Real redshift, host, and distance uncertainties are accounted for in the calculation. The calculation only quantifies the ideal grid. It is not equal to the posterior probability of rejecting another model.
## 4 The actual intervals provided by the four documents

The table lists the median and 68.3% interval in the original file's posterior column. The rightmost column substitutes the combined parameter samples of the same row into the formula for $z=1$, preserving the parameter correlations. It is a conditional forecast of the distance ratio of the redshift not independently measured.

|Model and $H_0$ Prior|Sample row| $\Xi_0$ | $p$ | $X(1)$ |
|---|---:|---:|---:|---:|
|Mass spectrum, narrow| 6,870 | 1.015 [.834,1.304] | 3.81 [1.00,7.65] | 1.012 [.867,1.219] |
|Mass spectrum, wide| 7,668 | 1.097 [.774,1.680] | 3.36 [.77,7.60] | 1.069 [.823,1.420] |
|DES, narrow| 7,558 | 1.211 [.915,2.384] | 1.81 [.39,5.88] | 1.134 [.937,1.466] |
|DES, Wide| 7,147 | 1.131 [.832,1.743] | 3.09 [.83,7.23] | 1.097 [.863,1.454] |

The first two lines verify the main results of Table 4, and the last two lines serve as additional controls. Four groups are permitted to propagate normally. It is particularly noteworthy that the sample correlation coefficient between $\Xi_0$ and the composite rate parameter $\gamma$ is approximately 0.68–0.79. If only $\Xi_0,p$ is modified to a logarithmic uniform distribution within the original range, and $1/(\Xi_0p)$ is reweighted, the middle two rows, $\Xi_0$ and 0.989, will be changed to 1.021, and the last two rows will be 1.306 and 1.129. The prior distribution will move in different directions. The models cannot be simply merged.

[Division and Related](results/parameters.csv) · [Reinforced weighting and sample concentration](results/tilt.csv) · [Different redshift distances and local derivatives](results/profile.csv). At the $z=0.01,0.025,0.05,0.1,0.15,0.2,0.3,0.4,0.5,0.6,0.8,1$ grid at the 12 point, calculate the value of §3.

|Ibid.|$\delta_2$: median|The proportion of sample $\delta_2>0.01$|The proportion of sample $\delta_2>0.05$|
|---|---:|---:|---:|
|Mass spectrum, narrow| .00453 | 31.2% | 1.02% |
|Mass spectrum, wide| .00571 | 39.3% | 4.41% |
|DES, narrow| .00065 | 18.0% | 0.36% |
|DES, Wide| .00364 | 31.4% | 2.39% |
|Only even sampling on $\Xi_0,p$ original prior rectangles| .05372 | 77.3% | 51.9% |

The last line simulates the prior distribution using 32,768 perturbed Sobol points with a fixed seed, excluding detection selection or event. The first four lines indicate that a large number of curves in the posterior may be approximated within a logarithmic error of 0.01 by the prior model at 12 ideal distance points. The ratio is defined as the frequency of obtaining a curve with a specific shape within the specified parametrization. Only by fitting the same batch of strain data with two families of models and calculating the evidence in the parameter space can one determine which model is more supported. Redshift range, calibration degrees of freedom, and changes in the background are described in [Window test](results/geometry.csv) and [Prior sensitivity](results/shape_prior.csv). The two lines that modify $\Omega_m$ are only translated on the horizontal axis and do not re-estimate the posterior after the fit.

## 5 A review difference that should not be omitted.

On the same analytical path, if the likelihoods of the narrow and wide runs are identical, and all other prior distributions are the same, with the difference being only in $H_0$, then the posterior narrow is equal to the posterior wide given $E=\{65\le H_0\le77\}$. At the same time.

$$
\log Z_{\rm narrow}-\log Z_{\rm wide}
            =\log[P_{\rm wide}(E)\times110/12].
$$

This is only a change of variable for the same integral. In the archive, key-by-key comparison revealed only $H_0$ differences, and the nested sampling configuration showed variations in the output location. All operations were recorded as 1000 live points. This cannot be guaranteed by these metadata for each selection function, interpolation table, random integral, and likelihood normalization.

To exclude the explanation of "merely the last re-sample," use four samples nested_samples and their weights, totaling 148,274 lines.

|Amount|Mass spectrum| DES |
|---|---:|---:|
|The mass of the posterior distribution over a narrow interval.| .2160 | .2446 |
|Postconditioned median of $\Xi_0$ and 68.3%| 1.048 [.831,1.460] | 1.095 [.893,1.513] |
|Directly narrow prior distribution.| 1.016 [.834,1.304] | 1.207 [.913,2.347] |
|Two $\Xi_0$ maximum difference in cumulative distribution| .0701 | .1680 |
|Recorded logarithmic evidence difference| 1.221 | −.088 |
|The conditional probability push difference| .683 | .807 |
|The difference between the two.| +.538 | −.896 |
|The square root of the sum of the squared logarithmic evidence errors.| .230 | .231 |

The last line does not include the estimated error $P(E)$ and its covariance with the evidence, and therefore cannot be used for significance testing. The effective number of samples is not equal to the number of independent repeated experiments. The discrepancy persists even with the use of ordinary posterior sampling. The more proximal shape determination exhibits some stability, for example, the nested weights for $\delta_2>0.01$ are 31.96% in the mass spectrum regularization and 31.15% in direct inference, while DES is 21.05% and 18.28%.

[Normal posterior comparison](results/overlap.csv) · [Nested weight correspondence](results/ns_check.csv) · [Evidential Identity Equation](results/ns_prior.csv) · [Shape sensitivity](results/ns_detail.csv).

**What minimum change is required to eliminate the difference?** takes only one $\Xi_0$ threshold $A$ that best distinguishes the two, merges the width distribution into $E\cap A,E\setminus A,E^c$ and three and merges the narrow distribution into $A,A^c$ and two. Note $w=P_{\rm wide}(E),p=P_{\rm wide}(A|E),q=P_{\rm narrow}(A)$. At the two finite tables, modifying both tables simultaneously to satisfy the condition of consistency, the minimum possible maximum total variation is:

$$
\frac{w}{1+w}|p-q|.
$$

If the common goal is $r$, then the narrow table must change $|q-r|$. The minimum width is at least $w|p-r|$, and the expected difference of the statistic ${\bf1}_E({\bf1}_A-r)$ taking values in $[-r,1-r]$ can be read out. Maintain $w$ unchanged and adjust two units to achieve $r=(wp+q)/(1+w)$ simultaneously. This is an exact finite table diagnosis, not an error estimate of an unknown true distribution. The lower bound corresponding to the mass spectrum is 1.25 percent and DES 3.30 percent. If the two conditions are exactly distributed and any differences are solely due to the relative likelihood multipliers, the ratio of the maximum to minimum multipliers is at least $[(1+d)/(1-d)]^2$ and $d=|p-q|$. Since the odds ratio ratio does not exceed the multipliers span, the minimum odds ratio is achieved at the two probabilities centered around 1/2 when the probability difference is $d$. [Specific threshold and modification amount](results/ns_coarse.csv).

Current evidence supports the classification of this difference as a posteriori stability constraint. Causal inference requires repeated runs under the same event, injection set, detection efficiency, galaxy weight, and random integral settings, or direct comparison at common parameter points of the likelihood. The current records do not provide sufficient information to distinguish these causes. **Four sets of results are compatible with conventional propagation, but one cannot infer an exact spatial dimension that is insensitive to the analysis path.**

## 6 Re-calibration and Authorization

[Source and official verification values](results/files.csv) · [Conversion records](results/extraction.csv) · [Nested data summary](results/nested.csv) · [Directory conversion and calculation](catalog.py) · [Prior consistency check](nested.py). This directory retains four ordinary posterior columns, $H_0,\Xi_0,p,\gamma$, and four columns from nested tables along with their weights. Extract in the original order, convert into a lossless double-precision array, attributed to §1. The data are reproduced in [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and the tests and explanations in this chapter are given here. The cooperation team has not endorsed them.

~~~sh
python catalog.py
python nested.py
~~~

To reconstruct the original documents from the official source, the following commands may be executed within the same directory. Downloads about 161 MB, only network when you explicitly call on download options. The code can be implemented using the same GW_ORIGINAL configuration as [O1](multimessenger.md).

~~~sh
python inputs_gw.py --download catalog
python catalog.py --extract
python nested.py --extract
~~~

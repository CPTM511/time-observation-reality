# What did the photon experiment record?

Appendix L1 · H02, H04, H07, H08, H11, · E1 public charts, E2 algebras, E4 values · 2026 years 12 months 23 days

The longitudinal position of a photon in the apparatus can serve as an internal clock, the polarization as the system, and the transverse path preserves two readings. Such an experiment can transform the probability of another event occurring at a specific clock reading into an end-count. The central issue is **Can the same set of observable endpoints be used to determine that the entire system has no external time, or that a subsequent measurement has no effect on it?**.

This verification of [Moreva 's manuscript v1](https://arxiv.org/abs/1710.00707v1) and [v2](https://arxiv.org/abs/1710.00707v2). Article published in [Physical Review D 96, 102005 (2017)](https://doi.org/10.1103/PhysRevD.96.102005). No page-by-page verifiable full-text from an open-access journal portal is available. The following numbers and terminology are limited to the author's manuscript. Two versions are considered statistically once. There is no original sequential photon record, and no re-do of optical experiments.

## What is the earlier reading?

The paper employs attenuated narrowband laser into the low-count working area, with polarization prepared for superposition of equal amplitude in horizontal and vertical directions. The quartz plate modifies the effective evolution quantity, and the polarization-related path separation encodes the two readings into space. The four detectors at the end correspond to four combinations. coherence of light source was also examined through frequency and differential arm intervention. The report states that the linewidth is below 3 MHz, and the coherence length is greater than 100 m. The device is approximately 1.5 m in length. Large coherence length supports the use of the extended wave packet approximation. It cannot be used to determine any multi-body global state as an eigenstate of the total Hamiltonian.

There are two methods of statistical analysis at the same end. Use [Memory-Indexed Relation Time Description](https://arxiv.org/abs/1504.04215), and process the history state conditioned on the clock position, followed by reading two records from the registers. Using the ordinary propagation description, apply rotation in sequence, path separation, further rotation, and endpoint detection. The two notations in the text yield the same probability. The observation supports the utilization of internal relationships to retrieve two moments, without distinguishing between the existence of an external evolution. At what moment was someone aware of the result but not designated as an experimental variable?

## Figure 3: How should the probability be read?

In the author's manuscript, the probability of the first result a given the first result (6) and the second result b follows the transition rule. The expression for the conditional probability designated as (7) contains an extra $1/2$, and summing over b after fixing a yields $1/2$. For ideal independent events, the first read numbers should be expressed as follows:

$$
P(a,b)=\tfrac12\big[\mathbf1_{a=b}\cos^2\delta+
                         \mathbf1_{a\ne b}\sin^2\delta\big],\qquad
 P(b\mid a)=P(a,b)/P(a).
$$

The average of the product of the two measurements is calculated by the first equation. This symbol problem does not contradict the subsequent relevant equations.

Press [Verification plan](audit-design.md), locate the image in embedded 8 group, 32 colour points, with two versions of the 3 pixel identical. Each set of four is added between **0.9959 to 1.0050**. The sum of the first two results is fixed within the range of approximately **0.4599 to 0.5305**. The graph is consistent with the joint probability normalization. The table is re-normalized using the sum of each group of actual readings. The given θ is equal to $\delta$, measured in radians.

|θ approximate|First, direct proportion.|Average of double multipliers|Ideal $\cos(2\theta)$|Poor|
|---:|---:|---:|---:|---:|
| 0.074 | 0.460 | 0.988 | 0.989 | −0.001 |
| 0.160 | 0.474 | 0.945 | 0.949 | −0.004 |
| 0.418 | 0.487 | 0.664 | 0.670 | −0.006 |
| 0.682 | 0.498 | 0.227 | 0.206 | 0.021 |
| 0.916 | 0.500 | −0.175 | −0.258 | 0.083 |
| 1.142 | 0.512 | −0.626 | −0.655 | 0.028 |
| 1.358 | 0.492 | −0.905 | −0.911 | 0.006 |
| 1.504 | 0.528 | −0.990 | −0.991 | 0.001 |

These decimals are convenient for re-calculation, and the effective resolution of the figure is low. Changes in the color threshold only consider a part of the positioning error. [Original graph node values](results/fig3pixels.csv) and [Table summary](results/fig3.csv) retain the difference. Without counting, dark counting, port efficiency, and common drift data, significance cannot be determined.

The change of spacing in the **Is the first proportion changed whether the future affects the past?** device involves the movement of the photorescords, and the physical conditions initially measured were not independently locked. a is the path label read back from the end. Different terminal efficiency, optical path loss, or sample selection can alter the a proportion in the recorded data. To determine reverse communication, all initial readings must be fixed and recorded in advance of the subsequent random settings, and checks for unrecorded events are permitted. There is a lack of such records here.

## Three: An explanation of an intentionally relaxed device.

Consider the ideal form of the first probability at a fixed angle and fixed amplitude. For 32 points, the root mean square error is 0.01841 in absolute probability. Adding a single fixed initial offset and allowing the angle to vary step by step results in an increase from 0.01841 to 0.01966. Allow four paths to have a fixed relative efficiency, and three adjustable ratios to ensure an error less than 0.01364. See [Fitting table](results/fig3fits.csv). This comparison only includes eight angles, and there is a lack of independent samples and measurement error weights.

The initial probability of **Each group** and the effective turning angle are unknown. Set the four desired probabilitys for each group to be in order

$$
(u,v,w,z)\ \propto\
 (g_{--}(1-p)\cos^2\theta,\ g_{+-}p\sin^2\theta,\
 g_{++}p\cos^2\theta,\ g_{-+}(1-p)\sin^2\theta).
$$

Lowercase subscript indicates the first occurrence, and all gains are fixed positive. Sum the four quantities and normalize them. For a strictly positive table, the necessary and sufficient condition for the model to hold simultaneously at all angles is:

$$
R=\frac{uv}{wz}
$$

For the same positive number. Necessity is derived by elimination. In reverse, let $g_{+-}=R$ remain as is, and take $p=w/(w+u)$ and $\tan^2\theta=z/u$ for reconstruction. To express the gain as a rate, divide each of the four factors by their maximum value. Common normalization leaves the result unchanged.

**What is the minimum amount that needs to be changed, given that each modification may be at most r?** is restricted to a value within ± r, negative values are omitted, and the sum of the four values must equal one. On the connected set, the feasible positive values of R form an interval. When seeking the minimum, first minimize the sum of the two terms in the numerator, as transferring mass from the numerator to the denominator will only reduce R. The molecules then try to be as unequal as possible and the denominators to be as even as possible. Try to reverse two sets to take reciprocal. If the interval meets zero, first take the positive inner point, then take the limit. The upper bound is strictly positive. All angles of R must have a public intersection, expanded with the r single.

- When $r=0.008$ is true, the 4 group requests $R\ge1.26127$, and the 6 group requests $R\le1.22069$; these cannot be satisfied simultaneously.
- The minimum radius is approximately **0.0087534**, and $R\approx1.24527$ can be taken at this point. [Sequential construction](results/gains_witness.csv) provides the actual probability, initial proportion, and effective angle.
- Change colour threshold, allowing two vertical axis points to be fixed at either positive or negative pixel point, with the threshold of the 48 scenarios being approximately 0.00851 to 0.01203. This is a sensitivity scan, which does not cover all system errors. Remove the 4 group, the required modifications reduce to approximately 0.00257. The result depends on a set of graph points.

The purpose of this step is to provide a direct countermodel for the revalidator. Even though the original count excludes it, factors such as general polarization-dependent loss, dark count, asymmetric flipping, and angle-dependent device drift still exist. No new physics has been established based on this.

## Table I and Figure 4: Three Consistency Checks

Command $K=C_{12}+C_{23}-C_{13}$. If three moments share a single binary history that is not subject to interrogation, then the history K can only be 1 or −3. The ideal in the text is

$$
K(\delta)=2\cos(2\delta)-\cos(4\delta)
 =\tfrac32-2(\cos(2\delta)-\tfrac12)^2.
$$

|The angle of incidence|Theoretical column|Substitute the angle of incidence.|Experimental station|The number of deviations.|Using the specified error bar to calculate $(K-1)/e$.|
|---:|---:|---:|---:|---:|---:|
| 0.2 | 1.159 | 1.14542 | 1.138 ± 0.004 |Rough 35| 34.50 |
| 0.5 | 1.499 | 1.49675 | 1.538 ± 0.018 |Rough 30| 29.89 |
| 0.7 | 1.282 | 1.28216 | 1.238 ± 0.018 |Rough 20| **13.22** |

1. The two versions of the table are consistent. The angle is given to one decimal place. If the angles 0.21021, 0.51059, and 0.70006, each in radians, can be reproduced in sequence, and each is rounded to the specified angle. Without more precise setting, it cannot be determined that the theoretical column is incorrect.
2. If the experimental values and errors are rounded to the last half unit, the direct ratio remains within the range of **12.84 to 13.63**, and cannot be reproduced approximately at 20. The author's error definition and original table are required to determine the source. Figure 4 is calibrated according to the reference line and peak values, with the third point approximately 1.231 in both versions, differing from the table by approximately 0.007, and an additional check of two pixels in pressure. The axis labels of the image are truncated and cannot be replaced with pixel estimates when printing the values.
3. The central value in the second row, 1.538, is approximately higher than 1.5 by **2.11: listed error bars**. This suggests that verification of the rules for joint preparation, selection, updating, drift, and error sources is necessary. The point estimate of two error bars is insufficient to determine a breakthrough beyond the quantum limit. This work does not assume the error bars listed as independent, Gaussian, and including all systematic errors in standard deviation.

[Table I Re-calculation](results/panelI.csv) · [Figure 4: Positioning](results/fig4.csv)

**Maximum allowable conclusion.** of the three outputs are all greater than the common binary historical value 1. If the readings can be set across different configurations, selected, and controlled for errors, this will place pressure on the disturbance-free history. Quantum sequential propagation may also exhibit this phenomenon, allowing classical models that alter the internal state to occur. The inter-situation commonality still requires independent verification. [Next article](third-observation.md) provides a quantitative prediction that must be recorded in full for further verification.

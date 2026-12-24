# R5 · Why the earlier candidate failed

In the **Retain the failed results.** 20 ion archive, the R1 single-path label scheme does not provide available evidence of hyperspace on several real readout files. Even if the layer calibration is believed to be undetected in all directions, the only close candidate cannot withstand the sampling. [The other test with the retained complementary tags.](complementary-observables.md) modifies the preserved information and has an effect on other sampling times.

## 1 determined what was observed and calculated what was inferred.

[Data and Authorization](../b-ion-records/data/sources-and-licenses.md) · [Original experiment](https://doi.org/10.1103/PhysRevX.8.021012) · [Public records](https://doi.org/10.5281/zenodo.7697376) · [Initially designed](direction-marker-plan.md)

The quantum bit represented by the symbol $i$ is a reliable path, and the symbol $j$ is a marker. The identification number is calculated from the highest bit of the archive, 0. Each time, with equal probability, both are subjected to an equal or a rotation of half a turn around Z, which on the original Pauli count is equivalent to simultaneously inverting the horizontal reading. Analyze the random number integral. It eliminates single transverse polarization and cross-talk correlation, while retaining two Z polarizations, ZZ combined tables, and $2\times2$ horizontal correlation matrices $T$. This uses a linear combination of the original records. If there is a change in the setup of the real instrument, the explanation of the common state will be affected.

Take $i$ 's X or Y as two labels, and $|\langle Z_i\rangle|=v$ as the complementary coherence lower bound. $r=|\langle Z_j\rangle|$ and $d$ are the Euclidean lengths of the $T$ rows. Further exploratory optimization, select the path axis to any horizontal direction, at which point $d=\|T\|_{\rm op}$. When the quantum axes on both sides of trust are prepared in common, the Bloch vector can be transformed into $(\pm d,0,r)$. No actual implementation of new tilted axis or time reversal manipulation has been carried out.

* Only the marked points X, Y, and Z, which have been measured, are used. The horizontal labels are fixed. The two rows of tables on different horizontal axes are in an alternating state of illumination and darkness. The vertical reading does not include this information. The upper limit is $\sqrt{1-\max(T_{\rm row}^2)}$, and it is not less than $\sqrt{1-d^2}$. These readings themselves cannot produce the desired difference.
* If the layer is formed, the upper $1-d^2/(1+\sqrt{1-r^2-d^2})$ line of the optimal mirror two readings can be calculated on [R3](noise.md), and the limit of all the marking axes can be calculated. The latter used.

$$
b=\frac{d}{\sqrt{1-r^2}},\qquad
 C_\infty=(1-r^2)\sqrt{1-b^2}
 +\int_0^b\sqrt{1-t^2}\,\frac{d^2r^2}{(d^2+r^2t^2)^{3/2}}dt .
$$

The endpoints are calculated in the continuous limit. It is not necessarily true that $v$ equals $r$, and one should not treat the white noise model of R3 as the actual noise of ions.
* Condition $d^2+\max(r,v)^2\le1$ is a necessary condition, but it is not sufficient to ensure the complete positive definiteness of the four-dimensional density matrix. The visibility function was incorrectly applied to the scaled variables during the initial integration and has been corrected, with verification using another elliptic integral formula. All previous candidate numbers are hereby invalidated. Each line is preserved as [Scanning table](results/screen.csv).

## 2 The only closeness

At time 8, there are 266 complete readable directed position pairs, 3 label selections, and 6,384 lines. Each element in the adjacent position is labeled 304. The mirror two-read method does not have a positive difference. The estimation is given only at one position and moment. Nominal 0.5 milliseconds, $i=19,j=18$, $v=0.975556,\ r=0.936667$.

$$
T=\begin{pmatrix}0.006&-0.169333\\0.147333&-0.020667\end{pmatrix}.
$$

|Label| $d$ | $v-C_2$ | $v-C_\infty$ |
|---|---:|---:|---:|
| X | 0.16944 | −0.002470 | +0.003016 |
| Y | 0.14878 | −0.007639 | −0.003515 |
|Most favorable transverse axis| 0.17579 | −0.000727 | +0.005229 |

Under independent and identically distributed two models, use Clopper–Pearson between two sides to cover 160 Z mean value and $4\times8\times133$ non-repetition transverse related, Bonferroni total error cap 1%. The lower bounds for the length and the maximum singular value are determined by the minimum absolute value in the sequential elements and the Frobenius perturbation bound. With increasing $r,d$, the classical upper limit decreases. The most advantageous label is [Spacing is below the bounds](results/confidence.csv) if and only if −0.03125. Row 95% is only for sensitivity reference and does not provide guaranteed coverage.

## 3 A proximate model that will shake the conclusion.

Take $v=0.974$, keep $r,\langle ZZ\rangle=-0.940667$ unchanged, and multiply each element of $T$ by 0.935. Both models are based on

$$
\rho=\tfrac14\left[I-v ZI+r IZ+\langle ZZ\rangle ZZ+\sum_{a,b\in\{X,Y\}}T_{ab}\,\sigma_a\otimes\sigma_b\right]
$$

Achieved. The new model is the smallest eigenvalue $0.001787$, with all tag readings and the most advantageous single transverse path labels **−0.000239**. This is sufficient to meet the record limits under this single label. Its partial transpose still possesses negative eigenvalues, therefore it cannot be used to claim that it is two-foldly separable or that all path integrals can be explained by a common record.

According to the original 27,000 samples, 3,000 times each of the four horizontal items, ZI and IZ each 6,000 times, and retain 3,000 and ZZ of the combined sampling. Recompute 100,000 independent simulations, recalibrating the optimal path for each batch. The frequency statistics of model **30,151** meet or exceed the observed discrepancy. This ratio is a case in point, and cannot be used as a formal p value, as it has not been corrected for post-event times, positions, and structural models. In the simulation, the frequency matrix has not been projected into the physical domain. Only the full matrix of 44,032 batches is positive semi-definite, and 2,568 batches reach this difference. Only these batches will alter the reference distribution; no validation can be performed by selecting a "valid" set from real samples. [Simulated table](results/sampling.csv) · [matrix](results/moment_models.csv) · [Positive statistics](results/sample_psd.csv)

Another risk comes from [Consistency between intervals](results/homogeneity.csv). The individual Y readings during the 9 setup interval are approximately $6.85\times10^{-14},1.50\times10^{-9}$ for each Pearson nominal p value. The four horizontal products used after flipping did not exhibit the same level of variation, but this does not prove the stability of the entire batch. Sloping axis prediction, common classical records, and experimental boundaries must be reported separately.

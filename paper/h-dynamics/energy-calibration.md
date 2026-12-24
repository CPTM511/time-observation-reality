# Can mean energy calibrate time?

**Technical paper H.2 presents the theoretical derivation, numerical verification, and pending experimental predictions from information response to physical reading ·.**

[Previous article](relative-entropy.md) 's relative entropy before and after the disturbance determines the evolution within the group, but the experimental measurement is more easily observed in the average energy. Assume that the changes in the readout of the two systems have been calibrated, and the specific direction of the energy operator is unknown. We have demonstrated how a set of finite automata helps determine physical generators, identifying which preparations would completely deceive such calibration, and from published nuclear magnetic resonance data, we derived a prediction that can be experimentally refuted.

## 1 can read what?

Take the finite system A, B, the state $\omega$, the edge $\rho,\tau$, and the initial and final read numbers as $F=H\otimes I+I\otimes G$. During the operation, coupling is permitted. Only records

$$
W(U)=\operatorname{tr}\omega(U^\dagger F U-F).
$$

Independent preparations of different times can be used to estimate the mean values before and after the operation. If the energy is measured, the experimental reading must be exactly the specified addable energy, and the circuit losses, residual coupling, and readout drift must be handled separately. No need to define the work for each realization. Two-point projection measurement may alter the initial state coherence, see [Perarnau-Llobet et al.](https://arxiv.org/abs/1606.08368). If $\omega$ is in the global Gibbs state of $F$ and the inverse temperature is $\beta$, then (2) is $R=\beta W$. If only local edges are in a thermal state, or if the temperatures on both sides are different, this equation generally does not hold.

Let $P,Q$ be any local projection.

$$
\begin{aligned}
L_H(P)&=(I-2P)H(I-2P)-H=4PHP-2(PH+HP),\\
C(P,Q)&=W(I-2P\otimes Q)\\
&=\operatorname{tr}\omega[L_H(P)\otimes Q+P\otimes L_G(Q)] .
\end{aligned}\tag{13}
$$

$I-P$ remains unchanged in $L_H$. From this

$$
\begin{aligned}
D(P,Q)&=C(P,Q)-C(I-P,Q)\\
&=\operatorname{tr}\omega[(2P-I)\otimes L_G(Q)],\\
b(Q)&=C(I,Q)=\operatorname{tr}\tau L_G(Q).
\end{aligned}\tag{14}
$$

If $\omega=\rho\otimes\tau$, even though the coherence, the structure of the readings, and their logarithms are unrelated, there is...
$D(P,Q)=(2\operatorname{tr}\rho P-1)b(Q)$.
Only $b(Q)\ne0$ is required to reconstruct $\rho$. Experimentally, $Q$ must be identified separately on the reference side. If you care about independence, avoid dividing, testing

$$
\boxed{\,V(P,Q)=|D(P,Q)|-|b(Q)|\le 0\,}.
\tag{15}
$$

The independent model requires that the same $\operatorname{tr}\rho P$ is obtained for different $Q$. Any violation beyond the error indicates the failure of the combined hypothesis of independent preparation, readable values, and specified control. Classical correlation may also lead to violation.

**The impact of small effects.** If $\tfrac12\|\omega-\rho\otimes\tau\|_1\le\epsilon$ is used, the probabilities deviation derived from the division of mode (14) is at most $\epsilon\,\operatorname{diam}(G)/|b(Q)|$. Since $\|L_G(Q)\|\le\operatorname{diam}(G)$, subtract the spectrum of $G$ to prove. When the denominator is small, do not treat this ratio as a stable probability estimate.

## 2 Identifiability and all hidden exceptions

**lemma.** If $H$ is not an scalar matrix, all $L_H(P)$ s of $P$ are span without trace. The following is proven. If Urmi $X$ with all orthogonal, for each pure vector $\langle H\rangle\langle X\rangle=\operatorname{Re}\langle HX\rangle$. Mix different phase angles between any two distinct eigenvectors in the space of $H$. The first order compels the corresponding $X$ off-diagonal element to zero, and the second order compels the same two diagonal element s. Take an arbitrary unit vector in the degenerate subspace, and let $X$ be a scalar. This is obviously false.

There is a duality $\operatorname{tr}X L_H(P)=\operatorname{tr}H L_X(P)$. If $\rho$ is not the maximum mixed state and has been recovered from the independent side, then $H$ 's residual part can be linearly inferred from $C(P,I)$. Project the rank-one projection until the rank of the linear equation reaches $d^2-1$, and select randomly and almost surely achieve the exact model. If $\tau$ is not the maximum mixture and $G$ is not a scalar, then $b(Q)\ne0$ must hold. If all the individual readings on a given side are zero, the following bilateral classification does not apply.

**Theorem H5 precisely reads the following: all possible models are assumed to be independent.** Assume that the response of each monomer on both sides is not zero. The fitted independent model is designated as $(\tilde\rho\otimes\tilde\tau,\tilde H,\tilde G)$, and the true model $(\omega,H,G)$ is relevant. $u=I/d_A,v=I/d_B$, subscript 0 denotes the subtraction of the trace of the normalized identity operator. The necessary and sufficient condition for all equations (13) to yield the same response is the existence of a non-zero real number $\lambda$.

$$
\begin{aligned}
\omega&=u\otimes v+\lambda(\tilde\rho\otimes\tilde\tau-u\otimes v)\ \ge0,\\
\tilde H_0&=\lambda H_0,\qquad \tilde G_0=\lambda G_0 .
\end{aligned}\tag{16}
$$

When the condition (16) is satisfied, the total mean change of any composite unitary operation is completely consistent.

**Prove it.** is equal to (14), and the single-sided $b(Q)$ is equal.

$$
\operatorname{tr}[(\omega-\tilde\rho\otimes\tau)(2P-I)\otimes L_G(Q)]=0 .
$$

By the lemma and the projection property,
$\omega=\tilde\rho\otimes\tau+(\rho-\tilde\rho)\otimes v$.
Interchange the left and right, obtain.
$\omega=\rho\otimes\tilde\tau+u\otimes(\tau-\tilde\tau)$.
The components of the tensor that have no trace on both sides.

$$
(\tilde\rho-u)\otimes(\tau-v)=(\rho-u)\otimes(\tilde\tau-v).
$$

All four factors are non-zero, therefore $\rho-u=\lambda(\tilde\rho-u)$, $\tau-v=\lambda(\tilde\tau-v)$. The return-to-singlet readout, by means of the duality lemma, yields the relationship between the two readout operators. Reverse direct substitution, since the average change of the maximum mixed state is zero. Proof.

This also implies that, when the non-scalar energy operators on one side have been independently calibrated, including their sign and scale, the strictly consistent full table above is sufficient to exclude such disguises. In contrast, if the gain is unknown, increasing the number of measurements of the same type cannot eliminate equation (16). The single-parameter degrees of freedom related to the estimation of preparation and measurement errors have been subject to systematic research. [Jayakumar et al., Theorem 1, §4.1, and Appendix I.3](https://arxiv.org/pdf/2308.15648) has been investigated with independent auxiliary and ratio elimination approaches. [Xiao et al.](https://arxiv.org/abs/2502.11772) studies the combined tomography under various processes. This work is restricted to additive mean and multiplicative product projection reflections, and focuses on the complete equivalence class of relevant models and their impact on the physical time direction.

### 2.1, even though knowing the temperature of each unit.

If the local edges of each model are independently confirmed as the same local Gibbs state under known $\beta>0$, then $\rho-u=\lambda(\tilde\rho-u)$ and (16) require local probability to satisfy both the affine and the logarithm inverse affine. Provided that at least three distinct probabilities exist on either side, the preservation of H1 's axis is forced by $\lambda=1$.

Exception is specific. The two sides are the same bit, and the fitting model takes.

$$
\tilde\rho=(I+a Z)/2,\qquad
\tilde H_0=-\operatorname{atanh}(a)\,Z/\beta,\qquad 0<a<1 .
$$

The local state bias is $\lambda a$, therefore $\lambda\operatorname{atanh}(\lambda a)=\operatorname{atanh}(a)$. Only $\lambda=\pm1$ is possible. Negative solution given

$$
H_0=-\tilde H_0,\qquad
\omega_2=2(I/2)^{\otimes2}-\tilde\rho^{\otimes2}.
\tag{17}
$$

This is a positive half-select for $(1+a)^2\le 2$, i. e. $a\le\sqrt2-1$. It is diagonal in the product basis and local to the specified temperature. The local Heisenberg evolution within the system is opposite in direction to the independent model, yet the total mean value changes are identical. This counterexample allows for unknown local energy levels and initial correlations. If the actual level sequence can be determined by spectral data, it immediately loses its applicability. It is not permissible to substitute the relevant state described by equation (17) into the global identity equation Gibbs. The reversed non-calibrated local generators are distinct from the reversal of heat flow, entropy decrease, or the reversal of causal order.

## 3 provides a new estimated value based on the published nuclear magnetic resonance parameters.

**Evidence localization.** [Micadei et al., Nature Communications 10, 2456 (2019)](https://doi.org/10.1038/s41467-019-10333-7) studies the heat flow between hydrogen and carbon spin with a local thermal state. [Open preprint (1), Supplementary Table SI, Page 7](https://arxiv.org/pdf/1711.03323#page=7) lists three initial preparation parameters. The following results were obtained using the rounded central values and individual errors, but no sequential experimental data was obtained. The original work investigated the exchange coupling. **The new sequence of (15) was not experimentally verified in the original data.** is the input condition for the predicted results of the prepared samples. It failed to independently verify the calibration assumption regarding the presence of the time-direction ambiguity in this instrument.

With $h\nu_0$ as the unit of energy, $\nu_0=1\ {\rm kHz}$, take $H=G=(I-Z)/2$. $p_A,p_B$ denotes the population of the excited state, and $\alpha=\omega_{01,10}$ denotes the population of the ground state. The model for the preparation of local diagonal states includes the direct product of $\alpha|01\rangle\langle10|$ and its Hermitian conjugate. This text uses two sets of transverse axes $i,j\in\{X,Y\}$, control

$$
P_i=(I+i)/2,\qquad
Q_{j,\pm}=[I+(3Z\pm j)/\sqrt{10}]/2 .
$$

$i,j$ is the Pauli matrix label. Three measures of (15) per axis and inclination, re-referenced. Write $T_{ij}=\operatorname{tr}\omega(i\otimes j)$ in the energy basis of B. Direct substitution yields.

$$
b=(1-2p_B)/10,\qquad D(P_i,Q_{j,\pm})=(T_{iZ}\mp3T_{ij})/10.
$$

Two opposite tilts eliminate the interference of unknown longitudinal-related effects, since the larger of the two absolute values is at least $3|T_{ij}|/10$. Even in the presence of other unlisted two-body correlations,
$T_{XX}+T_{YY}=4\operatorname{Re}\alpha$,
$T_{XY}-T_{YX}=4\operatorname{Im}\alpha$. And...

$$
\max V\ge
\frac{6\max(|\operatorname{Re}\alpha|,|\operatorname{Im}\alpha|)-|1-2p_B|}{10}.
\tag{18}
$$

The ideal preparation model reaches the equality sign. This utilizes the given local diagonality and specified matrix elements. If the measured transverse local coherence is not negligible, then $b$ must be directly measured and its change incorporated.

|Table SI Preparation of Labels| $p_A$ | $p_B$ | $\operatorname{Re}\alpha$ | $\operatorname{Im}\alpha$ |The maximum $V$ for the reconstruction as per the table.|The conservative lower bound for each component varying by 0.01|
|---|---:|---:|---:|---:|---:|---:|
|No relevant preparation| 0.29 | 0.22 | 0 | −0.01 | −0.050 | −0.058 |
|Correlated, phase difference $\pi$| 0.28 | 0.24 | −0.19 | 0 | 0.062 | 0.054 |
|Correlated, phase difference $-\pi/2$| 0.32 | 0.21 | −0.01 | −0.17 | 0.044 | 0.036 |

The last column only accounts for the sensitivity intervals that are adjusted in the unfavorable direction, and does not treat the individual error terms as covering probabilities. Some vertices may not correspond to positive semi-definite states, and relaxing the constraint will make the lower bound more conservative. The first label retains the paper's title, and the central value listed contains a small imaginary part. Negative $V$ cannot prove independence.

**How to refute or correct.**: independent verification of the local anti-commutativity, $\alpha$: and the additivity of the readings, $XX$: and the third row, $XY$: and the fourth row. If only the form (18) is specified without other matrix elements, all eight combinations must be considered. The mean value changes of each individual component must be controlled within $\delta$, and the error of $V$ shall not exceed $3\delta$. Additionally, account for gate error, relaxation, RF drift, and unit calibration. If the conservative forecast of $0.036$ remains positive, the total uncertainty must be less than this value, for example, single $\delta<0.012$ and other errors have been incorporated. The selection of the maximum value is controlled by the separation of the sample or the confidence interval bounds. If all the checks for the AND gate are passed, and the observed upper bound is still below the lower bound of equation (18), then at least one modeling condition or readout mapping must be rejected. The experiment does not involve subjective reports from humans.

[Original Table Parameters and Calculations](results/nmr_summary.csv) · [Each control reading forecast](results/nmr_controls.csv) · [Randomized inverse problem verification](results/mean_energy.csv) · [Recover note](replication.md)

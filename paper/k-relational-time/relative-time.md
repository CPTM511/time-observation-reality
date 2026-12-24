# Time between clocks

Appendix K1 · Real Quantum Bit Data E1, Conditional Proof E2, Numerical Verification E4 · 2026 Date 12 Month 23 Day

**The conclusion is as follows.**: The atoms maintain their phase relationship despite the loss of phase coherence with the same laser. Mathematically, the whole is static, and each group is static, yet the combined reading varies with the relative shift between the two groups. This level of 'internal time' can be defined by physical quantities. It does not provide a sequentially complete historical account of itself, and it does not exclude the existence of an external time parameter.

This paper reanalyzes the experimental data, corrects the interpretation of the correlation strength as a specific coherence condition, and presents a new measurement scheme that eliminates a class of confounding effects. The main conclusions of the peer-reviewed paper include independent initial state calibration. This work does not use subsequent relevant components to cancel the evidence of the prepared state in the original experiment.

## I. Original Experiment and Re-calculation

[Schine, Young, Eckner, Martin, and Kaufman are the subjects of the paper.](https://www.nature.com/articles/s41567-022-01678-w) prepares Bell in the optical clock qubit array, comparing the same laser reference with various Bell pairs and single-atom sets. The calculation uses [The submitted public records.](https://doi.org/10.5281/zenodo.6626065) and [Figure 3, Figure 4, and Supplementary Materials A, F](https://arxiv.org/pdf/2111.14653). The dataset is provided by the JILA team and is separate from the Oxford two-ion clock experiment. Original is authorized for CC BY 4.0, containing 16 text tables, with consistent archival verification values. Available are only graph points, partial error bars, and scatter plots; the reconstruction cannot determine the selection, omission, full phase order, and cross-table covariance.

1. **Preparation state.** and 3a occupy the sum of probabilities 0.95460, and the row without preparation and measurement correction is 0.92210. Fit the 25 point of Figure 3b with a constant term and a second harmonic, weighted by error bars, and determine the amplitude 0.91785. The average is 0.93623, after deducting approximately 0.009 deviation from the report, it is approximately 0.927, which is close to the fidelity of the paper's 0.928. No re-evaluation of the initial imaging correction was performed. [Four fitting methods](results/preparation.csv)
2. **Frequency relationship.**, 4d, and e share the same set of 60 vertical coordinates. Centralized single atoms spin is directly associated with Bell octopus Pearson is obtained 0.0126, and the second amount to be used as a person 0.9593. Further application of relative phase at points 4f, g, 50, 0.0225, and 0.0722. The latter group of lowlinear connections can also be derived from phase orthogonal, and it cannot be inferred that two bells are no longer related. The correlation between the first plot's x-axis and the second plot's x-axis is denoted as 0.9878 and 0.9923, and thus cannot be replaced point-by-point, nor can plots sharing the same vertical axis be considered as independent repetitions. [Recomputing the scatter plot](results/shapes.csv)
3. **Decay.** for 12 holding times with synchronised single readout with $y=a e^{-t/\tau}+c$ weighted least squares combined with reciprocal of author error bar squared. The following seconds are given in unison, with c freedom and c zero. The sensitivity of the error is independent of the final physical interpretation of the author.

|Read|Allow deviation|Not allowed to deviate.|Main comparison used in original|
|---|---:|---:|---|
|Bell is odd-even correlated with P.| 2.299 | 4.948 |There is a deviation of approximately 2.3.|
|Bell: parity and single-atom doublet Q| 2.595 | 5.312 |There is a deviation of approximately 2.7.|
|Spin-correlated single-atom interactions Z|31.764, highly unstable| 12.247 |Unbiased approximation 12.2|
|amplitude for single atoms relative to laser| 1.642 | 5.823 |There is a deviation of approximately 1.6.|

P allows for deviation during the fitting process, with the lifetime ranging from 1.54 to 3.33 seconds after each deletion of a time point. Prohibition of deviation from 4.50 to 5.39 seconds. The error in extrapolation outside the removed point is standardized by each point's error term, with the root mean square values being 2.91 and 2.60. The sum of squared residual errors, weighted by the fullness, is divided by the degrees of freedom, respectively reaching 5.20 and 5.79. Omissions, errors related, experimental drift, and error bars may all affect these quantities. Therefore, do not treat the form standard as complete uncertainty, and do not declare a curve as correct based on these two numbers. Only equal weighting is allowed, and the lifespan of P is reduced to 1.33 seconds. The partial alignment of Z with the deleted point can hit the search cap of approximately 403 seconds, which only indicates a lack of recognition. [Initial fitting](results/decays.csv) · [Delete point by point](results/decays_loo.csv)

According to the author’s independent decay assumption, extrapolated from P Bell coherence time is $2\tau_P$ and inferred from Q and Z is $(1/\tau_Q-1/\tau_Z)^{-1}$. Z always uses unbiased fitting. There is a deviation of approximately 4.60 and 3.29 seconds when the two inferences are at P and Q, and approximately 9.90 and 9.38 seconds when there is no deviation. These two paths share the data. The appendix to the original paper is Discussion long endings and two proposed differences. The biased offset value in Q shows minor differences from the original results, and the sequential data and original fitting program are missing, with the cause unknown. No explanation is given for the decay of curves in terms of the lifespan of time. [Inference Table](results/implied.csv)

## II. A specific alternative explanation

Ground state $|0\rangle$, excited state $|1\rangle$, phase analysis measurement is denoted as

$$
X_\theta=e^{-i\theta}|0\rangle\langle1|+e^{i\theta}|1\rangle\langle0| .
$$

Each pair of two atoms, output the parity $\Pi(\theta)=X_\theta\otimes X_\theta$. Symbols and a common phase origin may be transformed according to laser pulse conventions; the following two groups must be consistent. Remember $R=\lvert 11\rangle\langle00|$, $B=\lvert 01\rangle\langle10|+\lvert 10\rangle\langle01|$, yes

$$
\Pi(\theta)=B+e^{2i\theta}R+e^{-2i\theta}R^\dagger .
$$

A and B are denoted by subscripts. Let $\theta$ be uniformly and independently prepared, or use a discrete design to ensure that the second and fourth harmonics are exactly averaged to zero. Subtract the mean across all settings.

$$
\begin{aligned}
 P(\delta)&=\mathbb E_\theta\langle\Pi_A(\theta)\Pi_B(\theta+\delta)\rangle-
                \langle B_A\rangle\langle B_B\rangle\\
 &=\operatorname{Cov}(B_A,B_B)+2\operatorname{Re}
     (e^{-2i\delta}\langle R_A R_B^\dagger\rangle).
 \end{aligned}\tag{K1}
$$

If the average is taken over all different groups within the array, and the square of the overall mean is subtracted, the first term is modified to the average of the paired values minus the square of the overall mean. The non-centered upper bound still holds.

In **Four fixed single-atom product states**, the first term is zero, and the single-atom off-diagonal elements do not exceed $1/2$, so $P(0)\le1/8$. The upper bound holds for each group of independent, separable states with a fixed density matrix. This is consistent with the calculation in Appendix F of the original text.

If classical randomism is permitted for atoms to share, the single given hidden variable remains a four-atom product state, and the operation of total average may preserve the first term. The exact answer to this type of **All separable states** is

$$
\boxed{\max P(0)=3/8.} \tag{K2}
$$

Given a preparation, the expected values of four atoms are $r_j\cos(\theta-\alpha_j),\ 0\le r_j\le1$. By the Hölder inequality, the product of the averages does not exceed $\mathbb E\cos^4\theta=3/8$. After linear mixing, this upper bound remains valid. Subtracting the square of the mean of the same array will only lower the numerical value. If the mean is subtracted separately for each pair, further validation is required. Let the odd-even expectation of each group be $f_A,f_B$, and the covariance between the hidden variables and phases is bounded by $\sqrt{\operatorname{Var}f_A\operatorname{Var}f_B}$. The second-order moment of each is controlled by the same fourth-order moment bound. Two boreholes are valid.

Take $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$. Makes both groups preparation $\lvert ++\rangle$ at half probability and both groups preparation $|+-\rangle$ at the other half. Two groups of condition signals are identical, both equal to the same random symbol multiplied by $\cos^2\theta$, and all have a zero mean. Their correlation is $3/8$. All atoms are simultaneously subjected to a uniform unknown phase, and the overall system commutes with the total energy, leading to the same conclusion.

**More general phase design.** If two sets of settings have a given common phase distribution $\mu$ and each set preparation does not rely on this option, the maximum relevant part of all

$$
C_{\rm sep}(\mu)=\max_\alpha\int\cos^4(\theta-\alpha)d\mu
 \le \frac{3+4|\widehat\mu_2|+|\widehat\mu_4|}{8}.
$$

The upper bound and the equalization construction are retained as in the previous section, with only the phase of $|\pm\rangle$ being rotated. Final step from the fourth power expansion. This also demonstrates why merely a series of angular nominal values is insufficient; the actual selected phase weights and the selection process are also important.

If there is an additional average excitation probability $e$, under uniform phase, symmetric pairing, and common centering, it can be tightened to $P(0)\le(3/4)\min(e,1-e)$. For a group of multipliers, the vertical polarization of two atoms is $z_1,z_2$, $e_i=(1-z_1z_2)/2$, and transverse is larger than $\sqrt{(1-z_1^2)(1-z_2^2)}\le1-|z_1z_2|$. So the group of odd dolls second moment up to $(3/8)[2\min(e_i,1-e_i)]^2$, with a further 1 in brackets, takes two arithmetic averages and dimples. With the probability specified by $2\min(e,1-e)$, the rest can be prepared in appropriate eigenvalue multiplet states. Figure 3 's e comes from different stages; this is not used to restrict the time of Figure 4 's all maintenance.

## Three public data can determine to which step.

In [Archive table item-by-item comparison](results/joint.csv), the figure 4b blue 12 and purple 10 have a total of 22 central values. 18 is greater than $1/8$, and 4 is greater than $3/8$. There are two rows in the table at 0.033 seconds, and these four items are related to only three different time values.

|Series and original sequence number|Maintain time| P |Table: Error bar|The number of error bars exceeding 3/8|
|---|---:|---:|---:|---:|
|Purple 1| 0.033 s | 0.4244 | 0.0265 | 1.86 |
|Purple 2| 0.033 s | 0.4859 | 0.0287 | 3.87 |
|Purple 5| 0.163 s | 0.4218 | 0.0237 | 1.98 |
|Blue 1| 0.271 s | 0.4380 | 0.0282 | 2.23 |

Take the central value of purple 2 as an example; to accommodate a separable explanation solely through uneven phase weights, it must have $4|\widehat\mu_2|+|\widehat\mu_4|\ge0.8873$. This is a necessary condition. If the ideal setting is guaranteed and the central value is treated as the overall true value, then in any decomposition of the "separable state" and "any state," the weight of any state is at least $(0.4859-0.375)/(1-0.375)\approx17.7\%$. The expectation of any state's non-centered product is at most 1, and this bound holds for the common mean-centered case.

These numbers are **Exploratory sensitivity analysis**. Only after viewing the points in the figure was the test selected and derived. The error bars in the table do not encompass all systematic deviations, and the original sequential records are insufficient for verifying the central finite sample deviations, phase allocation, selection, sharing drift, and covariance correction. Do not treat 3.87 as statistically significant after multiple comparisons, and do not consider 2 as a separate confirmation of 1. When phase coherence, preparation-related, measurement interference, or any readout deviation occurs, the upper bound given above is no longer applicable.

## Four. A distinction between two related observables.

Independent random selection of $\delta=0,\pi/2$, maintaining the same group-wise pairings and identical phase-average strategy. Comparison

$$
D=\frac{P(0)-P(\pi/2)}2=2\operatorname{Re}\langle R_A R_B^\dagger\rangle .\tag{K3}
$$

The common part of the two analyses of the phase is canceled out. Directly differentiating the uncentered product can be done without estimating the mean. For any classic mix of single atoms product state $|D|\le1/8$, on the grounds that each single atom transverse coherence has a maximum of $1/2$, four times multiplied by 2. The separation between the two groups, which is arbitrary within each group, is denoted by $1/2$, since the expected value of $R$ is at most $1/2$. Any four-atom state is allowed up to 1. The difference in $\delta=\pi/4,3\pi/4$ can be measured to analyze another component of the phase. **The complete set of readings with inter-group labels is not provided in the archive.** cannot be calculated from P as a basis for D. The addition of phase to figures 4f and g is not a substitute for this option between single-atomic reference and Bell.

|Four-atom structure|Same P|After the misalignment, P| D |Is there a single group of $\lvert 00\rangle$ to $\lvert 11\rangle$ that is coherent?|
|---|---:|---:|---:|---|
|Fixed $\lvert ++\rangle$ product| 1/8 | −1/8 | 1/8 |Yes.|
|Shared symbols and erased common phases| 3/8 | 1/8 | 1/8 |None|
|Two Bell s share a unknown phase.| 1/2 | −1/2 | 1/2 |None|
|Two Bell phases are independently unknown.| 0 | 0 | 0 |None|
|Two groups with the same random positive or negative sign of $(\lvert 01\rangle\pm\lvert 10\rangle)/\sqrt2$.| 1 | 1 | 0 |None|
|Four-body overlap $(\lvert 0011\rangle+\lvert 1100\rangle)/\sqrt2$| 1 | −1 | 1 |None|

[Eight explicit density matrix results.](results/four_atoms.csv) simultaneously checks for local reduction, partial transposition, and overall rest. Line five is particularly crucial, as P can reach 1, and D, which is used to align the frequencies of the two groups, is zero.

If the clock is in state $(\lvert 00\rangle+e^{2i\phi}\lvert 11\rangle)/\sqrt2$, and the common removal of $\phi$ and the independent removal of two copies of $\phi$ result in a reduced state of $(\lvert 00\rangle\langle00|+\lvert 11\rangle\langle11|)/2$. Only the former retains cross-group coherence in the subspace with total excitation number 2. The subspace allows different but still identical sets of triggers. D reads one of them. For the two prior-independent candidate states, the difference in the density matrices is only this pair of off-diagonal elements, each equal to $1/4$. The distance traveled is $1/4$, so the optimal two-choice success rate is $5/8$. The difference between the two candidate states commutes with the total energy, and the optimal projection can be taken within the energy shell. The success probability of a guess is not equal to the number of settings required to determine an unknown coherent component through any multiple samples.

**Relationship to the original theory.** retains information within the degeneracy energy on an average basis when no common phase reference is available. This is known in quantum reference frame and hyperselection rules, see [Reference frame review](https://arxiv.org/abs/quant-ph/0610030), [entanglement under Hyperselection Rule](https://arxiv.org/abs/quant-ph/0303140). The original author derived the $1/8$ comparison values for phase doubling, two-class correlation, and separable products. The candidate increment is given as the sharp upper bound on the allowable shared randomness, additional odd excitation constraints, and a re-evaluation of the same archive. The priority of these results has not been confirmed in all equivalent forms. Further [Minimum setting with error proof](minimum-readouts.md) and [Compatibility of internal and external references](phase-noise.md) feasibility checks.

The phase within **The impact on H02, H04, and H08.** can be stored in the overall static state and read out through relational measurement, E2. The experimental results demonstrate different decay rates for internal and external reference frames, E1. The experimental preparation, duration, and pulse settings are still under the control of the laboratory, and it has not been proven that the entire universe has no time, or that the recorded data would yield a unique result. All calculations remain valid without assuming consciousness's participation.

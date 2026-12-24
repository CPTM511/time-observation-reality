# Ruling out reversed evolution

**Technical thesis H.3 randomly extracted, unknownly relevant and direction calibrated · model results, not tested**

[Previous article](energy-calibration.md) indicates that two related units can produce the same average energy change when the reverse physical generator is used. If a sample is randomly selected from a batch, how would the conclusion change?

The answer includes three levels. First, whether any correlation or entanglement can be interpreted in reverse can be reduced to a problem of integer probability distributions. Second, one of the units 12 has a directly executable distinct example. Third, after mathematically excluding the reverse explanation, the finite precision may still obscure all differences. [The complete proof of the critical value and precision.](sample-resolution.md) provides the derivation.

## 1 specifies the contents that are allowed to be read.

Each batch contains $N$ addressable two-level units, whose states are arbitrarily correlated. The substrate surface $Z$ and gap $2h>0$ are known. Each unit has no interaction term at the beginning and end, the sign of the same energy level sequence is $\xi=\pm1$, and the Hamiltonian is divided into scalar terms as $-\xi hZ$. The forward model under comparison is each unit independently fabricated at $(I+aZ)/2$, $0<a<1$, and denoted as $p=(1+a)/2$. The overall state of the reverse model does not presuppose independence, thermal equilibrium, or classicality.

The sample was prepared in the same population state or same preparation distribution. Uniformly and without replacement, select an ordered sequence of $j\le k$ distinct units. Apply the same gate to the position of the selected site, and compute the average total energy difference before and after the operation, using sampling average, without adjusting the gate or inferring the energy levels. Each control is reprepared. The selection of the door and the random sampling and preparation are independent. If the status is adjusted in advance according to the sampling list or measurement type, the following rules are no longer applicable.

This study considers the case of **Only mean value change, without signed independent level calibration.**. On devices that can directly distinguish which energy level is lower, the direction is known. If only the temperature was set, ♪ In a common knowledge ♪ $\beta>0$ Local Gibbs In the context of, The first average flip energy $2h\tanh(\beta h)$ Strict Increment, Or you can decide first $h$. The error must be propagated to subsequent results.

## 2: Each scale requires only one control.

In the $j$ units extracted, apply the Pauli flip $X$ to the first one only if all of the subsequent $j-1$ units are in the $Z=+1$ subspace. This is a coherent control gate that does not require reading out those units in the middle. Let $S_j$ be the average energy change divided by $2h$. $j=1$ is always flipped when taken.

Let $X_N$ denote the number of positive results obtained when measuring in the direction of $Z$. The distribution is determined by the total state diagonal elements, **No measurement of $X_N$ is required in the actual protocol.**. Set $m_0=1$, $m_j=\mathbb E\binom{X_N}{j}/\binom Nj$. Exact Relationship To

$$
S_j=\xi(2m_j-m_{j-1}).
\tag{19}
$$

The proof is straightforward. Back $j-1$ The probability of being right and right first is $m_j$, And the first negative probability behind that is $m_{j-1}-m_j$. The energy change of the two is opposite in direction. This door only permutes the basis vectors, and the initial coherent terms are not included in the average energy.

**Theorem H6 exhausts all counterfactual explanations.** is positively independently predicted as $S_j=a p^{j-1}$. Reverse models can replicate the average energy change of all at most $k$ unitary operations, provided there exists a random variable taking the value $0,\ldots,N$.

$$
m_j=2^{1-j}-p^j,\qquad 1\le j\le k.
\tag{20}
$$

Thus, only the (19) values of $k$ parameters are sufficient to make the same exclusion judgment at ideal precision.

**Prove it.** If replicable, model (19) takes negative and drops to deliver mode (20) if necessary. Draw $X_N$ according to the requested distribution, and assign a positive or negative sign uniformly, resulting in a valid diagonal state. For any length $j\le k$, the probability of a string with $r$ positive signs is given by the inclusion-exclusion principle.

$$
\sum_{\ell=0}^{j-r}(-1)^\ell\binom{j-r}{\ell}m_{r+\ell}
=2^{1-j}-p^r(1-p)^{j-r}.
$$

This is the local state $2(I/2)^{\otimes j}-\tilde\rho^{\otimes j}$, where $\tilde\rho=(I+aZ)/2$. The maximum mixed part has zero mean under any unitary transformation, and the remainder is negated and canceled by the generator's sign, hence sufficient. The proof does not require assuming the opposition's initial state is commutative. If sampling is uniform, then there exists a classical counterexample when a counterexample exists. Proof.

## 3: Twelve experimental units.

Take $N=12,\ a=1/5$, the positive probability of a positive model $p=3/5$. Target Reading

$$
(S_1,S_2,S_3)=(0.2,\ 0.12,\ 0.072).
$$

The total positive number of the **Only view the two documents.** reverse model is $4,5,6$, with a probability of $6/25,18/25,1/25$ respectively. Uniformly distributed, satisfying the first two conditions. By Theorem H6, the readings remain completely identical even when traversing each doubly symmetric unit.

**Third.** must satisfy the reverse model.

$$
\frac{11}{3}-2S_1-55S_3
=\frac1{12}\mathbb E[(X_N+1)(X_N-4)(X_N-5)]\ge0.
\tag{21}
$$

This is the identity for the substitutional (19). The integer cannot strictly lie between 4 and 5, therefore the right-hand side is non-negative. The measured value violates constraint $52/75$. If all specified readings are within $52/4275\approx0.012164$ of the target, then the reverse interpretation is impossible. This limit is exactly attainable. Let the reverse direction of $X_N=4,5$, and the corresponding probability $181/1425,1244/1425$, such that the three maximum deviations equal this limit. [Tests per total](results/conditional12.csv).

### 3.1: The worst-case precision of the optimal three-body gate.

If the three-body gate is allowed to be re-designed, with the same normalization energy gap as the unit.

$$
d_{N,k}(a)=\inf_{\omega_N}
\sup_{U\text{ acts on at most }k\text{ units}}
\frac{|W_+(U)-W_-(U;\omega_N)|}{2h}.
\tag{22}
$$

$\omega_N$ traverses all reverse preparation scenarios, and $W_\pm$ includes random sampling averages. The absolute error of the mean is not weighted separately by the number of controls or variance.

**Theorem H7.** $d_{12,3}(1/5)=28/1045\approx0.0267943$. A fixed weighted combination of three control readings achieves this separation degree.

**Construct.** is arranged in ascending order of positive numbers, and 8 input basis vectors, with identical numbers arranged in lexicographical order. The following table lists the corresponding positive numbers after each input is permuted. The same output numbers are assigned to the corresponding basis vectors in the order of their occurrence, resulting in a complete, reversible gate.

|Item| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |Combining factor|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Enter| 0 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | |
|Door one.| 1 | 1 | 1 | 2 | 2 | 2 | 3 | 0 | $422/627$ |
|Door two.| 2 | 1 | 2 | 2 | 0 | 1 | 1 | 3 | $-139/627$ |
|Dom.| 1 | 2 | 2 | 2 | 0 | 1 | 1 | 3 | $-66/627$ |

**Down bounds.**: Input has $l$ positive signs, output has $q$. The positive energy changes of individual strings divided by $2h$ equals $l-q$, inversely. The sum of the two models that are given to the given total positive number $x$, is

$$
v_l(x)=p^l(1-p)^{3-l}+
\frac{\binom{x}{l}\binom{12-x}{3-l}}{\binom{12}{3}\binom3l}.
$$

Sum $l-q$ across all input categories according to the coefficients in the table, where the four coefficients are $(-26,18,-414,422)/209$. The result of the scalar product between $v_l$ and the response in the combination of forward and reverse directions.

$$
\frac{28}{1045}+\frac{2x(x-4)(x-5)}{627}\ \ge\ \frac{28}{1045}.
$$

The average of any total distribution remains valid. The sum of the absolute values of the coefficients is one, so the maximum individual difference is at least this. The vector substitution is insensitive to the coherence terms, and thus the lower bound holds for any quantum state.

**Upward.** assigns the probability $x=0,4,5$ to $(62,165,2148)/2375$, uniformly distributed. Each string is assigned a value of $v_l$, which is equal to $(263,263,256,270)/1045$. At the diagonal initial state and under the measurement outcomes, the average energy response of any unitary gate is a linear expression in the square of the matrix elements, with the extremum achieved by the permutation. Repeat each $v_l$ $\binom3l$ times, pairing them with the positive numbers in order and reverse order, with the endpoints being $\pm28/1045$. Two-body and single-body gates can be embedded in three-body systems, thus covering them. Proof. [Line-by-line reading gap](results/optimal12.csv) and [Precise verification of the exact arrangement of outputs for 1,120](small_batch.py).

**Error semantics.** and $28/1045$ are the distance between two noiseless model sets. If the value at the center is equal to the specified forward prediction, the allowable deviation of the fitted value is this value. If two models are required to have the same half-width error band and to never intersect, the half-width must be less than half of its value. If the gap, bias, or gate presence contains systematic errors, their impact on the combination must be calculated. This example does not prove that the least experimental resources are used at a fixed total sampling count.

## 4 is larger than the actual limit.

Let $a_*(N,k)$ be the maximum bias for which the reverse explanation remains fully valid. Several critical points for $N=12$ are as follows.

|Allowed combined scale $k$| 2 | 3 | 4 | 6 | 8 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| $a_*$ | 0.202557 | 0.162812 | 0.116904 | 0.090179 | 0.076232 | 0.059463 |

Bias 0.2 exactly crosses the first two thresholds. In general, for $2\le k\le N$ and $k\to\infty$, there is a relation.

$$
a_*(N,k)\sim\frac{\log2}{\sqrt{k(2N-k)}} .
$$

$k$ is another law. Especially when only two samples are taken, the separation is approximately $1/\sqrt{2N}$. If the entire batch is operated in unison, the precise division is $2^{1/N}-1$. This indicates that obtaining more units from the same batch and increasing the scale of joint operations per operation have different effects.

**Within the threshold is equivalent, but beyond the threshold, precision must still be considered.** e. g. fixed four, so that $a=1/(2\sqrt N)$. The final model cannot exactly replicate the data when the batch size increases. However, it can achieve certain levels of accuracy.

$$
d_{N,4}\big(1/(2\sqrt N)\big)\sim\frac{27}{16N^2}.
$$

At $N=10\,000$, the actual distance is strictly between $1.60\times10^{-8}$ and $1.69\times10^{-8}$ for all cases of at most four orthogonal gates. This is the estimated response precision, and no specific evidence has been provided that any particular instrument can achieve this level of precision.

## 5 Theoretical Physics Interpretation and Opposition Review

1. Complete agreement of local thermodynamic quantities applies a computable constraint to a batch of prepared samples. Can they collectively originate from a single state, and be more consistent pairwise? This is consistent with the logical connection in [Transnational Bell Network](../g-clock-networks/cycle-consistency.md), where each cycle can be explained, yet together they cannot be accounted for. Two physical origins and constraint equations are independent of each other.
2. This criterion can be achieved with ordinary classical mixing, without requiring consciousness, a new collapse mechanism, or additional spatial dimensions. A batch description of the whole unit limits the local observers who can accept certain evolutionary models. Only by this derivation one cannot assert that the universe has only one global time.
3. The current equivalence is limited to the given measurement types. The final state of the same permutation, energy distribution, sequential trajectories, labeled records, or additional energy level calibration may directly disrupt equivalence. Observed boundary conditions should be re-evaluated during the initial observation phase.
4. This design is more suitable for use as a controlled simulation and integrity testing. Is the real energy device already leaking the energy level sequence when the available pulse and energy readings are given, must be verified before the experiment. If the information has been disclosed, retaining a "unknown direction" parameter offers no independent experimental value.

[Critical value and precision proof](sample-resolution.md) · [Recalculation and precedent](replication.md)

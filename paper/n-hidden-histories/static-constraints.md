# Expressing a history as a static constraint

**Appendix N3: Temporal, Clock, Intervention, and Finite Sample**
Associated with H02, H03, H04, H08, H11, H17, H18. [Basic model](inaccessible-history.md) and [Error theorem](reconstruction.md).

## How to obtain all intermediate readings from a vector.

Prepare n blank record positions for each location to be measured. At that position, the positive definite operator is read out.

$$
V_j=P_{j0}\otimes I+P_{j1}\otimes X_{R_j}
$$

Write into new position. During skip, use I; during phase addition, use $P_{j0}+e^{i\phi}P_{j1}$. The fixed inter-symbol evolution can be incorporated step by step. Place the entire program a into an unmodifiable register $V_j=\sum_a|a\rangle\langle a|\otimes V_{j,a}$. Classic feedback can be controlled by the prewritten records to determine subsequent operations. If the records are re-coherently merged, they have already changed the operational family.

Set $W_0=I,\ W_j=V_j\cdots V_1$. A n+1 -grade clock, system, and all records composed.

$$
|\Psi\rangle={1\over\sqrt{n+1}}\sum_{j=0}^n|j\rangle\otimes W_j|\psi,0_R,a\rangle .
$$

Define rectangular constraints $T_j=\langle j|\otimes I-\langle j-1|\otimes V_j$ and

$$
H_{\rm prop}=\tfrac12\sum_{j=1}^n T_j^\dagger T_j.
$$

Direct substitution of $T_j|\Psi\rangle=0$. In reverse, if $\Psi$ is in the null space, the positivity ensures that each constraint is satisfied, and each time layer sequentially satisfies $v_j=V_jv_{j-1}$. All layers have equal norm. Conditioned on the reading value j, the typical evolutionary state and all the combined records that have been written are obtained. Different initial states, programs, and histories can all belong to the same constraint's null space, and the initial state must be determined by boundary conditions.

Command ${\cal U}=\sum_j|j\rangle\langle j|\otimes W_j$. After conjugation, $H_{\rm prop}$ is the half of the Laplacian of a free graph tensor product with the internal unit matrix, and its eigenvalues are $1-\cos[\ell\pi/(n+1)]$ and $\ell=0,\ldots,n$. Therefore, even the spectrum of this operator cannot determine which program has been executed internally. The simultaneous application of ${\cal U}$ on all read-out channels will alter the physical interpretation of "which bit is recorded." The bell and record designation is an irrevocable input.

This is a limited realization of the ideas used by [The state space construction and path Laplace transform](https://arxiv.org/abs/1406.5631) and [Measurement of continuous time without external reference.](https://arxiv.org/abs/1504.04215). How can events be defined relative to a clock, in order to compare [Measurement events in the time reference frame.](https://arxiv.org/abs/2308.10967) and [Wigner's friend's conditional probability](https://arxiv.org/abs/1911.09696)? This section applies these ideas to the opposite forecast of N1 and the complete recording register. Do not treat the historical state itself as a new invention.

[Direct calculation](clock.py) sequentially applies a phase shift, records, or skips on each of the positions 1 to 4, and compares the two instruments at the end, totaling 240 groups. The final reading under the clock condition is consistent with N1. Complete the diagonalization of the full matrix for the three smallest examples, with the largest spectral difference less than $8\times10^{-15}$. [Group by Group](results/clock.csv) [Spectrum](results/stationary.csv)

## Two. Can this explain the arrow of time?

- **Order** is specified by the adjacency of the clock tag and $V_j$. Exchanging a pair of non-commuting operations typically alters the final result. Without observing the label structure associated with the propagation constraints, the fact of zero-energy does not yield any information about the order.
- **Orientation** can reverse the clock position, operating in reverse, to obtain another description that satisfies the same class of equations. The forward scheme requires blank records at one end and typically has records at the other end. The description must be made from the corresponding initial state. The asymmetry was introduced into the condition, and the reason for this condition remains unexplained.
- **No reverse transmission.**. Fix the ancestral branch, and all subsequent alternative programs are trace-preserving operations. The sum of the final results does not alter the probability of each early branch. The conditional distribution is variable after the specified final result. If both the terminal boundary and the history that satisfies it are selected, the selection process itself must be explained. Cannot be used as the latter conditional probability for the former intervention effect.
- **There is no single result axiom.**. The model provides the correlation and stability between records, using the standard Born rule for reading. Only positive static constraints fail to derive why only one result is experienced, nor do they provide the mechanism for the occurrence of experience.

Thus, the two notations—one with external step variables and one without—represent the same results for all specified experiments. Remove the extra explanation of "the primordial state of the universe," there is no loss in the measurement. To assign independent experiential content to H04, an additional restriction is required that differentiates its prediction from those of preparable states, clock errors, allowable global boundaries, or measurable interventions.

## III. Precise Identification and the Difference Between Exactness and Limited Cost

**Theorem N3.** has L positions in each of the two quantum histories. Initial state is $|0\rangle$, must read the final part. Decree

$$
|u_a\rangle=(\cos a,\sin a)^\mathsf T,\quad
 P_a=|u_a\rangle\langle u_a|,\quad
 \delta=\pi/(2L).
$$

At each step, the first projection is $P_0$. Positions 1, 3, 5,..., $P_\delta$ are used for the 2, 4, 6,..., $P_0$ positions. Both are allowed to skip, read, or shift by any angle on another branch, with a maximum of b phase positions per experiment, and $0\le b<L$.

A is always the first result. In B, the minimum probability of having the entire section read together with A is

$$
Q_{L,b}=(\cos^2\delta)^{L-1-b}\cos^2((b+1)\delta).
 \tag{N3}
$$

Therefore, the single best total variation $1-Q_{L,b}$. Prior to the first reset, N independent resets are performed, allowing the use of existing records to modify subsequent choices, and the minimum average error probability is exactly $Q_{L,b}^N/2$.

**Prove it.** Division between two adjacent reading results in the single path consistent with A. The first segment begins at input $|0\rangle$. List the endpoints of each segment and the positions of phase operations in order, omitting any blank operations. Each change in adjacent axes is recorded as one step. If a segment has g steps, its probability of passing is at least $\cos^2(g\delta)$. $\delta$ is added at most at each rotation, since quantum ray distance $\arccos|\langle v|w\rangle|$ meets triangle inequality, plus phase to this axis. Here's $g\delta\le\pi/2$.

The total number of steps across all segments is at most L, and $\sum (g-1)_+\le b$. Function $f(g)=\log\cos^2(g\delta)$ is a decreasing concave function. Adding any missing steps as independent single-step segments will decrease the product. Move two nontrivial steps from the shorter to the longer, and the budget will be met and the multiplier will not increase as long as at least one step remains short. Use the remaining phase budget to incorporate the single step into the longest segment. The minimum value corresponds to a b+1 segment and L−1−b single-step segments, with the endpoint being zero and taking the continuous limit in this case.

The first b positions are phase-shifted by $\pi$, and the remaining positions are read sequentially and taken as equal. Reflects $2P_a-I$ to turn the square x angle into $2a-x$, so the angle before the first readout is just $(b+1)\delta$. Each time, only $\delta$ is biased. If the second outcome occurs, then eth is judged; if the outcomes are identical, then meth is judged. The prior error is exactly as given above. Any forward feedback on the same branch can only determine a single program. After successive reset, the branch still retains at least $Q_{L,b}^N$ of the eth probability, and the random strategy, averaged over known seeds, cannot improve. Proof.

| L |Each cycle of phase budget|Single-wheel maximum total variation|The minimum number of rounds required for an average correct rate of 95%.|
|---:|---:|---:|---:|
| 10,000 | 0 | 0.00024671 | 9,333 |
| 10,000 | 1 | 0.00024676 | 9,331 |
| 10,000 | 100 | 0.00049584 | 4,643 |
| 10,000 | 2,500 | 0.146716 | 15 |
| 10,000 | 9,999 | 1 | 1 |
| 1,000,000 | 1 | 0.0000024674 | 933,201 |

At fixed b, $1-Q\sim\pi^2/(4L)$. The budget approaching $\sqrt L$ results in the cumulative phase shift effect being of the same order as ordinary measurements. The deviation remains non-zero during a single experiment when the budget increases in a fixed proportion to L. Here, the two historical records are compared, and all read results are preserved. If direct access to the configuration, initial state, or multiple preparations for joint measurement is permitted, the conclusion does not extend.

[Enumerate L≤10, 55 points with the budget.](results/exhaust.csv), [Additional continuous phase inspection](results/continuous.csv), [Turntable](results/cost.csv). This is related to [Quantum Zeno Effect: Measurement Scheduling](https://arxiv.org/abs/1909.03226), [Phase randomization preparation](https://arxiv.org/abs/0903.1652), and [Phase amplification](https://arxiv.org/abs/quant-ph/0006031) in mathematics. The specific contributions under consideration are the closed optimal forms of two interlaced histories, subject to the constraints of the exact identification theorem, and allowing for arbitrary phase angles, skips, and classical feedforward. It is not claimed to be the universal limit of all measurement protocols.

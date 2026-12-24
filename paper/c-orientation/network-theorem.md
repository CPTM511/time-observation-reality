# A theorem for networks of relative orientations

Appendix C · Finite Quantum Processes, Directed Reference Frames, and Usable Records in a Causal Sense · Conditional Proofs E2, Calculations E4

## C1 Problem and Convention

There are n independent devices. Each device may operate in one of two opposite phase directions. Which of these devices are in the same direction, and whether they can be used to determine their relative direction with respect to an external reference frame. The model allows for the retention of quantum memory during the observation process and determines the next step based on the results of the initial measurement. The basic operation, the classification of installations, the content of permitted exchanges and the comparison of indicators are defined.

1. Each port is a finite-dimensional quantum system, with an orthonormal basis specified in advance. The asterisk denotes the conjugate of each term. The i th device provides a deterministic causal quantum process $S_i^+$ or $S_i^-=(S_i^+)^*$ during the specified number of rounds. There is internal memory. The devices are independent, and the symbol $x_i=\pm1$ is equally possible. Any number of steps within a device is allowed to have correlation, but only when using tensor products between devices.
2. All operations are normally echoed by quantum mechanics. The observers are able to prepare, process and read with **The Kraus operator of a real matrix.** in addition to the resources provided. Each specified read value operation must satisfy this condition. Real numbers are only relative to a given basis. Do not replace the quantum mechanics of the universe with real numbers. If an unaccounted-for calibrated complex phase gate is permitted, the constraint no longer holds.
3. The apparatus is divided into mutually disjoint groups $G_b$. Within the group, arbitrary real quantum memory, joint operations, and adjustments to the operational sequence based on previous results are permitted, in accordance with the predetermined order of processes. Interactions between groups are limited to classical communication and shared classical random numbers; no quantum states or quantum communication are shared. Allow the final collection of the classical results from each group. Independent group b can obtain a known reference process $R_b$, which is used once at its own interface. Take any real process without reference. With multiple independent calls, they can be incorporated into a longer process.
4. Let $d_i\in[0,1]$ denote the optimal two-fold prior probability of **Unrestricted real numbers** when operating 1, and let $S_i^+$ and $S_i^-$ be the two parties. The $r_b$ referenced is defined by $R_b,R_b^*$. For the given state of the apparatus, $d_i=\tfrac12\|\rho_i-\rho_i^*\|_1$. For a single channel, take the half of the diamond norm of the channel difference. Take the strategy norm to be half of the multi-round norm. These numbers represent dimensionless discrimination capability, not the frequency of the clock. Allowed adaptivity is restricted to networks with ordinary causal order. Successful samples should not be selected after the event.
5. Each question specifies a set of devices, and the product of their symbols must be determined, for example, $x_1x_2$ positive indicates like-direction. Write questions to 0 or 1 vector w to model 2 plus closed to linear space W. The dimension $q$ represents the number of independent problems. All answers must be correct. Inconsistent answers cannot be successful, therefore, a complete symbol guess y is outputted and used for the response. This work employs binary linear algebra solely to describe problems of mutual dependence.

If $S_i^\pm$ is $\exp(\mp iH_it/\hbar)$ for actual Hamiltonian, this model compares given timescales with the phase -agreed evolving symbols. For multiple time intervals, maintain the order of questioning and repeat the conjugate. Reversing the causal order, the second law of thermodynamics, the invariance of microscopic time reversal, and subjective time reversal are all other issues. The same derivation also applies to tasks that do not involve time-dependent phase calibration.

## C2 Please verify the existing results.

- [Hickey and Gour](https://arxiv.org/abs/1801.05123) and [Wu et al.](https://arxiv.org/abs/2007.14847) investigated the resource's symmetry with respect to conjugation, its practical implementation, and its extractable phase capability. [McKague, Mosca and Gisin](https://arxiv.org/abs/0810.1923) presents a construction for simulating complex operations using additional degrees of freedom.
- [Luo et al., preprint dated 16 December 2026, Theorem 4](https://arxiv.org/pdf/2612.26831) has given an unknown channel and a reference channel side-use $2P-1=rd$ and applies to the marking of the corner symbol. This exception does not assert originality. This is a preprint.
- [Gutoski, Theorem 3, and its original and dual optimization problems.](https://arxiv.org/pdf/1008.4636) provides the multi-round process norm geometry required for the following. [Two-state comparison and discrimination study](https://arxiv.org/abs/1803.09030) addresses the optimal solution to the problem of discrimination followed by comparison. The mathematical approach related to the expansion of characters and the success condition of [Quantum XOR Game: Parallel Repetition](https://arxiv.org/abs/quant-ph/0608146) varies among the physical task, game, and available operations.
- This section further discusses the multi-rotor process, issues of interdependent directions, group communication, and reference correlation. Whether the combined results of these elements have fully emerged remains to be determined. The following is a separate reviewable proof, with priority rights left blank.

## C3 Theorem and Proof

Under the given conditions, the maximum probability of answering all questions correctly is **Title C1.**.

$$
P_{\rm all}=2^{-q}\sum_{w\in W}
\left(\prod_{i:w_i=1}d_i\right)
\left(\prod_{b:\,\sum_{i\in G_b}w_i\ {\rm is odd}}r_b\right). \tag{C1}
$$

The crew performance is 1. Within the group, simultaneous contact does not imply that the physical location is the same; it requires sufficient quantum communication or shared experimental space. If the actual availability is constrained by the light cone, only the operations that can be completed during communication are counted. The formula itself does not derive the spatial dimensions from the group.

### Lemma: The difference is expressed as the difference of legal processes.

$B=(S^+-S^-)/2$, d for the unbounded identification advantage of the pair, and when $d>0$, there are two same rotations, and a certain process of interface $U,V$

$$
B=(d/2)(U-V). \tag{C2}
$$

If $d=0$, there is $B=0$. The following is proven. In Choi, the binary observation strategy is marked operator as $T_0,T_1$, and its summation is a definitive dual strategy. For the same deterministic process, the total probability is 1, therefore $\max\langle B,T_0-T_1\rangle=d$. According to the duality theorem of deterministic strategies, there exists a deterministic strategy L such that $-dL\preceq B\preceq dL$ holds. The corresponding two positive operator $L+B/d,L-B/d$ meets certainty normalization, since the latter is composed of linear edge conditions and final units normalization, B being half of the difference between the same process and satisfying the condition of full number of occurrences. If represented in sequence, the intermediate positivity obtained by forward tracing is guaranteed by the overall positivity and deterministic causal constraints. Take these two positive operators as U and V. The d zero scenario is obtained by the same equation.

### Upper bound

Defines $\chi_w(x)=\prod_{i:w_i=1}x_i$. The instruction function for all matches is

$$
\mathbf1_{\rm all correct}=2^{-q}\sum_{w\in W}\chi_w(x)\chi_w(y).
$$

The reason is to select q independent problems and take the product of their correct indicator functions $(1+\chi_w(x)\chi_w(y))/2$. Show that each expectation is bounded by the upper bound of the product in the form of C1.

Fix a real experimental scheme. Given the input process, the expected value of $\chi_w(y)$ is the multilinear function F of the processes. For any valid independent determination insertion, it falls within [−1,1]. The classical branches can be expanded one by one and summed without altering the multilinear nature. Insert $B_i$ with the input symbol to be individually averaged and multiplied by the $\chi_w(x)$ position selected for w and the remaining position to be inserted in $A_i=(S_i^++S_i^-)/2$.

For any given set, if all its elements are inserted together with their conjugates and the reference is considered, the classical results' probabilities remain unchanged. For each local process with specific communication records, the resulting probability is real. No shared quantum state connects different groups, therefore each branch of the group still retains its probability. The difference and sum are extended by linear extension. A remains unchanged under conjugate, B variable. If the selected position in this group is an odd number, the contribution of R can be replaced by $(R-R^*)/2$. Even number of times, R is preserved.

All residuals are expressed by the formula C2. Each process is divided into two valid processes, with the sum of their absolute coefficients equal to d or r. In each term of the disassembled components, the absolute value of F is at most 1. triangle inequality gives the desired multiplier boundary for the character. The upper bound of the expression C1 is obtained by reversing. The entire process does not require separate testing of each device.

### To achieve all characters above all

Select a optimal binary test for each device under unconstrained conditions and output $u_i=\pm1$. Randomize between the fair coin and the "conjugate all test operations after the coin" in the following manner: the output is reversed. This symmetry holds for both directions, $\mathbb E[u_i\mid x_i]=x_i d_i$. As in the reference test, the average value is $r_b$ when the direction is known, and $-r_b$ when the direction is reversed.

Within the system, a two-level auxiliary system is used, denoted by $\Pi_\pm=(I\pm Y)/2$, where Y is the Pauli matrix. The initial state is taken as $I/2$, and it is not read to determine which Y eigenstate it belongs to. For every Kraus matrix M, use the following:

$$
\widetilde M=M\otimes\Pi_++M^*\otimes\Pi_- .
$$

This matrix is component-wise real, and the projections are orthogonal, so the completeness relation of each operation remains valid. It may also be used to prepare the same auxiliary state, implement an operation with a measured branch, and process the final output. The implicit label $s_b=\pm1$ under condition Y is evaluated by running the original scheme or its conjugate in each test, with the label remaining unchanged in that branch. Shared use of this auxiliary system is sufficient for marking the same equipment in the same group. If the auxiliary system needs to be distributed for issuance, the real density matrix $\tfrac12(\Pi_+^{\otimes k}+\Pi_-^{\otimes k})$ can be selected for its real eigenvectors. This is only permitted within the group.

Each ideal test is executed independently, under conditions x and label, and outputs an expected value of $s_b x_i d_i$. The expected value of $u_{0b}$ is $s_b r_b$. Without reference, use independent and fair symbols. Take $y_i=u_i u_{0b}$. A problem occurs in even numbers of positions within a group, leading to the cancellation of identical reference symbols. Only one reference remains when the number is odd. In each group, all $s_b$ are exactly canceled out in the final product. Under the condition independence, the expected value of each character is equal to the product of C1. A scheme that achieves all upper bounds is proven.

No physical resources of an unknown phase are replicated into independent copies. The real mixed state used for control generates a common label, and a single misclassification of the reference can simultaneously affect all answers within the group. The precise dependence of C1 on this shared error.

## C4: Ambiguous inference

**An instrument and a reference.** When a device and an independent reference are in the same group, $2P-1=dr$. If the device can be queried multiple times consecutively, the d should be calculated over the entire multi-round process. An independent reference provides only one r. No matter how many times the query is made, if the entire process is governed by this single reference, then $P\le(1+r)/2$. If each time a separate calibration resource is obtained, the initial r will change and cannot be applied to the original upper bound.

**Two clocks.**: The same group, the question is whether they are in the same direction. Expression C1 gives $(1+d_1d_2)/2$, without relying on an external reference. Only when the information is in two groups, with classical communication and no shared quantum reference, the answer is $(1+d_1d_2r_1r_2)/2$. For example, consider $d_1=0.8,d_2=0.6$. Allowing joint access can achieve a maximum of 74%, and when both groups have no phase reference, the maximum achievable is 50%. If the reference abilities of each group are 0.7 and 0.5, the optimal success rate is 58.4%. This example distinguishes quantum access privileges without involving subjective perception.

**Multiple clocks share the same reference point.**: A group is required to report the direction of each clock separately. Command $p_i=(1+d_i)/2$, then

$$
P_{\rm all}=\tfrac{1+r}{2}\prod_i p_i+\tfrac{1-r}{2}\prod_i(1-p_i).
$$

If all devices can be completely distinguished, the probability of the entire batch being correct is $(1+r)/2$, and this is independent of the quantity. Errors occurred in the entire batch in reverse order. There are n such clocks, and all relative relationships remain perfectly correct. Multiplysing n single-points to probability directly would be wrong. If only the directions of all relative positions are considered, the optimal value for d is $\prod_i p_i+\prod_i(1-p_i)$, obtained by taking all even-weight vectors from W.

**A reference clock inside.** is given the initial state $|+\rangle$ and $Z$ with angular velocity $\omega$. Fixed time interval length t, and treat the output state as a one-time readable device. The two outputs are $e^{\mp i\omega t Z/2}|+\rangle$, therefore $d=|\sin(\omega t)|$. Second clock can be used for comparative purposes. If t is an integer multiple of $\pi/\omega$, the direction information is lost, and further precise reading provides no benefit. If each of the m identical pure states is prepared independently in the same direction, then the entire system has $d=\sqrt{1-\cos^{2m}(\omega t)}$. This is the calculation relative to the specified starting point, frequency, duration, and given state. When free choice of channel input or unknown t is allowed, the discrimination problem must be re-provided.

## C5 Counterexample and Boundary

1. **Shared hidden variables will break the independence of insertion.** A common fair symbol with a two-hour output Y eigenstate with a label $s x_1,s x_2$ and s. Each individual device, after being given a specific direction, still provides $I/2$, i.e., d=0. The measurement of $Y\otimes Y$ will necessarily yield $x_1x_2$. This does not satisfy the premise of the device's independence, and cannot be used to predict the combined result using individual d.
2. **Treat the reference error as an independent and repeated event.** A pure phase is entirely flipped by the same random switch and then copied to multiple registers. The combined state is $\frac{1+r}{2}\Pi_+^{\otimes m}+\frac{1-r}{2}\Pi_-^{\otimes m}$. The trace distance between the state and its conjugate is r. If each state is prepared by independent switches, the entangled state is $((I+rY)/2)^{\otimes m}$; the discrimination problem is expressed as two binary distributions, and the capability approaches 1 when $r>0$ is fixed. A single statistical result is accompanied by a different overall limit.
3. **The joint local resource is not always locally generated.** distributes two independent regions.

$$
\omega_\kappa=(I\otimes I+\kappa Y\otimes Y)/4,\quad -1\le\kappa\le1.
$$

Each side is fully mixed, and together they form a real matrix. It equals the classical correlation mixture of two Y direction labels with a correlation coefficient of $\kappa$. For each side of an independent unknown device, if no reference is provided, the best relative direction success rate becomes $(1+|\kappa|d_1d_2)/2$. The proof is that the resources are decomposed into $I/4$ and $\omega_{\pm1}$. The former is only randomly assumed, while the latter is bound by the same upper set. Use two labels to control local testing, and achieve the product average, flipping the sign when there is a negative correlation. Although it can be written in the separable Hilbert space, it contains correlations that cannot be prepared using local real operations and shared random numbers. If no prior distribution or timely meeting occurs, this ability cannot be utilized. The independent source problem is discussed in [Renou et al.](https://arxiv.org/abs/2101.10873).
4. **Symmetry is broken by the device.** A single allowed complex operation may be equivalent to introducing a reliable phase reference. Conversely, if the device along with the reference and calibration records are conjugate, all relative probabilities remain unchanged. One cannot equate the direction judgment of a given measurement with an absolute time arrow.
5. **Applicable scope.** is a non-independent a priori, conditionally filtered, causally ordered process, with arbitrary nonlinear scoring, and results that are restricted by space and cannot be exchanged, as well as unmodeled environmental coupling, all of which require separate study. It is shown that the transmission of unaccounted quantum states between independent laboratories is not covered by the current framework.

## C6 It is located in the main study.

The relationship between time orientation and reference resources for H02, H04, and H17 is discussed in this section. A physical dynamics is given where there is an internal unity of direction and an absolute unresponsive direction. If the same experiment is conducted with an external parameter, the results can still be reproduced, and this cannot be used to determine whether the universe requires an external clock. For H08, H10, and H13, additional usable quantum information can increase the number of discernible relationships. No row proves that shared read values produced a common subject or can read information that has not yet been provided.

This inference employs current quantum strategy theory and phase resources. Remove the additional assumptions of high-dimensional consciousness, objective collapse, or new time-material, the formula remains unchanged. Only specific multi-round, multi-set, and interdependent problem scores are considered as the candidate for novelty. It is not yet possible to declare new fundamental physical laws.

## C7 independent numerical certificate and boundary example

Run python checks.py reproduction under Python 3.12.16 and NumPy 2.3.5. [Procedures](checks.py) Enumerates each real label and the desired answer, then takes the average of the entangled states within the group. Only when the experimental operations do not alter the probability of any internal branches within the group. Normalize each answer z state $E_z$, where prior has been multiplied $\sum_z\operatorname{tr}E_z=1$. Then, independently verify the following two directions.

- Construct the product of a binary optimal measurement and a reference measurement by combining the answers in the reference symbol and combining them within the group with the conjugate average. The positivity and completeness of the measurement are verified by directly calculating $\sum_z\operatorname{tr}(M_z E_z)$.
- $T_w=\sum_z\chi_w(z)E_z$, where z represents a type of input with the same answer. Take $D=2^{-q}\sum_w|T_w|$. For each z and $D-E_z\succeq0$, since the difference term after inversion is $|T_w|\mp T_w$. Any allowed measurement satisfies $\sum_z\operatorname{tr}M_zE_z\le\operatorname{tr}D$. The numerical verification of all minimal eigenvalues was not performed using the formula C1 in the upper bound calculation.

[203 Certificate](results/povm.csv) contains 1 to 4, two or three-level devices, different groupings, complete and incomplete sets of problems, and a fixed random seed 20261223. The maximum difference between the constructed measurement, independent upper bound, and analytical formula is no more than $1.1\times10^{-15}$. Only numerical checks for the state input of special cases should be performed, and this does not replace the proof of multi-round strategies. [Reference error table](results/shared.csv) takes one copy of $r=0.6$, and the same source error-corrected copy of 15 is still 0.6. The combined advantage of preparing 15 independent copies is 0.99152. All calculations, no actual clock experiments.

An example of a two-phase adaptive readout is given below. First round device emits uniform random classical bit b. Second round to receive a classic c, if $c=b$ gives the selected Y eigenstate, otherwise give the full mixed state. d=1 if you read b postselection c. If the condition of fixing c before b is required, the matching probability is 1/2; when misalignment occurs, the two directions are identical, hence d=1/2. The c port is defined as classical. Using the reference with the same capability $r=0.6$, the optimal success rate is 80% and 65% respectively. This demonstrates that the temporal order of the count also affects the accessibility of the information.

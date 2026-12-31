# Can separate observers recognize a common quantum event?

**Research note 43 · 31 December 2026 · v0.2.0-alpha.43**

[Figure](../figures/shared-spin.svg) · [Calculation](../experiments/shared_spin.py) · [Results](../experiments/shared_spin.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Two pairs of particles can start in a product state, interact once and give the same unpredictable answer to two separate questions about their spins. No compass, incoming message or preferred spatial direction is needed. Does a universe built from interactions of this kind acquire a common past?

**The distinction that matters is between sharing a physical quantity, recognizing when it is shared and knowing that someone else kept a record.** In the example below, learning the second can become almost perfect while the third remains impossible from one side. Even the entire sequence of local observations can be reproduced with the other recorder removed.

![Two pairs of spins interact. After 384 readings over 98 percent of one side's new reports are matched. Fewer than seven percent of all windows yield two reports.](../figures/shared-spin.svg)

## 1. A proposal and a way to defeat it · E6

**Perhaps the elementary changes of the universe are reversible exchanges of conserved quantities.** Their mutual incompatibility could identify which changes share a constituent. Distances might then follow from how many exchanges it takes to influence another region. Recurrent patterns could supply clocks. Stable groups of constituents could become matter, and the alternatives that those groups can distinguish could define accessible information.

A stronger conjecture says that the very symmetry protecting these groups makes a later encounter legible in each group. Public quantum outcomes, a shared history and ultimately an orientation of time might all arise from this rule. Feedback on the records could support agency. The continuing organization of the records might help explain the persistence of a self. There is no account yet of why any organization has experiences.

**A possible defeat.** Suppose the symmetry makes the same observable accessible in two places only when those places exhaust a closed system. A typical small part of a larger universe might then see almost none of the agreement. Even an apparent recovery through long observation would be suspect if removing one of the memories preserved all the evidence available to the other side.

[Note 42](42-twin-origins.md) obtained many genuine histories at the price of separate restrictions on 4,096 possible shapes. Here we try one conserved vector and a contact between two initially uncorrelated pairs. We also remove the restriction on the whole universe and ask what changes. The tests grant the conjecture considerable advantages. The particles, the list of possible exchanges, the duration of a pulse and later the instruments are supplied. Deriving these resources remains part of the problem.

## 2. Which changes share a constituent? · E2 and E3

Take even $N\ge4$ spin halves. Set $\hbar=1$. The exchange of factors $i,j$ and its associated reversible pulse are

$$
 P_{ij}=2\mathbf S_i\cdot\mathbf S_j+\tfrac12 I,\qquad
 U_{ij}(\theta)=\cos\theta\, I-i\sin\theta\,P_{ij}.
$$

Here $P_{ij}^2=I$. The dimensionless angle is an integrated coupling. Every pulse conserves all three components of total spin. A reader can distinguish the singlet $S$ (spin zero) from the triplet $T$ (spin one) of a pair using the projectors $(I-P_{ij})/2$ and $(I+P_{ij})/2$. No common axis is needed.

Let $\mathbf J_D=\sum_{i\in D}\mathbf S_i$. Give every allowed quantum state the same statistical weight within the global spin-zero subspace. In symbols,

$$
 \omega=\Pi_0/d_N,\qquad
 d_N=\frac{1}{N/2+1}\binom{N}{N/2},\qquad
 m_l(j)=\binom l{l/2-j}-\binom l{l/2-j-1}.
 \tag{1}
$$

Here $\Pi_0$ projects onto total spin zero, $m_l(j)$ counts copies of spin $j$ for $l$ spins, and out-of-range binomial coefficients are zero. Each multiplet contributes once at every allowed magnetic weight between $-j$ and $j$. Subtract the counts at $j+1$ from those at $j$ to obtain (1). In particular $d_N=m_N(0)$. See [Livine and Terno](https://arxiv.org/abs/quant-ph/0502043) (U362) for the spin and permutation decompositions.

This state maximizes entropy within a chosen sector. The restriction costs $N-\log_2 d_N=\tfrac32\log_2 N+O(1)$ bits relative to the fully mixed state. No first instant is selected. Every sequence of the pulses leaves $\omega$ unchanged. The full state is stationary even if an individual conditional history is eventful.

**Give a theorist only the set of all pair exchanges as operators on the singlet space.** For $N\ge6$ one can recover their incidence up to relabeling.

1. Disjoint exchanges commute. Exchanges sharing one site fail to commute already on four spins, as the two-dimensional matrices in section 4 show. Tensor with spectator singlets for larger $N$.
2. For $N\ge6$ disjoint exchanges are distinct. A third exchange can touch one and avoid the other by using a fifth site. For four spins the two complementary exchanges act identically on the singlet space.
3. In a collection of mutually noncommuting exchanges every pair of edges intersects. Two edges meeting at a site allow a third edge missing that site only if it closes a triangle. No fourth distinct edge intersects all three sides of the triangle. Thus the maximal collections of size greater than three are exactly the stars at the original sites. Each exchange belongs to two such stars.

This recovers constituents from a specified set of allowed changes. With all pairs available the reconstructed graph is complete. No three-dimensional metric, speed limit or unique choice of primitive operators follows. The four-spin exception will be precisely what permits perfect agreement.

## 3. A limit on common records in small regions · E2

Fix disjoint regions $A,B$ of sizes $a,b>0$, with $a+b\le N$. Each side makes any local quantum measurement on its share of $\omega$ and assigns a real score to the result. Local instruments and private randomness are allowed. There is no shared external random seed, communication, joint selection of successful cases or extra correlated memory. A choice of subsystem made **inside** a region can be part of its measurement. If a prior search through the universe chose the two regions, its effects must be included.

Without an external frame, require every effect in each measurement to be invariant under arbitrary common rotations of that region's spins. This permits using internal relations as directions. We also compare arbitrary local measurements with a shared axis.

**The sharp maximum absolute Pearson correlation** of the scores is

$$
 \begin{aligned}
 r_{\rm axis}&=r_1,\qquad r_{\rm invariant}=r_2,\\
 r_j&=\sqrt{\frac{\binom a j\binom b j}
 {\binom{N-a}j\binom{N-b}j}}\qquad (1\le j\le\min(a,b)).
 \end{aligned}
 \tag{2}
$$

Set $r_2=0$ if a region has only one spin. A rotationally invariant measurement there contains no local spin information. This is an operational question related to [Beigi's maximal correlation](https://arxiv.org/abs/1210.1689) (U363). We derive the two optima for this ensemble and these measurements directly.

### Why arbitrary local measurements obey the limit

Center a score with effects $E_i$ and values $x_i$. Its first moment $X=\sum_i x_i E_i$ has zero expectation and $\operatorname{tr}(\omega X^2)\le\sum_i x_i^2\operatorname{tr}(\omega E_i)$. For a proof compress the diagonal score operator using the isometry with components $\sqrt{E_i}$. Squaring after compression inserts a projection bounded by the identity. The covariance with the other score is exactly $\operatorname{tr}(\omega XY)$ because the regions are disjoint. Bounded scores suffice by truncation in mean square.

Average each first moment over permutations within its own region. This preserves the covariance by invariance of $\omega$ and can only decrease the two norms. Now transport the symmetrized operators to every subset of the corresponding size. Define vectors with Hilbert–Schmidt inner product by

$$
 f(A)=X_A\sqrt{\omega},\qquad g(B)=Y_B\sqrt{\omega}.
$$

The covariance is the average inner product over uniformly sampled disjoint subsets. The norms of $f,g$ in their respective uniform subset measures are at most the original standard deviations.

Both vector averages vanish. Indeed the permutation average of $X_A$ commutes with all permutations. In the spin decomposition, by Schur–Weyl duality the singlet carries a single copy of the permutation irrep with diagram $(N/2,N/2)$. No other spin space carries that irrep. The averaged operator therefore acts as a scalar there and centering makes the scalar zero.

For invariant measurements even the average over sets containing any one fixed site vanishes on the singlet. This average preserves total spin and commutes with permutations of the other $N-1$ spins. Those spins must couple to spin $1/2$ to make a singlet with the fixed spin. Their multiplicity space is again one irreducible permutation representation, so the restriction is scalar. Its trace in $\omega$ vanishes. Thus $f,g$ are orthogonal to every function linear in site membership as well as to constants.

### The cost of keeping the regions disjoint

Let $K_{ab}$ average a function of a $b$-set over all such sets disjoint from a given $a$-set. In uniform inner products its adjoint is $K_{ba}$. Write $I_T(A)=1_{T\subseteq A}$, and let $V_j$ be the span of these functions up to degree $j=|T|$, separately on each subset size. For $j\le\min(a,b)$, counting and inclusion–exclusion give

$$
 K_{ab}I_T=\frac{\binom b j}{\binom{N-a}j}
 \sum_{S\subseteq T}(-1)^{|S|}I_S.
$$

Both operators preserve the filtration and therefore map the orthogonal increments $V_j\ominus V_{j-1}$ to the corresponding increments. On such an increment $K_{ba}K_{ab}$ acts by $r_j^2$. Multiply the two leading coefficients above. The remaining lower-degree terms vanish by orthogonality. Higher increments on the larger side are killed because the smaller side is already spanned. This argument also applies to each component of a vector. See [Filmus](https://arxiv.org/abs/1406.0142) (U364) for the surrounding theory of functions on a slice.

The successive squared ratios are $(a-j)(b-j)/[(N-a-j)(N-b-j)]\le1$ wherever the next level exists. Cauchy–Schwarz applied to $\langle f,K_{ab}g\rangle$ now gives (2). With a common axis the first surviving degree is one. With separate rotational invariance it is two.

**Attainment.** For the linear case measure $J_A^z$ and $-J_B^z$. For the quadratic case measure $\mathbf J_A^2$ and $\mathbf J_B^2$. After centering they have only the indicated degree on the singlet. In the linear case the average on the complement uses $\mathbf J_{A^c}\Pi_0=-\mathbf J_A\Pi_0$. In the quadratic case expand the square into a constant and pair terms. Each pair in the complement appears with probability $\binom b2/\binom{N-a}2$ and $\mathbf J_{A^c}^2\Pi_0=\mathbf J_A^2\Pi_0$. Consequently the conditional subset average of each centered vector is proportional to its partner, giving equality. The linear variance is nonzero for any proper nonempty region. In the quadratic case both the region and its complement must have at least two spins. They then admit at least two common total spins of the required parity by (1).

### From correlation to a record of the same event

A merely constant answer can agree perfectly. Require the readers to cover all $M\ge2$ possible labels of a fact $W$. Allow abstention, count it as a missed opportunity and let $u$ be the mean of the two report probabilities. For any **jointly defined** test of genuine origin and readings, put

$$
 \Gamma=M\min_j\Pr(W=j,\ \hat W_A=\hat W_B=j,\ \text{genuine}).
$$

For uniform $W$ this is the worst conditional probability that both genuinely succeed. There is no assumption of joint values for incompatible measurements. The unconditional reader statistics must still come from the local protocol on $\omega$. A physical check that changes those statistics needs a new analysis.

For some label the two marginal probabilities $p_j,q_j$ of reporting it have mean $t\le u/M$. Apply (2) to the indicators. The probability of two reports of that label is at most $p_jq_j+r\sqrt{p_j(1-p_j)q_j(1-q_j)}\le t^2+rt(1-t)$ by the arithmetic–geometric mean inequality. This gives the necessary condition

$$
 \boxed{\Gamma\le u\,[u/M+r(1-u/M)].}
 \tag{3}
$$

Equation (2) is sharp. Equation (3) need not be. With $N=100$ and $a=b=2$, the two correlations are $1/49$ and $1/4753$. Even allowing reports on every trial, the invariant bound is **50.0106%** for a fair bit and **25.0158%** for a fair two-bit word, rounded up. For a state within trace distance $\epsilon$ of $\omega$, the $u=1$ bound increases by at most $M\epsilon$ for fixed local measurements. Apply the bound to the least frequent matched report guaranteed by the argument on $\omega$ and transfer that event.

For $m\ge3$ disjoint readers, take the two smallest. Their sizes sum to at most $2N/m$. At fixed sum the ratio $ab/[(N-a)(N-b)]$ is largest for equal sizes. Hence $r_1\le1/(m-1)$ and $r_2\le r_1^2\le1/(m-1)^2$. **Even three regions covering the entire system have at most 62.5% worst-case joint success on a fair bit** without a shared axis. This applies to arbitrary unequal sizes, including any storage already inside those regions.

A closed evolution conserving total spin leaves the unconditioned ensemble unchanged. It cannot evade (3) simply by waiting or scrambling. This rules out the strong claim that the one global constraint by itself produces reliable, widely replicated, locally readable facts at ordinary times in this ensemble.

## 4. How one contact really can give two readings · E2 and E3

Consider four spins with pairs $A=12$, $B=34$. Let $h$ denote their combined spin. For $h=0$ a basis consists of two singlets $SS$ and two triplets coupled to spin zero, denoted $TT_0$. The first state is a **product across the two pairs**. The pairs share no correlations there. Each is internally entangled. This is a statement about a state, with no guarantee that the pairs have formed independently or can sustain themselves.

In that basis,

$$
 P_{12}=P_{34}=\begin{pmatrix}-1&0\\0&1\end{pmatrix},
 \qquad P_{23}=\begin{pmatrix}1/2&\sqrt3/2\\\sqrt3/2&-1/2\end{pmatrix}.
 \tag{4}
$$

In $SS$ the middle spins are individually mixed and independent, so the expectation of their swap is $1/2$. The rest follows from $P_{23}^2=I$ with a choice of phase for $TT_0$. This is the familiar singlet encoding used in work on [exchange control](https://arxiv.org/abs/1702.01650) (U365). Four-particle singlet encodings have also been studied in [photon experiments](https://arxiv.org/abs/quant-ph/0309041) (U366). Those experiments do not test the cosmological hypothesis.

From $SS$, apply $U_{23}(\theta)$ once. Write $x=\sin^2\theta$. The probability that both readers now obtain $T$ is $3x/4$. Both obtain $S$ otherwise. No external event bit enters. At $x=2/3$ their common label is fair. Repeat a pulse and a projective reading after each step. From either preceding label the next is fair. The successive common labels are independent **conditional on this measured protocol and sector**. This is a shared measurement outcome in ordinary quantum probability. We have assumed its statistics and derived no unique realized branch.

The two readout operations have disjoint physical supports but represent the **same logical observable** on this subspace. Counting them as independent witnesses would overstate the evidence. Two checks demonstrate both the role of the interaction and the limits of the claim.

- **Remove or reorder the contacts.** Start in $SS$. Write $S=0,T=1$ for the common reading after each pulse. With no interaction the word is always $00$. With a zero pulse followed by a full swap the word is $00$ with probability $1/4$ and $01$ with probability $3/4$. Reverse the order and the words are $00$ and $11$ with the same weights. The final single readings agree in distribution, while the ordered laws have total variation distance $3/4$. The instrument must keep the first result to tell these cases apart.
- **Undo the interaction.** A tuned pulse followed coherently by its inverse returns $SS$ with certainty. An intervening unread projective check on either side lowers the return probability to $1/2$. More generally, let the two alternatives correlate with normalized memory states of overlap $z$, leaving the spin basis vectors intact. The inverse pulse gives return probability $(1+\operatorname{Re}z)/2$ by interference of the two equal amplitudes back to $SS$. Orthogonal memories suffice. Random phase noise can give the same loss of interference. This test probes coherence and gives no evidence for a conscious cause of collapse.

The conditional starting state matters. For four spins drawn from (1), how can one side know that a subsequent contact will have the shared reading property?

## 5. What one side can know, even with a long history · E2

Separate four specified spins from the rest during a run. They keep their $h$ under all the stipulated pulses and pair measurements. The statistical weights before reading are

$$
 w_h=\frac{m_4(h)m_{N-4}(h)}{d_N},\quad
 (m_4(0),m_4(1),m_4(2))=(2,3,1).
$$

Each matching pair of spin-$h$ multiplets gives exactly one global singlet. Within an $h$ block the four-spin marginal is completely mixed by rotational and permutation symmetry. Its three possible block dimensions are $2,9,5$. In particular

$$
 s=\Pr(SS)=\frac{d_{N-4}}{d_N}=\frac{w_0}{2},
 \qquad p=\Pr(A=S)=\frac{d_{N-2}}{d_N}.
 \tag{5}
$$

When both pairs are measured and give $SS$, the joint post-measurement state is a product of the two singlets. Its frequency is part of the calculation. The ensemble has a classical mixture over $h$, so testing the initial sector has an unambiguous meaning.

**If spin 4 is inert and the rest of the universe stays inaccessible, any nonzero report based on spins 1, 2 and 3 satisfies**

$$
 \Pr(h_{\rm initial}=0\mid\text{report})\le\frac{s}{p}
 =\frac{N}{4(N-3)}.
 \tag{6}
$$

Even arbitrary adaptive operations on all three spins, unlimited laboratory time and initially uncorrelated private aids obey this inequality. Every complete report is an effect on those three input spins. For arbitrary interventions (6) concerns the initial sector. Some such interventions would change it.

To prove (6), condition first on $h=0$. The first three spins must have spin $1/2$ and are uniform in that subspace by permutation and rotation symmetry. Call this reduced state $\tau$. Without conditioning, the same subspace still has the uniform state, with weight $2p$. Indeed one of the two equal spin-$1/2$ copies has pair 12 in a singlet, which accounts for all of $p$. The full input on three spins is therefore $2p\tau$ plus a positive operator. For any effect the conditional likelihood times the prior $w_0$ divided by the total likelihood is at most $w_0/(2p)$. A report on $A=S$ attains equality.

At $N=100$ the ceiling is $25/97$, about **25.77%**. The two spin-$1/2$ contributions that look identical on three spins can have different couplings to spin 4. A longer sequence of observations confined to the same three inputs cannot separate them.

## 6. A repair that changes the physical experiment · E2 and E4

Allow both pairs to measure their own spin after every contact. Each uses the projective update that preserves coherence inside a measured subspace. They keep separate logs. They exchange no reports, but **they continue to interact** through spins 2 and 3. The fourth spin is now physically involved.

Given $h$, each compatible pair of local labels identifies exactly one spin multiplet. The exchange acts on the copies of a multiplet and identically on their magnetic states. Thus even conditioning on all previous labels, the next joint label follows a Markov chain. The probability matrix is $(1-x)I+x|P_{23}|^2$ where the square of the modulus is taken entry by entry in the copy basis. For the diagonal terms the two amplitudes have a relative factor of $i$ and the swap has real diagonal entries.

For $h=1$ work at magnetic weight one. In the basis indexed by the position of the single down spin, vectors for $ST,TS,TT$ can be chosen as

$$
 (1,-1,0,0)/\sqrt2,\quad (0,0,1,-1)/\sqrt2,\quad (1,1,-1,-1)/2 .
$$

Swap entries 2 and 3, take overlaps and square. At $x=2/3$ one obtains, in orders $(SS,TT)$, $(ST,TS,TT)$ and $(TT)$ respectively,

$$
 T_0=\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
 T_1=\tfrac16\begin{pmatrix}3&1&2\\1&3&2\\2&2&2\end{pmatrix},\qquad
 T_2=(1).
 \tag{7}
$$

The first label is uniform within each sector and remains so marginally. The local frequency of $S$ tends to $1/2$, $1/3$ or zero, respectively. A reader now has a way to recognize the sector by its own history.

### An explicit rule for local reports

Take $L$ preceding readings. Each side independently reports when it counted at least $k=\lceil5L/12\rceil$ singlets in those $L$ readings **and** the current reading is $S$. The threshold lies halfway between the two positive limiting frequencies. No optimality claim is required. For $L=0$ only the current reading matters.

If both report, $SS$ implies $h=0$. Their preceding local histories agree and they have prepared a product state for the next encounter. Two more measured pulses will give both of them the same two fair bits. The rule is decided before those bits occur. One side alone may still report in sector one.

Let $G_L$ be the probability of at least $k$ heads in $L$ fair coin tosses. For $h=1$ define $B_L$ to be the probability of at least $k$ occurrences of $ST$ in the preceding window **and** a current $ST$. With $\pi=(1,1,1)/3$, $D(z)=\operatorname{diag}(z,1,1)$ and $e_1=(1,0,0)^\top$,

$$
 B_L=\sum_{r=k}^{L}[z^r]\ \pi(D(z)T_1)^L e_1 .
$$

Every step marks the label it leaves. The final vector selects the current label. The entire experiment reduces to

$$
 \begin{aligned}
 \Pr(\text{both report}) &= sG_L,\\
 \Pr(\text{only A reports}) &= w_1 B_L,\\
 \Pr(\text{B reports}\mid\text{A reports}) &=\frac{sG_L}{sG_L+w_1 B_L}.
 \end{aligned}
 \tag{8}
$$

By the law of large numbers and ergodicity of the positive matrix $T_1$, $G_L\to1$ and $B_L\to0$. Conditional reliability tends to one while the fraction of all windows with both reports tends to $s$.

| Earlier readings | A reports | Both report | B also reports given A |
|---:|---:|---:|---:|
| 0 | 25.7576% | 6.6386% | 25.7732% |
| 48 | 10.2606% | 5.9966% | 58.4427% |
| 192 | 7.3645% | 6.5821% | 89.3758% |
| 384 | 6.7505% | 6.6356% | 98.2986% |
| 768 | 6.6417% | 6.6385% | 99.9521% |

These figures pool preparations at $N=100$. They are ratios of integer counts rounded for display. At 384 readings the threshold is 160. Most of the improvement comes from rejecting false opportunities. A **fixed** quartet keeps its sector. In sector zero the long-run fraction of windows with two reports tends to $G_L/2$ at fixed $L$. In either other sector it is zero forever. Overlapping windows are dependent. The table cannot be read as repeated independent chances for one quartet.

### Remove the global constraint

Start instead with all spins independent and completely mixed, $I/2^N$. There is no entropy deficit even relative to the full spin space. At any single unconditioned time the two disjoint regions have zero correlation. The quartet now has prior $(2,9,5)/16$ by the dimensions of its three sectors. The same argument gives $s=1/16$, a solo ceiling of $1/4$ and exactly (7). For $L=384$, (8) gives **98.2289%** conditional reliability and **6.2472%** joint opportunities. Even the small differences from the constrained case disappear as $N\to\infty$ for a fixed quartet, by (1).

This control removes the global state constraint while retaining the exchange symmetry, the isolated quartet and the measuring procedure. It defeats the explanation that an exceptional total spin of the universe accounts for the success. Local conservation during repeated encounters is enough given these extra resources. Neither example derives the occurrence of long isolation or the instruments themselves.

## 7. Remove the other recorder · E2 and E5

Let $Q_S,Q_T$ be B's projectors. Suppose B makes no use of its past readings that feeds back into the spin dynamics. For the joint state $\rho$, including A and any aids on A's side, the channel after ignoring B's reading is

$$
 Q_S\rho Q_S+Q_T\rho Q_T
 =\tfrac12(\rho+P_{34}\rho P_{34}).
 \tag{9}
$$

**Replace B's entire log and measuring device with a fair random choice between doing nothing and swapping spins 3 and 4.** No value of the pair spin need be computed or written. A mixed, independent control bit at each step suffices for a reversible controlled swap. The bit selects an operation and need carry no record of the pair label. This control still supplies a source of randomness if physically implemented. The current pair can retain its spin until the next contact.

Condition on any transcript on A's side. At the next step both models apply the same map (9) when the remote operations are inaccessible, followed by the same next contact and A's next instrument. Induction gives equal probabilities for **every** A transcript, including adaptive choices on A's side under this schedule. This equality persists when the interaction creates a real change in both pairs. There is no way to infer an actual second log from these data alone. In contrast, when B is completely inert and spin 4 is never used, (6) applies. The physical disturbance and the storage can be varied separately.

**A test that would separate these particular rivals.** Use a verified $SS$ start and two tuned contacts. A records after both. B either saves both readings without feedback or implements (9) by the fresh classical choices. After the second reading, disconnect the pairs. Ask B for the **first** bit, withholding A's log, and only later compare answers.

- With ideal storage B is correct with probability one.
- With the random swaps and no other storage, the best probability is $1/2$. Conditioning on A's first bit puts the quartet in $SS$ or $TT_0$. The random swap then changes at most a phase. By (7) A's second check prepares either of these same two states with equal probability independent of the first bit. The second swap again contributes at most a phase. Even B's current spins together with the classical swap choices contain no information about the first bit.

Reading the current bit would fail to distinguish the rivals. The delayed question requires access to a reply from the other side and a trustworthy way of excluding side channels. A hidden third archive could supply the reply. This is a proposed discrimination of two specified physical models, with no new experiment reported.

## 8. The price of a history and the direction of time · E2 and E7

**Where did the memory come from?** In the monitored example there are pulse times, two prescribed partitions, projective instruments, counters and the possibility of retaining results. The complete experiment includes systems outside (1). An implementation can couple to ready pointers unitarily. For example $Q_S\otimes I+Q_T\otimes X$ flips a binary pointer exactly on $T$. A maximally mixed uncorrelated pointer gives no readable outcome under this operation. Making the pointer usable is a separate physical requirement.

For a quantitative accounting, suppose two disjoint registers can each retrieve the same uniform $k$-bit word perfectly at a common time with fixed local decoders. Their quantum mutual information is at least $k$ bits by data processing. For a finite closed state $\rho$ of dimension $D=D_A D_B D_R$, subadditivity gives

$$
 \log_2 D-S(\rho)\ \ge\ \log_2(D_A D_B)-S(\rho_{AB})
 \ \ge\ I(A:B)\ \ge\ k .
 \tag{10}
$$

Entropies are in bits. This is a necessary bound for unconditioned reliable storage in that factorization. It is conserved on the left under unitary evolution. For $N=100$ in (1) the entire deficit is less than ten bits. The fully mixed control has none. Conditioning on a rare preparation, bringing in instruments or changing the factorization changes the accounting. A counter retaining only a frequency has a different requirement from a log retaining each event. Equation (3) is stronger for small regions even when (10) would permit a word. Neither estimate is a universal thermodynamic cost of every measurement.

**Does ordering the readings orient time?** All three matrices in (7) are symmetric and their initial laws are uniform within sector. The probability of a label path is its sector weight times the initial uniform factor times the product of its transition probabilities. Reversing the path leaves that product unchanged. Mixing sectors preserves the equality, as does projecting to local labels. A test using the next $L$ readings to explain a present $S$ succeeds just as often as the test using the previous $L$. Reversing a physical pulse uses its inverse, which leaves (7) unchanged.

The records distinguish two orders when we supply a recording history, as in section 4. The stationary spin trajectories alone select neither temporal orientation. A ready register that fills in only one direction supplies an asymmetry outside this proof. This leaves open spontaneous ordering in other ensembles, as well as [a common orientation with no transmission of event content](40-oriented-memory.md). It also leaves open why a particular history is experienced.

## 9. What survives across the eight directions

| Direction | What the comparison changes | What is still needed |
|---|---|---|
| 1. Underlying structure and higher dimensions | Overlap of possible exchanges can reconstruct sites. In the four-spin sector distinct physical pairs can encode the same observable. | Select the elementary changes and derive stable bodies, distances, dimensionality and propagation. Spin space supplies no physical extra dimension. |
| 2. Time | Ordered reports distinguish two sequences. The stationary law also supports their reflection. | Derive internal clocks and a common orientation including the material state of the registers. |
| 3. Measurement and definite reality | A local collision starting from a product of two singlets allows two certain readings of a common random label. Coherent reversal tests an intervening disturbance. | Derive the measurement rule, outcome weights and definiteness. Noise can imitate an unread check. |
| 4. Conscious experience | Replacing a whole recorder by random operations preserves the other side's evidence. | Specify an experiential prediction that would discriminate physical accounts with identical reports. |
| 5. Self and memory | A delayed question distinguishes retention from a present correlation after the first bit has been overwritten. | Show how an organized material system preserves personal continuity through turnover and loss. |
| 6. Local access and higher-dimensional consciousness | Equations (2) and (6) limit what a region can infer even with flexible local processing. Further contact can change the limit. | Account for the selection of regions and what a physically realized observer can access. No inference of higher-dimensional awareness follows. |
| 7. Causation, free will and the future | Removing the pulse, removing the remote action and removing storage have different consequences. | Derive internal choice and feedback. The investigator supplies the interventions here. |
| 8. Ontology | A globally constrained universe and a product ensemble permit nearly identical recognition. Remote storage and random swaps give exactly identical local transcripts. | Find a distinguishing consequence for a theory of the whole universe, including why this history is realized. |

**Verdict.** One global conservation condition fails as a sufficient explanation of redundant history in this stationary universe. A smaller idea survives. A symmetry can make complementary parts agree on the outcome of a new encounter even from a product preparation. Changing what each part does between contacts can make that regime locally recognizable. The calculations do not connect these two effects to the spontaneous formation of independent, persistent recorders or to a shared arrow of time. A common mathematical description has survived a test that the stronger physical and ontological claims have yet to pass.

**Next decisive test.** Include the clocks, memory and the rules that identify bodies in the closed reversible dynamics. Sample ordinary histories, allowing separately assembled structures to interact and separate. Require at least three disjoint structures to answer a delayed question about the same earlier event after later events have overwritten the current signal. Count all opportunities, including failed assembly. Remove durable storage while preserving instantaneous statistics, reverse the histories and charge any preparation or selection. If a proposed law succeeds only with externally ready registers or chosen time boundaries, it fails the strong proposal. A law exceeding (3) must identify exactly which ensemble, access or subsystem premise it changes.

## 10. Evidence, checks and limits

Equations (1)–(10) are conditional mathematics and applications of quantum theory. The recognition percentages are finite calculations. The delayed test is a prediction for ideal instruments. The proposed universal law and the interpretation of experience remain conjectural. No new astronomical, laboratory or human evidence enters this note.

- [The calculation](../experiments/shared_spin.py) tests subset averaging on explicit pairs of disjoint sets and evaluates both attainable correlations from spin addition for eleven partitions. It constructs the 16-dimensional swap and total-spin projectors directly, uses their traces to recover (7) and counts label histories forward with integers. The two priors use the same transitions. [Saved results](../experiments/shared_spin.json) give rational squared correlations and transition probabilities, and window probabilities to twelve decimal places.
- [The separate checks](../tools/verify.py) count multiplicities by adding one spin at a time, recompute spin-one amplitudes from magnetic vectors and condition on the last $ST$ to count earlier arrivals in reverse. They compare each saved window probability to within half a unit in the last place. A separate propagation of complex amplitudes from the two singlets checks the coherent echo, the loss after a measurement and the independence of the final ray from the first result under either swap choice, to absolute tolerance $10^{-13}$. These are internal checks. They do not replace independent scrutiny of the proof or physical replication.
- The [source register](../evidence/sources/U.md) lists U362–U367. In addition to the sources above, [Freedman, Hastings and Shokrian Zini](https://arxiv.org/abs/2105.04649) (U367) study computation with singlet and triplet tests. Such measurements, spin encoding, permutation harmonics and maximal correlation all have prior literature. The comparison here concerns the operational restrictions, record counts and deletion tests under the stated assumptions. No priority claim is made.

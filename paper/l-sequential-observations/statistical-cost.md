# Statistical cost and an apparatus counterexample

Appendix L4 continued · executable discriminable · E2, E4 · 23 December 2026

[Theorem L4.1](two-meters.md) converts the square error of a single operator over $2d$ targets into three quantities that can be measured by two binary instruments. The following experimental counts are given with upper and lower bounds, and the extent to which classical memory can be used is examined.

## One distinguishable rule that can be registered in advance.

**Test object.** The target is uniformly sampled. Only the d -dimensional system may be used at the input end, and it allows for pre-shared randomness, but it is independent of each new target per round. Two sensors are updated according to a fixed binary projection rule. The preparation of $2d$ -dimensional systems with zero loss is achieved in L4. At each reset, all records are saved by the experimental end.

After drawing $s\in\{-1+(j+1/2)/d\}$, the B and C single tests each occupy 0.4, and the order BC occupies 0.2. In the condition of **Ignore outcomes**, single measurements are incorporated into the scoring according to the probability $|s|$, and both measurements are fully included. All ungraded records are still delivered for inspection and review of selection and non-response. A successful trial is recorded as positive when the symbol is of the same sign as s. A successful trial is recorded when the two symbols are different.

Uniform grid, $\mathbb E|s|=1/2$, therefore, on average, three out of five are scored. The success rate after scoring is P. Let $2P-1$ represent the average of positive and negative scores, obtained by three weighted arrangements.

$$
2P-1=\frac{0.4\,\mathbb E[s(\langle B\rangle+\langle C\rangle)]
             -0.2\,\mathbb E\langle T\rangle}{0.6}
       =\frac{\mathbb E[s^2+1/2]-W}{3/2}.
$$

Here's $T=(BC+CB)/2$. And...

$$
P_{\rm low}\le p_0=\frac79-\frac{1}{9d^2},\quad
 P_{\rm target}=p_1=\frac79-\frac{1}{36d^2},\quad
 p_1-p_0=\frac1{12d^2}.
$$

If all the trials are scored according to the independent and fair coin, the unscored trials prior to the initial scoring will be given points. Successful probability is $1/2+0.6(P-1/2)$. No event of detection may be arbitrarily deleted in this independent drawing.

Predefined scoring trials n. The decision rule based on the midpoint of two probabilities has an error probability of at most $\exp[-n/(288d^4)]$ for each type. The table below uses the binomial distribution end probabilities to select the full number of times that can be easily implemented, and the success rate is reached to the threshold before the low-dimensional hypothesis is rejected. False alarm rate at most 5%, and target detection rate at least 95%. The global minimum was not considered for all integer exponents.

|d is to be excluded.|Scored times|Success threshold|Worst false alarms|Ideal detection|
|---:|---:|---:|---:|---:|
| 2 | 5,000 | 3,801 | 0.04905 | 0.96400 |
| 3 | 22,900 | 17,635 | 0.04874 | 0.95283 |
| 4 | 71,800 | 55,532 | 0.04947 | 0.95391 |
| 6 | 352,700 | 273,643 | 0.04963 | 0.95033 |

The expected number of rounds actually started for scoring purposes is $5/3$. If drift exists, then as long as, given all previous records, each round still satisfies the low-dimensional upper bound for new target values, the upper tail of the binomial remains governed by the condition randomly. The detection rate also requires a round-by-round approach. The transition is not applicable when the condition is invalid. The table only provides design values and does not include running hardware. If the systematic uncertainty allows the success probability on each side to change by $\epsilon$, then $2\epsilon<1/(12d^2)$ is required to maintain this dual interval. For d=4, this requires that each side be less than approximately 0.2604 percent.

## Two, even after reading each one, four scales are required.

**Theorem L4.3** fixes the control completely to the zero-loss target of L4. Only individual queries for single B, single C, and ordered BC are permitted. Each round can adaptively select and schedule targets based on all existing records, and save the complete results of both measurements. The total number of trials should be of the order of $\Theta(d^4)$, such that the number of errors of at most d dimensions and two types of errors does not exceed a fixed $\alpha\in(0,1/2)$. If $\alpha$ also tends to zero, and the upper and lower bounds both include $\log(1/\alpha)$. The evaluation of all rounds from the previous section shall be used as the upper bound.

**Constructing an indistinguishable low-dimensional model.** sets $m=\lfloor(d-2)/2\rfloor$, $d\ge4$, $\delta=\pi/(2m)$. S: spectrum point

$$
\pm\sin^2(k\delta),\quad k=0,\ldots,m.
$$

Two copies are kept at the zero point, with total dimension $2m+2\le d$. Construct B, C using the reverse order of L4, and when the diagonal ground state is taken, the eigenvalue of S is t. The mean of each instrument is t. On this block, $\{B,C\}/2=(2t^2-1)I$, therefore

$$
P_t(b,\text{same sign})=(1+bt)t^2/2,\qquad
 P_t(b,\text{opposite signs})=(1+bt)(1-t^2)/2,\quad b\in\{-1,1\}.
$$

This form also applies to high-dimensional targets, taking $t=s$.

For any s, find adjacent spectral points $a\le s\le b'$ on both sides, and mix them in a low-dimensional space to achieve an average of s. The distribution is exactly coincident. Let $V=(s-a)(b'-s)$ be the mixed variance. It can be proven on the non-negative half-axis by symmetry.

$$
V/s=a+b'-s-ab'/s\le(\sqrt{b'}-\sqrt a)^2\le\delta^2 .
$$

Likewise, $V/(1-s)\le\delta^2$, since the square root of the complement is the cosine. $V\le2\delta^2 |s|(1-|s|)$ therefore. The non-uniform spectrum avoids large relative errors in small probability events.

Let Q be the mixed four-cell table of BC, and P be the high-dimensional table. The second-order mixed moment is greater by $s^2$ than V, and the third-order moment is greater by $s^3$ than $V(s+a+b')$. Substituting in each cell,

$$
D_{\rm KL}(Q\|P)\le\chi^2(Q\|P)
 =\frac{V^2[1-s^2+(a+b')^2]}{s^2(1-s^2)^2}\le20\delta^4 .
$$

The target grid does not have zero-sum endpoints. By the chain rule of relative entropy, the relative entropy of the data from the N round is at most $20N\delta^4$, even if the next round is temporarily selected based on past results. All data is compressed into a binary conclusion using data processing inequalities. If the errors of both types do not exceed $\alpha$, then...

$$
N\ge\frac{(1-2\alpha)\ln[(1-\alpha)/\alpha]}{20\delta^4}.
$$

This is a size-level proof, with a very wide constant. The table also lists the maximum single-wheel relative entropy for each specific tag. It does not guarantee that it is the hardest of all low-dimensional alternatives. It cannot be extrapolated beyond this lower bound when S is read, internal control is contacted, or cross-wheel coherence is measured in conjunction, or after another set of interventions.

## Four classical memories are sufficient to conceal.

Treat the target table $P_s$ as a combined sampling rule for two symbols. Prepare a pair of $(r,t)$ bits and transmit only these two bits. B and C will use the first bit as the answer and rewrite the state to $(t,t)$. If read only once, the mean of B or C is s. If B is read before C, the order yields $r,t$, and the joint probability is equal to $P_s$. Two instruments do not need to know in advance the target, and the rule of transformation is fixed.

In the fixed classical model of **No shared randomness**, the four states are also the minimum number required for these complete tables. $2d$ rows and four BC columns. The columns of the matrix are linear combinations of $1,s,s^2,s^3$. At least four different s when the rank is four. Only for the classical states arriving, the fixed readout has a rank not exceeding the number of states. The shared randomness can alter this decomposition, and thus, it is not claimed in the classical lower bound under the assumption of shared switches.

This counterexample does not satisfy the non-selective Lüders update of L4. In general, even the four-state device cannot guarantee the preservation of the first result during repeated measurements. Re-examination should randomly include BB, CC, and verify coherence within the degenerate subspace. Repeatability itself is insufficient to guarantee that there are no additional rotations or resolution within the degenerate space. Without independent calibration, the readings support only a certain data table, and no higher-dimensional source can be inferred.

**attribute.**: The mechanism here is different from that in the previous [The last lamp study](../../history/README.md). Early application of a weak probe on a specified pattern, followed by verification based on odd-even and end markers. This depends on many controlled samples and two strong projections. Both must be prevented from considering the results of the instrument's own actions as external dimensions. Simulated entrance and number table are [Re-calculation and review](replication.md).

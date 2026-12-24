# P2 · Observers with biased responses

**An example that can be accounted for.** Two observers can average 75.4% under equal forward playback and reverse playback. First, in both directions, it is approximately correct for three out of four. The second one particularly favors the "positive rotation," with the correct identification marked as 90.6% and the incorrect one as 60.2%. If a set of hidden records is strictly reversible under two conditions and the rule for reading the records is the same, then the occurrence of the first type of answer statistics requires at least approximately **0.195 bit** direction information. The latter one at least requires **0.299 bit**. Two numbers can be precisely attained. The second example uses [Public diagram frequency](shared-videos.md), and the first one is a simulation control with a constant average accuracy rate.

These numbers are the lower bounds for a class of statistical experiments. No cerebral experience is assigned a bit count. Even if the exam score is high, the clues recorded may still be entirely from the first frame, differing only from the first frame in the reverse phase.

## 1 assumed what?

Hidden state $x$ follows $P$ or $Q$, with each label prior distributed equally, and there exists a transformation $R$ that swaps the two conditions, leading to $R^2=1,Q=R_*P$. It may be a single batch of films and their reverse versions, or any physical records that meet this condition. The same state is subjected to the same random readout $K$, and the readout rule does not receive the true label. No need to read the inherent left-right symmetry. Remember

$$
p=\Pr(\mathrm{positive report}|P),\quad q=\Pr(\mathrm{positive report}|Q),\quad
 d=|p-q|,\quad a=1-|p+q-1|.
$$

Accuracy is $(1+d)/2$ at $p\ge q$. Answers may be exchanged. $d\le a\le1$. $a$ represents the maximum proportion of responses that can be placed in one of two opposing answers after balancing the responses.

**Theorem.** is simultaneously minimized in all models that possess the aforementioned reversed structure and produce this report table.

$$
\mathrm{TV}_{\min}=d,\qquad
  I_{\min}=a\left[1-H_2\!\left(\frac{1+d/a}{2}\right)\right],\qquad
  D_{\min}=2d\,\operatorname{artanh}(d/a).
$$

$I$ is the label mutual information obtainable by observing hidden records, equal to the Jensen–Shannon dispersion with respect to 2 and the binary entropy $H_2$. $D$ is the two distribution relative entropy, using natural logarithm. $d=0$ is zero for all three. $a=d>0$ $D_{\min}=\infty$. Only the accuracy of $a=1$ is the most efficient direction for information recovery, [The sharp boundary of the total differential inverse](https://arxiv.org/pdf/2204.00875). The background for the emergence of entropy is discussed by direction judgment at [Feng and Crooks](https://doi.org/10.1103/PhysRevLett.101.090602) and [The method of involutionary symmetry.](https://arxiv.org/abs/2211.05878).

**Short proof.** adds a uniform random seed to the output to convert the random output into a deterministic one, and fixes the seed during reversal. Seeds and labels are independent, and the three information quantities remain unchanged. The positive state is grouped into $A$. At $P$, record both $\mathbf1_A(x)$ and $\mathbf1_A(Rx)$ as possible responses. The intersection mass is denoted by $u$. Two different pair masses are $p-u,q-u$. In $Q$, the values are interchanged, and the rest remains unchanged. paired The total inconsistent mass $b=p+q-2u$ is at most $a$, because $u\ge\max(0,p+q-1)$. Pairing is a function that does not increase the amount of information. Directly calculate the four expressions given above, temporarily replacing $a$ with $b$. At constant $d$, the difference $d$ can be distributed over a larger mass to reduce the cost. This can be derived from the convexity of $\phi(0)=0$, where $b\phi(d/b)$ is non-increasing with $b$. Find the minimum value of the intersection, with these cells as the hidden state, and invert the order of the two opposing answers, reading the first one, i.e., simultaneously achieving all lower bounds. At most three non-zero values are required. This construction represents a possible combined readout, and does not claim that the experiment observed the same random seed twice.

### Which premise cannot be omitted?

Remove the reversal structure of the two conditions and use the two reports as the hidden states. Min. mutual information at this time to

$$
H_2((p+q)/2)-\tfrac12[H_2(p)+H_2(q)].
$$

It is 0.223 bits in the public graph summary table. Only after reversing symmetry can the system be raised to 0.299 bits. If the rule can directly receive direction tags and use completely identical hidden records, and set the reporting probability according to the tags, the lower bound will descend to zero. Therefore, the use of programs that are pre-known to produce the answer, two different operational procedures, or label leaks to verify this theorem is meaningless.

## 2 allows a portion of the answers to bypass this mechanism.

Allowing for arbitrary responses from both the positive and negative groups with proportion $\eta$, the responses can be derived from other sources. Remaining $1-\eta$ follows the common read-out model described above. This work does not assume knowledge of which trials are exceptions. If $\eta<d$, substitute the above equation.

$$
d'=(d-\eta)/(1-\eta),\qquad a'=(a-\eta)/(1-\eta)
$$

The minimum information required for each normal trial. If $\eta\ge d$ is zero. Take $p\ge q$, for example, remove the positive quality of $\eta$ from $P$ and remove the negative quality of $\eta$ from $Q$. Optimality is given by [Various readout and multiple allocation theorems](multiple-readouts.md). No more than the same proportion may be adopted." The "exception" merely indicates that the judgment is not constrained by the same pathway. If all answers can be expressed using the initial frame, and cannot be assigned a proportion of 10%.

## 3: Actual chart, idealized reconstruction, and numerical sensitivity.

Take $p=3263/3600,q=1433/3600$, retain the schematic frequency, and complete it by binary classification. At this time $d=61/120,a=313/450$, the total inverted mass of the least-consumption information is $313/450$ and the common quality of $137/450$. These scores should not be used to refer to actual numbers. The third column is in bits, and the fourth column is in natural information units, as per standard trial units.

|Enter|Any exception proportion|Minimum directional mutual information|Minimum relative entropy|
|---|---:|---:|---:|
|Balanced response, average correctness is the same.| 0 | .19539 | .56982 |
|Figure frequency| 0 | .29917 | .94602 |
|Figure frequency| 10% | .24648 | .76192 |
|Allow 90 to be an unknown variable.| 0 | .25563 | .78509 |
|Allow 90 to be an unknown variable.| 10% | .20420 | .61446 |

The error set within $|\Delta p|+|\Delta q|\le90/3600$ is calculated in the final two lines. If the fragment is excluded from a maximum of $u$ responses and categorized by the nearest tenth, the integer hit count $k$ satisfies $f-u\le k\le f$. After completion, the distance to $f$ is at most $u$. The total of two directions is at most 90 times, thereby covering the corresponding denominator ambiguity. When this information is available, all of it is used to lower $p$ to minimize $d$ and to maximize $a$ to give the worst in the above table. This set has not used each additional constraint from the paper. **All of these are described values obtained from the schematic table, not confidence limits for the crowd.**

[Table recalculations](video.py) · [More exceptions are included.](results/bias.csv) · [The minimal experimental state mass](results/minimal.csv).
## 4 Will it be better to keep different segments?

If the identity is known in advance, and the same two directions are compared, the identity itself and the random direction are independent, and the information lower bound can be calculated by averaging over the fragments. Use the original figure 360 's 58 grid values, weighted by the number of cells they contain. Even without assuming that different fragments share a reader, the minimum directional mutual information reaches .47958 bits. **Here is the severe zero-counting problem concealed.** Only 10 nominal answers per segment. Treating frequency as an exact probability will result in a mixed mass of approximately .42333 occurring in only one direction, with the minimum relative entropy divergence. This infinite quantity does not indicate the existence of infinite physical dissipation.

Add half of a fictitious count for each segment and each direction as a pressure test, and modify the mutual information to .34082, which is approximately three-quarters lower than the original table, and the relative entropy becomes 1.224. Each answer is assigned a fictitious count, and the two counts are reduced to .26832 and .8822. Imaginary counting only displays sensitivity, without any new observations. Segment grouping is a retrospective fitting of the same data and cannot be used to assert that knowing the segment type will necessarily improve the judgment ability of the new subjects.

If an exception is allowed in all trials with 45%, and the allocation is optimally distributed across the fragments according to the total budget, the relative entropy lower bound becomes a finite value. All plates must have the same 45% exception, yet there are still zero grids that result in infinity. Specifically, the minimum weights for all test times are mutual information to .03534 and .19315 bit. This comparison is deliberately chosen in the interval where a qualitative change occurs, merely as a mathematical example. No evidence of an anomaly in 45% trials in the study. [All group results](results/strata.csv) · [Each cell budget](results/allocation.csv) · [Minimum distribution](results/stratum_law.csv).

## 5: Does the model hold true without subjective experience?

It remains valid. The minimal model consists of a single pair of commuting states and a common state, and one definite rule is used to report among these two. Variables without subjective experience. It can even distinguish between "pre-event image" and "post-event image". The empirical nature of this evidence is a statistical constraint on visible directional information, and no necessary conditions for consciousness have yet been provided.

In nonequilibrium physics, the ability to interpret a certain path entropy as entropy production requires the separate specification of dynamics, initial ensemble, thermal reservoir, parity variables, and reverse driving protocol. If the positive experimental results and the independent inverse protocol are not necessarily connected by the same exchange transformation. Only use the symmetric lower bound after the condition is confirmed. The content of the video, the activity of the observer's brain, and the dissipation of the video playback device cannot be expressed by the same number.

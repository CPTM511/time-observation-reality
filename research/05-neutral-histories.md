# Can a time-neutral universe contain observers with a past?

**Research note 5 · 24 December 2026 · v0.2.0-alpha.5**

[Charter](../paper/charter-v1.md) · [Foundations challenge](https://github.com/CPTM511/time-observation-reality/issues/6) · [Calculation](../experiments/neutral_histories.py) · [Numbers](../experiments/neutral_histories.json) · [Assessment](../STATUS.md)

**Proposal.** Give a complete possible universe more weight when independently accessible records agree. Give every comparison the same strength. Supply no preferred initial end. Can this rule make a common direction of memory typical, determine which events can directly influence one another and explain why someone encounters one particular world?

**Verdict.** An internal arrow of *reliable recording* is possible, even in a history exactly equal to its reflection. Its prevalence depends sharply on the information available to adjacent records and on how histories are weighted. When the wiring of the memory slots is itself allowed to vary, the rule leaves its prior probabilities exactly unchanged. Applied without restrictions to possible links, it predicts a dense network. It also permits a rival that reproduces every observation at one position while severing the link to the remembered events. These failures rule out the strong proposal in this model.

![A 32-step direction becomes common with independent cues. Even within a stable run the probability of recalling the entire sequence falls much faster than recall of one event.](../figures/history-arrows.svg)

*Left, a uniformly sampled location in a history with exactly as many positive as negative orientations. Right, independent events given a coherent direction over the indicated depth. These are different conditional probabilities. All numbers in the figure are calculated.*

## 1. What would count as an explanation?

[Note 4](04-primitive-changes.md) found a class of response laws that identifies possible elementary changes yet cannot select a unique dynamics. Here we ask whether a single statistical rule on **complete histories** could supply what is missing. We make three demands.

1. **Typicality.** A uniformly sampled internal position should show a persistent direction that predicts events withheld from the assignment of direction. Showing one carefully chosen history would establish only possibility.
2. **Structure.** The same parameter should constrain which interactions are elementary. Allow the interaction graph to vary and see whether spatial locality survives.
3. **Reality.** Condition on everything available at one position. Try to recover the specific past and to exclude a rival with the very same data.

We distinguish four meanings of symmetry. A reversible equation can come with asymmetric boundary conditions. A symmetric probability law gives equal mass to a history and its reverse. A balanced history has an equal count of both orientations. A reflected history agrees with its reverse field by field. The latter two impose additional restrictions. We test all three statistical cases. The model already has adjacency and admits consistent comparison of its two ports around a loop. It does not derive temporal order from nothing or describe a spacetime with a topological obstruction to time orientation.

An observer here is a device with a present input and a finite array of readable memory slots. To give the device a past we require that a succession of slots preferentially predict **one side** of its surroundings. A preference in a label alone earns no credit. Whether the device experiences anything remains open.

## 2. One weight on all allowed histories

### The proposal and its assumptions · E5 as a model, E6 as cosmology

Take an even ring of $N=2m$ labelled positions, with two neighbours per position and no initial end. The integer $t$ is a position modulo $N$. A positive scan is a coordinate convention. All variables and couplings below are dimensionless. A history specifies all of the following.

- Each position has a selector $\sigma_t=\pm1$. It reads from the neighbour $t-\sigma_t$. Under reflection $t\mapsto -1-t$, the selector changes sign. The base measure makes the selectors independent and fair.
- Each link $e=(t,t+1)$ has two candidate strings $X_{e,+},X_{e,-}$ of $k$ binary cues, one for each port convention. Reflection interchanges the strings. In the base measure both are independent draws from the same distribution $p$ on sign strings. Different links are independent. Each endpoint holds its own record $M_{e,t}$ or $M_{e,t+1}$ of $k$ signs.
- A separate stream $Y_t$ of fair independent events is available to test the memories. Each position carries an array $B_{t,1},\ldots,B_{t,L}$, with $B_{t,0}=Y_t$. Take $N>2L$ so that the two remote anchors are distinct. All record and array entries start independent and fair in the **reference measure** $\nu$. This is a counting convention over whole assignments, with no blank state at a first instant.

Let $C(h)$ be the sum of products $ab$ over pairs of signs to be compared in a complete assignment $h$. For each link and each cue, include three comparisons. With $u,v$ the two endpoint records and $x_s$ the cue selected by sign $s$, their joint factor is

$$
(1+c\,u x_{\sigma_t})(1+c\,v x_{\sigma_{t+1}})(1+c\,uv).
$$

For every position and depth $\ell=1,\ldots,L$, include one more factor

$$
1+c\,B_{t,\ell}B_{t-\sigma_t,\ell-1}.
$$

Multiply *all* factors, multiply by $\nu(h)$ and normalize once. For this fixed set of comparisons the result is

$$
\mu(h)=\frac{\nu(h)\exp(\lambda C(h))}{Z}, \qquad c=\tanh\lambda,\qquad 0<c<1 .
$$

This follows from $\exp(\lambda ab)=\cosh(\lambda)(1+c\,ab)$. Reflection permutes all comparisons and preserves $\nu$. Thus $\mu(h)=\mu(Th)$ for the reflection $T$. There is no product $\sigma_t\sigma_{t+1}$ in the input weight. The shared convention for choosing a cue, the use of one selector across slots, a preference for agreement and the ordering by slot depth **are** physical assumptions. They supply an orientation-capable architecture. Summing the two choices at each position would hide the selectors without removing those assumptions.

**Why this distribution?** For a specified mean $C$ equal to its value under $\mu$, the measure minimizes relative entropy to $\nu$. For any competitor $q$ with that mean, expanding the logarithm gives

$$
D(q\Vert\nu)-D(\mu\Vert\nu)=D(q\Vert\mu)\geq0.
$$

Equality requires $q=\mu$ on this finite support. This is the [maximum entropy inference principle](https://doi.org/10.1103/PhysRev.106.620). Elevating this inference rule to a law of nature is an additional conjecture. Neither the reference measure nor the numerical mean follows from time neutrality.

### How the direction acquires persistence · E2

Sum the array entries beginning at depth $L$. Every last comparison averages to one under a fair child sign. Repeating this step removes all memory factors, leaving the $Y$ stream fair, independent of the selectors and cues. Thus these events cannot influence the direction assignment.

On a link, average the three cue factors over independent fair $u,v$. Only the constant and the term containing both signs twice survive. The result is $1+c^3 x_{\sigma_t}x_{\sigma_{t+1}}$. Multiply over coordinates and average over the two strings. Equal selectors use the same string. Unequal selectors may use strings differing in $d$ coordinates. Their weights are respectively

$$
A=(1+c^3)^k,\qquad
B=A\,\mathbb E_{X,X'\sim p}\!\left[z^{d(X,X')}\right],\qquad
z=\frac{1-c^3}{1+c^3}.
$$

The draws in this expectation are independent. The subscript on $B_{t,\ell}$ distinguishes the array from the scalar $B$. For $R=A/B$, keeping only collisions $X=X'$ in the denominator proves

$$
1\le R\le \frac{1}{\sum_x p(x)^2}.
$$

The upper bound becomes tight as $c$ approaches one. In particular,

| Cues in each string | Effective ratio $R$ |
|---|---|
| $k$ independent fair bits | $(1+c^3)^k$ |
| One fair bit repeated $k$ times | $2/(1+z^k)\le 2$ |
| A fixed string | $1$ |

For independent bits each coordinate agrees by chance with probability one half. For repeated bits all coordinates match or all differ. The comparison holds fixed the number of registers, the isolated comparison strength and the accuracy of an elementary memory transfer. Whole-history weighting can change the marginal distribution of the cue records. It would be incorrect to call the *measured* reliability of every cue identical across ensembles.

**Physical intuition.** Two neighbouring devices that choose opposite ports can still satisfy all their comparisons by accident. The chance that independent strings coincide sets a limit on that escape. A thousand copies of a single fair bit still leave a one-half chance. This is why the redundant writing cost in [note 4](04-primitive-changes.md) cannot by itself predict a long arrow.

After the sums, the probability of a sign configuration is proportional to $R^{n_=}$, where $n_=$ counts the equal neighbouring pairs. This is the ordinary zero-field Ising weight with dimensionless coupling $J=\log(R)/2$. Integrating out auxiliary variables is an established [decoration transformation](https://arxiv.org/abs/0908.2880). The comparison rule above supplies a particular coupling that can be tested separately.

## 3. Can an internal recorder make a successful prediction?

### A test that does not use the cues · E2

Conditional on the selectors, the memory law has the following equivalent sampling procedure. Assign independent noise signs with $\mathbb E[\xi_{t,\ell}]=c$ and set

$$
B_{t,\ell}=\xi_{t,\ell} B_{t-\sigma_t,\ell-1}.
$$

The product of the normalized conditional probabilities is precisely the array weight times the fair base probabilities. Slot depth strictly decreases when tracing a bit, even if its path revisits the same position. This order is part of the design. It does not establish a physical flow of time.

Start at a uniformly drawn $t$ after sampling a history. Write $s=\sigma_t$. The proposed oldest event is $Y_{t-sL}$. Reaching it in $L$ unit steps requires every selector on the walk to have the same sign. Any wrong step makes the endpoint unreachable within the remaining steps. Reaching $t+sL$ is also impossible because the first step goes the other way. The size restriction prevents wraparound. For a coherent path the product of $L$ independent noises has mean $c^L$. Otherwise the source is independent of the designated anchor. Thus, in the unrestricted and balanced ensembles,

$$
\begin{aligned}
P(B_{t,L}=Y_{t-sL})&=\tfrac12(1+c^L S_L),\\
P(B_{t,L}=Y_{t+sL})&=\tfrac12,\\
\mathbb E[B_{t,L}(Y_{t-L}+Y_{t+L})]&=c^L S_L ,
\end{aligned}
$$

where $S_L$ is the probability that a fixed block of $L$ selectors agrees. The equality of the fixed-block and directed-walk probabilities follows by adding the all-positive and all-negative cases and translating their blocks. The last statistic needs no direction labels. At $L=1$ it identifies $c$. Higher depths are predictions. The array and the independent anchors are needed to measure it.

### Count whole histories, including rare symmetric ones · E2

**Unrestricted ring.** After dropping common link factors, the transfer matrix has diagonal $R$ and off-diagonal 1. Its eigenvalues are $R+1$ and $R-1$. The partition sum is the trace of its $N$th power. A uniform block fixes $L-1$ internal transitions to the diagonal, leaving a return path through the rest. With $a=R/(R+1)$ and $\tau=(R-1)/(R+1)$,

$$
Z_{\rm ring}=(R+1)^N+(R-1)^N,\qquad
S_L=a^{L-1}\frac{1+\tau^{N-L+1}}{1+\tau^N}.
$$

This $Z_{\rm ring}$ omits the base sign probabilities and the link factor $B^N$. They cancel in all the sign probabilities. The result tends to $a^{L-1}$ in the infinite chain at fixed $L$. At finite $k$ it then vanishes as $L$ increases. With independent fair cues, keeping this run probability bounded away from zero as $L$ grows requires $R$ at least of order $L$, hence $k\geq(\log L-O(1))/\log(1+c^3)$. Independently, a nonvanishing oldest-bit advantage requires $1-c=O(1/L)$. A long run can carry useless memories.

**Exact balance.** Impose $\sum_t \sigma_t=0$ in every history. With $2r$ changes of sign there are $r$ positive and $r$ negative runs, each sign occupying $m$ positions. Mark a positive start, choose two compositions of $m$ into $r$ positive lengths, then divide by the $r$ equivalent marks. This gives

$$
C_r=\frac{N}{r}\binom{m-1}{r-1}^2,\qquad
w_r=C_r R^{N-2r},\qquad Z_{\rm bal}=\sum_{r=1}^m w_r .
$$

A run of length $j$ contains $\max(j-L+1,0)$ valid starts. In a uniform composition, the expected number in the first run is the sum over $i\ge L$ of the probability its length is at least $i$. Subtract $i-1$ places from that run. The tail sum is $\sum_{i=L}^m\binom{m-i}{r-1}/\binom{m-1}{r-1}=\binom{m-L+1}{r}/\binom{m-1}{r-1}$. Multiplying by $2r/N$ gives the desired fraction. Consequently

$$
P({\rm balance})=\frac{Z_{\rm bal}}{Z_{\rm ring}},\qquad
S_L^{\rm bal}=\frac{1}{Z_{\rm bal}}\sum_{r=1}^m w_r
\frac{\binom{m-L+1}{r}}{\binom{m}{r}} .
$$

Binomials outside their support are zero. At $R=1$, every balanced sign field is equally likely. At $R\to\infty$ just two runs dominate and $S_L^{\rm bal}\to 1-(L-1)/m$. Global balance always leaves interfaces. [Antal, Droz and Rácz](https://arxiv.org/abs/cond-mat/0308442) treat the related magnetization problem under different boundaries.

**Exact reflection of the entire microhistory.** Separately condition on $Th=h$, with the fixed reflection axis of Section 2 through two opposite links. This is stronger than balance. The two halves have opposite selectors, reflected records and equal paired input bits. On each fixed link the two tags coincide and the two endpoint records coincide, so its summed weight is independent of the sign at the end of the half. Every other comparison occurs twice. For $b=\pm1$,

$$
(1+cb)^2=(1+c^2)(1+c'b),\qquad c'=\frac{2c}{1+c^2}.
$$

A paired base string has distribution proportional to $p(x)^2$. This preserves both uniform examples in Section 2. The independent half is an open chain with coupling computed at $c'$ and with the same memory recursion at $c'$. At a seam the reflected neighbour can be identified with a boundary site at a smaller slot depth, so array normalization still holds. We restrict the prediction test to positions at least $L$ steps inside either half. This leaves both anchors and the whole path in that half, away from reflected duplicates. For $m>2L$ and a **uniform draw over the full ring**, the joint probability of being in this interior and having a coherent path is

$$
P({\rm interior\ and\ coherent}\mid Th=h)=
\frac{m-2L}{m}\left(\frac{R(c')}{1+R(c')}\right)^{L-1}.
$$

This counts a sufficient set of positions. It makes no assumption about the performance of the others. In the original unconditioned law, matching the $m$ pairs of $Y$ bits alone costs a factor $2^{-m}$. Therefore exact reflection about this axis has probability **at most** $2^{-m}$. The construction answers a compatibility question. It cannot explain why such a global constraint would hold.

## 4. Numerical consequences and attempts to break the mechanism

**E4, evaluation of finite sums.** Use $N=1024$, $k=12$, $L=32$ and $c=0.99$. These are illustrative values, with no fit to observations. The elementary array channel succeeds with probability 0.995. The last column averages over all positions under balance, including paths that reverse.

| Model | $R$ | $S_{32}$ unrestricted | Probability of balance | $S_{32}$ given balance | Oldest bit correct given balance |
|---|---:|---:|---:|---:|---:|
| Independent cues | 3422.83 | 0.997411 | 0.000042286 | 0.938821 | 0.840313 |
| One cue repeated | almost 2 | 0.000003477 | 0.017619 | 0.000002687 | 0.500000974 |
| Normalize comparisons locally | 1 | $4.657\times10^{-10}$ | 0.024928 | $2.825\times10^{-10}$ | 0.50000000010 |

In the first row, **98.89% of balanced histories** have exactly two changes of sign. High coverage comes from many typical histories within this conditional class. Balance itself occurs only about 42 times per million unrestricted draws. Under the separate exact-reflection condition the safe, coherent fraction is 0.868398. Its oldest-bit accuracy is 0.999193 because paired factors sharpen the effective channel. Comparing that accuracy directly to the first row would mix two different measures.

**Failure under noise.** Keep 12 independent cues and lower $c$ to 0.90. The balanced run probability is still 0.926027. Even on a coherent path the oldest-bit accuracy is just 0.517168. At $c=0.80$ those numbers become 0.788722 and 0.500396. Persistent alignment and usable information are separate demands.

**Removal controls.** Delete the comparison $1+cuv$ between the endpoint records. Averaging the remaining two factors over $u,v$ yields one for each selector pair. Alternatively retain every comparison but normalize the full law of the two records and strings on each link *at fixed selectors*. This divides each weight by $A$ or $B$. All conditional link data given the selectors are then unchanged, yet $R=1$. Thus agreement as an ordinary observation made after each routing choice is insufficient. The original proposal gains its explanatory force from letting the number and weight of compatible record assignments change the probabilities of the choices themselves.

**A rival with the same passive data.** On an open chain start a fair binary Markov process and stay with probability $a$. Each step gives the weights $R,1$ divided by $R+1$. On a ring take $N$ transitions and condition on return. Generate link data conditionally and then generate the arrays by depth. The joint law agrees exactly with the whole-history construction, also after equal conditioning on balance. A sampling algorithm with a chosen scan can reproduce every passive prediction. A global metaphysics cannot be inferred from this success.

## 5. Can the same rule select the interactions of a universe?

### Does the law favour the architecture of an observer? · E2

Return to the unrestricted ring or the law conditioned only on sign balance. Remove a hidden assumption from Section 2. Keep the cue selectors, but give every memory slot a separate routing choice $d_{t,\ell}\in\{-1,1\}$. Its parent is $B_{t-d_{t,\ell},\ell-1}$. Allow any prior distribution $\pi(d\mid\sigma)$ on these choices. All memory factors still use the same strength $c$.

**Proposition.** Suppose a finite directed acyclic memory network has fixed inputs, a fair base bit at every other node, exactly one parent per such node and a single comparison with that parent. Allow its wiring to vary, holding the rest of the comparisons fixed. Marginalizing all memory bits leaves the probability of each wiring unchanged conditional on the inputs and cue configuration.

**Proof.** A leaf with value $b$ and parent $a$ contributes $\sum_{b=\pm1}(1+cab)/2=1$ irrespective of $a$ and the identity of the parent. Remove it. A finite acyclic graph can be exhausted in this order, including graphs where several children share a parent. Every wiring contributes the same factor one. Hence, prior to conditioning on observed memory contents,

$$
\mu(d\mid \sigma,X,M,Y)=\pi(d\mid\sigma).
$$

At independent fair routing the chance that all $NL$ slots use the cue selector of their own site is exactly $2^{-NL}$, for every $c$. That is the probability of one specified design. Many other designs could work. A less restrictive test asks which remote event a random slot actually reaches. Each successive choice visits a distinct depth. Reaching either extreme requires $L$ prescribed signs and has probability $2^{-L}$. Consequently both sides give the **same** accuracy

$$
P(B_{t,L}=Y_{t-\sigma_t L})=P(B_{t,L}=Y_{t+\sigma_t L})=
\frac{1+(c/2)^L}{2}.
$$

At the benchmark this is 0.5000000000844 on either side while the cue selectors still give the original run statistics. **The weight aligns selectors through closed comparison loops but gives no preference among these ways to wire a recording tree.** This is a failure to derive the observer architecture, independent of the failure to select a spatial graph below. Extra cross-checks, a capacity constraint or a law governing the distribution of apparatus could change the result. Any such addition needs a new prediction. The proof concerns a specified class of devices and does not bound the frequency of conscious observers.

### Where a larger system helps · E2 and E3

The calculation of $A$ and $B$ works link by link on any prescribed graph with independent auxiliary variables. Suppose many parallel recorder chains compare their selectors on a **given** square lattice. Arrays still read along the chains. All nearest-neighbour links carry the same three comparisons. This assumes a common convention for comparing ports on distinct chains. Integrating the links gives the isotropic two-dimensional Ising model.

By the [Onsager–Yang result, equations 1.1–1.3](https://ipparco.roma1.infn.it/pagine/deposito/1967-1979/onsageryang.pdf#page=1), spontaneous magnetization is nonzero for $\sinh(2J)>1$, or

$$
R>1+\sqrt{2}.
$$

Here one takes the infinite-volume limit before removing a positive field. Equivalently the periodic zero-field system has a nonzero limiting two-point correlation at large separation above this ratio. Every finite zero-field system retains zero mean sign. Repetition of a single fair bit fails to cross the threshold for **any** number of copies. Two independent fair bits at $c=0.99$ give $R=3.8821$ to four decimals and cross it. This conditional statement concerns agreement between distant orientations. Finite local noise still degrades memory with depth. Long-range order does not yield a flawless or eternal personal history.

### Where the same proposal fails · E2, with an E5 prediction

Try making the set of comparison links itself a random variable. Keep the candidate ports and array paths, and add a possible direct comparison between each eligible pair of sites. Interpret a present link as a candidate elementary coupling in the sense of [note 4](04-primitive-changes.md). This identification is an extra physical hypothesis. A comparison alone establishes no signalling channel.

Give each possible extra link independent prior probability $\rho$. An absent link has weight 1. A present link contributes the three factors per cue in Section 2, with auxiliary variables normalized under the base measure. This choice matters. When the number of links varies, powers of $\cosh\lambda$ would otherwise change the prior odds. We specify $\rho$ for the product-of-factors convention.

Sum over its records and strings with all selectors fixed. For $W=A$ on equal selectors or $B$ on opposite selectors,

$$
P(e\ {\rm present}\mid \sigma)=\frac{\rho W}{1-\rho+\rho W},
\qquad
\frac{{\rm odds}(e\mid {\rm equal})}{{\rm odds}(e\mid {\rm opposite})}=R .
$$

This odds ratio is the *same* number that predicts record persistence on a fixed chain. It is a cross-check across two ensembles. One must condition on a fixed graph for the ring prediction. Adding optional links changes the distribution of selectors.

For independent fair cues $B=1$ and $A=R$. At the benchmark with $\rho=1/5$, equal signs give link probability 0.998833 and opposite signs give 0.2. Even opposite signs cannot suppress long connections. At fixed positive $\rho$, a site with $n$ candidate neighbours has degree stochastically at least a binomial variable with parameters $n,\rho$. Indeed the conditional edges are independent and can use the same uniform draws as a graph of density $\rho$. The probability of degree below $n\rho/2$ goes to zero by the variance bound $4(1-\rho)/(n\rho)$. This holds after averaging the selectors.

**Failure.** Allowing all pairs this way predicts a growing number of direct neighbours. It fails the requirement of a finite local neighbourhood at fixed resolution. Penalizing links by taking $\rho=O(1/N)$ at fixed $c,k$ can make mean degree finite. Given the signs, distant and nearby eligible pairs still have identical odds. Introducing a distance penalty would assume the very geometry we seek. A new physical constraint must explain sparsity and locality together. A graph already fixed by a response form avoids this failure at the price of retaining that form as an input.

## 6. Which of the possible histories is ours?

### A probability of experience needs a location rule · E2 and E7

Let $D_t(h)$ be the data available at a position and let $\omega(t\mid h)$ denote a sampling distribution over positions. Bayes' rule gives, for nonzero denominator,

$$
P(h,t\mid D)=
\frac{\mu(h)\,\omega(t\mid h)\,\mathbf{1}\{D_t(h)=D\}}
{\sum_{g,u}\mu(g)\,\omega(u\mid g)\,\mathbf{1}\{D_u(g)=D\}} .
$$

The calculations above take $\omega=1/N$. This assumption cannot be dropped silently. For two equally weighted worlds of equal size with one versus nine locations showing the same evidence, uniform sampling followed by conditioning gives posterior odds 1 to 9. Choosing uniformly between the worlds that contain the evidence and then between the matching locations gives 1 to 1. If the worlds make different further predictions the distinction matters. See [Srednicki and Hartle](https://arxiv.org/abs/0906.0042) on first-person probability and [Chen](https://arxiv.org/abs/2001.09972) on locating an observer in time.

There is a simple obstruction to unique selection. With $0<c<1$ every history in the base support still has positive weight. Whenever two distinct histories in that support realize the same data at sampled locations with positive probability, the posterior cannot be concentrated on just one of them. A rule that counts all logically possible worlds provides neither the support of this finite model nor its weights. Even the uniform reference measure here, with $c=0$, leads to chance performance on the independent event test.

### Exact reconstruction is harder than finding a direction · E2

Give the recorder every advantage. Reveal its direction, confirm that the $L$ selectors agree along its path, and give it the current input, all its slots and local cue records. Withhold remote $Y$ bits. Work in the unrestricted or balanced model. Each depth $\ell$ points back to a distinct fair event with accuracy $(1+c^\ell)/2$. The paths for two different slots use distinct noise keys. At a common position reached after $j$ steps their remaining depths differ by the initial depth difference. Thus the likelihood factors, and conditioning on the selectors and cues supplies no extra information about the event bits.

For observed array $b$, the most probable exact ordered sequence of events is $b$ itself, with posterior probability

$$
P_{\rm best}=\prod_{\ell=1}^L\frac{1+c^\ell}{2}.
$$

Every other sequence has positive probability. At the benchmark the oldest event is individually correct **86.25%** of the time within a coherent run. Even the best guess of the complete 32-bit sequence is correct only **8.13%** of the time. This is a property of this noisy binary channel and its prior, with no estimate of the reliability of human recollection. As $c\to1$ the local sequence becomes perfectly recoverable on a coherent path. Distant unobserved events still need not be unique.

### A counterfeit with exactly the same present · E2

Keep the actual selectors, cues, link records and events. At each position $t$ make a private independent copy of the event field, pin just its present event to $Y_t$, draw new noise and compute the local array by the same recursion on that private field. Discard everything except the resulting array at $t$. Do this separately for each position, without privileging either direction.

In the unrestricted or balanced law, conditional on all selectors, cues, link records and the one true $Y_t$, the private event field and noise used here have exactly the genuine conditional distribution for computing this array. Pinning the current event covers paths that double back to it. Thus **every statistic of the full single-position snapshot has the same distribution in both models**. Even a perfect classifier of such snapshots has no evidence for updating prior odds between them. Yet in the counterfeit the actual distant event is independent of the array. Its accuracy is one half, even on aligned paths. The counterfeit generally violates joint array consistency between positions. That is the price of this alternative and the basis of the next test.

If a separate and trusted audit reveals $y_\ell=Y_{t-s\ell}$ on a confirmed coherent path, the likelihood ratio of genuine to counterfeit for the observed array and these anchors is

$$
\Lambda=\prod_{\ell=1}^L (1+c^\ell b_\ell y_\ell).
$$

The common anchor prior cancels. At the benchmark a perfect match would have likelihood ratio about $3.49\times10^8$. The genuine model itself gives a perfect match probability of only 0.0813. Score every audit, including mismatches. Selecting the best match after looking would invalidate this comparison. A rival allowed to fabricate all the audit channels too could survive it, as in the unrestricted static table of [note 2](02-shared-record.md).

The inference is limited. Independent evidence can discriminate *specified laws* for how records relate to events. Neither a large likelihood ratio nor a unique maximum of a posterior supplies a physical mechanism that actualizes one history, selects a quantum outcome or gives a subject its experience.

## 7. Can this become a physical theory?

### Rivals and possible tests

[Hartle](https://arxiv.org/abs/1301.2844) already exhibits local arrows compatible with globally symmetric conditions in model cosmologies. [Barbour, Koslowski and Mercati](https://arxiv.org/abs/1409.0917) give a gravitational account of opposite directions around a distinguished configuration. A low-entropy boundary plus ordinary forward recording can also produce a long coherent run. A uniform initial sign and persistent Markov transitions can match the full model here. The distinction between reliable memory and accidental fluctuations has an extensive literature, including [Mlodinow and Brun](https://arxiv.org/abs/1310.1095) and [Wolpert, Rovelli and Scharnhorst](https://arxiv.org/abs/2507.10959). This note offers a particular combination of a cue-dependent coupling, exact symmetry conditions, withheld events, an optional-link prediction and a counterfeit construction. No claim of priority is made.

A concrete discriminator for a **specified implementation** would use the following order.

1. Establish how the device chooses ports and where candidate cues and independent events come from. Determine the *base* cue distribution before conditioning on agreement. Fix the two boundary ensembles, the field size, missing-data policy and error model. Measure $c$ from one-step anchors without using longer records.
2. In matched arrays compare independent cues with repeated ones at fixed register count. Estimate the reversal-invariant correlation of Section 3 across preselected depths. Wrong-side advantage above calibration error or loss of the predicted contrast rejects the proposed array law. Record full histories as the sampling units because overlapping windows are dependent.
3. In a separate setup with variable links, independently measure which sites have an elementary coupling. Estimate the conditional odds ratio from Section 5. A disagreement with the value predicted from the cue distribution defeats the common law, even if the memory fit succeeds. A match would still admit a deliberately designed simulator.
4. Check the records against independently protected anchors. A successful joint prediction discriminates against the specific counterfeit. Under the stipulated recursion, replacing an input by an independent challenge changes the descendants that trace to it. In the counterfeit the remote array would ignore this substitution. The physical ability to make that intervention is an extra condition.

This is a proposed test sequence. No suitable natural system, calibrated intervention or astronomical ensemble has been identified here. Implementing weights in software verifies consequences of a choice. It cannot show that nature chose them.

### Review across the eight directions

| Direction | Surviving conclusion | Strongest limitation or rival |
|---|---|---|
| Structure and dimensions | A specified graph controls the possibility of long-range alignment. | Making all links eligible predicts excessive connectivity. No emergence of three large dimensions, metric or relativity. |
| Time | Local records can identify one side in a symmetric law or an exactly mirrored assignment. | Ports, graph and slot order are given. There is no derivation of duration, expansion or a thermodynamic arrow. |
| Measurement and definite reality | Local data constrain a distribution of compatible histories. | This is classical conditioning. It assumes definite bits and derives neither interference nor the Born rule nor one realized outcome. |
| Consciousness | A recorder can be scored without assuming a subject. | An automatic register passes. No link to experience, reporting or biological evidence follows. |
| Self and memory | A stable path supports some reliable recall. | Counterfeit snapshots and nonunique pasts prevent equating a remembered biography with unique personal identity. |
| Access beyond a local observer | Independent anchors add measurable information. | A bigger state space conveys no access to another time, other histories or a cosmic subject. |
| Causation and agency | The proposed recursion predicts how an input replacement would propagate. | Observational equivalence leaves its physical interpretation open. Conditioning alone licenses neither retrocausal control nor a claim about free will. |
| Ontology | A law on complete histories gives conditional predictions once the sampling rule is specified. | A sequential sampler reproduces them. Neither singles out why this world exists or why one perspective is experienced. |

**Physical consistency.** One array dependency advances at most one link per depth on the fixed graph. Slot depth has no calibrated relation to proper time. The ring is a statistical boundary condition, with no claim of closed timelike curves. The weight supplies no Hamiltonian, matter stress tensor, source of free energy, disposal of entropy, guarantee of conservation laws or relativistic no-signalling proof. It is a classical probability model with no quantum or classical-limit derivation. Even in time-neutral quantum models the operational interpretation of causality calls for separate checks, as illustrated by [Kent](https://arxiv.org/abs/gr-qc/9703041). The five-ion observations in note 4 do not test this law.

**What survives the attack?** A law indifferent to reversal can make one-sided, independently useful memory common *given* a recording architecture and a measure. Neither the typicality of such architectures among possible universes nor the selection of our particular reality follows. These are conditional mathematical results and a failed sufficiency claim. There is no new E1 evidence.

**Next decisive question.** Can a constraint stated before selecting a graph, a memory architecture or a low-entropy boundary make sparse causal structure, reliable records and an entropy gradient typical together? Require an explicit counting measure over the alternatives and an observable joint prediction. Compete against ordinary reversible dynamics with a special boundary and against a locally normalized model. If supplying the same architecture, prior and boundary to the rivals removes the difference, the stronger physical interpretation has gained no support.

## 8. Reproduction and error checks

From the repository root with Python 3.11 or later and assertions enabled, run `python3 experiments/neutral_histories.py`. Compare with [the numerical output](../experiments/neutral_histories.json). The [offline verifier](../tools/verify.py) independently counts even sets of sign changes, uses a recurrence for relative run weights and checks the reflection and reconstruction formulas. [Full replay](../REPRODUCING.md) regenerates the outputs. [Figure source](../tools/history_figure.py) reads the saved curves.

The calculation uses 60-digit decimal arithmetic and reports values to 13 significant digits, with ordinary rounding in the text. Exact rational checks sum the hidden records for both two-cue laws, enumerate 3,840 sign fields counting multiplicity across three laws on 8 and 10 sites, test a reflected half-chain, sum all 64 assignments for each of 64 small wirings and compare the entire depth-two local distribution of genuine and counterfeit arrays on straight and backtracking paths. The displayed sensitivity scan and the benchmark use finite sums, with no Monte Carlo sampling uncertainty. The tests check the stated mathematics within one project. Independent replication, a physical implementation and a cosmological measure remain open.

# How can two routes carry the same history?

**Research note 41 · 31 December 2026 · v0.2.0-alpha.41**

[Figure](../figures/return-times.svg) · [Calculation](../experiments/return_times.py) · [Results](../experiments/return_times.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Imagine a flash that can take either of two colours. Two distant pieces of matter each retain the last two colours to reach them. When would their agreement count as evidence of two common events? Would the order of the colours tell them which way time runs?

**In a world of reversible round trips, geometry can predict a timing difference between reliable copies.** If one trip takes two ticks longer, the shorter route must start its copy one tick later to exceed a sharp **62.5%** limit on matching simultaneous launches of two fair bits. Delaying the second launch permits perfect transfer. The same geometry gives an equally good history in reverse.

There are two deeper obstacles. A fixed finite reader in one world has vanishing advantage on arbitrarily old questions that were genuinely new in a specified sense. And two separate relays that operate independently in both directions can keep a common signal only if their changes leave some distinctions exactly protected in the finite classical setting below. Neither result presupposes an equilibrium of independent regions.

![Two routes take six and four ticks. A one-tick delay aligns their records. At equal launch times a sharp example gives different scores for matching, direct transmission and response to alternative inputs.](../figures/return-times.svg)

## 1. What could make a past public? · E6

**Suppose the primitive objects are reversible changes, their possible contacts and a probability measure on compatible histories. A pattern that survives continual local replacement could also relay the changes that sustain it. Perhaps the very conditions for stable matter force a common geometry, a shared history and an internal direction of time.**

In this proposal, which changes can reach which others would set causal distances. Repetition would supply clocks. Histories distinguishable by a surviving region would carry accessible information. Multiple surviving responses to one contact might explain why a measurement becomes public. Feedback from them might support action. A continuity of organization through replacement might supply a physical basis for a self. The proposal leaves open why any history has quantum probabilities or a definite outcome and why any pattern has experiences.

**A possible defeat.** The only information available arbitrarily far away may be information already present before every finite event. Even an unlimited chain of repairs might then fail to make a new common past available at ordinary times. A rival could circulate old material forever while preserving every distribution visible at one time.

[Note 40](40-oriented-memory.md) found an ordered phase that carries a directional preference across rows while carrying none of their new symbols. Here we remove the direction field, allow relays and ask whether two separate regions can recover the **same new sequence**. We first give the putative readers every advantage, including their existence. Failure under this concession also rules out weaker versions of the proposal with the same access. A successful example still owes an explanation of the readers.

## 2. How much of the distant past can a finite region read? · E2

Fix one joint probability law and one present physical record $A$ with at most $D$ states. Allow arbitrary dynamics, hidden variables and correlations. Let $\mathcal F_s$ be the increasing history of the material variables through time $s$, with the present at zero. It includes an event as soon as it happens. It can omit reservoir variables that have yet to interact. Specify this choice **before** calling anything new.

For $B>T\ge 0$, a question about the interval $(-B,-T]$ has an answer $W$ known by $-T$ and uniform on $M\ge2$ alternatives even conditional on $\mathcal F_{-B}$. For instance it could be two consecutive fair outcomes of a distant interaction. Define, in bits,

$$
J_t=I(A;\mathcal F_{-t}),\qquad
J_*=\lim_{t\to\infty}J_t,\qquad
b_T=J_T-J_* .
$$

The numbers $J_t$ decrease weakly from at most $\log_2 D$ to a nonnegative limit. A conserved sign can contribute to that limit. If a local decoder reports with probability $p$ and is correct with probability $q$ given a report, then

$$
\boxed{\quad p D_{\rm bin}(q\Vert 1/M)
       \le I(W;A)\le J_T-J_B\le b_T\longrightarrow 0 .\quad}
\tag{1}
$$

Here $D_{\rm bin}(x\Vert y)=x\log_2(x/y)+(1-x)\log_2[(1-x)/(1-y)]$, with the continuous convention at $x=0,1$. A silent rule contributes zero.

**Proof.** Compare the joint law of the answer and report to the product of their marginals. Coarse grain to silent, right, wrong. The two distributions are $(1-p,pq,p(1-q))$ and $(1-p,p/M,p(1-1/M))$. Relative entropy can only decrease under this operation and the decoder. For the other bound put $F=\mathcal F_{-B}$. By freshness and the chain rule,

$$
I(W;A)\le I(W;A,F)=I(W;A\mid F)
   \le I(\mathcal F_{-T};A\mid F)=J_T-J_B .
$$

For infinite histories use the supremum over finite measurable partitions or the corresponding conditional entropies with finite $A$. Only monotonicity is needed for the limit. The proof never identifies $J_*$ with the information in a particular phase variable. If $I(W;F)\le\delta$ for a marginally uniform question, add $\delta$ to the right side of the information bound.

A quantum register of dimension $D$ obeys the same inequality for a **jointly specified classical history** and conditional states of the register. Use the Holevo information $S(\bar\rho)-\mathbb E S(\rho\mid\mathcal F_{-t})$ for $J_t$, where the second entropy is that of the conditional mean state before averaging the entropy. Concavity gives monotonicity, the classical conditioning chain rule gives the same difference, and measurement cannot increase information. This does not assign simultaneous values to incompatible quantum histories. A separate measurement choice is allowed for each question.

**Consequences.**

* Even a different optimal decoder at every age has vanishing excess accuracy over chance if $p$ stays positive and bounded away from zero. For disjoint age intervals the left sides of (1) sum to at most $\log_2 D$ by telescoping. The bound for a single question is attained by retaining a symmetric noisy answer with an independent erasure flag and no other past information.
* For two readers required to be right together, the unconditioned joint success cannot exceed either individual success. For reports gated by comparing both sides, apply (1) to their joint state if that state is fixed. A moving remote partner is an extra resource. A local report's accuracy on a subset picked by that partner need not obey the local bound.
* In a homogeneous stationary world, translate the same bounded reader to the origin. A common source a distance of at least half the separation from one reader needs increasing time at finite propagation speed. Apply (1) to that reader when even the **newest** event is old. This argument requires the same law of the reader and the translated full history at all separations. There is no universal rate over different systems. Coordinates, external clocks, changing fields of view and source labels supplied to the decoder can change that law.
* The bound concerns access at one ordinary time. It permits rare reports, growing receivers, records accumulated over an increasing observation period and questions selected by the current evidence that fail the freshness test. A fully specified invertible universe has no outcome unpredictable from its complete earlier microstate. Restricting the past to the interacting material is a substantive choice.

[Note 38](38-fresh-events.md) bounded squared correlations at successive delays for normal dynamics. Equation (1) allows a nonnormal evolution and arbitrarily many intervening repairs. It changes the question to the information available in a single present record about different age intervals.

### Let each region find its own recorder

One extreme way of giving the universe no special start is to choose the uniform state on a finite product of elementary variables and let any permutation act. At every fixed frame the state is still product uniform. Choose disjoint search regions before the trial. Within each, allow **any** rule for finding a temporary body, recognizing its organization and reporting a value or remaining silent. All its memory, timing and reference information must be physically available there. Independent private randomness is harmless. No material object or input device needs to be specified.

Let $W$ have $M$ equally likely alternatives. It can be any event in the history, however correlated with the present. For $m\ge2$ regions, let $p_{ij}$ be the probability region $i$ reports $j$, and $w_j$ the probability that $W=j$ and all report $j$. The reports are independent across regions before conditioning on the event. Consequently

$$
w_j\le \min(1/M,\ \prod_i p_{ij}),\qquad
\sum_j w_j \le M^{-(1-1/m)}
   \sum_j\prod_i p_{ij}^{1/m}
   \le M^{-(1-1/m)} .
\tag{1a}
$$

The first sum bound uses the weighted geometric mean of the two upper bounds. The last step is Hölder's inequality and $\sum_j p_{ij}\le1$. Moreover $\sum_j w_j^{1/m}\le1$, so the worst conditional success among alternatives is at most $M^{1-m}$, as in [note 26](26-disjoint-records.md). For two regions and two fair bits, the limits are **50% on average and 25% for the worst word**. These are separate sharp bounds. They apply even if the readers discover quite different physical structures on different trials. They do not require assigning a location to the event.

For the average bound, two independent local bits $a,b$ suffice. Both report a leading zero followed by their own bit. Let the previous event be $(a\oplus b,a)$. It is uniform, the mapping between event and present pair is invertible, and the reports are jointly right exactly when $a=b$. For the worst-word bound, give the first reader the full uniform word and the second an unrelated uniform word. There is no inference of a common cause from achieving either bound.

A uniform global ensemble can contain remarkable coincidences, even perfect ones after searching for the most favourable pair **jointly**. That search supplies a comparison. Common preparations, conditioning on a rare sector, accessible archives of entire trajectories and correlated stationary laws can invalidate independence. The result excludes a route to typical public history from unconstrained uniform mixing alone. It does not exclude spontaneous matter in an interacting equilibrium.

## 3. Can the routes themselves select a common chronology? · E2

Consider two arms leaving and returning to a junction in $L\ge R$ ticks. At frame $t$ after the exchange, the long arm contains $(X_t,X_{t-1},\ldots,X_{t-L+1})$ in travel order. The short arm contains the corresponding $R$ symbols of $Y$. One tick advances a symbol by one slot. Let $\Delta=L-R$. Symbols are even under time reversal. Reversal reverses both arrays and the sequence of frames. Assume the **stationary path law** is invariant under this operation. Invertibility by itself would be insufficient.

Reading the first slots of the reversed arrays gives

$$
X'_t=X_{1-L-t},\qquad Y'_t=Y_{1-R-t}.
\tag{2}
$$

Suppose the $X$ sequence is independent and uniform on $a\ge2$ symbols. For $k$ successive symbols write $X[t]=(X_t,\ldots,X_{t-k+1})$ and likewise for $Y$. Our comparison at lag $d$ is

$$
S_d=\Pr\{X[t]=Y[t+d]\}.
$$

A positive $d$ means the shorter arm launches later. At a common frame the two consecutive blocks can be read starting at slots $i,j$ numbered from zero, with $d=i-j$, provided they fit. The equations also apply to stream comparisons beyond a single frame.

**Return times constrain the lag.** Reversing both words in the same comparison preserves equality. Equation (2) and stationarity therefore imply $S_d=S_{\Delta-d}$. Hold the $Y$ word fixed for the two comparisons. Their target $X$ words have starting points separated by $|h|=|\Delta-2d|$. If $h\ne0$, both comparisons can succeed only when the target words coincide. Hence

$$
\boxed{\quad 2d\ne L-R \quad\Longrightarrow\quad
        S_d\le \frac{1+a^{-k}}2 .\quad}
\tag{3}
$$

For a shift $0<|h|<k$, the union has $k+|h|$ letters and equality forces periodicity, leaving $|h|$ free letters. For a larger shift the blocks are independent. Both cases give probability $a^{-k}$. The bound uses the sum of the two success probabilities, at most one plus their intersection probability. With dependent inputs use the actual probability of word repetition at the specified shift. With total variation error at most $\epsilon$ between the forward and reflected comparison laws, add $\epsilon/2$ to (3).

**What if a reader decodes instead of comparing?** A decoder from the short word with success $s$ gives, by reversal of its input and output, a second decoder with success $s$ for the other target. We can choose deterministic optimal decoders because a mixture cannot outperform its best component on this score. With $C$ possible short readings their joint output can name at most $C$ target pairs. The targets have $a^{k+\min(k,|h|)}$ equally probable pairs. Thus for the same short word, $C=a^k$,

$$
2s\le 1+a^{-\min(k,|h|)} .
\tag{4}
$$

For any larger alphabet use $\min(1,C/a^{k+\min(k,|h|)})$ in place of the power on the right, provided reflection acts by a known bijection on the readings. Two extra slots can matter. A decoder with a clock or a store of previous words has to include them.

For two bits and $\Delta=2$, simultaneous launches give **at most five eighths** by either test. At $d=1$ the two target questions collapse to one. If $\Delta$ is odd there is no integer lag exempt from (3). For many routes with lengths $L_i$, pairwise lags exceeding the direct bound must satisfy $2d_{ij}=L_i-L_j$ and sum to zero around a cycle, assuming the requisite independent uniform streams. This provides a consistency test on measured durations. A universal clock remains to be derived.

One can strengthen the simultaneous test. For $L>R$, reflection maps each simultaneous launch to a long-arm symbol and a **later** short-arm symbol. If the latter is itself uniform conditional on the entire preceding material history, the reflected pair is independent. A common event with perfect simultaneous copies would violate this premise or the reversal law. In the successful construction the shorter arm uses a value already present in the material.

## 4. How much of a match was actually transmitted? · E2 and E4

The simultaneous bound is sharp for $k=2$, binary input and $L=R+2$ with $R\ge4$. The following rule uses only the nearby outgoing slots, the new input and independent fair choices.

1. If $X_{t-1}\ne X_{t-3}$, the last short symbol $Y_{t-1}$ tells which of these two values was used. Keep that choice of current or two ticks old.
2. If they agree, choose current or old with equal probability. Supply a prospective coin each tick, even if unused.
3. Set $Y_t$ to $X_t$ or $X_{t-2}$ as chosen. The choice precedes the new value.

**Why the history is symmetric.** Conditional on the entire long stream, every maximal run of sites with $X_t\ne X_{t-2}$ uses one independent fair choice. Ties give the same value either way and separate the runs. The run ends exist almost surely because each new comparison has conditional tie probability $1/2$. Reflection maps $Y_t$ to a short symbol whose alternatives are exactly the reversed pair in opposite roles. The runs reverse and every relevant choice exchanges current with old. Their joint probabilities are unchanged. This proves symmetry of the emitted histories. It makes no claim that unused coin labels or an externally attached path recorder obey the same reversal.

In two adjacent comparisons the probability of two ties is $1/4$. Whenever any comparison is unequal, all unequal comparisons in this pair use the same fair choice. Hence $S_0=1/4+(3/4)/2=5/8$. Choosing afresh at every step instead gives $(3/4)^2=9/16$.

| Question at equal launch times | Fraction of all trials | What the test knows |
|---|---:|---|
| Did both short values match the two new ones? | $5/8$ | Only the compared values |
| Were both routed from the current input? | $3/8$ | The actual choices, even on ties |
| Would both pass through correctly for all four inputs? | $1/4$ | The prior state and the same prospective coins |

For the second line, the first choice is current with probability $1/2$. Conditional on this, the next keeps it on a mismatch and redraws on a tie, giving $3/4$. Thus just **60% of the matching words** used both direct paths in this implementation. A hidden choice on a tie is specific to the physical implementation. For the third line the first choice must be current, and the next reserve coin must also select current because a change of the first input can force a tie. These conditions are sufficient. This stronger test checks the map for alternative inputs. A successful causal test still need not be recognizable from the words themselves.

## 5. A working route and two rivals · E2

Keep $L=R+2$. Take independent fair $X_t$ and independent errors $N_t$ of probability $\eta$ independent of $X$. Let

$$
Y_t=X_{t-1}\mathbin{\oplus}N_t,\qquad 0\le\eta\le 1/2 .
\tag{5}
$$

The shorter arm uses the long symbol still adjacent to the junction. Reversal maps the lag to itself and reverses the independent errors. The stationary snapshot has uniform independent long bits $x_0,\dots,x_{L-1}$ and independent error bits $y_i\oplus x_{i+1}$ for $0\le i<R$. Their joint law has full support for $\eta>0$. From arbitrary arrays, $L$ exchanges with the specified inputs generate this law for the arrays. There is no synchronization pulse or reserved observation date.

This changes the junction rule as well as the lag. Waiting one tick with the rule of section 4 would give only $1/4$ direct agreement at lag one. At lag one under (5) both readers recover the same two long events with probability $(1-\eta)^2$, **98.01%** at $\eta=0.01$. A flip of either source bit with all other inputs and errors held fixed flips the corresponding bit in each record. Swapping two distinct inputs changes their order in both answers. Equal input values carry no visible evidence of their interchange. The short reader alone knows neither the errors nor the distant clock.

**Include the exchanges.** At one tick let $u$ be the new long bit and $v$ the new error. Shift both arrays by one, discarding their last positions into the outgoing partners. The first slots and partner variables become

$$
\tilde x_0=u,\quad \tilde y_0=x_0\oplus v,\qquad
u'=x_{L-1},\quad v'=y_{R-1}\oplus x_{L-2}.
\tag{6}
$$

The other slots take the respective previous values one place earlier. In the coordinates of the independent long bits and error bits, this is just a shift of each list with exchange at the two ends. Reverse the new arrays and supply $u',v'$. Equation (6) gives the reversed old arrays and $u,v$. The product weights are preserved. Both the penultimate and last returning long slots are needed. This requires a fixed range of two sites at the junction. The incoming sequences can be carried by two-sided tapes with outgoing symbols stored behind the exchange. Then the map is invertible and preserves the stationary weights. No information is created in the complete description. In the material description the arriving long bit is new relative to all earlier arrays. Two independent fair thermal bits could supply $u$ by taking their parity and keeping one of them to invert that change of coordinates. This moves the origin of the inputs one step back.

**Remove the shared input.** Supply the short arm with an unrelated fair bit. This has the same stream law as (5) at $\eta=1/2$. Both single arms still see fair independent sequences of events, including all of their local temporal statistics. Joint recovery falls to $1/4$. In contrast, launching $Y_t=X_t\oplus N_t$ immediately gives $S_0=(1-\eta)^2$ and $S_2=1/4$. At $\eta<1/2$ this attractive high score violates the reversal test. A reversible circuit implementation alone cannot make its path law symmetric under (2).

**Remove the arrival of news.** Feed back $u',v'$ as $u,v$ at each step of (6). The two coordinate lists now rotate independently. This deterministic law is reversible and preserves **every stationary distribution of a single frame used in (5)** for the given $\eta$. A current snapshot of all arms has zero power to discriminate the two mechanisms beyond the prior odds. A newly offered bit has no effect under feedback.

How long could this deception last? At $\eta=0$ let the two terminals each see a sliding pair of consecutive symbols at the aligned positions described below. Both see identical words. Their joint record over $m\ge1$ frames contains $m+1$ consecutive bits. In the live model these are uniform. Under recirculation they repeat with period $L$, starting from a uniform $L$-bit list. Until $m=L-1$ both laws are identical. Subsequently the live probability of the periodic set is $2^{L-m-1}$ and conditional on that set the laws agree. Their total variation distance is exactly

$$
\operatorname{TV}_m = 1-2^{-\max(0,m+1-L)} .
\tag{7}
$$

At $m=L$ it is $1/2$, or 75% optimal success with equal priors. A single long terminal suffices. The formula concerns these readings and a rival of known period. Longer hidden storage can extend the ambiguity of any finite experiment. At positive noise the shorter cycle of the error list can give additional evidence.

**Where did the order come from?** Each arm separately is maximally random. The mutual information between entire arms is

$$
I(x;y)=R[1-h_2(\eta)] ,
\tag{8}
$$

where $h_2$ is binary entropy. Indeed $H(y)=R$ and $H(y\mid x)=R h_2(\eta)$. This is also the deficit in bits from independent uniform arrays. At 1% errors the deficit is about **0.9192 bits per short slot**. The input $v$ has precisely that deficit relative to a fair bit, and $v'$ returns with the same law. The invariant circuit transports the resource. It need not consume it irreversibly. Uniform initial weights on all degrees of freedom of a finite permutation would stay uniform and could never produce (8) in fixed, disjoint arrays. There is no preferred low-entropy date in this construction. A structured stationary measure and a specified wiring remain essential.

## 6. How independent can the relays be? · E2 and E3

There is a difference between disjoint matter, independent changes conditional on the local states, and statistically independent records. The last would already exclude redundant perfect reports of a nonconstant word. The second is a serious constraint even without the last.

Let $A,B$ be two finite input states of a pair of relays and $C,D$ their outputs in a specified tick. Suppose their forward transition factors as $P(c,d\mid a,b)=P(c\mid a)P(d\mid b)$. Then

$$
\mathbb E_{C,D} D_{\rm KL}\!\left(P(A,B\mid C,D)\,\Vert\,
                     P(A\mid C)P(B\mid D)\right)
        = I(A;B)-I(C;D).
\tag{9}
$$

To see it, the log ratio on the left is the log of $P(a,b)/[P(a)P(b)]$ minus the log of $P(c,d)/[P(c)P(d)]$ by Bayes' rule and the assumed product. Take expectations. The product of the two actual local backwards channels minimizes the divergence over all such products, since any replacement adds the two average marginal divergences.

**If the reverse step also factors locally, every transmitted correlation requires exactly distinguishable classes.** Equality of the two mutual informations forces equality throughout $I(A;B)\ge I(C;B)\ge I(C;D)$. In particular $I(A;B\mid C)=0$ since $C$ depends only on $A$. Hence $P(B\mid a)=P(B\mid c)$ whenever $P(a,c)>0$. On the bipartite support graph of $A,C$ these laws agree along every path. A connected graph, including any strictly positive channel, forces $A,B$ to be independent. The same argument holds for the other relay. This is the support argument behind common information. Even tiny independent logical noise with full support defeats **exact** simultaneous forward and reverse independence in the presence of correlation.

The premise concerns the same pair of transitions. Time reversal of a whole world need not imply that both conditional laws factor after removing a bath, other travellers or the rest of a repair mechanism. A noisy system can pay for its losses in those dependencies. For fair inputs differing with probability $\eta$ and independent flips of probability $f$,

$$
\eta'=\frac{1-(1-2\eta)(1-2f)^2}{2},\qquad
I(A;B)-I(C;D)=h_2(\eta')-h_2(\eta).
$$

This follows by multiplying the three independent parity signs of the initial disagreement and two flips, with flips independent of the pair. At $\eta=0.01$, already $f=0.001$ costs about 0.012718 bits in (9), rising to 0.110601 at $f=0.01$. This measures a statistical obstruction, with no conversion to heat assumed.

**A repair that passes.** Encode a logical value by the majority of three parts. Each of the eight possible triples is specified uniquely by its majority and a mask in $\{0,1,2,3\}$ for unanimity or the site of one minority. Each hop transfers the majority to three replacement parts with a new independent mask drawn with weights $(3,1,1,1)/6$. Concretely, if the arriving parts have an arbitrary majority $c$ and mask $n$ and the departing ones have majority $b$ and mask $m$, swap their majorities. The new parts leave with $(b,n)$ and the spent ones with $(c,m)$. A fair independent $c$ cancels from the logical rule. No blank triple is needed. The mapping of old triple and new mask to new triple and old mask is invertible. The stationary mask weights are preserved under reversal. In either direction two separate hops use independent masks. This extension can be applied to every travelling slot of (6), including independent replacement of masks when the junction exchanges logical values.

A unanimous group, then a minority, then unanimity occurs with probability $1/8$ in three consecutive independent masks. In $s$ disjoint triples of mask times a given symbol has probability at least $1-(7/8)^s$ of such a repair. The four transmissions for two symbols on two arms can have independent mask histories after the split. They all pass this damage and recovery test with probability at least $[1-(7/8)^s]^4$ if each has the required length. The logical error at launch is unaffected. Turnover here means transfer to a fresh set of parts at each hop. A persistent binding of the parts into a body has not been derived. The mask exchange cannot change a majority. A second uncorrected error that changes it would remove the exact protection. This example exposes the assumption that makes reliable relays possible.

## 7. Can this law describe ordinary equilibrium matter? · E2 and E3

There is a spatial price for a sustained supply of copies, even when every transmission takes only one local step. Say the two arrays are conditionally independent given some present material $Z$ with at most $K$ possible states. The variable may be hidden. A strip separating the two sides in a classical finite-range Gibbs state has this property when all paths across the partition go through it. Fixing the strip makes the remaining interaction weight factor. Any additional route around the strip must be included.

**Exact test.** The joint table of the $R$ aligned long bits and the short arm must then be a sum of at most $K$ rank-one matrices, by conditioning on $Z$. In (5) it is

$$
2^{-R}
\begin{pmatrix}1-\eta&\eta\\\eta&1-\eta\end{pmatrix}^{\otimes R}.
$$

Its single-bit factor has eigenvalues $1$ and $1-2\eta$. Thus for every $\eta\ne1/2$ we require $K\ge2^R$. At exactly $1/2$ one state suffices. This bound is sharp for abstract conditional independence, since the long substring itself is a separating variable. Nothing says that such a variable physically exists at the junction. Near $1/2$ the rank test is extremely sensitive to small errors in the table.

**Robust test.** Drop the independent error model. Keep independent uniform long bits. If each of the $R$ aligned long bits can be read from the short side with average error $e\le 1/2$, then

$$
\log_2 K\ \ge\ I(x;y)\ \ge\ R[1-h_2(e)] .
\tag{10}
$$

The first inequality is data processing through $Z$. For the second, the aligned substring has entropy $R$. Its conditional entropy given the short side is at most the sum of the entropies of its individual error indicators, at most $R h_2(e)$ by concavity. The noisy copy saturates the lower information bound. If only the error $e_w$ of each consecutive pair is known, use $\lfloor R/2\rfloor$ disjoint pairs and replace the right side by

$$
\lfloor R/2\rfloor[2-h_2(e_w)-e_w\log_2 3].
$$

A wrong pair has at most three alternatives. Stationarity supplies the same error for each pair if the same decoder works from the corresponding two slots. No independence of the errors is required. A specially equipped terminal whose extra information is unavailable elsewhere would require a new argument.

For example, a **256-state separator** gives at most eight bits. Even ten short slots at 1% average error would need at least 9.19 bits. The two-bit score 98.01% alone also excludes ten slots under the repeated decoder assumption. A global order parameter with two values contributes at most one extra bit if conditioning on it restores the factorization.

The [thermal area argument of Wolf and colleagues](https://arxiv.org/pdf/0704.3906) (U206, equations 2–3) also tests a quantum Gibbs explanation. For a finite bipartition with Hamiltonian $H_A+H_B+V$ at inverse temperature $\beta>0$, compare the Gibbs state to the product of its marginals. That product raises entropy by the mutual information and changes only the interaction energy. Free energy minimization gives $I_{\rm bits}\le\beta(\lambda_{\max}(V)-\lambda_{\min}(V))/\ln 2$. Local measurements cannot increase it. Here $\beta V$ is dimensionless. A bounded interaction across the whole partition at fixed temperature cannot support an unbounded right side of (10). There is no general classical rank bound from that quantum argument.

**Verdict on the proposed mechanism.** The local circuit really works. Its invariant measure cannot be a family of ordinary finite-range Gibbs equilibria with a fixed narrow boundary, finite local alphabet and no other connecting degrees of freedom under the above hypotheses. This is the distinction between a local law of motion and a local explanation of the statistics of its histories. [Note 36](36-shared-distance.md) used an area bound to constrain event rates across many cuts. Here a single cut and repeated readings suffice. Extra contacts, a lower rate of genuinely independent events, long-range constraints, a changing environment or departure from thermal equilibrium remain possible. The bound must apply to the actual ensemble. Selecting special geometries or histories can change it.

## 8. How often do distant pairs exist in one world? · E2

Place a junction between two arms of $n+2$ and $n+1$ sites, $n\ge1$. Each site has an outward and a returning slot. A step moves the signal to the next site, turns it between the two slots at the end, or returns it to the junction. One lattice spacing per tick is the speed along a straight stretch. Thus $L=2(n+2)$ and $R=2(n+1)$. The long terminal holds slots $n+1,n+2$, the other $n,n+1$. At time zero the long terminal reads $X_{-n-1},X_{-n-2}$ and the short one reads $Y_{-n},Y_{-n-1}$. Equation (5) aligns exactly those events. Local velocity labels order the entries. Neither terminal needs a synchronized date or a measurement of $n$.

For a **single** spatially stationary example, concatenate independent modules with

$$
\Pr(n=j)=\frac{4}{j(j+1)(j+2)},\qquad j\ge1.
$$

Use the length-biased module at the origin and a uniform site in it. This gives every position of a typical module equal weight per unit length and is invariant under a one-site shift, including a shift across a module boundary. The law telescopes to $\Pr(n\ge N)=2/[N(N+1)]$ and $\mathbb E n=2$. The mean size including the junction is $8$. Each module has two terminals separated by $2n+3$ spacings. The probability per site of being a terminal with separation at least $2N+3$ is therefore

$$
\frac{1}{2N(N+1)} .
\tag{11}
$$

This is $1/4$ for any separation, $1/220$ at 23 spacings and $1/20200$ at 203. Count pairs once by dividing by two. Multiply the pair density by $(1-\eta)^2$ for two accurate entries in the delayed law. The density describes eligible positions in a frame. Two independently sampled sites would pose a different question. The gate of being a terminal is local. Its distance to the partner is hidden. In the simple terminal state, even a full history of one live arm's terminal words gives no information about the length under (5). A reader cannot pick just the exceptionally distant pairs from those data.

There is no conflict with (1). Increasing $n$ by hand changes the law. In one fixed mixture the mass of the selected long routes goes to zero. Conditioning on a long module for (10) is legitimate for a proposed equilibrium explanation **only** if the conditional law still has the asserted separator or free energy bound. Fixing prescribed static geometry is different from postselecting successful deliveries.

The example supplies static modules, two matched arm lengths, turns and a junction. The distribution of lengths was chosen to allow arbitrarily long paths with finite mean size. It was not derived from the exchanges. The end sites are separate readouts within one organized system. They have no mechanism for recognizing one another autonomously. Tapes in the invertible extension are additional degrees of freedom outside the counted material sites.

## 9. What direction do the terminals agree on? · E2 and E5

They can both use the outward slot as newer and the return slot as older. Reflection swaps these slots at **both** terminals. What is now read as an outgoing event was a return in the first description. With both the target events and the rule for ordering reflected, the two directional success probabilities are exactly equal. In an equally weighted test between the history law and its physical reverse even the whole material movie gives at best **50%**. Recognizing the order of two emissions given a direction and inferring a direction without that convention are different tasks.

**A discriminating prediction for this model.** Calibrate the round trips independently of the words. Fix the symbol convention, permitted slots, missing readings and time reversal map before comparing. Measure the repetition probability of the input words at the reflected offset. A direct match rate above (3) away from half the difference, after allowing errors in reversal and repetition, would reject the joint assumptions. The half difference alone does not predict a large score. The cut wire has exactly the same trips. With the proposed coupling, changing the order at fixed partner states predicts a corresponding swap in both records. The recirculating rival fails the intervention and predicts (7) without intervention. The independent relay hypothesis also predicts (9) with zero left side when applied to the same isolated pair in both directions.

All are model tests. No cosmic return path, control over primordial events or independent chronological convention for the universe has been measured. A system passing (3) might simply have the proposed geometry built in. Observing a high score at a different lag would not by itself establish a thermodynamic arrow.

## 10. Which foundation survives?

| Direction | What changed | Remaining obligation |
|---|---|---|
| Structure and higher dimensions | Return durations constrain the relative timing of high quality copies. The amount of fresh common content bounds the size of a separating region. | Derive contact geometry, interactions, dimension and effective propagation speed. The example assumes a line. |
| Time | A common ordered pair can arrive at a time selected by neither event. Reversing both routes gives equally good records. | Explain the local velocity convention, a shared orientation and any entropy gradient. A tick remains an input. |
| Quantum observation | Finite quantum access satisfies (1) for classical histories. The thermal bound also applies before local quantum readout. | No definite outcome, rule for amplitudes or derivation of the Born probabilities follows. No unknown quantum state was copied. |
| Consciousness | Reports of order can be tested separately from reports of a direction. | Neither test indicates whether there is an experience or why time seems to pass. |
| Self and memory | A word survives replacement and observable repairs under exact protection. | Show that the same dynamics forms, maintains and renews distinct bodies and their boundaries. |
| Limits of local access | A terminal cannot identify the distant source or distinguish a live history from a short stretch of a cycle. | Give the participants a physical way to locate, compare and challenge origins without a supplied map. |
| Causation and agency | A controlled change separates live and circulating answers. Only a quarter of the simultaneous example survives all input changes. | Derive agents able to choose, perform and retain such tests within the law. |
| Ontology | The same local news can be pre-existing information in an enlarged invertible description. | Justify a measure over histories and the status of its unused alternatives. |

**Assessment.** The strong inference from stable reversible matter to an ordinary, continuously renewed common past fails. A fixed finite record cannot retrieve arbitrary old innovations reliably at a nonvanishing reporting rate in the setting of (1). Exact independence of both relay directions forbids unprotected correlated logical traffic. The working route pays for its success through geometry, protected distinctions and an extensive correlation across a narrow division. A recycled sequence can mimic the present perfectly. The mathematical links survive. A universal physical mechanism and a common origin of experience remain unestablished. Identifying a self with the persistence of a word would be an additional philosophical claim (E7).

**Next decisive test.** Can a stationary reversible interaction form its own separate bodies and its own communication paths, with the accessible boundary growing just enough to meet (10)? Let events be local collisions of the same constituents that renew those bodies. Measure the entropy rate of the new outcomes, the actual separating material, the lifetime of the carriers, successful joint histories per volume and both reflected tests. Give each side only its own changing parts. Compare to relays that circulate existing material and to a field that aligns orientation while suppressing transmission. A finite density of reliable records with vanishing new entropy rate would favour a common inherited order over continual shared discovery.

## 11. Sources, checks and limits

[Ellison and colleagues](https://arxiv.org/abs/1107.2168) study information and reversibility in stationary processes (U353). [Munakata and Rosinberg](https://arxiv.org/abs/1401.0771) examine the effect of time delay on reversal for continuous feedback (U354). We work with discrete return paths and a specified reflection of slots. We use neither a Langevin approximation nor a conversion of lag asymmetry into heat.

[Dambre and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC3400147/) bound processing capacity for orthogonal input tasks and linear combinations of readout functions (U355, theorem 4). [Nayak](https://arxiv.org/abs/quant-ph/9904093) studies quantum random access codes (U135). Equation (1) uses a nested history, abstention and arbitrary decoding. [Salamatian, Cohen and Médard](https://arxiv.org/pdf/1601.06882) describe common information by the components of a support graph (U356, definition 2 and following discussion). We apply that structure to independent forward and reverse relays. The information identities and data processing used here are standard (U179). The comparison with [note 27](27-common-history.md) is instructive. Mirrored histories also pay an extensive correlation cost. Here the timing test predicts which offset could work and compares ongoing arrival with recirculation. We make no priority claim.

The [program](../experiments/return_times.py) enumerates all positive stationary transition weights for $R=4,6$, $L=R+2$ using integers and fractions. It checks the reflected flux of every edge, including all 65,536 input cases for the larger noisy exchange. The simultaneous rule with independent 1% errors fails on 51,808 of those edges. The delayed, independent and run rules have zero failures. The product example includes all 625 pairs of local policies with silence. Prospective coin enumeration checks all substitutions of the two inputs. Further checks enumerate overlapping words, terminal movies and masks, reduce the probability matrices by integer row operations and sum the reverse divergence over the full four-bit law at two decimal precisions. The [separate checks](../tools/verify.py) use closed counts, entropy differences and a second construction of the two comparisons. The [replay](../tools/replay.py) regenerates the [stored results](../experiments/return_times.json).

The lattice has a speed bound in slots per tick, no relativistic symmetry or derived conservation of physical energy. The exchanges preserve probability weights and information in the stated extended model. No Hamiltonian realization is claimed. The temporal and spatial bounds are conditional mathematics (E2) using established results (E3). Enumeration and arithmetic checks are E4. The predictions in section 9 are conditional on a proposed mechanism (E5). The foundation is E6. This work addresses the charter's L9 question. No new observations, outside replication or peer review are claimed.

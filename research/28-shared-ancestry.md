# Where could a common past come from if no beginning is specified?

**Research note 28 · 27 December 2026 · v0.2.0-alpha.28**

[Illustration](../figures/shared-ancestry.svg) · [Calculation](../experiments/shared_ancestry.py) · [Finite results](../experiments/shared_ancestry.json) · [Checks](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Imagine that all events in a universe can be traced to a common origin. Would two distant parts of that universe be able to find their shared past? Could they tell whether there was a beginning at all?

In one exact model with a million events and room for a thousand earlier entries per reader, **60.44%** of pairs have some earlier event in common. For an event picked uniformly before inspecting the pair, the chance of appearing in both lists is **0.02025%**. Even a shared entry need not reveal whether the chain of earlier events ends or closes into a loop. These are probabilities within a specified family of graphs, conditional on successful ordering and ideal storage.

## 1. A proposed foundation and what would defeat it · E6

**Candidate.** Suppose the basic objects are local physical alternatives, links along which changes can be compared and reversible operations on those alternatives. No location is identified as the beginning. Require a proposed predecessor of an event to be able to leave a consistent trace there. Perhaps histories permitting the most independently variable events will select a sparse geometry and a coherent temporal order.

Paths of compatible changes would supply relative distance and clocks. Patterns maintained through successive changes might act as matter. Where paths divide, an event might leave copies in separate bodies. Such copies could support agreement about outcomes of measurements. Feedback could let a structure act on its records, and continuity of those records might support a persistent self. We still need to explain why quantum alternatives have particular weights, what selects a single outcome and how any of these processes yield experience. Access to more records does not by itself define a higher-dimensional subject.

**Defeat test.** If local consistency fails to select a shared ancestry, or a selected ancestry fails to give separate observers accessible common records, the proposed explanation is incomplete. If the same records can also arise in a world with no first event, they cannot by themselves establish a beginning. We will also remove physical writing while preserving the visible records, and remove the preparation while preserving reversible propagation.

The [preceding study](27-common-history.md) gave the readers a line, an event address, a clock and an orientation. Here we remove that geometry and compare two histories without giving readers the names of any events. We assume a finite number $n\ge2$ of distinguishable vertices and **minimal connectivity**. Each candidate network is a tree on these vertices. Graph distance counts links. This is an assumption about possible dependencies. It is not a derivation of physical space, Lorentzian distance or a ban on loops in nature. We test the loop restriction explicitly.

The three principal results have different premises.

1. The number of tests of local consistency needed to keep a single origin likely grows as $\tfrac32\log_2 n$ in a specified ensemble. Counting all compatible microscopic assignments instead removes the preference entirely.
2. Even after selecting a single origin, a pair of uniformly sampled records needs a depth of order $\sqrt n$ to have an appreciable chance of overlap. At this scale a simple rule can recover a relative offset without shared names.
3. In the same model the probability of overlap nearly equals the statistical distinguishability of a particular open world and a particular cyclic world. The **observations** responsible for these two effects differ. We determine their intersection as well.

## 2. Can a local test select a beginning? · E2

### Two ways to count the same constraints

Take each labelled tree and each direction of its $n-1$ links with equal prior weight. Labels serve only to count distinct sites. An arrow is a proposed dependence. No ordering of the labels is used. Call a vertex with no incoming link a source. Let $S$ be their number and $k_v$ the incoming degree. Since the total incoming degree is $n-1$,

$$
D=\sum_v (k_v-1)_+ = S-1 .
\tag{1}
$$

Each vertex has a $b$-bit value $X_v$, initially independent and fair across vertices. One realization uses the bitwise difference modulo two of two independent local strings, retaining one input so the operation is reversible. This supplies local alternatives without a designated sender. It does assume a common alphabet and a distribution. At vertex $v$ a single proposed record $M_v$ must equal $X_u$ for **every** predecessor $u$.

**Measure A, test whether a record can exist.** Draw the $X$ values, then accept if any choice of records works. At a vertex with $k_v>0$ the $k_v$ proposed values must agree. The exact acceptance weight is

$$
w_A=2^{-bD}=z^{S-1},\qquad z=2^{-b}.
\tag{2}
$$

To count the independent constraints, split every vertex into an event variable and a record variable, retaining a link from $X_u$ to $M_v$ for each arrow. This bipartite graph is a forest. A cycle would project to a closed trail using distinct edges of a tree. In each nontrivial component with $a$ event variables and $c$ record variables, $a+c-1$ edges impose $a-1$ independent agreements among the events. Summing gives $D$. Thus a many-parent proposal can pass by accidental agreement. After selection, those formerly independent values are correlated.

**Measure B, count the physical records too.** Give all $M$ values independent fair priors as well. In the same forest all $n-1$ equalities are independent restrictions on the complete assignment. The probability of passing is $2^{-b(n-1)}$ for **every** oriented tree. Equivalently, counting the $2^{bS}$ choices of unused record values cancels the entire orientation preference of (2). This removal test extends the cancellation in [note 5](05-neutral-histories.md). A principle that favours compatibility must specify which variables are counted. Reversibility alone does not choose that measure.

**Measure C, demand robustness.** Require feasible records after every independent change to one proposed input, with affected records allowed to update. For $b\ge1$, indegree two or higher fails. Equation (1) then forces exactly one source and every arrow points away from it. On each tree there are $n$ such assignments among $2^{n-1}$. They give a uniformly random root. Our test thus recovers exactly the distribution of a rival that chose a first vertex uniformly and drew all arrows away from it at the start. These two explanations agree even with full knowledge of the resulting rooted graph. The test has effectively required unique parentage. On each accepted graph all event values can then vary independently. A device with separate slots for separate predecessors would pass for every orientation.

All these tests distinguish the *role* of a record from the role of an event. They do not derive the sign of physical time. To treat the two interpretations of all arrows symmetrically, mix (2) and its full reverse with equal weights. In the formulas below we work in the convention used by the trial. The mixture costs a common sign convention and permits a time-reflected explanation. It does not prove spontaneous selection of the same sign by isolated regions.

### Exact counting and a scale for global consistency

Use the joint weighting of trees and directions in (2). It may alter the distribution of tree shapes. Write $C_s$ for the number of oriented labelled trees with $s$ sources, and $G_n(z)=\sum_s C_s z^s$. At positive $z$,

$$
P(S=1)=\frac{n^{n-1}z}{G_n(z)},\qquad
G_n(z)=\sum_{j=0}^{n-1} A_j(z-1)^j ,
\tag{3}
$$

where $A_0=2^{n-1}n^{n-2}$ and, for $1\le j\le n-1$,

$$
A_j=\binom nj (n-j)^{j-1}(2n-j)^{n-j-1}.
$$

**Proof.** Expanding $z^S$ counts choices of $j$ nominated sources. Edges between nominees are impossible. Edges to the remaining vertices have one allowed direction and edges among the others have two. Apply the weighted matrix-tree theorem [U277](../evidence/sources/U.md#u277). In the Laplacian, differences within the two groups have eigenvalues $n-j$ and $2n-j$ with multiplicities $j-1$ and $n-j-1$. The remaining nonconstant vector, constant within each group, has eigenvalue $n$. Divide the product of nonzero eigenvalues by $n$ and choose the nominees. The one-source coefficient is $n$ times the Cayley count $n^{n-2}$.

The first competing coefficient has a geometric meaning. If $d$ denotes distance between two fixed distinct vertices of a uniform labelled tree, then

$$
\frac{C_2}{C_1}=\frac{n-1}{2}\,\mathbb E(d-1)
\ \sim\ \sqrt{\frac{\pi}{8}}\,n^{3/2}.
\tag{4}
$$

For two sources, (1) allows exactly one vertex with two incoming edges. Choose the two sources and any internal vertex on their connecting path. Both paths point into the chosen meeting place and all remaining branches point away from the path. This exhausts the possibilities. The distance asymptotic follows from (7) below.

**A matching scale bound.** Define $\lambda_n=z n^{3/2}$. If $\lambda_n\to\infty$, the probability of one source tends to zero by (4). If $\lambda_n\to0$, it tends to one. In the intermediate regime where $\lambda_n$ stays bounded away from zero and infinity, that probability stays bounded away from both zero and one.

For the remaining direction of the proof, mark one actual source $a$ and regard its undirected tree as rooted there. Mark every edge pointing back toward $a$. Each connected group of marked edges is the union of upward paths starting at its bottom leaves, which are precisely the additional sources. No marked edge reaches $a$. Each additional source $v$ has at most $d(a,v)-1$ possible upper endpoints. Counting all subsets and endpoint choices overcounts admissible orientations. Each orientation is counted for at least one choice of $a$. Divide by the one-source count and apply $1+x\le e^x$ followed by Jensen's inequality over the other vertices,

$$
1+\frac{C_2}{C_1}z
\ \le\ \frac{G_n(z)}{n^{n-1}z}
\ \le\ \mathbb E_{T,a}\prod_{v\ne a}[1+z(d(a,v)-1)]
\ \le\ \mathbb E\exp\{z(n-1)(d-1)\}.
\tag{5}
$$

The Gaussian tail bound following (7) bounds the right-hand side uniformly for bounded $\lambda_n$ and makes it tend to one when $\lambda_n\to0$. Thus the transition scale is $b=\tfrac32\log_2 n+O(1)$. This locates a window. It does not assert a limiting probability of one half at the center.

| Vertices | Bits at the center of the window | One source at that value | One source with four more bits |
|---:|---:|---:|---:|
| 16 | 6 | 72.22% | 97.87% |
| 64 | 9 | 63.29% | 97.04% |
| 256 | 12 | 58.99% | 96.61% |
| 1,024 | 15 | 56.90% | 96.39% |

Equation (3) gives each entry with integer arithmetic. The bits here count independent components of the **local test**. They do not represent cosmological entropy or a measured energy.

### Could a typical pair still have a common ancestor at fixed cost?

A globally perfect tree may be too strict. Allow two distinct uniformly sampled sites to have any common ancestor, including one of the sites. For every fixed $0<z\le1$, even this probability tends to zero in the joint ensemble.

On a path of length $m$ a common ancestor is possible exactly when the arrows point outward from some path vertex. The path has $m+1$ successful assignments. With the tree and every other direction fixed, reversing one edge changes $S$ by at most one. Either direction therefore has conditional probability at most $1/(1+z)$, including after averaging over any unrevealed directions. The conditional probability of a successful path is at most $(m+1)(1+z)^{-m}$.

We need to check that the weighting has not made typical paths short. Condition on the presence of any specified simple path ending at $v$, allowing a path of length zero. For each neighbour $w$ of $v$ outside this path, cut the edge and reattach $w$ to any vertex on the $v$ side. Preserve its direction relative to $w$. This preserves the specified path. If there are $k$ such neighbours, at least $n(k-1)$ reattachments are available since the detached branches are disjoint. For each resulting tree and choice of $w$, the reattached edge is the first edge from $w$ toward $v$, so there are at most $n$ preimages with their choices. The weight ratio is at most $1/z$. Summation gives $\mathbb E k\le1+1/z$. Extending paths and summing conditionally, the expected number at distance $m$ is at most $(1+1/z)^m$. Hence for any positive integer $K$,

$$
P(\text{common ancestor})\le
\frac{\sum_{m=1}^K(1+1/z)^m}{n-1}
+\sup_{m>K}(m+1)(1+z)^{-m}.
\tag{6}
$$

First take $n$ large and then $K$ large. This result is for **fixed** finite test strength. It does not locate the pairwise transition for varying $z$. Nor does it apply to all geometries or to a rule with independent records for every incoming link.

## 3. From a common origin to two usable histories · E2

Give the candidate its most favourable geometry. From this point onward use the hard single-source ensemble C. Draw a uniform labelled tree, a uniform independent root $R$, and two uniform distinct readers $U,V$, allowing either to be the root. An earlier vertex is found by moving along the unique path toward $R$. Each reader stores its first $L$ **strictly earlier** values, stopping if the root is reached. The present vertex never counts as its own record. The readers need not occupy the same generation. We sample a pair of entries in a history, without assuming that a physical meeting is available. The provision of this archive will be challenged in Section 5.

### A three-vertex count

For $1\le m<n$ put $t_m=\prod_{i=2}^m(1-i/n)$, with $t_1=1$ and $t_m=0$ for $m\ge n$. The distance $d$ between the two readers satisfies

$$
P(d=m)=\frac{m+1}{n}t_m,\qquad P(d\ge m)=t_m .
\tag{7}
$$

Choose the ordered intermediate vertices of the path in $(n-2)_{m-1}$ ways, where $(x)_r$ is a falling factorial. A fixed connected pattern of $m$ edges extends to $(m+1)n^{n-m-2}$ trees [U277](../evidence/sources/U.md#u277). To see this, contract the pattern into one vertex of weight $m+1$, assigning weight one elsewhere. Each incident edge has as many possible endpoints as that vertex's weight. Summing products of weights through the Prüfer sequence gives the product of vertex weights times the sum of weights to the power of the number of contracted vertices minus two. For a spanning pattern there is one completion. Divide by $n^{n-2}$ and telescope $t_m-t_{m+1}$. Compare [note 10](10-moving-relations.md) and [U278](../evidence/sources/U.md#u278).

The inequality $\log(1-x)\le-x$ gives $t_m\le\exp[-(m(m+1)-2)/(2n)]$. At $m/\sqrt n\to x$ with $m\ge1$, the quadratic remainder in the logarithm sum is $O(m^3/n^2)$ for bounded $x$. Thus $t_m\to e^{-x^2/2}$ and $\mathbb E d/\sqrt n\to\sqrt{\pi/2}$ by the tail sum. This bound also controls every fixed exponential moment of $d/\sqrt n$ used in (5).

Let $W$ be where the root path first hits the $U,V$ path. Let $j,k$ be its distances from $U,V$, respectively, and $H$ its distance from $R$. Then $W$ is their most recent common ancestor if the present sites are included. For $j,k\ge0$, $m=j+k\ge1$ and $r\ge0$,

$$
\boxed{\displaystyle P(j,k,H\ge r)=\frac{t_{j+k+r}}{n}.}
\tag{8}
$$

Indeed, conditional on a specified path, a particular attachment point and an extra arm of length $\ell$ have probability

$$
\frac1n\,\frac{(n-m-1)_\ell}{n^\ell}\frac{m+\ell+1}{m+1}.
$$

This chooses the extra vertices in order, uses the ratio of the two completion counts and requires the final vertex to be the independent root. At $\ell=0$ the attachment point is the root. Put $g_\ell=(n-m-1)_\ell/n^\ell$, zero beyond the available vertices. Since $g_\ell-g_{\ell+1}=(m+\ell+1)g_\ell/n$, summing from $r$ and multiplying by (7) gives (8).

### How much of the past overlaps?

Let $C_L$ count distinct earlier vertices present on both lists, whether or not the readers recognize them. For $1\le h\le L$,

$$
\boxed{\displaystyle
P(C_L\ge h)=\frac1n\left[
\sum_{j,k=1}^{L-h+1} t_{j+k+h-1}
+2\sum_{m=1}^{L-h}t_{m+h}
\right].}
\tag{9}
$$

When $j,k>0$ the common part starts at $W$. To obtain $h$ entries we need $H\ge h-1$ and $\max(j,k)+h-1\le L$. If either distance is zero, $W$ is a reader. Exclude it and begin one step earlier, requiring $H\ge h$ and $m+h\le L$. Equation (8) gives the two terms. This handles both comparisons along a lineage and pairs on separate branches.

With $L/\sqrt n\to a$ and $h/\sqrt n\to c$, $0\le c\le a<\infty$, the sum converges to

$$
\int_0^{a-c}\int_0^{a-c}\exp[-(x+y+c)^2/2]\,dx\,dy .
\tag{10}
$$

This follows by the same logarithm expansion, uniformly over the bounded rescaled square. The second term vanishes. For $h=1$, the overlap probability vanishes for $L=o(\sqrt n)$, is strictly between zero and one at any finite $a>0$, and tends to one for $L/\sqrt n\to\infty$ by monotonicity and the integral over the positive quadrant. At $L\sim\sqrt n$ even a shared segment of length $c\sqrt n$ for $0<c<1$ retains positive probability.

For an independent uniformly selected event $E$ the probability that both remember *that particular event* is

$$
P(E\text{ on both lists})=\mathbb E C_L/n
=\frac1n\sum_{h=1}^L P(C_L\ge h).
\tag{11}
$$

This is at most $L/n$ and also at most the expected depth of one reader divided by $n$, hence $O(n^{-1/2})$ even with unlimited archives. Choosing a typical observer pair and searching for a shared event answers a different question from choosing an event first.

| Events $n$ | Earlier slots $L$ | At least one shared | Mean shared entries | One preselected event on both | Shared and both lists full |
|---:|---:|---:|---:|---:|---:|
| 10,000 | 10 | 1.1723% | 0.0472 | 0.000472% | 1.1622% |
| 10,000 | 100 | 61.1736% | 20.94 | 0.209385% | 26.1842% |
| 10,000 | 200 | 95.9260% | 54.80 | 0.547983% | 4.0799% |
| 1,000,000 | 100 | 1.0138% | 0.3463 | 0.0000346% | 1.0053% |
| 1,000,000 | 500 | 21.8031% | 36.75 | 0.003675% | 17.6821% |
| 1,000,000 | 1,000 | 60.4437% | 202.52 | 0.020252% | 26.1151% |

![An open tree and a loop give identical full lists to two readers. In larger trees, more memory raises the probability of overlap but a particular event is rarely shared.](../figures/shared-ancestry.svg)

### Recognizing a shared event without event names

Grant a comparison of the two ordered lists, each containing independent uniform $q$-ary vertex values copied faithfully. Independence is between distinct vertices. An event's two copies are identical. A list starts with the most recent earlier value. Compare every pair of contiguous blocks of length $h$, in that order. For a match, propose the two **oldest** entries of the blocks as the common event. A match between actual common entries exists whenever $C_L\ge h$.

If the proposed endpoints are distinct, then every matched pair of positions has distinct underlying vertices. A coincidence earlier in the comparison, scanning from recent to older entries, would have forced all remaining pairs to coincide. The $h$ comparisons form a forest of equalities. To prove this, direct each comparison from the first list to the second. Every vertex occurs at most once per list, so any undirected cycle would also be directed. If corresponding depths differ, every step changes root depth by the same nonzero amount, excluding a cycle. If depths agree, the edges between distinct vertices at a given depth form a single pair at most. Thus a false endpoint passes all $h$ tests with probability $q^{-h}$.

The probability of **any** false endpoint is at most $L^2 q^{-h}$ by a union bound. For true matches, the lag difference of the endpoints equals the difference of the readers' depths in a fixed subtraction order. Report this offset only if there is a match and all matching offsets agree. The probability of a correct offset is at least $P(C_L\ge h)-L^2 q^{-h}$. This identifies a relative generation count. It need not identify the most recent common vertex, an absolute date or a duration in seconds.

With $n=10^6$, $L=1,000$, $h=16$ and $q=16$, the probability of sufficient overlap is about 58.6613%. The false endpoint bound is below $5.43\times10^{-14}$. These small error odds require independent values and perfect copying. Repeated patterns defeat them. On a six-vertex binary example with overlapping lists of lengths four and five, all 64 assignments have a false endpoint for $h=1$. For $h=3$ the rule returns 44 correct offsets and 20 abstentions. These small counts are exhaustive for the specified example.

The alphabet is a separate choice from the strength $b$ of the test in (2). The readers must share the meaning of symbols and a convention for reading a list. A meeting, physical comparison or message of up to $L\lceil\log_2 q\rceil$ data bits plus a length description suffices to bring the lists together at one side. If such contact were a physical signal, the minimal tree of dependencies might itself change. The model does not supply that channel, the apparatus or a way of choosing a comparison partner. No independence after conditioning on accidental agreements in the soft model has been used.

## 4. Can the records establish that time began? · E2

**A rival with no first vertex.** Take the same tree, values and root. Give the root a predecessor chosen uniformly from all vertices. Following predecessors now reaches a directed cycle. A self-loop and a two-step return are allowed. The full graph has changed. This is an alternative law of dependencies with one extra link. It is neither a uniform random mapping [U282](../evidence/sources/U.md#u282) nor a solution of a gravitational theory with closed timelike curves.

The open world stops at the root. The cyclic world continues following predecessors for exactly $L$ steps, including repeats. Show an analyst both anonymous words and their lengths. The analyst knows the rules, has no root flag and cannot inspect unseen vertices. Write $\Delta_L$ for total variation distance between these two report distributions.

**Exact discrimination.** Coupling the two worlds as above makes the words identical whenever both open lists reach length $L$. Otherwise the open pair contains at least one short list, impossible in the cyclic world. The coupling upper bound and the short-list lower bound coincide. Thus $\Delta_L=P(\text{at least one short list})$ under the open law. For equal prior odds the best success probability is $(1+\Delta_L)/2$. The conclusion holds even if the closing vertex follows a different rule, as long as existing entries are preserved and the cyclic lists have full length.

There is a finite identity linking this distinguishability to the overlap calculation,

$$
\boxed{\displaystyle
\Delta_L-P(C_L\ge1)=\frac{2-\sum_{m=L+1}^{2L}t_m}{n}.}
\tag{12}
$$

**Proof.** At fixed $j,k$ a short list occurs when $H+\min(j,k)<L$. Group by $i=\min(j,k)$. At $i=0$ there are two choices for every $m\ge1$, giving $2\sum_{m=1}^{L}t_m$ after telescoping (8) and multiplying by $n$. For $1\le i<L$ there is one choice at $m=2i$ and two at every larger $m$. Their contribution is $t_{2i}+2\sum_{m=2i+1}^{L+i-1}t_m+t_{L+i}$. Group like terms to obtain

$$
n\Delta_L=\sum_{m=1}^{L}(m+1)t_m
+\sum_{m=L+1}^{2L}(2L-m)t_m .
$$

For $h=1$ the first sum in (9) counts pairs along diagonals, with multiplicity $m-1$ until $m=L+1$, then $2L+1-m$. Adding its second sum gives coefficients $m+1$ for $2\le m\le L$ and $2L+1-m$ for $L+1\le m\le2L$. This proves (12). Since $\sum_m t_m=\mathbb E d$, the absolute difference is $O(n^{-1/2})$ uniformly in $L$.

**The same frequency need not refer to the same trials.** The probability of a common entry and two full lists is

$$
\frac1n\left[\sum_{i=1}^L(2i-1)t_{L+i}
+2\sum_{i=1}^{L-1}t_{L+i}\right].
\tag{13}
$$

Group the strictly positive distances by their maximum $i$. There are $2i-1$ choices and the full-length condition is $H\ge L-\min(j,k)$. This makes the index in (8) equal to $L+i$. If one distance vanishes, require the other at most $L-1$ so that a strictly earlier event is shared. This gives the second sum. In the million-event example at depth 1,000, $\Delta_L=0.604099\ldots$ and (13) gives $0.261151\ldots$. In that latter fraction the open and coupled cyclic worlds display the very same shared entries. This is pointwise agreement under the coupling. It does not imply that the two hypotheses assign equal posterior odds to every full pair.

A different test, allowing access to the topology, could distinguish the worlds. For example, following a predecessor far enough reveals either termination or a repeat if vertex identity is physically distinguishable. Conversely, for a fixed pair the history-length test is spoiled if a recorder can run out of space or erase old entries without a known rule. The numerical identity is specific to this comparison and sampling measure.

## 5. What would have to write the records?

### A reversible implementation and its price · E2

So far a list has meant a mathematical path. Supply a physical register $B_{v,0}=X_v$ at each vertex and one target register $B_{v,h}$ for every available lag $1\le h\le\min(L,d(v,R))$. Each holds a bit or several independently processed bits. The arrival order of the entries is encoded by the supplied slot index. With $p(v)$ denoting the predecessor, apply layers $h=1,\ldots,L$,

$$
B_{v,h}\ \longleftarrow\ B_{v,h}\oplus B_{p(v),h-1}.
\tag{14}
$$

The same update works on the closed graph with all $L$ targets present, including on a cycle. Edges point between **different register layers**, so cyclic dependencies of the graph cause no circularity in this circuit. Every layer is an involution. Its gates commute even when a control is shared. A high-degree vertex can require many sequential operations on real hardware, so counting layers alone gives no physical speed. Running the layers in reverse order restores every bit. This construction implements the path lists with laboratory steps. It does not produce a causal time machine.

For zero targets the two displays at vertices 3 and 6 of a seven-vertex example both contain the value at vertex 1. The parent list in order from 0 to 6 is $(\varnothing,0,1,2,1,4,5)$ with $L=3$. Their relevant lags are two and three. In every one of 128 input strings both records are correct and both change when the event at vertex 1 is toggled.

**Remove writing.** A disconnected replay can start with the same final visible lists and leave them untouched. It reproduces every passive report. Changing the original event in that rival leaves both reports unchanged. Reversing the live circuit erases the prepared copies back into blank targets. No irreversible step has been derived.

**Remove preparation.** For fixed input events the map on all targets is bijective. With independent fair targets its entire output is uniform independently of the event values. In the example, all 16,384 target patterns transmitted the effect of a controlled toggle to both specified slots. Only 4,096 recorded the right value on both sides for both settings. A detector of change alone would miss this failure.

For the exact construction with $w$ bits per entry let $A=\sum_v\min(L,d(v,R))$. All $wA$ initially blank bits specify a fraction $2^{-wA}$ of uniform configurations. On the open ensemble,

$$
\frac{\mathbb E A}{n}=\frac{n-1}{n}\sum_{h=1}^L t_h .
\tag{15}
$$

This uses the chance of a nonroot vertex and the distance tails in (7). At one million vertices and $L=1,000$, the mean is about 855.20 entries per vertex. With four bits per entry this costs about 3.42 billion bits of initial specification for the whole graph. The count excludes the routing, slot ordering, control and ability to recognize a missing entry. It measures a probability deficit against a given reference. It is neither a heat estimate nor a lower bound for every conceivable memory. Having all these registers ready is a substantial boundary condition.

### What survives ordinary errors? · E2

To avoid making everything depend on exact copying, replace the blanks by independent bits equal to one with probability $p\in[0,1/2]$. Use the open tree. A slot at lag $h$ contains its ancestor's bit plus the parity of $h$ target errors. For a fixed reader the paths for two different lags use disjoint target coordinates and different independent event bits. In particular, even if a reader knows the correct address and can inspect its entire list, the optimal probability of inferring that one fair bit is

$$
P_h=\frac{1+(1-2p)^h}{2}.
\tag{16}
$$

Independence multiplies the mean sign of the errors. The other entries contain no further evidence for this bit under these premises. The two readers' errors can be correlated with one another on a common part of their paths. These errors refer to independent initial target values, even when subsequent propagation is exactly reversible. We do not multiply their individual success probabilities.

For a concrete standard require $P_h\ge3/4$ for **each** reader. Let $K$ be the largest eligible lag at most $L$, or zero if none qualifies. The probability that a pair has at least one common earlier event meeting this reliability criterion is exactly $P(C_K\ge1)$ from (9), taking $C_0=0$. This is an availability test with known addresses. It grants the readers more information than the anonymous matching test. Its probability is not the fraction of correct guesses in a single realization.

| Initial error probability per target | Usable depth $K$ out of 1,000 | Pairs with a common event meeting the standard, $n=10^6$ |
|---:|---:|---:|
| 0 | 1,000 | 60.4437% |
| 1/3,000 | 1,000 | 60.4437% |
| 1/1,000 | 346 | 11.2399% |
| 1/100 | 34 | 0.1221% |
| 1/10 | 3 | 0.0013% |
| 1/2 | 0 | 0% |

With fixed $p>0$ the usable depth stays bounded, however large the archives become. To keep positive limiting availability in this uncoded model, $L$ must be at least of order $\sqrt n$ and $p=O(n^{-1/2})$ is necessary. Indeed $(1-2p)^h\le e^{-2ph}$, and (9) tends to zero if $K=o(\sqrt n)$. Conversely if $L\ge c\sqrt n$ for fixed $c>0$ and $p\le C/\sqrt n$ for fixed $C$, a sufficiently small fixed multiple of $\sqrt n$ is eligible for large $n$ by (16). Equation (10) gives a positive lower limit. The argument extends to any fixed accuracy strictly between one half and one. Under this repair the entropy deficit per binary target is $1-h_2(p)$ bits, tending to one, where $h_2$ is binary entropy. Coding, repair and communicating readers are genuine alternatives. They require their own resources.

### A quantum control · E2 under the usual quantum postulates

Promote (14) to controlled bit flips in the computational basis. Let one event be in a coherent superposition of zero and one, with other events fixed in that basis. The conditional permutations of the targets for the two alternatives differ by a nonzero translation whenever the event has at least one child and $L\ge1$. In particular the first target of each child changes. For target state $\rho$, the factor multiplying the event's off-diagonal element after tracing out the targets is $\operatorname{tr}(U_0\rho U_1^\dagger)$, where $U_x$ is the conditional circuit.

| Available target state | Remaining coherence factor for a parent | Evidence of the label in the targets |
|---|---:|---|
| All zero | 0 | One affected target suffices |
| Maximally mixed | 0 | Both conditional states are the same |
| Product of equal positive superpositions | 1 | Both conditional states are the same |

With zero targets the two output vectors are orthogonal. In the second case the relative permutation has no fixed point, so its trace vanishes while it preserves the uniform mixture. In the third case every permutation preserves the equal superposition. The finite example checks both permutations on every target string. Access to an external purification of a mixture is outside this comparison. These operations copy a distinguished classical label. They cannot make two copies of an arbitrary unknown quantum state.

For an event sampled uniformly in the open tree the probability of having any child is

$$
1-(1-1/n)^{n-1}\longrightarrow 1-e^{-1}.
\tag{17}
$$

A vertex has no children exactly when it is a nonroot leaf. It is absent from a uniform Prüfer sequence of length $n-2$ with probability $(1-1/n)^{n-2}$ and is independently a nonroot with probability $1-1/n$. Thus the same fraction of sampled events can lose their local coherence under either of the first two preparations, even though the mixed targets contain **zero** information about which label was used. This is also distinct from (11), which tests two particular readers. See the broader discussions of imperfect environments [U126](../evidence/sources/U.md#u126) and decoherence mechanisms [U173](../evidence/sources/U.md#u173). No quantum outcome selection follows.

## 6. What the tests can establish

**Mathematical checks · E2/E4.** [The generator](../experiments/shared_ancestry.py) uses only the Python standard library. Run `python3 experiments/shared_ancestry.py` and compare the result with [the stored integers](../experiments/shared_ancestry.json). It enumerates all Prüfer strings and all orientations through $n=6$. For six vertices the 41,472 orientations give source counts 7,776, 21,960, 10,800, 930 and 6 for one through five sources. The fixed pair has a common ancestor in 30,144 orientations, counting a reader as an ancestor here as in (6). These totals test the graph law before adding any stored history.

All 7,776 rooted six-vertex trees are also checked at every depth one through five with strict lists. The four-vertex comparison enumerates both binary word distributions including all closing choices at three depths. It computes their total variation by summing the positive differences of integer counts. For length two the result is $3712/4096$. The large examples use integer polynomial evaluation and exact rational sums. Geometry metrics and probabilities in the weighting tables are stored as floors after multiplication by $10^{12}$. A stored zero there can represent a tiny positive value. The paper rounds for display.

The [separate verifier](../tools/verify.py) compares the two-source coefficient with the distance law, checks the short-list identity and recomputes mean overlap through its increments. To see the latter check, extend both lists from length $u-1$ to $u$. At most one common entry is added. For positive arm lengths with larger value $s\le u$ and smaller value $i$, this happens if $H\ge u-s$. Its weight is $t_{u+i}/n$ by (8). For a zero arm require $s<u$. The expected increment is therefore

$$
\frac{2(u-1)t_u+\sum_{i=1}^u[2(u-i)+1]t_{u+i}}{n}.
$$

The reader on the longer arm must reach the new lag, while the other may already have reached the root. Requiring two full lists would give the different, smaller quantity (13). These second calculations are internal checks. No empirical observations entered them.

**Prior work and limits of novelty.** Labelled tree counts, extensions of forests and distance statistics are classical [U151](../evidence/sources/U.md#u151), [U277](../evidence/sources/U.md#u277), [U278](../evidence/sources/U.md#u278). Reduced random trees and square-root scaling have an established theory [U279](../evidence/sources/U.md#u279). Ancestor maps and local limits of rerooted trees provide other ways to think about an apparently endless past [U280](../evidence/sources/U.md#u280), [U281](../evidence/sources/U.md#u281). A fixed neighbourhood and the relation between two distant vertices pose different questions. Broadcasting on trees [U153](../evidence/sources/U.md#u153) includes reconstruction using a whole generation. We restrict the available data to the lists of two vertices. The source weighting, archive comparison and loop test have been derived here for these premises. No priority claim is made.

**What could overturn the result? · E5.** A configuration escaping the marked-path count in (5), a nonvanishing chance of a distant common ancestor at fixed $z$ in this ensemble, or a coupling failure on two full unchanged words would directly challenge the mathematical conclusions. For a physical test of (14), independently measure target bias, unintended communication, layer order and correlated errors. Compare one-bit accuracy at increasing depths with (16), while toggling the source independently of the initial targets. Measure residual coherence and conditional distinguishability separately. Failures could reveal a different circuit or correlated errors. No experiment was conducted. Existing observations do not establish a uniform labelled tree law for the universe.

## 7. Consequences for the proposed foundation

| Direction | What survives | What remains unresolved |
|---|---|---|
| Underlying structure and dimensions | A sparsity assumption and a constraint on independent changes give an exact distribution of common ancestry. | Minimal connectivity is imposed. The distance scale is a property of a dependency graph. No three-dimensional metric or relativistic propagation has been derived. |
| Time | Ordered shared entries can give a relative generation offset. The loop comparison quantifies how much evidence the records carry for a beginning. | Equal link durations, thermodynamic orientation and a global time coordinate are absent. The successful circuit uses ordered layers and prepared targets. |
| Quantum measurement | Coherence loss, existence of a readable trace and access by two particular readers have different tests. | The basis, gates and quantum state rule are supplied. Neither unique outcomes nor a role for conscious collapse follows. |
| Conscious experience | A bound on information available to an explicitly restricted physical reader is available. | Matching the logs says nothing about how many experiences occurred or why any occurred. |
| Self and memory | Two histories can have a long common part even when they now belong to different sites. | Persistence of a material body through repair, identity and the individuation of subjects need independent mechanisms. |
| Higher dimensions and access | Joint inspection, a longer list and an external view of the graph can lead to different inferences. | Enlarging an accessible data set does not produce an extra spatial dimension or show that a higher subject exists. |
| Agency and the future | Changing an event distinguishes the live circuit from passive replay. | The change is supplied by the test. No autonomous decision or free choice has been derived. |
| Ontology | Selecting histories by robustness can reproduce exactly the law obtained by placing a first vertex in advance. | A different measure removes the selection. Coupled open and cyclic histories can show the same finite records. Which, if either, is physically realized is open. |

**Three judgments.** The mathematical connection between overlap, memory depth and evidence for a beginning is precise. A reversible mechanism gives readable records only with additional resources in the tested implementation. A single ontology of matter, time and experience remains unsupported. The strongest version of the candidate fails.

**Next decisive comparison · E6.** Allow multiple incoming causes and redundant routes. Ask whether the same autonomous interaction that stabilizes a material region can preserve a growing common history under disturbances at a fixed positive rate. Charge the preparation, renewal and disposal of damaged records. Test whether an internal comparison can identify a new common event when the proposed first vertex, the storage order and an external controller are all withheld. Compare with a cyclic replay and the time reverse at equal preparation cost. A physical asymmetry in sustained access would change the verdict more than another example of agreement.

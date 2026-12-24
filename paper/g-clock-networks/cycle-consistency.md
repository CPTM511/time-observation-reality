# Why consistent cycles can fail to fit together

**Mathematical appendix G1, · H02, H08, H17, · E2 prove, E4 constructs the verification of · and [European optical clock re-analysis](european-network.md).**

Four clocks are sufficient to indicate the problem. A and B are always on, C is on only the front half, and D is on only the back half. All clocks share a common time in the middle. Two open clocks are compared each time, and only the average of each pair is retained in the records. Even if **Each simple cycle.** of a triangle, a quadrilateral, is checked, the minimum clock rate change rate required to interpret all data can be underestimated by several times as much as possible. The issue lies in the order of quantifiers between "each cycle has a explanation" and "there exists an explanation that accounts for all cycles."

The following provides necessary and sufficient joint testing, as well as the classification of how much the sequential loop method may deviate. The time-average of relative frequency or other linear differences. If readings are available on a time-by-time basis, the problem of identification changes, as reflected in section VI.

## Models and permissible interpretations

$G=(V,E)$ is a finite, connected, undirected, simple graph, with each edge assigned a directional label. If $e=(i,j)$ records $x_i-x_j$, then the $e$ th row of the association matrix $B$ is $+1,-1$ at $i,j$. $t_0<\cdots<t_n$ is the given common coordinate time, $\Delta t_k=t_{k+1}-t_k$. Normalized non-negative weights $w_{e,k}$ represent the actual time window for edge $e$. Only knows

$$
y_e=\sum_{k=0}^n w_{e,k}(Bx(t_k))_e+\eta_e,\qquad
 |\eta_e|\le\delta_e,\qquad
 |x_v(t_{k+1})-x_v(t_k)|\le L\Delta t_k .\tag{1}
$$

$x_v$ is an effective time dilation offset, allowing for the inclusion of real frequency shifts and node instrument effects. $L$ constrains the rate of change for each node, with initial values not restricted, and the discrete history can be segmented and extended linearly. It does not restrict observable operations outside of the simultaneous time. If $x$ is a fractional frequency shift, then $L$ has units of fractional frequency shift per unit time. If additional requirements such as zero-mean specific norms, dynamic equations, sparsity, random spectra, or correlated errors are imposed, the conclusion must be re-evaluated. Is **Existence**, a basis element, consistent with the boundary? Specifically, adding any common function to each clock simultaneously does not affect the frequency difference, but does alter the $L$ of a representative element.

Remember $L_{\rm all}$ is the smallest $L$ to explain the whole side, and it is not possible to take it infinity. Let $L_{\rm one}$ be the minimum value obtained by fitting each simple cycle separately, and set to zero if no cycle is present. Each loop can be solved with a different node history. Obviously $L_{\rm all}\ge L_{\rm one}$.

## For all closed loops, the necessary and sufficient condition

Let $F_e(k)=\sum_{\ell\le k}w_{e,\ell}$ and $F(k)$ be the corresponding diagonal matrices. Circulation is any real-valued vector satisfying $B^\top z=0$, with components that can be positive or negative. A single directed cycle has $+1$ when the edge directions are the same, and $-1$ when they are opposite. Definitions

$$
D(z)=\sum_{k=0}^{n-1}\Delta t_k\|B^\top F(k)z\|_1,\qquad
 E(z)=\sum_e\delta_e|z_e| .
$$

**Title G.1.**: When $L$ is given, (1) is feasible if and only if **For each closed loop**.

$$
|z^\top y|\le L D(z)+E(z).\tag{2}
$$

And so...

$$
L_{\rm all}=\sup_{B^\top z=0}\frac{(|z^\top y|-E(z))_+}{D(z)} .\tag{3}
$$

Zero denominator: if the numerator is also zero, it contributes zero; if it is strictly positive, it contributes infinity. If the node limits are different, the absolute value term of $L$ should be placed before each node.

Set **Prove it.** $d_k=x(t_k)-x(t_{k+1})$. By reversing the summation.

$$
y=Bx(t_n)+\sum_{k<n} F(k)B d_k+\eta .
$$

Gives $L$, the right-hand desirable value to form the sum of linear subspace symmetry with the centre of the tight contour, closed and strong. The upper limit of $z$ is finite only when $B^\top z=0$ is finite. At this point, each $d_{v,k}$ and $\eta_e$ can take the value that maximizes their contribution, and the support function is exactly $LD(z)+E(z)$. Violation of the form (2) immediately excludes feasibility. If $y$ is not in the set, then the finite-dimensional strict separation theorem yields a direction with finite support, exactly the direction that violates the equation (2). Therefore, the condition is sufficient. Find the lower bound of $L$ in the expression (3). Proof.

**Single loop.** command $C$ is a single simple ring, with $c$ for directed edge vector. The system's own circulation space has only one dimension. Each ring top $v$ has one in and two sides $e_v^-,e_v^+$, so

$$
D(c)=\sum_{v\in C} W_1(w_{e_v^-},w_{e_v^+}),\quad
 W_1(p,q)=\sum_{k<n}\Delta t_k|F_p(k)-F_q(k)|.
$$

This is the minimum average time difference for transporting a unit probability distribution on a one-dimensional time axis. Each segment must transport at least the cumulative mass imbalance on both sides, and matching from left to right in chronological order will simultaneously achieve the lower bound for each segment. Only this discrete formula is required. It explains why different seconds on the same day may still result in systematic differences.

**When do you average all the closed rings?** requires that any time-varying clock rate produces a static node difference without error, and that all edges of each simple cycle must be assigned the same time weight, with this condition being sufficient. The necessity can be expressed as a single pulse at a specific node and time, allowing the difference in weights on the two edges to be observed. sufficiency is obtained from the Circumsole over time and from simple span circulation. The bridge is unconstrained. If only polynomial terms in time are allowed up to degree $p$, and each cycle requires equal scalar-valued matrices of order up to $p$, then the necessity is obtained by successive substitution of monomials. If all clock rates are constant, any normalization weight will automatically be satisfied.

(2) is not required to be additional data. The key is to select the original readings as an appropriate linear combination. Although a single ring can form the entire magnetic field space, $D$ may decrease due to cancellation during superposition at a common node. The verification of individual simple loops is not sufficient.

## III. Complete Classification of Errors in the Closed-loop Method

**Title G.2.**, for a fixed graph, asks whether there exists a finite constant $K$ such that if $L_{\rm one}$ is finite, then $L_{\rm all}\le K L_{\rm one}$ holds. Any arbitrary sampling distribution, observation values, and non-negative per-edge error bounds are permitted.

1. If there is no cycle, then both the smallest values are zero, and any static node difference can be propagated along the tree.
2. If there is a cycle in the graph and each edge is contained in at most one simple cycle (a cactus graph), then construct an auxiliary bipartite graph. One side contains all the cycles, and the other side contains all the original vertices of these cycles, with an edge connecting each vertex to its corresponding vertex on the same cycle. Ignore the bridge. This figure is a forest. Let $r$ be the maximum number of ring nodes passed through in a simple path. Optimal constant **$r$**. Specifically, when any two cycles share no common vertex, the cyclic inspection is equivalent to a combined inspection. Only two loops connected to a single public clock may differ by a factor of two.
3. In all other cases, any finite $K$ will fail. Even if the requirement that $L_{\rm all}$ is finite, each clock operates within a single continuous interval, and the ratio is always equal, **All clocks have a common starting time.** remains without an upper bound.

The equality in the second term can also be achieved under the strict sampling restrictions specified in the third term. The worst-case multiplicative factor applies to the given graph, unknown measurement values, and unknown window. The actual multipliers of the fixed data set should be extrapolated.

### 3.1 The proof of finite multiple.

If an edge is shared by two different simple cycles, and a segment is taken along the second cycle, leaving the first cycle and returning for the first time, this segment forms a path with two arcs connecting the same endpoints on the first cycle, and these three paths are non-intersecting in the interior. Abbreviated $\theta$ subgraph. Conversely, three such paths immediately yield two cycles that are common to both. If there is no $\theta$, then any two cycles intersect in at most one vertex. A biconnected graph that contains a cycle must contain the shortest cycle. Take, for each original cycle, a segment of the arc connecting two adjacent vertices on that cycle and connect them end to end. An adjacent ring cannot have another overlapping destruction path; otherwise, a shorter cycle would be found in the bipartite graph. This leads to a contradiction using a new simple cycle formed from a given original cycle. Therefore, this figure is a forest.

Select a direction $c_j$ from each simple cycle. No two edges intersect, and any closed loop is uniquely expressed as $z=\sum_j\alpha_jc_j$. Repeatedly take the ring in the non-zero flow direction and subtract the minimum flow on the ring to prove Zhang's theorem. The flow rate of the bridge is zero. $E(z)=\sum_j|\alpha_j|E(c_j)$ at this time. Each ring is individually feasible.

$$
|z^\top y|\le E(z)+L_{\rm one}\sum_j|\alpha_j|D(c_j).
$$

Fixed time interval $k$, a symbol flow is placed on each vertex of the loop – in the auxiliary forest.
$f_{jv}=\alpha_j[B^\top F(k)c_j]_v$ is positive, from the ring node to the original vertex. At each loop node, the flow is conserved, since $B\mathbf1=0$. The net inflow at the vertex is $g_v=[B^\top F(k)z]_v$. Reverse the negative current and decompose it into a positive current path from source to sink within the forest. Specifically, extend each positive flow edge to a source with net outflow and a sink with net inflow, subtract the minimum of the source, sink, and residual flow along the path, and repeat this process. Due to the absence of cycles, there is no residual circulation. Total transport is $\sum_v|g_v|/2$, and each path passes through at most $r$ ring nodes, and has a length of at most $2r$. So, why?

$$
\sum_{j,v}|f_{jv}|\le r\sum_v|g_v|.
$$

The sum of the durations for each time interval is $\sum_j|\alpha_j|D(c_j)\le rD(z)$. Substitution of (2) yields an upper bound. Even though $D(z)=0$, the argument remains valid.

**Equalization structure.** takes the longest path $v_0,C_1,v_1,\ldots,C_r,v_r$. Only 0 and 1 are present at this moment. Each ring $C_j$ takes two arcs connecting $v_{j-1}$ and $v_j$. At least one internal point of the longer arc is activated only at time 0, and all other nodes are activated continuously. Each side is uniformly and evenly activated at the time of common start-up. Long arcs are measured only 0, and the other arc is half each at two moments. The properties of the forest ensure that the second arc is not disrupted by the startup rules of other selected cycles. Select a path from $v_{j-1}$ to $v_j$ along the latter arc, assigning a direction of observation 1, and all other edges are designated as 0 with an error of 0.

Set $d_v=x_v(1)-x_v(0)$. Advance along the double-time arc and return along the single-time arc, with the total being $(d_{v_{j-1}}-d_{v_j})/2=1$. A single ring requires $L=1$, and the sum of the unselected rings is zero. Series $d_{v_0}-d_{v_r}=2r$, and combine at least $L=r$. It is possible to attain the upper bound proven above. This demonstrates that the longest series of rings should be counted rather than the total number of rings when multiple rings pass through the same point.

### 3.2: The proof of unbounded multiples.

Let there be three internally disjoint paths between vertices A and B. A simple graph contains at most one direct edge; the other two are designated as $P,Q$, and the remaining ones as $R$. The integer $m\ge1$, at time $-m,\ldots,0,\ldots,m$. All interior points of $P$ operate only on the left half of $[-m,0]$, and all interior points of $Q$ operate only on the right half of $[0,m]$. A, B, $R$, and all other vertices in the figure are continuously running. At every moment of common operation, the quantity is uniformly averaged. Therefore, only four types of weights: full segment $F$, left segment $P_0$, right segment $Q_0$, and single point $O$. Let the data on the entire boundary be static difference $h_i-h_j$, where $h_B=0$, and the rest $h_i=m$. Not all errors are zero, and the entire segment is not zero.

**Roll the ring.** A cycle is said to be zero if it is entirely composed of full-length edges or entirely composed of non-full-length edges. Otherwise, divide the entire segment into $k$ continuous arcs. The magnitude of each arc is at most $m$ in absolute value. Each transfer between different types or return, involving a minimum distance of $m/2$.

$$
W_1(F,P_0)=W_1(F,Q_0)=m/2,\qquad
 W_1(F,O)=m(m+1)/(2m+1).
$$

The first two equations can also be derived from random permutations and mean differences. At least $2k$ switches, therefore $|c^\top y|\le km\le D(c)$. $R$ and $P$ are equal to $L_{\rm one}=1$.

**United.** Write $f=x_A-x_B$. Three paths are internally canceled, requiring

$$
\overline f_{P_0}=0,\qquad \overline f_{Q_0}=0,\qquad\overline f_F=m .
$$

The sum of the left and right segments exceeds the total by 0 seconds once. Therefore $f(0)=-m(2m+1)$. By $|f(t)-f(0)|\le2L|t|$, the average is calculated as $m(2m+1)\le Lm$. Take

$$
x_B(t)=-g(t),\quad x_v(t)=g(t)\ \text{for all other full clocks},\quad
 g(t)=(2m+1)(|t|-m/2).
$$

Two separate $g$ means are zero, and the overall mean $m/2$. All half-intervals are taken at time $x=0$; the edges spanning two half-intervals appear only at time 0, and both ends are zero. Iterative return-type (1), all readings are consistent, $L=2m+1$. This proves that the ratio of combined to sequential is equal to $2m+1$. Each clock can compare itself with its neighbors at time 0. The proof also allows for any additional edges in the figure. Proof.

**Strictly impossible limit example.** takes only the moments 0 and 1, with a direct edge from A–B and two indirect paths, A–C–B and A–D–B. Directly, using two moments uniformly, with an average of 1. C only observes the time 0, D only observes the time 1, and the four indirect edges are zero. The upper limit 1 for each simple cycle is sufficient, but the subsequent two paths lead to $f(0)=f(1)=0$, contradicting the direct edge. This example discards the entire common startup, indicating that any history may sometimes be unsolvable.

## Four or four times how to overturn the John Fake.

Take the four clocks from the previous section and compare each of the six points with all of them, taking $m=1$. Startup phase occurs in sequence as $-1,0,1$. A, B participated in all three instances, C in the first two, and D in the last two. The only non-zero average is A–B, with the value 1. Each triangle and quadrilateral, considered individually, can be explained by the upper bound on node change rate, 1. Common history requires $f(-1)=3,\ f(0)=-3,\ f(1)=3$, A, and B to each bear half the burden, and at least a step change of 3.

Even while preserving all the averages and coverage, the nodes can be augmented with any common function. This operation provides a family of different absolute histories. Increase $m$ by two half-segments. If concern is raised regarding the speed of light becoming negative, add a common normal reference to all rates, and multiply all relative changes and error bounds by a small positive number; the ratio of the two tests remains unchanged. This mathematical construction does not require superluminal signals or intervention in the past.

[Directly fitted control program](graph_tests.py) is assigned unknowns separately for each clock at each moment, without using the method of auxiliary functions to determine the joint bound. In the graph spectrum, the NetworkX 3.5, 2, and 7 nodes have 995 mutually non-isomorphic connected simple graphs examined in sequence: 24 trees, 78 cyclic palm palm graphs, and 893 graphs with $\theta$ elements. The 468 random window examples of the two subsequent classes were tested, as well as the long-chain and four-clock extended examples. A graph with 50 series loops is given 50 times, and four types of $m=64$ are given 129 times. See [Frame](results/graph_atlas.tsv), [Random inspection](results/graph_random.tsv), [Limit sequence](results/graph_limits.tsv). The calculation is the means to identify errors and counterexamples, and any conclusion depends on proof.

## Five: How to vertically clamp the answer under the real window.

In the two experiments in Europe, $w_e$ was uniformly distributed over each edge's effective second. The average value after normalization is calculated as $10^{-18}$, and $\Delta t$ is expressed in days. The measured quantity is the total compatibility cost. Real-time clock micro-noise, transmission errors, and calibration do not need to obey this model.

Let the rows of matrix $H$ be independent basic cycles, $HB=0$, with $r'=|E|-|V|+1$ rows. In the subfigure of this data, a triangle can be formed by a clock node connected to all other nodes. Mark $b=Hy$, $a_{vk}=\Delta t_k H F(k) B e_v$. The undetermined initial bias in the physical domain is transferred to $\ker H={\rm im}\,B$. The rest of the problem is...

$$
b=\sum_{v,k} a_{vk}\ell_{vk}+H\eta,\qquad
 |\ell_{vk}|\le L,\quad |\eta_e|\le\delta_e .
$$

- **Down bounds.** takes any $p$ to generate $z=H^\top p$ substituting (3). The delivered $p$ can be replaced by an integer. Each time interval in this direction only requires $\sum |p^\top a_{vk}|$. In the continuous or non-available records, the cumulative count is a parallel column with a projection of up to one direct addition by reasoned numbers.
- **Upward.** Any group of symbols $s_{vk}\in\{-1,1\}$ gives a point $u=\sum a_{vk}s_{vk}$ change rate. If $b=\sum_j\lambda_j u_j+H\eta$, then it is possible to take each segment $\ell_{vk}=\sum_j\lambda_j s_{j,vk}$ with a maximum rate of $\sum_j|\lambda_j|$. Add the remaining quantity of each edge along any spanning tree sequentially to obtain terminal $x(t_n)$, and reverse the above incremental changes to reconstruct the full historical record. Any closed choice provides a real upper bound, and it is not optimal exactly when it is not dependent on it.
- **Seek evidence.** solves linear programming on a small set of candidate vector symbols, and then selects the symbol that maximizes the inner product from the dual direction, adding it to the candidate set repeatedly. The optimal labeling of the solver is not final proof. Integer verification involves summing the original string in decimal form, normalizing the rational ratio according to metadata, and reconstructing all candidate action values on integer counts. Symbol selection allows for floating-point computation. No matter which symbol is chosen, a feasible unit point will be formed. Finally, use rational number Gaussian elimination to compensate for minor fitting residuals, verifying that each cycle is exact and that noise on each edge does not exceed the tolerance, and then round the boundary outward. Zero drift is feasible when [Static graph criterion](../f-optical-clocks/common-rate.md) is applicable.
- Optimize the inlet as [drift.py](drift.py), and refer to the re-calculation at [certify.py](certify.py), [Integer weights, endpoint residual, and fractional certificates](results/rational_proof.json), and [Lower and upper bounds](results/certified.tsv). All cycles involving the same node share a time function. Remove only the corresponding measurement when removing a clock or a side; no assumption is made about the availability of other sides' seconds.

## Six: How does the detection range change when recording occurs at a rate of one per second?

If the set of available edges at time $t$ is given by matrix $B_t$, and all noiseless readings $B_t x(t)$ are present, and no additional developmental laws are introduced, then the goal is...
$\sum_t a_t^\top x(t)$ can be uniquely determined at each moment, provided that for each connected component $D$ of the graph at that moment,

$$
\sum_{v\in D}a_{t,v}=0 .
$$

necessity Moves equally from the full fraction to the same number of readings. Sufficiency can be selected for each component, and all relative quantities are calculated by traversing the tree. The undetermined constants can be eliminated by using the coefficients and setting their sum to zero. Equivalently, $a_t=B_t^\top q_t$. The rule of arbitrariness cannot bypass this uncertainty.

For example, to compare A and B at the same time, it is sufficient that there exists a path connecting them at that instant. If the switch must be closed in succession at two distinct moments, and the change in the clock between these moments is unknown, then the records from the two moments cannot be directly added together. This rule simultaneously provides the strength and limitations of shared records. It assumes that the same coordinate time has been defined by the protocol, and cannot be reversed from aligned data to prove the existence of a universal now. After the inclusion of errors, the distinction between the uncertainty in the path length and the independent information and the related ones is presented in [The worst-case error theorem](../f-optical-clocks/common-rate.md).

## VII Priority, hypothetical deletion and extrapolation of boundaries

- Based on the closed-loop criterion for the steady-state condition, and the decomposition into gradients and circulations, see [Jiang et al. HodgeRank](https://web.stanford.edu/~yyye/hodgeRank2011.pdf). [Dynamic ranking sync with migration](https://arxiv.org/abs/2207.01455) compares and smooths the constraints at each moment. [The standard form of the time-frequency network.](https://arxiv.org/abs/2010.10324) and [Brécheteau 's 2022 -year records reanalysis](https://doi.org/10.5281/zenodo.18300382) have been applied with network comparison and common time window techniques.
- One-dimensional transport distance, supporting function of a convex set, differential constraints on a graph, and tree decomposition of flows are existing mathematical tools. (2) itself can be derived from these existing tools. The complete circulation conditions for **Each side is left with a different time average.** are specifically outlined, and the exact worst-case multiple in the single-loop approximation is presented on a fixed graph. Additionally, a counterexample of continuous operation is provided, with verification using data from two consecutive annual windows. The following aspects have been compared: dynamic synchronization, graph sorting, clock consistency checks, and static ring defects. The same classification has not been found and does not amount to proof of the first creation.
- **Elimination of the test.** does not require the introduction of new temporal entities, as the classical node difference, given time window, and ordinary convex geometry can produce differences. If the time window is made completely consistent, then $D(z)$ in equation (2) is eliminated. If the observational records are sufficient for reconstructing at each second, then the sixth section should be used directly. Assuming the dynamics of the real clock, equation (1) is only weakly constraining, and there exists a feasible history that does not explain the history's occurrence. The results support the observation and summation of identifiable structural changes, without implying the involvement of consciousness in physical time, collapse, or the origin of spacetime.

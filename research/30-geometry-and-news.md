# Can the geometry that protects a record also carry fresh news?

**Research note 30 · 27 December 2026 · v0.2.0-alpha.30**

[Charter](../paper/charter-v1.md) · [Assessment](../STATUS.md) · [Program](../experiments/geometry_news.py) · [Computed results](../experiments/geometry_news.json) · [Issue 6](https://github.com/CPTM511/time-observation-reality/issues/6)

**Candidate foundation · E6.** Suppose that the elementary constituents of a universe are reversible comparisons. Short closed paths check one another. Where paths share comparisons, a physical disturbance can spread. This incidence structure would give a geometry. Long-lived, independently accessible patterns could serve as matter. A sequence of changes recorded by two such patterns might give a common clock, a direction of time and a basis for action. A quantum version would have to transmit coherent alternatives as well as classical reports. Even if it did, the continuity of a self and the origin of experience would need an explanation.

**How it could fail.** Enforce every local check and still find too few places for separate readers. Or transmit a new event reliably but only by supplying an order of operations that does the explanatory work. The strongest rival keeps ordinary local excitations and a schedule, with no global memory in the geometry. Test whether any of the proposed observations distinguishes them.

**Three results.** First, exact agreement on many separate sets of links can coexist with a severe shortage of separate sites. Changing the weight of every possible topology cannot by itself remove the shortage in the ensemble studied here. Second, the same reversible interaction can rapidly lose track of an event or carry it arbitrarily far. We exhibit both behaviours and account for the scheduling. Third, a sequence that always transfers a classical bit can leave most of its phase information in the surroundings. For one small geometry we find the exact minimum numbers of operations for the two tasks.

![The same checked surface may have many separate link records on a few shared sites. Different sequences of one contact give different ranges for an event and different phase visibility.](../figures/geometry-and-news.svg)

[Note 29](29-loop-records.md) showed how a common reversal can defeat parallel copies. An additional path that goes around the affected link can reveal the reversal. What organization of such paths will actually arise? We first sum over geometries, then follow two events on a geometry that permits the comparison. This separation is essential. Existence on a chosen path does not establish that paths, a schedule or readers of this kind arise typically.

## 1. Let the small checks choose the space

### What is given?

Take an oriented polygon with $2n$ sides, $n\ge2$, and a marked starting side for counting. Pair the sides uniformly, gluing each pair with opposite orientations. Independently choose a uniform triangulation of the polygon. These finite conventions define the probability law. Distinct descriptions can yield the same unmarked surface. We allow multiple edges, loops and repeated corners of a face. The quotient is a connected closed orientable surface. We grant two-dimensional cells, with no embedding, metric, external message or special initial date.

Call the image of the polygon boundary the **original graph**. Before triangulation it has one face. Write $V$ for the number of identified vertices and $g$ for the number of handles. Euler's relation gives

$$
V=n+1-2g,\qquad F=2n-2,\qquad E=3n-3. \tag{1}
$$

Here $E,F$ count links and triangles after adding the $2n-3$ diagonals. We keep three possible locations for physical degrees of freedom distinct throughout — vertices, links and faces. For example, reading an edge variable might require apparatus at both of its endpoints. The choice has observable consequences.

Put a binary sign $a_e$ on each link. Changing the frame at a site reverses every incident sign once per incident end. The parity $z_f$ of the three sides of triangle $f$, counted with multiplicity, is invariant. Give a triangle with $z_f=1$ energy $\Delta$ and call it a defect. Let $x=\exp(-\beta\Delta)$, with $0\le x\le1$ including the exact constraint at zero. A sign configuration has weight $x^{\sum_f z_f}$. This energy and the counting measure are hypotheses, not consequences of reversibility.

### The check energy has no effect on the geometry marginal · E2

Choose the $n$ original signs freely. For any prescribed even-parity list of $F$ defects, solve the diagonal signs by successively removing an outer triangle from the polygon. At each removal two signs and the prescribed defect determine the third sign uniquely. The last face is consistent exactly because every physical link occurs twice. There are $2^n$ assignments per even list, independent of how the polygon was paired or triangulated. Thus

$$
Z=2^n\frac{(1+x)^F+(1-x)^F}{2}. \tag{2}
$$

Deleting the check energy by setting $x=1$ gives exactly the same probability law on geometries as imposing perfect agreement at $x=0$. This cancellation concerns the normalized geometric distribution. It does not say that the two materials have the same observable defects.

At $x=0$ every original sign word extends to a flat field. Local changes of frame remove $V-1$ binary choices since the graph is connected. The number of independent, gauge-invariant binary choices is $n-V+1=2g$. A large stock of invariant information can accompany a shortage of separate sites. Counting each gauge orbit once changes the weight by $2^{1-V}$. That change favours surfaces with fewer sites. Section 2 also handles weights biased in the other direction.

**A stronger repair.** Allow comparisons in a finite, possibly noncommutative group $G$ and require the ordered product around each triangle to be the identity. Fixing a tree of frames leaves a representation of the surface fundamental group, with a frame retained at the root. Restoring the tree choices and applying the orientable surface formula [U292](../evidence/sources/U.md#u292) gives

$$
|G|^{V-1}\,|\operatorname{Hom}(\pi_1,G)|
=|G|^{n-1}\sum_{\rho}(\dim\rho)^{2-2g}. \tag{3}
$$

The sum runs over irreducible complex representations up to equivalence. It lies between 1 and $|G|$, by the trivial representation and the sum of squared dimensions. This repair can bias topology. It leaves the conditional law of the geometries at given genus unchanged. We do not extrapolate (3) to arbitrary noncommutative interactions at finite temperature.

### Do the connections have to be static?

A convenient reversible microscopic change on two adjacent triangles replaces their shared diagonal with the other diagonal of the quadrilateral. Mark one boundary side to distinguish the two slots. Prescribe the two new defects in the same slots with their combined parity unchanged. The four boundary signs then determine the new diagonal uniquely. The inverse solves for the old one. This construction works inside the polygon, even when some outer vertices become identified after gluing.

In Section 3 the operation on two such pairs preserves each pair's parity. It can therefore either change the two diagonals or keep them. Choose disjoint quadrilaterals with fixed boundary slots and the same proposal weights in reverse. An unavailable proposal can be idle. This gives reversible moves preserving (2) for the joint ensemble. Flips preserve genus. The distribution over pairings is still supplied, and stationarity proves neither mixing nor the origin of this distribution. The later routing tests hold the diagonals fixed.

## 2. How many different bodies can read the information?

### A sharp distinction between sharing a site and sharing a link

For the uniform pairing law the Harer–Zagier series [U290](../evidence/sources/U.md#u290) gives

$$
\mathbb E[y^V]=\tfrac12[z^{n+1}]
\left(\frac{1+z}{1-z}\right)^y,\qquad
\mathbb E[2^V]=2(n+1). \tag{4}
$$

For the second equality evaluate at $y=2$ and extract the coefficient of $z^{n+1}$. Hence $\Pr(V>b)\le2(n+1)2^{-b-1}$ for integer $b$. At **one million paired links** the chance of more than 60 vertices is below $8.68\times10^{-13}$. On the complementary event there are at least 999,941 independent flat binary choices. Yet at most 60 readers can each occupy even one vertex that no other reader uses.

Now allow a reader to use link variables while sharing endpoints. In the very same geometries we can find **at least 40,780 pairs of readings**, all on mutually disjoint link sets. The two readings in a pair are always equal in the flat field. Different pairs carry independent fair bits in the unselected flat ensemble. Here is a constructive lower bound.

1. For each original edge choose an incident triangle with three distinct physical links, if available. A triangle with a repeated link must contain two adjacent boundary sides glued to one another. Their common corner is a vertex by itself. At most $V$ original edges are lost this way.
2. Greedily take assigned triangles that share no physical link. A triangle can be assigned to at most two original sides. Each of its three links belongs to at most two triangles. A choice removes at most twelve candidates, including itself. This gives at least $m=\lceil(n-V)/12\rceil$ selected original edges when $n>V$.
3. Keep each self-loop as a closed path. Pair up the remaining selected edges with identical unordered endpoints to make two-link paths. At most $\binom V2$ unused edges remain. The number of closed paths is at least $\max(0,\lceil(m-\binom V2)/2\rceil)$.
4. Replace each original edge of each path by the other two sides of its assigned triangle. The new closed walk has the same parity by flatness. All the original and replacement link sets are disjoint. Each original path uses its own nonempty subset of independent original signs. Its parity is fair, and the parities are independent across pairs.

The count is a lower bound obtained by searching the geometry. Selecting by shape alone does not look at signs. The two readings depend on the same physical constraint. Their agreement contains no date and certifies no particular encounter. They are correlated before any search for successful values, so the product premise of [note 29, equation (1)](29-loop-records.md) does not apply.

**Actual error detection.** Reversing just one of the original links changes its reading and leaves the detour unchanged. A triangle then signals the mismatch. If a change preserves all face parities it need not be detectable this way. One example is reversing a set of links crossed by a closed path of the dual graph. A path winding round a handle can change an invariant bit while leaving every face check satisfied. Overlap improves detection of a localized disturbance. It does not diagnose every correlated change.

### A bound uniform over topological preferences · E2

Could one simply favour a better number of handles, even with a weight growing arbitrarily fast with size? Keep the uniform law **within each genus** and the independent uniform triangulation. A reader here sees signs on a subgraph, has no extra frame, and can distinguish at least two flat sectors of that graph's ambient surface. Readers have disjoint vertex supports. Write $R_n$ for their maximum number, optimizing even after the geometry is known.

$$
\boxed{\quad R_n/n\ \longrightarrow\ 0\ \text{in probability for any choice of the genus weights.}\quad} \tag{5}
$$

This is a density per original edge. It allows some observers, even a growing number of them. It says nothing about devices that use defects, private frame fields or repeated temporal samples. We give the proof because neither the mean vertex count nor local convergence at a typical root settles the optimization.

**Step 1. Reduce the test to short paths.** If a subgraph has only contractible cycles, all flat restrictions are equivalent under changes of frame. Fix frames along a spanning forest and check the remaining links. Each reader must therefore contain a simple closed path, including possible loops or double edges, noncontractible in the surface. Take one per reader. At most $(3n-3)/B$ of these paths use more than $B$ links.

**Step 2. Control long diagonals.** Let the span of a diagonal be the shorter distance between its ends on the original $2n$-gon. In a uniform triangulation the probability of a specified diagonal of span $j\le n$ is

$$
\frac{\mathrm{Cat}_{j-1}\mathrm{Cat}_{2n-j-1}}{\mathrm{Cat}_{2n-2}},
\qquad \mathrm{Cat}_k=\frac{1}{k+1}\binom{2k}{k}.
$$

Cut along the diagonal and count the two triangulations separately. Stirling bounds give at most a constant times $j^{-3/2}$ uniformly here. There are at most $2n$ candidate diagonals per span. The expected number $M_D$ of realized diagonals longer than $D$ is thus $O(n/\sqrt D)$. At most $M_D$ of the chosen paths use such a link.

**Step 3. Return to the original graph.** Replace every remaining diagonal by its shorter boundary arc. This is a homotopy inside the polygon before identification. Each resulting walk has length at most $BD$ and remains noncontractible. It contains a simple graph cycle, since a closed walk confined to a tree contracts. A given original edge can occur in the expansions of at most $c_D=1+2(D+1)^2$ of our paths. There is its direct use and a bounded number of boundary intervals of length at most $D$ covering either of its two occurrences. The paths were link-disjoint before expansion.

Fix a spanning tree of the original graph. Each expanded walk must use an edge outside this tree. There are $2g$ such edges. Alternatively, assign to the walk a simple cycle it contains. Each such cycle can be assigned at most $c_D$ times, by picking any one of its edges. If $N_j$ counts original simple cycles of length $j$, these arguments give

$$
R_n\le\min\left\{V,\ \frac{3n-3}{B}+M_D+
 c_D\min\left(2g,\sum_{j=1}^{BD}N_j\right)\right\}. \tag{6}
$$

**Step 4. Cover the three possible regimes.** Along any subsequence with $g/n\to0$ use the $2g$ bound. For $g/n\to1/2$ use $V$. For an interior limit, the uniform rooted one-face map theorem of Janson and Louf [U291](../evidence/sources/U.md#u291) gives joint Poisson convergence of the fixed-length counts, so the displayed sum is bounded in probability for fixed $B,D$. Rooting labels the boundary by traversal, giving exactly the conditional pairing law used here. Choose $B$ large and then $D$ large to control the first two contributions by the expectation bound and Markov's inequality. Take $n$ large with those cutoffs fixed. A sequence of genera violating uniformity would have a subsequence with a limiting ratio, contradicting one of these three cases. Mixtures over genus inherit the bound.

**What evades the theorem?** Give a square grid periodic boundaries in both directions and triangulate its squares. With a fixed circumference of at least three and a growing length, successive cross sections give a positive density of vertex-disjoint readings of one common flat bit. Each adjacent pair bounds a strip of faces. This is a deliberately selected geometry within its topology. The genus alone does not specify this arrangement. It supplies a useful counterexample to any claim that local checks or global conservation forbid many readers on *every* surface.

## 3. Can an internal event be carried to two different places?

The flat bits in Section 2 can be inherited indefinitely. A change that permutes the flat configurations, controlled by an independent message, leaves their uniform distribution unchanged for each message. Even an observer seeing the entire final configuration learns nothing about that message under this preparation. We therefore move to defects that actually occur in the equilibrium population and try to follow a designated internal event.

### One reversible interaction

Choose two adjacent pairs of faces along a four-face path in the dual graph. The first pair has defect bits $u,v$, the second $a,b$. The order of the pairs is part of the proposal. Apply

$$
C(u,v,a,b)=
\begin{cases}
(u,v,a,b)&u\ne v,\\
(a,b,u,v)&u=v,\ a=b,\\
(u,v,b,a)&u=v,\ a\ne b .
\end{cases} \tag{7}
$$

The three cases are invariant under their respective operations. Thus $C^2=1$. Total defect number and the parity of each pair are conserved. On a fixed triangulation, whenever both bits of a pair have to change, reverse the one link shared by the pair. A second application undoes exactly the same reversals. These operations use comparisons already in the model and can convey energy $2\Delta$ between the pairs. They are an explicit kinetic assumption. Equation (2) does not uniquely determine them.

**Event selection.** Mark a possible meeting in advance. When $u=v$, call the common incoming value $H$. If $a=b$, each of the two outgoing target faces now carries $H$. If $a\ne b$, one answer is wrong. Toggling both source defects changes both outputs in the first case and neither in the second. This intervention is a comparison between possible preparations. Its change of energy must be supplied or compensated in a physical test. The source is a selected fluctuation of the same material. The two incoming defects already agree. We claim neither creation of a new independent degree of freedom nor generation of an external coin.

**Remove the proposed cause.** Replace the exchange of two equal pairs by the identity, retaining the other cases. This involution preserves the same Gibbs distribution. It leaves every unconditioned snapshot unchanged in law and gives the targets no dependence on the selected incoming value in the independent limit below. An isolated toggle distinguishes the mechanisms. Agreement after selecting equal targets cannot do so by itself.

### Two events and a question about order

For $0<x\le1$, defect bits have the law of independent Bernoulli variables of mean $p=x/(1+x)$ conditioned on even total parity. First calculate in the independent limit. For any fixed number of sampled cells this is exact as $F\to\infty$ at fixed positive $p$. We give the finite correction below. Define

$$
d=p(1-p),\qquad \alpha=1-2d,\qquad q=p^2/\alpha .
$$

The incoming pair qualifies with probability $\alpha$ and then $H=1$ with probability $q$. Given $H=h$, the two targets are both right with probability $\alpha$, and each of the two ways to have one wrong answer has probability $d$. The individual accuracy is $1-d$. The errors are dependent given the event. The two faces initially touch. They become separate records only after transport to disjoint supports.

Choose two such meetings on disjoint fresh sets of faces. Require both to qualify and their incoming values to differ. The two words $01$ and $10$ then have equal probabilities. Their total fraction among **all** nominated trial pairs is

$$
r=2\alpha^2 q(1-q)=2d^2. \tag{8}
$$

Each of two readers receives one output from each meeting. Score how well one can tell which word occurred, assuming the two received positions are labelled by arrival order. A second score requires that **both** readers recover **both** input bits exactly with the direct charge readout. This stronger score allows no guessing to repair ties. Neither score supplies an autonomous slot label. Without slot order and with exchangeable routes the unordered observations have identical laws under $01$ and $10$. Their order success is exactly $1/2$.

### Let other encounters interfere

For a transfer over one step use a fresh source pair $u,v$, the current signal at $a$ and a fresh neighbour $b$. Read the last output in (7). A mixed source leaves the neighbour alone. For an equal source the result is the sender's value when the target pair is mixed and the source value otherwise. Thus the change in the probability of output one when the sender changes from zero to one is

$$
\lambda=(1-p)^3+p^3=1-3d .
$$

For instance, the two positive contributions come from an all-zero or all-one triple of the fresh bits. The map preserves the unconditioned marginal $p$. After $\ell$ steps the chance that the terminal face is one given an initial value $y$ is $p+\lambda^\ell(y-p)$. Assume no reuse of the fresh cells, and independent routes for the two sides and the two trials. The number of steps is an imposed route length. It equals geometric distance only for a shortest path.

The two binary channels for $H=0$ and $H=1$ now differ in their chance of output one by $\alpha\lambda^\ell$. For the two equally likely words, mixed answers select the matching order and ties give no information. Subtracting the probabilities of the two mixed answers gives the difference of the two single-bit probabilities. The optimal order accuracy of one reader is therefore

$$
A_\ell=\frac{1+(1-2d)(1-3d)^\ell}{2}. \tag{9}
$$

For the joint score let $m_0=1-p,\ m_1=p$, $z=\lambda^\ell$, $b_h=m_h+(1-m_h)z$ and $c_h=m_h(1-z)$. The last two quantities are the probabilities of reading $h$ from a correct or an incorrect starting bit. Condition on the three possible output pairs of the first encounter. Both readers recover both entries of the selected word with probability

$$
J_\ell=\prod_{h=0}^1 \left(\alpha b_h^2+2d b_h c_h\right). \tag{10}
$$

The product is over the two different values in the selected word.

**A tempting obstruction.** For $\ell>0$, requiring $A_\ell\ge1-\epsilon$ with $0<\epsilon<1/2$ forces

$$
r\le \frac{2[-\ln(1-2\epsilon)]^2}{9\ell^2}. \tag{11}
$$

Use $(1-3d)^\ell\le \exp(-3d\ell)$ and (8). At 99% order accuracy and 100 steps this gives at most $9.08\times10^{-9}$ eligible trials. Cooling the system conceals the loss of signal by making distinct events rare. Section 4 will disprove the extension of this bound to arbitrary uses of the same interaction.

### Finite geometry and selection costs

Let $t=1-2p$. For a word $w$ of $k$ distinct face bits, the exact likelihood ratio relative to the product law is

$$
\frac{1+(-1)^{\sum w_i}t^{F-k}}{1+t^F}. \tag{12}
$$

This follows by matching the parity of the remaining $F-k$ bits. The total variation distance is $t^{F-k}(1-t^{2k})/[2(1+t^F)]$, by averaging the absolute difference over the two parities. For conditioning on a rare event one must divide the error budget by its frequency. More directly, if $t^{F-k}<1$ the ratio of conditional probabilities lies between $(1-t^{F-k})/(1+t^{F-k})$ and its reciprocal. This check matters when $p$ decreases with distance. The independent estimate requires enough unused faces.

For the two marked meetings the exact eligibility fraction is $2d^2(1+t^{F-4})/(1+t^F)$. At birth the conditional probability of both readers getting the whole word right is $\alpha^2(1+t^{F-8})/(1+t^{F-4})$ for $F\ge8$. In both formulas the specified pairs contribute even parity. At $p=0.1$ and $F=8$ the second quantity is $1681/1762$, far above the independent value $0.6724$. A small closed universe can supply information through a global constraint. The four fresh routes for (9)–(10) use $8+12\ell$ face values in total. The following lossless routing construction needs no hypothesis of independent intermediate states.

## 4. Try to defeat the rate bound using the same interaction

### An exact transfer that needs no empty intermediate faces

Number five consecutive faces from 0 through 4. Write $ij\mid kl$ for applying (7) to that ordered pair of adjacent pairs. The four choices on the path are

| Symbol | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Contact | $01\mid23$ | $12\mid34$ | $23\mid01$ | $34\mid12$ |

Apply these six symbols from left to right.

$$
\boxed{0\quad3\quad2\quad1\quad0\quad3} \tag{13}
$$

For **all 32 assignments** the last value at position 3 equals the first value at position 1. Shift the five-face window by two places and repeat. Since the statement is independent of the other four inputs, even earlier used cells are admissible. Induction transmits the bit over $2m$ steps with $6m$ contacts on $2m+3$ faces. Intermediate data can change. The complete evolution remains invertible. No assumption that the intermediate faces are clean or cold enters this identity.

Place the two outputs from (7) at the second sites of two such paths. Each needs a spare neighbour on the other side and an onward path. For instance, in a tree of triangles the two central faces can each have two other neighbours. Use one as the spare and the other to continue outwards. The original source pair can be on one of the spare branches, since the intermediate data can be arbitrary. Require distinct terminal supports, and a second allocation for the second meeting. A long face path in a highly identified surface need not have physically distant ends. We grant suitable paths and final separation. The packing theorem warns against assuming many such locations without a physical definition of separation.

For these paths $A_{2m}=1-d$ and $J_{2m}=\alpha^2$ in the independent birth limit. At $p=0.01$, the event fraction is $0.00019602$ and the single-reader order accuracy is **99.01% at every even distance**. This exceeds the 100-step rate ceiling of (11) by more than four orders of magnitude. It is a counterexample to a universal rate bound. Equation (11) remains valid with fresh interfering contacts.

| Defect probability | Fraction of nominated trials with opposite events | Order at birth | Order after 100 fresh steps | Order after 100 scheduled steps | Both readers recover the full word after scheduled transfer |
|---:|---:|---:|---:|---:|---:|
| 0.5 | 12.5% | 75% | 50.000% | 75% | 25% |
| 0.1 | 1.62% | 91% | 50.000% | 91% | 67.24% |
| 0.01 | 0.019602% | 99.01% | 52.404% | 99.01% | 96.079% |
| 0.001 | 0.0001996002% | 99.9001% | 86.961% | 99.9001% | 99.601% |

**Check on physical links · E4.** We also implemented the four routes on a periodic triangular grid. Split each square from lower left to upper right. In each of two separated rows use the two triangles in one square as targets. The source pair occupies the square above it. Run the two routes outwards along the row, using the opposite vertical neighbours as spare faces. For each distance test both orders and all sixteen initial assignments of the four target bits. At 100 steps the surface has 204 by 8 vertices and 4,896 link signs. The four terminal faces use twelve distinct vertices. Their two sides are separated by at least 99 horizontal lattice steps. The 1,202 contacts deliver exactly the four charges present just after writing for all 32 inputs. In eight cases both readers also have the entire original word right. Those are the cases with equal targets in each pair. This enumeration weights target assignments equally and uses a fixed background with controlled adjustments. It checks the transport separately from the thermal frequencies. Reversing every contact restores every link. The same checks pass at distances 2 and 10. This is a chosen regular surface.

**What the rescue buys and costs.** It changes which neighbours interact and reuses their states. It needs three contacts per step per route, disjoint arms, reliable addressing, timing, protected delivery and an oriented allocation of output slots. Only three of the $4^6=4096$ length-six words on this window deliver the specified coordinate for all inputs. Under independent uniform choices the probability of obtaining one such word in each of $m$ preassigned blocks is $(3/4096)^m$. That is a probability for this particular construction. Other lengths and routes could work. A periodically driven device could run (13) cheaply once built. The origin of the program remains unexplained.

**Causal control.** The scheduled transfer preserves the accuracy of the initial records, including their mistakes. With the exchange of equal pairs disabled at the first encounter, both readers lose their information about the indicated word. With two identical incoming source values there is no order challenge. We count those cases in the denominator in (8). The result does not establish perpetual accumulation of records in a finite material.

### Why a loop still makes a difference

On the path the four moves generate exactly 12,960 different permutations of the 32 assignments. Only the identity acts just by permuting the five positions. Closing the path into a five-cycle permits a rotation of three positions while leaving both other charge values unchanged. One certificate, in order, is

$$
\begin{aligned}
23\mid40,\quad34\mid01,\quad12\mid40,\quad34\mid12,\quad01\mid34,\\
40\mid12,\quad23\mid01,\quad40\mid01,\quad34\mid01,\quad12\mid34.
\end{aligned}
$$

The five outputs are $(s_1,s_2,s_0,s_3,s_4)$ for input $(s_0,s_1,s_2,s_3,s_4)$. This concerns the charge coordinates. Extra link information around a closed route could change. The contrast is for exactly five available faces. It would be wrong to infer that a larger line could never realize this permutation with additional working space.

### A stronger quantum test · E2 and E4

Use the unitary that permutes the charge basis with no added phases. On the path the four touched links form a tree in the dual graph. Given all other link values, the allowed five charges determine the four touched links uniquely by stripping leaves. A general description uses a dual spanning tree containing this path and keeps non-tree link signs as extra coordinates. On the test path these extra coordinates are unchanged. This is an encoding assumption about allowed preparations and measurements.

Even total parity forbids varying just one face coherently while fixing all others. Use a distant untouched partner with the same bit as the input, so the two logical alternatives have the same parity. If needed a further spectator compensates the parity of the other four bits. Equivalently use two opposite partner values to keep the pair's energy fixed. For the test, average uniformly over the 16 settings $b$ of the four working bits, independent of the logical state. Retain the partner and position 3, and trace out the rest. This is a comparison of relative phase across a pair. A measurement on the destination alone cannot read that phase.

For any exact classical transfer write the action in input and output coordinates as $|x,b\rangle\mapsto |x,g_x(b)\rangle$. After tracing out the working bits, the multiplier of logical coherence is

$$
\mathcal V=\frac{1}{16}\sum_b \mathbf1\{g_0(b)=g_1(b)\}. \tag{14}
$$

The overlap of the two outgoing basis states of the environment gives each summand. Six contacts are necessary and sufficient for exact classical transfer from 1 to 3. All three shortest words have $\mathcal V=6/16$. Among the 96 distinct exact transfer permutations only one has $\mathcal V=1$. Its shortest word has thirteen contacts.

$$
\boxed{1\quad2\quad3\quad0\quad2\quad1\quad3\quad0\quad2\quad3\quad0\quad1\quad0} \tag{15}
$$

For (15) the working transformation is independent of $x$, so the transfer also works for arbitrary quantum states of the working space in this encoding. These counts come from complete finite search with checks below. Extra phases, other gates, access to the discarded outputs, active recovery or different preparations would change the task. The contact that creates two classical reports has not cloned an unknown quantum state. The coherence test moves one encoded input. It makes no prediction that conscious awareness is needed for an outcome.

## 5. Do these records imply a shared past?

**Remove the global geometry.** Keep a graph of face adjacencies, binary excitations with even total parity and exactly the same permitted contacts. Delete the link signs, handles and global flat memory. The projection from signs to face defects commutes with every fixed-geometry contact. Each projected configuration has exactly the same multiplicity by (2). Thus this rival reproduces the full distribution of defect transcripts for any prescribed contact schedule and any interventions defined entirely on those variables, including rules based on prior defect readings. The initial agreement on closed paths from Section 2 requires additional variables. A measurement that distinguishes two flat holonomies at the same defect configuration would separate the models. This identifies which observation actually tests the proposed extra structure.

**Reverse the history.** Reverse each contact list and start with the outgoing microstate. Every step has the same equilibrium weight as the step it reverses. Give a schedule and its reverse equal prior weight. Pair the selected meeting and its two distant records with a reverse history in which the same distant configurations precede the meeting. The data at the matched cut are identical. Any classifier restricted to those data has equal likelihoods for the two orientations. Conditioning only on incoming equality in one comparison and on that same unreversed preparation in the other could introduce an arrow by hand. The paired test reflects the entire selection rule, probes and slots included.

A reader with a working delivery clock can distinguish $01$ from $10$. The origin of the clock and the use of a common ordering convention are precisely what is still missing. Equal weights of reversed histories allow locally oriented domains. They give no reason here for many separated readers to choose the same orientation. Nor have we produced structures that restore their own delivery programs after damage.

## 6. Reproduction, prior work and limits

**Established tools.** The surface count uses [the Harer–Zagier series and recurrence, U290](../evidence/sources/U.md#u290) and the fixed-length result [U291](../evidence/sources/U.md#u291). Local convergence at a typical root [U296](../evidence/sources/U.md#u296) and a bound on a globally chosen packing address different questions. The comparison in (3) uses [Mednykh's formula, U292](../evidence/sources/U.md#u292). Gauge fields on fluctuating triangulations have a substantial history, including a distinct causal model [U293](../evidence/sources/U.md#u293). Local gauge invariance and recovery under specified noise have precedents [U285](../evidence/sources/U.md#u285), [U288](../evidence/sources/U.md#u288). Reversible operations that preserve weights and the restrictions of a line are established research questions [U294](../evidence/sources/U.md#u294), [U295](../evidence/sources/U.md#u295). None of those references supplies the finite schedules as an assumption here. We derive the packing comparison, the conditional event rate and the transport tests for this model. No priority claim is made.

**Offline checks · E4.** See the [reproduction guide](../REPRODUCING.md). Run `python experiments/geometry_news.py` to produce the table. The [verifier](../tools/verify.py) checks it against a different computation. No fitted data, random seed or external observations enter these finite calculations.

- We enumerate all side pairings through $n=7$ and check the counts against the map recurrence. For $n=2,3,4$ we test all 6, 210 and 13,860 combinations of pairings and triangulations respectively. We solve every flat binary word and check the constructed disjoint detours. We also count all sign assignments for every triangulation through $n=3$ and one triangulation per pairing at $n=4$ to check (2). We enumerate boundary products in the group of permutations of three objects for every pairing through $n=4$ to check (3).
- Finite event selection is checked on all 256 assignments of the eight participating cells, with the remaining parity integrated exactly. The verifier uses a binomial sum. The propagation calculation iterates the transition probabilities and compares them to the closed expressions. Reported integer probability scores in the data are floors at $10^{-12}$. Counts and fractions are exact.
- Starting at the identity, append each allowed move until no new permutation appears. Breadth-first depth gives shortest length. The verifier composes in the opposite order and checks the layer sizes, the counts at each visibility and the shortest lengths. We test all $4^6$ six-contact words, all assignments through five overlapping blocks for each displayed path schedule and every input for the cycle example. The finite search was exploratory. The five-cycle suggested a role for geometry. The six-contact sequence then falsified our initial suspicion that a pure permutation of all positions was needed. The thirteen-contact sequence also defeated the inference that the line had to lose phase.
- The periodic-grid test acts on link signs and checks the parity at each contact. The route labels refer to steps along the face graph. Neither the speed nor the graph spacing is calibrated to physical time or length.

**What could overturn the conclusions? · E5.** A positive limiting density of vertex-disjoint flat readers under one of the specified conditional pairing laws would contradict (5). A counterexample would need to check how the triangulation depends on the pairing and what the reader can observe. A six-contact transfer achieving unit visibility for the prescribed uniform environment, or a coherent path transfer shorter than thirteen allowed contacts, would refute the finite result. A physical discrimination would require independently calibrated phases, equal access to the partner, the same states of the working cells and a separate comparison of the global loop sectors. Existing data do not identify these operations as a microscopic law of nature. No experiment has been conducted.

## 7. Consequences for the proposed foundation

| Direction | What survives | What is missing |
|---|---|---|
| Underlying structure and dimensions | Geometry controls the distinction between link and site independence. Closing one extra route changes the accessible operations in a small example. | The law assumes two-dimensional cells and a measure on pairings. It does not derive three dimensions, stable material objects or relativistic propagation. |
| Time | Event rates, range, usable order and the duration of scheduled transfer are linked. | Calibration of the schedule and alignment of independently arising clocks remain open. The matched reverse is equally probable. |
| Quantum measurement | The same classical truth table for one output can accompany very different retained coherences. | No derivation of the Hilbert space, amplitudes, Born probabilities or unique outcomes. |
| Conscious experience | The calculation limits information available to a specified physical readout. | Access, experience and a feeling of duration are different claims. No theory of experience follows. |
| Self and memory | A bit can travel through changing material. The surrounding material can retain information about it. | A self-maintaining body would have to produce and renew the paths, program and records of its own succession. |
| Higher dimensions and access | Different global sectors can have identical observations on every small contractible patch. | Restricted access gives no evidence for a higher-dimensional observer or extra physical coordinate. |
| Agency and the future | Intervening on an incoming pair can distinguish transfer from passive agreement. | The experimenter still chooses the contacts. The material has not generated a reliable controller or a preferred open future. |
| Ontology | A theory with extra loop variables and one with face excitations alone can agree on all defect observations. | A common ontology requires an observation sensitive to those extra variables and an explanation of why that realization occurs. |

**Three judgments.** The mathematical connection between geometry, records and control survives. A shared physical operation can move energy and convey both classical and coherent information under explicit arrangements. The additional global memory does no necessary work in the defect observations. The strong claim that emphasizing local consistency or choosing a topology will generate independent observers, fresh shared history and its orientation fails for this family.

**Next decisive test · E6.** Remove the external order of operations. Can the same material form persistent moving structures that schedule contacts for other structures and reproduce those schedules through turnover? Count their appearance and the accessible order of independently changed encounters in an unselected stationary ensemble. Compare with a static correlated preparation, a cyclic controller of equal capacity and the complete reversed process. A schedule that forms, renews and orients itself would change the assessment. Another externally supplied sequence would leave the main gap in place.

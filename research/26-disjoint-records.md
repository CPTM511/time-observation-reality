# Can a reversible universe give separate bodies a common past?

**Research note 26 · 26 December 2026 · v0.2.0-alpha.26**

[Research charter](../paper/charter-v1.md) · [Open question](https://github.com/CPTM511/time-observation-reality/issues/6) · [Collision law and trials](../experiments/disjoint_records.py) · [Results](../experiments/disjoint_records.json) · [Assessment](../STATUS.md)

**Candidate foundation · E6.** Suppose the universe is a set of locally compatible, reversible encounters. What we call matter would be patterns that survive successive exchanges. A change would count as an event when its effects separate into independently readable pieces of matter. If the number of accessible accounts grew in one direction along a history, observers using those accounts might acquire a shared past without a global initial clock or a preferred sign in the equations.

**Defeat test.** Remove the original carriers. Demand that two disjoint, subsequently formed structures can each answer a question about the same earlier encounter. Change only that event and require both answers to follow. Then ask a harder question. Could a reader who found just one of the structures tell whether it actually came from that event? Compare with a law that generates the same level of agreement about a different fact, and with the exact reversed histories.

**Outcome.** There is a conditional yes for two separate records in a reversible field model at equilibrium. No distinguished sender, receiver, population of assembled bodies or low-entropy initial date is supplied. A particular local reaction and its alphabet are supplied. The two renewed records in the base law share a hidden correlation even after specifying the event. A modified collision removes that residual correlation for a precisely defined transfer history. The stronger explanation of a universal shared past fails. A reader can have the right bit while having extraordinarily little evidence for its origin. Furthermore, the same traces can join as well as separate.

![Two dimers move away from a collision and transfer their records to incoming material. In sixteen synthetic rings 75 of 8,265 spontaneous births left both records under the specified delay and separation test.](../figures/disjoint-records.svg)

[Note 25](25-reversible-archive.md) obtained overlapping reconstructions on a staggered cut. It also exposed a conserved partition of the material ranks. Here both tests are different. The carriers are disjoint pairs of field values on a common time slice. They can form, turn over and disassemble. We track the information in their *complete* local states, including the parts used for routing.

## 1. Start with fields and encounters

### What is granted?

Take a line of sites with two streams of field values, one moving one site to the right per tick, the other one site to the left. A site has no permanent memory slot. A moving value has three components.

| Component | Values | Function |
|---|---|---|
| Phase | 0 or 1 | Determines which neighboring fields can interact |
| Mode | $0,L,R_0,R_1$ | Determines the local reaction channel |
| Data | 0 or 1 | Can carry a relation across encounters |

There are 16 states per moving position. A ring is a finite realization. Probabilities for propagation use the infinite line or a ring large enough to avoid returns. Each tick consists of a local permutation followed by streaming. We assume a lattice, a time parameter, local transport of compatible symbols and two characteristic velocities. The reaction reaches one neighboring column before streaming. One should not infer that its propagation cone is limited to the speed of a free stream. Two sites per tick is a conservative bound on dependence.

At a column $i$ form the exclusive-or of the two phases, $g_i=\phi_i^+\oplus\phi_i^-$. An encounter acts on adjacent columns $i,i+1$ when $(g_i,g_{i+1})=(0,1)$. No two such pairs overlap in a tick. In the base law the phases travel with their streams. There is no fixed division into two-site cells. The choice of spatial order within a pair is a primitive convention.

For either velocity, read a pair in increasing column order. We distinguish

* $O(a,b)$, two mode-zero positions with data $a,b$.
* $D(s,b,x)$, a pair with modes $L,R_s$ and data $b,b\oplus x$. Its readable bit is the parity $x$ of its two data bits.

Call the second pattern a dimer. This name has a testable kinetic meaning. No encounter involving just one end of the pattern can act. A pair ending in $L$ or starting in $R_s$ is neither $O$ nor $D$. Thus the two parts move together and enter or leave a reaction jointly. They can subsequently change an encounter elsewhere. No boundary or observer is assigned to maintain them.

A body in this study means a pattern with that collective interaction and a positive lifetime. Independence is tested below on the new material, not assumed of all bodies. This is a limited model of matter. The joint reaction and rigid translation are built into the rule. No force, inertial mass, restoring force against arbitrary damage or three-dimensional geometry has been derived. Random configurations already contain some dimers. The birth test starts with **none on the four fields involved**, without requiring the rest of the universe to be empty.

### A single local permutation

Use a plus and a minus slot in each encounter. For two bare inputs put $X=a\oplus c$. The birth and absorption branch is

$$
\big(O(a,b),O(c,d)\big)
\ \longleftrightarrow\
\big(D(a,b,X),D(c,d,X)\big).
\tag{1}
$$

Each ordered pair of dimers on the right can react back only if both parities equal the exclusive-or of the two subscripts. The subscripts and first data bits recover all four inputs. All 16 bare input states have distinct images. The other dimer pairs do nothing.

For one dimer and one bare pair the transfer branch, in either order of velocities, is

$$
\big(D(s,b,X), O(u,v)\big)
\ \longleftrightarrow\
\big(O(b,b\oplus s),D(u\oplus v,u,X)\big).
\tag{2}
$$

Each output stays in its own moving stream until the streaming step. The original dimer becomes bare. Its record now resides in two *different* field values in the opposite stream. The new head and subscript are supplied by that incoming material. The old subscript can be recovered from the old stream's new parity. The data have been redistributed reversibly. Nothing has been globally erased.

All other inputs pass unchanged. In order of roles, the five bits before (2) are $(b,X,s,u,u\oplus v)$. Afterward the dimer and bare roles have exchanged and the five bits are $(u,X,u\oplus v,b,s)$. Applying this exchange again restores the input. Equations (1) and (2) act on disjoint cases. At fixed phases the entire 4,096-entry mode and data table is an involution. The number of dimers can change by two. Their parity of number is conserved on a ring.

### Equilibrium and reversal

Choose every elementary field value independently and uniformly on any one complete slice. This is the maximum Shannon entropy distribution on the finite state space. Every history is then determined. A local permutation preserves the uniform joint law, and streaming permutes positions. Every complete slice has the same product law. On the infinite line use finite regions of dependence. A random field of this kind is a hypothesis about histories, not a derivation of a cosmological measure. We assign equal microscopic energy to all states. This is a kinematic model with no heat bath, work source or gravitational field.

Let $G$ be the encounter permutation, $S$ the streaming shift and $J$ the exchange of velocities. Since $G^2=1$, $JG=GJ$ and $JSJ=S^{-1}$, the map $R=SJ$ on a pre-collision slice obeys $R^2=1$ and

$$
R(SG)R=(SG)^{-1}.
\tag{3}
$$

The extra shift just fixes the location of the slice relative to the encounters. Thus forward and reversed finite cylinders of histories have the same weight. Reversibility alone would not imply that equality for an arbitrary initial measure. Here the chosen measure has it.

## 2. An event with two physical consequences

### Where does the information come from?

At any candidate position and tick, define a birth by the incoming phase condition and the four bare modes. Test the *predeclared incoming relation* $X$, asking whether the two first data bits differ. There is no reserved transmitter. In fact, conditional on birth, each input stream alone still gives exactly zero information about $X$. The other stream's head remains a fair independent bit. Change one head at fixed modes, phases and other bits, and both new parities change.

The phases meet the two-column condition with probability $1/4$. Each direction has bare mode probability $1/16$ and dimer mode probability $1/8$. The birth probability per candidate start is

$$
p_0=\frac14\left(\frac1{16}\right)^2=\frac1{1024}.
\tag{4}
$$

This selection costs ten bits of surprise. It is not a preparation of the four data bits, which remain unrestricted. The reverse reaction has exactly the same probability, since a pair of dimers is compatible with probability $1/4$. A rare local configuration and a low-entropy boundary for the whole universe are different assumptions. The first is essential here.

If the set of possible events were defined after examining the outputs one could call whatever was repeated the event. Section 4 keeps the input question fixed and changes the law instead.

### How long does a new body last?

On an outgoing path the chance per subsequent tick of a first transfer is $b=1/64$ conditional on still travelling undisturbed. The analogous absorption hazard is $c=1/128$. Indeed an independent opposite pair supplies the required phases with probability $1/4$. Its modes are bare with probability $1/16$, or form a dimer with probability $1/8$. For a given dimer only one quarter of those dimers are compatible. Denote the probability of neither reaction by

$$
a=1-b-c=\frac{125}{128}.
\tag{5}
$$

The letters $a,b,c$ here and below denote probabilities when used outside the collision tables. The mean number of subsequent ticks to the first reaction is $1/(b+c)=128/3$. The lifetime is finite almost surely. The relation may outlive one set of constituents through (2).

**Why the fresh-pair calculation is valid · E2.** Work in the frame of an outgoing dimer. The next opposite pair arrives from two columns farther ahead. Encounters centered across just one end are inactive for this dimer. While it travels intact, all encounters beyond its leading edge are therefore a closed permutation on the exterior fields for that step. Initially, at birth, the two crossing boundary operations are also excluded by the active phase pattern. The unconditioned incoming exterior is independent on the two sides. A product exterior remains product and independent of the inspected path. In each step two opposite field values leave the exterior toward the dimer. The unexposed exterior remains independent of them, even after conditioning on the result of their collision. Induction gives the same hazards at every first encounter. The two departing arms use disjoint exteriors, so their first reaction times and types factor conditional on the birth data. The hazards do not depend on those data. After an arm reverses its motion, it faces the previously traversed interior. We do **not** use the same independence argument there.

### A common time of inspection

Label the birth tick 0 at columns 0 and 1. A transfer at tick $j$ on the originally positive arm occurs at columns $j,j+1$. Immediately after streaming to tick $H$, if no later reaction has occurred, the renewed pair starts at $2j-H$. The original moving positions start at $H$. The negative arm has the reflected starting positions $H-2j$ and $-H$.

For a fixed test choose $H=32$. Require the first reaction of each arm to be a transfer in ticks 20 through 31 inclusive and no later reaction on that renewed pair before the reading. The final records start at positions from $8$ to $30$ and from $-30$ to $-8$. The supports and original moving positions are disjoint. The reader of each record receives only its own pair. Changing either pair after separation cannot affect the other answer in that readout. No copy of the original data or list of the intermediate encounters is given to the parity decoder.

Let $F$ be this two-arm route, conditional on a birth. A direct, conservative interval follows without a new independence assumption. Both first transfers in the last tick suffice. Both first transfers somewhere in the window are necessary. Thus

$$
\boxed{\displaystyle
(a^{30}b)^2\le P(F\mid{\rm birth})\le
\left(b\sum_{k=19}^{30}a^k\right)^2
}
\,.
\tag{6}
$$

The numerical lower and upper bounds are approximately 0.00005884 and 0.01107168. The lower construction has a positive probability for any finite delay $H\ge4$ by replacing 30 with $H-2$. It gives arbitrarily distant finite examples with a rate decreasing exponentially in distance. It does not imply an unlimited supply of records at arbitrary distances in a typical finite region.

### What is being selected?

An analyst with the complete spacetime history can locate the two renewed pairs, since the transfer times determine the addresses. This is an external selection cost. The test does not grant each local reader knowledge of the event's location, age or even of its existence. We assess those separately. We count failures before selecting the readable pairs. Discarding original carriers means excluding them from the readout. They still evolve elsewhere under the same closed law. The requirement on later survival can depend on the environment and data. We therefore restrict claims of full statistical factorization to the synchronized case proved next.

## 3. Four different tests of independence

1. **Separation.** The two pairs at tick 32 have disjoint material support, distinct from the original outgoing positions.
2. **Local use.** The two data bits of each dimer specify $X$ by equality alone. No common labels for zero and one are needed to test equality under a simultaneous relabeling within a pair. The law still provides a compatible binary interface.
3. **Independent disturbance.** Invert one data bit of one dimer after the transfer. Just that answer changes. One can discard all other fields and read the surviving dimer.
4. **Statistical independence given the event.** The full records $M_1,M_2$ should satisfy $P(M_1,M_2\mid X,F_*)=P(M_1\mid X,F_*)P(M_2\mid X,F_*)$, where $F_*$ fixes the two first transfers to the same tick and inspection immediately after streaming. Both records must still predict $X$. Unconditional independence would be impossible for two perfect reports of the same nonconstant bit.

**The base law fails the fourth test.** After a simultaneous first transfer, (2) makes the two new heads and two new subscripts independently fair, even at fixed $X$. But let $p$ denote the two-bit phase vector of the original positive-going pair. The other vector is $p\oplus 01$ by the birth condition. A transfer requires the new material to have the complementary vector at each side with the same mask $01$. Thus the renewed phase vectors are $p\oplus01$ and $p$. The value of $p$ stays uniform because the survival and transfer probabilities are phase-independent. The full new records share exactly **two additional bits** conditional on $X$ and $F_*$. A test of just the data would have missed them.

### A separate, reversible repair

Add one independent uniform spectator bit $\rho$ to every moving field value. These bits are retained by their own moving positions. At a transfer only, for each of its two columns use

$$
(\phi^+,\phi^-)\mapsto
(\phi^+\oplus\rho^+\oplus\rho^-,\ \phi^-\oplus\rho^+\oplus\rho^-).
\tag{7}
$$

Both transformations are self-inverse and preserve every $g_i$ within the current tick. Birth and absorption are unchanged. The complete permutation, reversal and stationary product arguments still hold. Later phase alignments can differ.

**Proof of full conditional independence for $F_*$.** In the first transfer on each side the previously unused spectator bits of the *old* dimer are independent and uniform. Neither the birth nor its earlier survival consulted them. Condition even on the old phases and on the new spectators. The two old spectator bits on each side make the two outgoing phase bits of that side independent and uniform. The two sides use disjoint masks. By (2) the new subscript and head are uniform independent bits from the incoming bare data. Only parity remains dependent on the event. Thus, in each fixed $X$ class, all 64 possible complete renewed states on each side give all $64^2$ pairs uniformly. The material is statistically independent **conditional on the common bit and specified route**.

For a matched count, equip the base model with the same unused spectator bits and hold them passive. Exhaust the 16 input data assignments, 16 combinations of bare target data, four initial phase vectors and $4^4$ old and new spectator assignments. This is 262,144 local environments for the synchronized transfer calculation. It enumerates every allowed assignment at that stage, not every full world history.

| Law, per value of $X$ | States on either side | Joint support | Residual information |
|---|---:|---:|---:|
| Passive spectators | 64 | 1,024 | 2 bits |
| Phase exchange (7) | 64 | 4,096 | 0 bits |

Every supported joint value has the same multiplicity in its row. Given the event, the joint law factorizes only in the second row. The old material and environment have not been destroyed. The extra bits carry a cost in state space and shift the correlations outside the two retained pairs. They require no initially pure bits. This calculation does not automatically apply after further path-dependent survival tests.

**Can the record do anything?** For a dimer of subscript $s$ send a test dimer with proposed parity $y$ and subscript $s\oplus y$ at aligned phases. The pair disassembles by (1) exactly when $y=X$. This follows for all eight dimer contents and both choices of $y$. The response is a distinct physical change. It requires access to the subscript, control of the probe and a destructive encounter. It does not derive a scientist who can arrange it.

## 4. Put the proposal at risk

### Count all births first

In 16 independent random rings of width 4,096, examine all positions at ticks 0 through 127. Continue through the required observation times. This gives 8,388,608 candidate origins, with 8,192 births expected from (4). No birth is inserted in these runs. The counting rule uses the incident data before the update. The alternative route tests use separate samples.

| Results at tick 32 relative to each birth | Count among 8,265 births |
|---|---:|
| Neither arm passes the window and survival test | 6,830 |
| Exactly one passes | 1,360 |
| Both pass | 75 |
| Both pass and both answers are right | 75 |

The joint yield in this particular test is **0.9074% of births**. Both first transfers occurred in the window in 82 histories. Seven of those failed the subsequent survival requirement. The 75 successes are genuine examples. They give no general high probability of survival. A failure in this table can include a valid earlier record, a later transfer or a body outside the specified observation region. Origins on the same ring can overlap, so we do not assign independent binomial errors to the 8,265 cases.

### Hold the surroundings fixed

Use 32,768 separate random rings, each conditioned on one central birth. This conditions only the local modes and the phase trigger. We retain all values of the input data and sample all other fields from the uniform law. Change one incident head bit and run the entire history again.

| Paired outcome | Trials |
|---|---:|
| Both histories pass at the same two addresses | 217 |
| Only the original passes | 112 |
| Only the changed history passes | 108 |
| Neither passes | 32,331 |

In **217 of 217** histories surviving both settings, both answers switch. That is **217 of 32,768** before the paired survival requirement. The two histories need not keep the same later reactions when the parity changes. The 220 one-sided successes are important failures of robustness. In the original set of 329 dual successes, inverting one bit of one final pair made that report wrong in all 329 while leaving the other correct in all 329. The local decoder reads just its own material.

### Keep agreement but take away the right history

Use the same incoming samples, holding the definition $X=a\oplus c$ fixed.

* **Wrong relation.** Exchange the roles of head and tail on both bare inputs in the birth bijection and change its inverse consistently. The emitted parity is $b\oplus d$. The set of possible reaction images and the transfer rule are unchanged. The two outgoing statements agree perfectly while generally answering a different question.
* **Remove transfer of parity.** Replace (2) by $(D(s,b,X),O(u,v))\leftrightarrow(O(b,b\oplus X),D(s,u,u\oplus v))$. The shape and subscript cross streams. Each stream's original data stay in place. The replacement is reversible. The new parity is locally unrelated to $X$ at a first transfer. Some information can remain in the two subscripts taken together.
* **Phase exchange.** Run (7) on a new set of independent rings with the additional bits. The factorization claim is confined to $F_*$, irrespective of other yields.

| Law | Birth trials | Both qualify | Reports agree | Both report $X$ |
|---|---:|---:|---:|---:|
| Original | 32,768 | 329 | 329 | 329 |
| Change just the first input head | 32,768 | 325 | 325 | 325 for the new $X$ |
| Wrong relation | 32,768 | 337 | 337 | 172 |
| No parity transfer | 32,768 | 315 | 166 | 69 |
| Phase exchange | 32,768 | 266 | 266 | 266 |

These are counts after applying the same physical window. Changing the law can change which histories qualify. We do not treat the rows as controlled changes of a fixed group of survivors. The first two rows have the paired analysis above. The fourth row scores the designated parity, leaving the subscript correlation visible only to a joint reader. A descriptive 95% Wilson interval for the original conditional yield is 0.902% to 1.118%. For phase exchange the analogous interval is 0.720% to 0.915%. For count $k$ in $n$ trials take $\hat p=k/n$, $z=1.96$, center $(\hat p+z^2/(2n))/(1+z^2/n)$ and half-width $z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}/(1+z^2/n)$. These intervals refer to the independent, birth-conditioned samples only. The upper confidence limit can exceed (6) because the interval calculation does not impose the analytic ceiling. A lower observed yield with altered routing does not by itself establish a new asymptotic rate.

**Small counts matter.** In the original conditioned run there were zero cases with both first transfers exactly at tick 31. The expectation from (6) was about 1.93. The phase extension had two at tick 31 and 31 simultaneous first transfers somewhere in the window, counting those before further reactions. The latter expectation is about 30.44 from $32768\,b^2\sum_{k=19}^{30}a^{2k}$. The exact factorization result comes from the conditional proof and finite enumeration, not from fitting a distribution to two observations.

### How much was built into the rule?

Keep the same 16 bare inputs and 16 allowed birth images. Choose a bijection between them uniformly and its inverse for absorption. Each image still has perfectly matching parities. For the predeclared $X$, the eight positive inputs map into a uniformly chosen eight-element subset. If $k$ of those images have positive parity, then exactly $k$ negative inputs also have the desired negative parity. Thus

$$
P(k)=\binom{8}{k}^2\Big/\binom{16}{8},
\qquad P(\text{correct}\mid k)=k/8 .
\tag{8}
$$

Only two subsets give a perfect parity readout up to a fixed reversal of labels. Their fraction is $2/\binom{16}{8}=1/6435$. This is a control on the *chosen input question and parity decoder* in a specified family. It includes other reversible bijections that need not commute with velocity exchange. It does not estimate a probability over fundamental laws. The matched alternative above retains the velocity symmetry. The mechanism selecting the correct incoming relation is a substantive feature of (1).

## 5. Why a correct bit can have almost no evidence of origin

Take the phase extension, a fixed candidate origin and the two predetermined readout positions for both first transfers at tick 31. Call this precise route $E_*$. Include its birth probability. At equilibrium

$$
p_* = P(E_*)=\frac1{1024}\left[\frac1{64}
        \left(\frac{125}{128}\right)^{30}\right]^2
      \simeq 5.746\times10^{-8}.
\tag{9}
$$

Given this route and the event bit, each final pair is uniform over its compatible internal states and independent of the other by (7). Averaging over $X$, the single-pair law equals the ordinary equilibrium law conditional on being a dimer. This holds even if its phases and spectators are available. At a given address the background probability of a dimer is $1/8$. By Bayes' rule **every particular complete state of one such dimer** gives posterior $8p_*$ for that particular route.

The two specified positions are disjoint. Under the equilibrium reference they are both dimers of equal parity with probability $1/128$. Conditional on $E_*$ their joint law equals that reference conditioned on this coincidence. Even the complete pair of matching records gives posterior $128p_*\simeq 7.35\times10^{-6}$ for the specified route. Incompatibility gives posterior zero.

This is about a particular source, trajectory and time. There may be many other shared causes. We have not computed the probability of *any* common past. A trusted external announcement that the event happened, an identifying label, access to neighboring witnesses or a different prior would change the answer. The tiny posterior demonstrates how much an analyst spends by knowing the trajectory. It is not the probability that a parity decoder errs when the route really occurred.

### A general bound on source identification

Here is a broader question independent of the collision law. Can many separate readers reliably certify the same event **and** report its value, when they must also operate on backgrounds where the event did not happen?

Fix the readers, their local decision rules and their timing before seeing the answers. Each reports one of $d\ge2$ labels or abstains. A target event $E$ has probability $p>0$. Its $d$ alternatives are equally likely conditional on $E$. A genuine positive report must give the right label **and** correspond to an actual target event. Let

* $r>0$ be the minimum, over labels, of the probability that all $m$ readers report that label given that it genuinely occurred.
* $q_i$ be the probability that reader $i$ is right about both occurrence and label given that it issued a report. Write $Q=(\prod_i q_i)^{1/m}$.
* $a_i$ be its unconditional probability of issuing a report, and $p_{ij}$ the unconditional probability it reports label $j$.

The event may be correlated arbitrarily with the data. The condition on the **unselected report distribution** is

$$
P(\text{all report }j)\ \le\ \kappa\prod_i p_{ij}^{1/k},
\qquad 1\le k\le m,\quad\kappa\ge1 .
\tag{10}
$$

For independent local states and separate readouts take $k=1,\kappa=1$. More generally take $\kappa=1$ if the reports are classical functions of independent random inputs, each input influencing at most $k$ reports. The inputs can overlap. This is the relevant equal-exponent case of [Finner's inequality, U269](../evidence/sources/U.md#u269). See [U270](../evidence/sources/U.md#u270) for the distinction between classical and quantum networks.

To verify this case directly, write the event as a product of $m$ local indicator functions. Integrate one independent input at a time. At most $k$ factors use that input. Apply Hölder with exponent $k$ to those factors, padding with ones if necessary. Replace each affected factor by its $k$-norm in that input. Successive replacements combine into the $k$-norm over the independent inputs. At the end the result is the product of the marginal probabilities to power $1/k$. This proof does not assume that disjoint locations in an arbitrary interacting universe have independent states. A shared variable used by everyone can make $k=m$. One can instead allow a measured excess factor $\kappa$, but it must bound the probabilities in (10) on the actual unselected population.

**Proposition · E2.** Under these premises,

$$
\boxed{\displaystyle
p\le\frac{\kappa}{r}\,d^{\,1-m/k},\qquad
Q\le\left(\frac{\kappa}{r}\right)^{k/m}
          \left(\frac{p}{d}\right)^{1-k/m},\qquad
rQ\le\kappa\,d^{\,1-m/k}.}
\tag{11}
$$

**Proof.** The probability of all reporting $j$ is at least $pr/d$. Apply (10), take power $k/m$ and sum over labels. A second Hölder inequality gives

$$
d\left(\frac{pr}{d\kappa}\right)^{k/m}
\le\sum_{j=1}^d\prod_{i=1}^m p_{ij}^{1/m}
\le\prod_{i=1}^m a_i^{1/m}\le1 .
$$

This proves the first claim. Each $q_i a_i$ is at most $p$. Divide $p$ by the lower bound on the geometric mean of $a_i$ to get the second claim and substitute the first to get the third. The proof still holds if local operations include private randomness. A reference or search procedure shared among readers must be accounted for in the unselected law.

For eight independently distributed readers, two labels and perfect joint recall, the geometric mean of the local precisions cannot exceed **1/128**. With independent sources each shared by at most two readers the corresponding limit is 1/8. To attain both 90% joint recall and 90% geometric precision with eight readers and a product comparison ($k=1$), some common-label probability must exceed its product estimate by a factor of at least $0.9^2\,2^7=103.68$. These statements constrain a full reporting protocol with false alarms. They do not limit accuracy on a sample guaranteed in advance to contain the event.

**Tight example.** Let $m=nk$ and take $n$ independent uniform variables $X,N_2,\ldots,N_n$ modulo $d$. Define $E$ on the input by all $N_j=0$, with label $X$. Reversibly replace the variables by $X,X+N_2,\ldots,X+N_n$. These are independent uniform variables unconditionally. Allow a group of $k$ reporters to read each coordinate. Everyone always reports. Then $r=1$ and $Q=p=d^{1-n}$, attaining all three bounds at $\kappa=1$. This illustrates the overlap allowance. The $k$ readers of one coordinate do not provide $k$ independent physical copies. With $n=1$ the same construction makes the bound trivial. A global shared cause is a genuine alternative to a product reference.

This adds a requirement absent from the selection-cost argument of [note 23, equation (6)](23-ordered-memory.md) and the preparation calculation of [note 25, equation (11)](25-reversible-archive.md). Readers must make a decision when no experimenter has told them which histories count. The statement applies at fixed addresses. Using the trajectory to choose the two successful bodies in section 4 is **not** a test of (11) for fixed, independently distributed reports. Equation (9) uses fixed addresses explicitly.

### A second limit when only the bit matters

For comparison, suppose the unselected reports are $m$ independent unbiased votes, with no abstention, and rate $p$ of selected cases. The number $K$ of positive votes has the binomial law with parameters $m,1/2$. Even an analyst assigning the most favorable true answer to each configuration can credit at most $\max(K,m-K)$ correct votes. Select the largest $p$ fraction of that score, splitting ties as necessary. The mean of that upper tail divided by $m$ is the exact upper envelope on average accuracy if arbitrary selection and labeling are allowed. Complement symmetry lets the labels be balanced. This is a deliberately permissive ceiling. It does not exhibit an endogenous cause.

| Readers | All cases | Best quarter | Best 1/64 |
|---:|---:|---:|---:|
| 2 | 75.00% | 100% | 100% |
| 8 | 63.67% | 78.91% | 93.75% |
| 32 | 57.00% | 64.44% | 73.83% |
| 64 | 54.97% | 60.29% | 67.06% |

For our model, the product reference is a consequence of a uniform full slice and a permutation. For an actual universe, correlations, observational selection and shared infrastructure must be measured or bounded. Even strong correlations do not tell us whether the shared variable was dynamically written, inherited from an earlier state or supplied in a reference.

## 6. Do the records select a common past?

### The same process can be read in reverse

An event in (1) produces two lines carrying $X$. In a transfer one line enters and one leaves with $X$. In an absorption two compatible lines carrying $X$ end together. Draw an undirected connection between the lines at each creation or absorption and connect each incoming line to its successor at a transfer. Continue nonreacting dimers across the tick. Every internal connection in this description has degree two. The parity is constant along each connected path.

Thus there is an alternative description of the same record data by unoriented paths, with births and absorptions appearing where a path turns with respect to the time slices. This statement concerns the recorded parity, not the full microscopic state. It cannot by itself predict whether an arbitrary entrance will birth a dimer. A path can cross a time slice more than twice. There is no theorem limiting every possible common history to two reports. The construction does show that observing a pair of equal reports alone need not identify a direction of production.

Let $N_t$ count dimers on both streams of a periodic line of width $W$. A pre-existing dimer cannot be changed at only one end. A new one cannot form across the edge of an active pair because both $O$ and $D$ have a first mode different from $R_s$ and a last mode different from $L$. Let $B_t,A_t$ count births and absorptions at tick $t$. Then

$$
N_{t+1}-N_t=2(B_t-A_t),\qquad
\left|\sum_{t=0}^{T-1}(B_t-A_t)\right|\le W/2 .
\tag{12}
$$

Each stream holds at most $\lfloor W/2\rfloor$ nonoverlapping dimers. Streaming does not change their count. This proves (12), including for deliberately atypical states. In equilibrium the mean imbalance vanishes at each step by (4). In an open subregion one must also count flux across its boundary. Balanced numbers allow considerable writing, loss and renewal. They rule out permanent net production at positive rate on this fixed ring. They do not bound all notions of thermodynamic entropy or subjective passage.

### Local orientation and relative agreement

Consider a specified positive-going dimer just before a collision. Ask whether it was born in the immediately preceding tick and whether it will be absorbed in the immediately following collision. These are physical questions about adjacent events, not beliefs inferred from the bit. The preceding partner can be tested by inverting the preceding gate. It is now two columns behind the dimer's starting position. The next partner occupies the two columns at its present position. These are disjoint regions on the opposite stream. The following count uses the base law. Condition on the dimer's own complete state. Each partner has 256 equally likely two-column states, two of which meet the required phases and compatibility. Hence the two questions are independent fair-in-direction tests with the same small probability $1/128$ each.

| One-tick evidence, given any of the 32 local dimers including phases | Partner assignments out of 65,536 |
|---|---:|
| Birth only | 508 |
| Absorption only | 508 |
| Both | 4 |
| Neither | 64,516 |

For two fixed locations separated enough that these neighborhoods are disjoint, the signs agree with probability one half conditional on both having a unique sign, even if one also fixes equal internal parities. This follows from independence on the common equilibrium slice. It is **not** a measured rate for the two descendants selected by a known birth. Selecting such a route explicitly gives them a common earlier event. Its reverse gives them a common later event with the same probability.

The one-tick sign is a narrow diagnostic. Reversal symmetry does not exclude two sectors with all internal arrows aligned and opposite global signs. For example, distribute one fair sign to all sites as a common variable. Everyone agrees while the overall law remains invariant under flipping all signs. This rival violates the product assumption for those reports and consumes a shared degree of freedom. No such global sign was derived here. Ordinary thermodynamic records also involve far more than one collision.

### Could a quantum account change the result?

A permutation acting on basis vectors defines a unitary. Orthogonal values of a classical label can be carried into locally distinguishable sectors. On a coherent superposition the same unitary maps a sum of input basis vectors into a sum of correlated branches. It does not give independent copies of an arbitrary unknown state. The full uniform ensemble corresponds to the maximally mixed state on a finite ring. Conditioning on the input sector supplies the correlations tracked in the experiment.

No quantum measurement postulate, unique history of outcomes or experience follows from this embedding. Equation (11) uses the distribution of reports and applies whenever (10) holds. The independent-input derivation supplied here does not cover arbitrary multipartite entangled sources.

## 7. What has been checked?

[Source code](../experiments/disjoint_records.py) · [Complete count tables](../experiments/disjoint_records.json) · [Independent checks](../tools/verify.py) · [Environment](../REPRODUCING.md)

**Mathematical and numerical evidence · E2/E4.** The generator uses NumPy's `default_rng`. Integers encode mode, data and phase, with one additional bit in the extension. The reproduction script compares every integer output, including the full two-reader counts and the counts by ring. The interval in (6) is also checked from rational geometric sums. The independent vote envelope is checked using its integrated upper tail.

| Seed | Test and scope |
|---:|---|
| 260001 | For each of the original, wrong-relation, no-transfer and phase exchange laws, evolve eight rings of 1,024 columns for 64 ticks. Undo each transition, then separately reverse by velocity exchange with the slice shift. Recover every field and the reversed reaction list. |
| 260002 | Scan every origin on 16 rings, with the initial sample and follow-up lengths in section 4. Record all births, including later failures. |
| 260003 | Sample in batches of 1,024 on 208-column rings. Use the same initial fields across the original, head flip, wrong relation and no-transfer trials. Force only the bare modes and phase eligibility at the selected origin. |
| 260004 | Draw another 32,768 birth-conditioned rings with independent spectator bits for the revised rule. |

The half-width 104 exceeds $3H+1=97$, covering the largest displacement plus a conservative two-site-per-tick dependence cone. The 16 large rings provide overlapping spacetime samples and are reported separately. The presence of a designated origin in the intervention trials must not be used to argue for ordinary incidence. The phase extension, complete-state dependence test, source precision bound and adjacent-time diagnostic were developed after seeing the first simulation. The second seed for the extension is a new synthetic sample. These are internal calculations and retrospective checks, not a registered experiment or outside replication.

The direct-transfer calculation checks every new local state with its own disassembly probe. The local permutation table, including the symmetry under exchanging streams, is checked exhaustively. The sweep checks nonoverlapping collisions and complete reversibility of full histories. A development run of the phase extension failed reversal because the update discarded the extra spectator bit. Preserving that bit in the field representation restored the inverse and left the base summaries unchanged. No failed base histories were dropped to obtain the reported frequencies.

### Relevant earlier work

* [Margolus, U130](../evidence/sources/U.md#u130) develops reversible collision models of computation. [D'Souza and Margolus, U259](../evidence/sources/U.md#u259) model reversible aggregation with energy exchange. The dimer here has a joint kinetic rule but no binding energy.
* [Riedel and Zurek, U267](../evidence/sources/U.md#u267) and [U268](../evidence/sources/U.md#u268) examine redundant records in scattered light. [Korbicz and colleagues, U265](../evidence/sources/U.md#u265) relate objectivity to broadcasting. The role of full conditional independence is particularly clear when reading [Le and Olaya-Castro, Q08](../evidence/sources/Q.md#q08), the [comment, Q15](../evidence/sources/Q.md#q15) and the [reply, Q09](../evidence/sources/Q.md#q09) together. We used the full two-record joint law. Agreement on one label alone fails that test.
* [Unden and colleagues, U266](../evidence/sources/U.md#u266) examined information about the state of a nitrogen-vacancy center's electronic spin in a nuclear spin environment (E1). Those experiments address records of an identified system. They do not observe these simulated origins, independent transfers or a cosmological time direction.
* [Henson, Lal and Pusey, U271](../evidence/sources/U.md#u271) and [Renou and colleagues, U270](../evidence/sources/U.md#u270) distinguish network structure from observable constraints. The product inequalities are established mathematical tools. Equation (11) combines such a constraint with an occurrence requirement, abstention and validity of the reported label. [Wolpert and Kipper, U137](../evidence/sources/U.md#u137) discuss physical memories with access to both temporal sides.

The specific collision, the two hidden phase bits, the conditional repair and the combined reporting bound are proposed for scrutiny. We make no claim of priority for reversible collisions, redundant records, the use of independent inputs or time-symmetric descriptions. The history of a physical model and a test of record provenance solve different problems.

### What would falsify the implementation? · E5

A reversible array could separately prepare the incident mode combinations and all 16 input data assignments. Verify the inverse, transfer into new material, and the two single-pair disassembly tests on separate trials. Compare the original relation with the wrong relation at identical controlled incoming data. When the two candidate parities differ, the ideal models predict opposite answers even though both predict perfect agreement. If the independently bounded probability of any preparation, propagation or reading error in a trial is at most 0.02, the predicted probabilities of the original answer are at least 0.98 and at most 0.02 respectively on this subset. Fix the calibration and sampling plan before observations.

A distinct test would compare the complete phases of transferred pairs at fixed simultaneous handoff. In the base model the two phase vectors differ by mask $01$ with certainty. With (7) they do so with probability $1/4$. Count every attempted route and report survival alongside this conditional statistic. A failure of the ideal gap after calibration would reject the specified mechanism. No laboratory trials were performed. Even a successful implementation would not identify the laws of our universe.

## 8. Verdict on the underlying theory

| Charter direction | Result that survives | What is still missing |
|---|---|---|
| Structure and dimensions | Two-site structures form, act jointly, transfer and disassemble. There is no permanent list of dimers | The space, velocity channels, allowed modes and phase alignment rule were supplied. Binding forces and measured dimensions remain unexplained |
| Time | A common event can precede two records in one history. The reverse has the same weight, and net growth is constrained | Local event counting does not derive clocks, a common thermodynamic gradient or a preferred orientation |
| Quantum observation | Distinguishable classical alternatives can be written into separate physical supports | A unitary embedding supplies no unique outcome or derivation of quantum probabilities |
| Consciousness | No consciousness premise is required to form or read these correlations | There is no test for a subjective experience or a mechanism connecting it to physical records |
| Self and memory | A relation persists through the replacement of every field position that first carried it | A single transferred bit is far short of autonomous maintenance, accumulated history or identity through damage |
| Limits of local access | A local copy can be right about a label and still be nearly uninformative about its origin | Finding a route without an external history, validating multiple sources and keeping local references all cost resources |
| Causation and agency | Changing one incoming bit changes two separated answers on matched surviving paths | The intervention set is specified. No agent selecting and performing these tests arises here |
| Ontology | A history of births and absorptions admits an alternative description by unoriented paths | A local observer needs a new discriminating prediction to choose between equivalent descriptions |

**What failed.** The existence of several readable physical records does not force a shared time direction. Even the entire inference from local agreement to a specified common origin fails without information about the background. Neither a phase convention nor perfect correlation is sufficient evidence of independence.

**What survived.** In a specified reversible rule, ordinary fluctuations can create material patterns and transfer a genuinely relational event bit onto disjoint new supports. The revised law gives full conditional independence in the synchronized construction. This is a conditional mechanism. The underlying rule contains the coupling that makes a particular bit important. The event itself, the participating sites and their time are not designated in the neutral run. The much stronger claim that space, persistent matter, observers and experience have a unique common origin remains open.

**Next proposal · E6.** Seek a correlated equilibrium or a dynamically growing history in which the same interaction that forms matter also makes the provenance of new records locally trustworthy. Distinguish a shared background sign from the transmission of fresh information by conditioning on the background and changing only the local event. Require the readers to locate one another and validate a sequence of reports using their own stored evidence. Count false reports on periods with no target and include the cost of the clocks and references. Compare both orientations at equal preparation cost. A surviving model must explain where the correlations needed to escape (11) originate, why they support many fresh reports, and why their orientation persists.

Mathematical structure, a physical mechanism inside a model and an ontology of experience remain three different claims. Identifying the last with agreement among records would add an untested philosophical premise (E7). The whole program remains open to independent mathematical review and external replication.

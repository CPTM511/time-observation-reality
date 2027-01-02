# An illustrated guide to the research

[Project overview](../README.md) · [Current assessment](../STATUS.md) · [Research notes by release](../CHANGELOG.md) · [Programs and results](../experiments/README.md)

Choose a question below. These short introductions group the studies by subject. Each links to a derivation, calculation or source. The [assessment](../STATUS.md) records which conclusions changed as the project developed.

1. [What can an observer infer?](#what-can-an-observer-infer)
2. [Where do space and interactions come from?](#where-do-space-and-interactions-come-from)
3. [How does a common past form?](#how-does-a-common-past-form)
4. [What makes a quantum record accessible?](#what-makes-a-quantum-record-accessible)
5. [Where do models meet observations?](#where-do-models-meet-observations)

## What can an observer infer?

Start with the test for distinguishing two possible worlds, then try it on the duration between two slices of spacetime.

### When can a record determine a fact?

Let $\omega$ denote a candidate physical model and its preparation. An observer $O$ has access to a family of procedures $\mathcal A_O$. For each procedure $a$, the observer can in principle learn a distribution over records $r$, including failures and missed detections.

$$
F_O(\omega) = \bigl(P_\omega(r\mid\operatorname{do}(a))\bigr)_{a\in\mathcal A_O}.
$$

A target quantity $T$ is identifiable over the candidate family exactly when

$$
F_O(\omega_1)=F_O(\omega_2)
\quad\Longrightarrow\quad
T(\omega_1)=T(\omega_2).
$$

This gives a practical way to challenge a theory. Construct two models that agree on every available record. Make the proposed quantity differ. Then ask which new measurement would separate them. The three-clock example below uses maximal proper time as the target. A different experiment might target a hidden spatial direction, a phase relation or a condition for observers to agree.

Even an identifiable quantity can require an impractical number of observations. [The short-window example](../paper/README.md#finite-access) shows how large the gap between mathematical possibility and experimental access can be.

### Clocks inside a universe

**Could two universes leave exactly the same records of pairs of events, yet allow radically different amounts of time to elapse?**

In one four-dimensional construction, they can. Draw two events independently by physical volume. Their relative coordinates and causal order have the same distribution in both models. Yet between two specified slices, the longest possible proper time in one model is about **1.86 times** that in the other.

What would it take for an observer inside such a universe to tell which one they inhabit?

![Six synthetic three-clock tests. With 508 levels per clock, joint measurement reaches about 77.452 percent success. Reading each phase once permits at most 50.069 percent.](../figures/clock-readout.svg)

*Each column represents a different construction. The green dot gives the optimal joint success probability. The amber diamond bounds the success of one specified phase readout. At 12 levels the markers almost coincide.*

In the final case, three clocks share an unknown initial phase. Each model is equally likely. Read each clock’s phase once and even the best use of the three answers barely improves on a coin flip. Preserve the quantum state of the three clocks and measure them together, and the optimal success probability rises to **77.452%**. Restrict the receiver to a short segment of each wave and almost all of that advantage disappears.

This is a mathematical example. It requires coherent access to the signal. The 1.86 ratio compares maximal proper times between slices, and says nothing about the ages of particular observers.

[Read the argument](../paper/README.md#three-clocks) · [Inspect the integer bounds](../experiments/arc_cert.json) · [Run the calculation](../experiments/arc_cert.py) · [Challenge the result](https://github.com/CPTM511/time-observation-reality/issues/3)

[Back to the guide](#an-illustrated-guide-to-the-research)

## Where do space and interactions come from?

Compare a single quantum state with a law of possible changes. Then ask what it costs to obtain a spatial neighbourhood.

### Could a universe derive its own parts from a single quantum state?

Imagine knowing the complete quantum state of a universe, but having no labels for places, clocks or observers. Could you predict whether a signal can travel from one end of that universe to the other?

Research note 3 gives two finite worlds with the **same abstract state, the same mathematical flow and the same three-site interaction graph**. One can transmit a bit from end to end. In the other, an intervention at one end has no influence on the other under uninterrupted evolution. The difference lies in which operations count as local.

A richer proposal supplies a family of physical changes that the universe allows. We recover the three sites even after scrambling their labels and bases. The recovery fails if every operation generated by composition is treated as elementary. Explaining which changes nature privileges is now a central test of the proposal.

[Read the argument and its limits](03-whole-state.md) · [Reproduce the examples](../experiments/whole_state.py) · [Challenge the proposal](https://github.com/CPTM511/time-observation-reality/issues/6) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.3)

### Which changes are elementary?

Suppose the only new physical input is a rule for how strongly possible changes disturb each observable. Could that rule reveal what the universe is made of, which parts can affect each other and why memories point toward the past?

In a finite family of quantum models, **a joint change of two sites is elementary, while turning one site alone takes a sequence of joint changes**. We recover the sites and their connections even after removing their labels. The symmetry that makes this possible also prevents the law from selecting one nontrivial evolution by itself.

![Four equally accurate memories with opposite rates of change. Three improve while a fourth declines, even as total correlation grows.](../figures/record-directions.svg)

Four devices start blank and learn the same bit. At the marked instant each gives the correct answer with probability 93.3%. Three are improving. The fourth is already losing information. This reversible model tests the idea that increasing total correlation aligns every local record. It makes no claim about how fast a person feels time passing.

[Read the proposed law and its failure tests](04-primitive-changes.md) · [Reproduce the results](../experiments/primitive_changes.py) · [Check the ion evidence](../data/README.md#five-ion-comparison-in-research-note-4) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.4)

### Can the same law make space and a past?

Give each cell in a possible universe only three reversible moves and their inverses. Reward routes that meet and records that agree. Can one rule produce both a spatial neighbourhood and an arrow of time?

**Limiting the number of neighbours still leaves too many ways to connect them.** In the model we can count how unlikely it is to get a connected space in which the number of reachable cells grows at most as a fixed power of distance. Even a complete set of accurate records cannot make such a space typical at fixed comparison strength. Requiring every pair of moves to commute can restore local lattice volumes if we also require connectivity. Each restriction needs its own explanation.

![Four equally accurate records respond differently to a fresh bit. Two rival explanations of a directional history become hard to distinguish as records accumulate.](../figures/space-records.svg)

A time-symmetric rule can produce a direction by giving extra weight to whichever end has more accurate records. The catch is that **choosing one special end by a coin toss makes almost the same predictions**. With 96 links in the example, the largest difference in event probabilities between the two complete history laws is about 0.0000000000324. Even a fresh input cannot reliably tell them apart under the same response rule.

These are proofs and finite calculations for specified ensembles. They leave the origin of physical time, observers and experience open.

[Read the study and its failure tests](06-space-and-records.md) · [Reproduce the counts](../experiments/space_records.py) · [Inspect the results](../experiments/space_records.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.6)

### Do observers need three dimensions?

A hot instrument has to lose heat. A distant instrument has to collect enough of a signal to recognize it. Could the same physics let both instruments work only in a three-dimensional world?

In a simple model, steady cooling requires more than two dimensions. Stable circular orbits under a particular force require fewer than four. A very large array of independent readers also singles out three if the readers have to become arbitrarily accurate at recognizing the sign of a steady source.

![Three tests at twice the distance. In three dimensions a steady source gives twice the squared evidence, a conserved transfer gives half as much and the upper bound on the rate of new information halves.](../figures/observer-dimension.svg)

The distinction is familiar from watching a light in the distance. Detecting that it is on can be easier than reading a rapidly changing message. In the diffusion model the difference persists even if every distant reader shares every measurement. We can bound the rate of news without first assigning the world any spatial dimension.

A one-dimensional counterexample separates two other questions. With a stored copy of what they sent, two readers can both recover the same event even with completely random input signals. Comparing the original and returned signals works equally well in either order. An asymmetry in the incoming signals can tell them which side contains the records, but the interaction alone cannot explain that asymmetry.

[Read the derivation](14-observer-dimension.md) · [Run the tests](../experiments/observer_dimension.py) · [Check the results](../experiments/observer_dimension.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.14)

### Can expansion give observers a past?

In a closed system with no walls, attraction and short-range repulsion can make a bond stable. The same interaction can force the system as a whole to reach its smallest size exactly once and expand away from that point on both sides.

There is a tempting way to turn this into a preference for our three dimensions. Count how often the particles form a close pair. At twice the equilibrium separation, three dimensions win. Change what counts as close and a different dimension wins.

![Three different choices of maximum pair distance favor three different ranks. A separate prepared experiment can store a local choice on either branch of expansion.](../figures/relational-expansion.svg)

We also tried using two pairs as detectors. When we carefully prepared both, a change in the motion of three central particles left a trace in both pairs. At equal conserved quantities, randomizing the velocities made that preparation rare. In the large, dilute, zero-energy limit the usual history under our counting rule has just one surviving pair.

Hide the branch and give each reader three possible energy readings. They identify the input with 75% accuracy under the stated equal weights. Both see the same category, so combining their reports gives no further advantage. Including the equally likely reversed histories leaves the sign of the time coordinate at chance.

The simplest force fails a separate test. It turns the closest point of an orbit in the opposite direction to the [advance observed for the star S2](https://arxiv.org/abs/2004.07187). In a revised family, two orbits can have exactly the same distance at every time while turning in opposite directions. Measuring the angle reveals what the distances hide.

[Read the derivation](15-relational-expansion.md) · [Run the tests](../experiments/relational_expansion.py) · [Check the results](../experiments/relational_expansion.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.15)

[Back to the guide](#an-illustrated-guide-to-the-research)

## How does a common past form?

Follow a signal through a reversible world. Check whether it reaches anyone, whether they can read it and whether the next signal carries new information.

### Can a universe with no preferred future contain observers with a past?

Imagine a complete history that looks exactly the same when reflected, down to the contents of every memory. Could a device inside it still tell which way it has been recording?

**Yes, in a finite model with a recording mechanism.** We give more weight to histories in which adjacent records agree. Neither end is special. We then ask if a device can recover events that played no part in choosing its direction. A device in the reflected half succeeds in the opposite direction.

![The probability of 32 aligned steps rises to 93.88% with 12 independent cues on a balanced ring. The probability of correctly reconstructing all 32 events within a coherent run is 8.13%.](../figures/history-arrows.svg)

A less restrictive test gives every history exactly as many forward as backward positions. With 12 independent cues per link, a random position has a **93.88%** chance of sustaining one direction for 32 steps. With the same bit copied 12 times, the chance is **2.69 in a million**. The calculation holds the number of registers and the elementary memory accuracy fixed. Requiring exact balance is itself a strong selection.

The most revealing failure comes when we let the **wiring of the observer** vary. For a broad class of memory trees the rule gives no extra weight to any wiring. If each slot chooses its input independently, both sides become equally predictive. The proposal also connects far too many sites when every pair can interact. A second model can reproduce the entire local snapshot while breaking the connection to the apparent past. Checking independent records could distinguish the two. Neither model explains why an observer has conscious experience.

[Read the derivation and counterexamples](05-neutral-histories.md) · [Reproduce the model](../experiments/neutral_histories.py) · [Inspect the numbers](../experiments/neutral_histories.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.5)

### Can a universe earn a past by repeating its local interactions?

Imagine a closed universe that has to reuse the same six moving bits at every cell. Signals travel, collide and return. No one outside the system supplies a blank memory. Give extra weight to whole histories that leave accurate records. Would enough time produce a spatial world full of observers with a reliable past?

**The rule rewards repetition.** In one finite example, agreement alone makes a record match its reference at least 99.817% of the time, but a change to that reference affects at most 0.366% of the channel pairs. Giving a large reward for sensitivity nearly reverses the result. Now at least 99.701% of pairs respond, yet at least 95.49% of the ordered pairs repeat their state four steps later.

![Response bounds and examples of two-step, four-step and twelve-step histories.](../figures/recurrent-records.svg)

Those are bounds for 1,000 cells and 1,000 reversible steps. The longer-run result is more revealing. Away from a precise tie between the two rewards, even a reader with access to **every moving register** has vanishing capacity per cell for additional independent bits at fixed accuracy. At the tie we found a twelve-step counterexample to universal four-step repetition. The spatial obstruction survives throughout.

The study tests one family of closed models. It leaves open other interaction laws, memories encoded in the network itself and the presence of conscious experience.

[Read the proofs and counterexample](07-recurrent-records.md) · [Reproduce the calculations](../experiments/recurrent_records.py) · [Inspect the numbers](../experiments/recurrent_records.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.7)

### Does a reliable past give us reason to trust the next record?

Imagine an observer inside a universe with no preferred direction of time. It can read sixteen records and check each one against its source. They all agree. The device even responds correctly when the source changes. How likely is it to record the next sixteen signals correctly?

**The same verified past permits every answer from zero to certainty.** In a closed model, a signal changes the route between two places. The route itself holds a record. We keep the laws of motion fixed and compare three ways to assign probabilities to entire histories. They give exactly the same odds for every possible display, including the original signal values.

![Sixteen correct entries have equal likelihood in three models, which give different chances of another perfect batch.](../figures/record-forecasts.svg)

Each observer sees only half a track. The laws differ in how the unseen half is related to the visible half. One way to settle the forecast is to require that the probabilities themselves depend only on interactions within observed windows. That is a stronger physical assumption than requiring signals to move locally.

A local direction of recording survives. Access to an extra output removes its advantage. This distinction leaves open why distant observers agree on a past, why one particular history is experienced and whether any device in this example is conscious.

[Read the full argument](08-record-forecasts.md) · [Inspect the calculation](../experiments/record_forecasts.py) · [Check the probabilities](../experiments/record_forecasts.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.8)

### When a change reaches everyone, who remembers it?

Imagine a universe in which two things can interact because they share a comparison. Keep just enough comparisons to relate every pair. Now allow one link to move at a time, carrying its comparison with it. This gives a changing network, a distance and a reversible rule for what happens to the matter on it. There is no preferred starting moment.

Flip one bit and repeat the same moves. In about half of long histories of large systems, **nearly every site changes its answer**. How many of those sites can tell what the original bit was from a single run?

![At 100 million sites two late signs agree 99.87% of the time. Either reader alone recovers the new bit about 50.001% of the time.](../figures/moving-relations.svg)

With only about ten background disagreements among 100 million sites, a pair of distant readers is overwhelmingly likely to agree. Give each the full list of attempted moves. Either one still does barely better than a coin toss at identifying a fresh event. The information survives. Recovering the answer without error for every possible input requires reading **50 million signs on average**.

These are long-time predictions of a mathematical model. Treating all signs equally removes the agreement. The high degree of order in the example is an extra assumption, even though no end of time is preferred. A theory of our common past still needs to explain why the world keeps particular events accessible to many observers.

[Read the argument](10-moving-relations.md) · [Reproduce the census](../experiments/moving_relations.py) · [Check the numbers](../experiments/moving_relations.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.10)

### When can a universe rewrite a shared past?

A medium stable enough to keep a public record may be very hard to update. Suppose a new event must change a hundred displays. If they can change one at a time, the system must spend time with the displays divided. How often does the law of the universe allow that to happen?

**We can bound how long it takes to write a new answer from how rarely the readers disagree.** The bound applies to finite reversible systems and has a quantum version. It counts the cost of choosing a favourable moment to start. It needs no prior spatial metric.

A closed example gives the bound a concrete test. A mobile bit visits 100 displays on a ring, then waits at home. At the same distance in time on either side of a reading, change the source alone. At qualifying moments the change on one side reaches every display. On the other it reaches none.

![In a 10,000-step clock cycle, all readers recover the earlier source at 49.01% of positions and the later source at another 49.01%.](../figures/record-window.svg)

The result has a catch. Hide the clock and even the entire board plus the current source give no clue to which side supplied the answer. The system reuses just two independent bits. Waiting longer increases the fraction of readable moments while slowing the arrival of the next record.

The model supplies an ideal clock and a highly ordered medium. It has no first moment. It still leaves open how observers learn the same direction of time or acquire a succession of genuinely new memories.

[Read the proof and challenges](11-record-window.md) · [Repeat the census](../experiments/record_window.py) · [Check the fractions](../experiments/record_window.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.11)

### Can distant observers agree on the order of events?

Take four observatories around a square. Each pair of neighbors receives its own stream of random pulses. They know their recordings began at most one pulse apart, and they have no labels saying which end to read first. Can they work out whether one of them needs to turn a record around?

The two rows below have only one possible match. Now imagine getting the same answer on every side of the square. If each observatory started one pulse later than the previous one, returning to the first would put it **four pulses later than itself**.

![Two local logs have a unique match, yet their inferred shifts can fail to add to zero around a square. The lower bar counts conflicts among squares with four unique matches.](../figures/overlap-order.svg)

This puzzle has ordinary explanations. An observatory may start its two instruments at different times. Travel times may differ. A common reading direction alone cannot tell us how to synchronize the clocks.

Extend the square into a grid and the number of routes matters. With six pulses per end of each link, relative direction remains recoverable above chance at arbitrarily long range. Five lose that advantage. A line of observers loses it for every fixed finite length. All these conclusions depend on how the observers sample shared events. Let the recordings miss one another often enough and even the grid fails.

How much longer does it take for everyone to learn the same event? On a 101-by-101 grid with independent local resources, messages can move one link per round. Until round 100, at least one reader falls short of 90% accuracy on any shared fair bit. A new bit sent from the center reaches every reader exactly at round 100.

A separate test changes a new pulse after it passes one station. A live carrier changes the second record. Fixed recordings miss the change. A theory of a common past must still explain what carries that pulse, who can keep a copy and why the same side of the event is remembered.

[Read the derivation](12-overlap-order.md) · [Repeat the counts](../experiments/overlap_order.py) · [Check the results](../experiments/overlap_order.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.12)

### Can collisions make a clock and a common past?

Start with quantities that can change in pairs. We ask which changes can cancel exactly, with every participant included and no smaller group able to cancel on its own. The simplest transfers that satisfy this rule form a circle. Now let carriers traveling in opposite directions exchange places whenever they meet.

A counter at a single location gives a testable prediction. If 50 carriers go each way, a tagged carrier comes back after 50 local encounters. The counters elsewhere can start at different readings. No clock has to tell the whole system when to advance.

There is a catch. A carrier can travel around the entire circle without leaving a single copy of its message. We therefore try a second rule. Each carrier has an input bit and a blank register. Every time it meets a carrier whose input is one, it flips its register.

![A pair can read whether the total number of ones is odd or even after one sweep. Another sweep clears the record. At 100 carriers a random encounter gives 50.25 percent accuracy.](../figures/collision-order.svg)

Once every opposite pair has met exactly once, two passing carriers can tell whether the entire circle contains an odd or even number of input ones. Many pairs can see this fact at the same time. Yet the reader who arrives without a timing cue has very little chance of doing better than guessing. The same answer can also be reconstructed from either of the two blank stages. Start with independent random registers and the chance that 25 disjoint pairs chosen in advance all read the right answer after one sweep is just one in 33,554,432.

A shared fact about the present and a memory of a particular event are different achievements. In a second test, a newly flipped input changed many records. The answer those records supplied still gave no clue to whether that particular flip had occurred.

[Read the derivation](13-collision-order.md) · [Run the collisions](../experiments/collision_order.py) · [Check the results](../experiments/collision_order.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.13)

### Can a signal create the matter that records it?

Earlier examples gave the universe ready-made detectors. Here a passing particle can do two things at once. It can leave two particles bound together and set the strength of their bond. A second pair far away can preserve the same answer.

![Two distinct ranges of energy encode a central choice. Removing the interaction or displacing the paths leaves both pairs unbound.](../figures/capture-signals.svg)

The inputs change only the central motion and preserve the same total energy and momentum. At 21 sampled times, a single threshold identifies the input at both pairs. The receivers start unbound, but their arrivals are precisely coordinated. The example shows how one bit could survive. It leaves open the prevalence of such arrivals and the supply of fresh messages.

A separate test increases the population at fixed spacing. On a grid with more than two million particles, our velocity distribution gives an expected **1.62 nearest-neighbor pairs** with negative internal energy at the instant of smallest overall size. Counting possible places for a bond overstates the number likely to hold together.

Three dimensions look special if we balance available time with opportunities for fast encounters. The preference disappears when we require an encounter to produce a stable bond in a hot gas of independently moving particles. The critical unknown is how neighboring velocities become correlated before capture.

[Read the argument](16-capture-signals.md) · [Run the encounters](../experiments/expansion_signals.py) · [Check the results](../experiments/expansion_signals.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.16)

### Can a universe fill itself with recorders?

An encounter can create a bond. A universe full of independent readers would need many such opportunities. We let the particles choose their partners through the dynamics and ask how many compact pairs can move together at the most favorable instant on either expanding branch.

![The cost of many simultaneous pairs rises from two to four dimensions. The time available shrinks in three dimensions. A separate small test distinguishes binding from recording.](../figures/history-volume.svg)

At fixed global density, a small concentrated group can release a great deal of energy into motion. Choosing partners freely compensates for the difficulty of finding neighbors. The cost of matching their velocities remains. Under the specified way of counting histories it grows more steeply in three dimensions than in two. This comparison survives a ban on close packing at preparation and observation.

A separate test followed 256 eight-particle histories. Many pairs passed a short binding test. Only one pair under the original dynamics distinguished a supplied bit across the two forecast starts combined. None retained both bits. The two arms of each history count as one draw. The test leaves room for a rare, long-lived community after most matter has dispersed.

[Read the proof](17-history-volume.md) · [Repeat the forecasts](../experiments/history_volume.py) · [Inspect the results](../experiments/history_volume.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.17)

### Can distant survivors keep sharing news?

Even if most particles disperse, a few stable pairs could keep time. In a four-particle universe we found an open set of histories where both pairs stay bound forever. A separate test counted how often a sufficient condition for survival was met without selecting the pairs in advance.

![Two pairs can survive in all three ranks. A separate quantum calculation shows how distinguishability falls when the sender waits longer to choose a bit.](../figures/separating-groups.svg)

The two pairs can have excellent records of the same early events. Learning something new about each other is harder. An interaction that falls as inverse distance can produce a phase that grows without limit. Most of that phase is also present when the source and receiver evolve independently. Only the small remainder can carry news.

We allowed a receiver to wait as long as necessary, keep every reading and start with entanglement. A sufficiently late choice still becomes indistinguishable from a guess in the limit under the specified localization assumptions. A controlled source and receiver can beat this restriction by growing almost as fast as the distance between them. The underlying mechanical groups cannot grow that fast. The study leaves communication within one group and the use of travelling messengers open.

[Read the argument](18-separating-groups.md) · [Run both tests](../experiments/separating_groups.py) · [Inspect the results](../experiments/separating_groups.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.18)

### Can an isolated world keep making memories?

Inside a surviving group, a memory can fill up and still keep working. In a reversible model two readers reuse the same cells. At every encounter an internal event replaces an old entry. Both readers can check the recent history. The first reader's entries also predict the next departures through another port.

![One row recalls earlier inputs and predicts future outputs. A classical transcript test and a quantum interference test show matching numerical thresholds for two cells, with different physical meanings.](../figures/renewing-records.svg)

Where does the novelty come from? The continuous source reveals finer and finer digits. A finite version gives exactly the same record statistics until the available information has been read out. An alternative with two previously synchronized copies reproduces every ordinary observation. Changing an input breaks the tie. The active source changes both readers, while its disconnected counterpart changes neither.

The quantum example gives an independent check. A row of three logical cells returns intact after six steps if left alone. Reading it halfway through and discarding the result lowers the return probability to one eighth. Bypassing the change of basis removes the effect. This is a prediction of an ideal circuit.

[Read the proof](19-renewing-records.md) · [Run the comparisons](../experiments/renewing_records.py) · [Inspect the results](../experiments/renewing_records.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.19)

[Back to the guide](#an-illustrated-guide-to-the-research)

### Does expanding space create information?

A reversible rule inserts two sites into the middle of a path. Each side can carry a record of the same event. In one case the two readers see matching, unpredictable bits. In another case they see independent bits. The geometry grows in precisely the same way.

Suppose four pairs have appeared, in order A, B, C and D. Copy two labels into a separate memory. Now try to remove the pairs in reverse order, leaving the memory alone.

![The chance of removing the newest two pairs is one when the oldest two labels are copied, and one quarter when the newest two are copied.](../figures/growing-space.svg)

Both choices leave exactly two readable bits. What matters partway through the return is whether the surviving copy distinguishes any of the events being undone. A controlled reversal of the copying itself removes the difference. This selective reversal can be tested in an ordinary quantum circuit.

A detector held near the junction keeps encountering new labels. A detector carried outward with one of the original sites never sees another one. The answer to the question about new information depends on where the observer can go and which measurements are available. The model still assumes its junction and its sequence of steps.

[Read the proof](20-growing-space.md) · [Run the comparisons](../experiments/growing_space.py) · [Inspect the results](../experiments/growing_space.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.20)

[Back to the guide](#an-illustrated-guide-to-the-research)

### Can an expanding universe count its own degrees of freedom?

Can two parts of the same world tell time for each other without an external clock? In a model built from two matrices, both time readings advance at the same rate. Their zeros mark the moments when their respective parts reach minimum size. The shaded interval below shows a growing whole with one part still contracting.

![The two minima occur at different times. A separate experiment compares a smaller signal with a better phase reference against a larger signal.](../figures/internal-standards.svg)

The lower panel asks what a physical measuring system could tell us. A reference with a stable relative phase lets a smaller signal carry as much readable information in this test as the larger one. Randomizing the phase while preserving the energy probabilities separates them. A hidden quantum memory can erase the distinction, so checking how the receiver was prepared matters.

There is a deeper limit. When every possible site has a name, an account in which systems appear at those sites can have exactly the same dynamics as one in which vacancies become occupied. Treating the clock and its energy as part of the experiment still leaves the two accounts equivalent under the stated conditions.

[Read the proof](21-internal-standards.md) · [Run the comparisons](../experiments/internal_standards.py) · [Inspect the results](../experiments/internal_standards.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.21)

[Back to the guide](#an-illustrated-guide-to-the-research)

### Can the force that binds matter give it a common past?

Imagine a messenger that passes two groups and keeps going. Something remains behind in each group that changes what happens the next time its members meet. Could all three roles, messenger, memory and reader, come from the same material?

In a model of two interacting wave components, one attraction holds packets together and lets them exchange part of their internal orientation. A pair can keep the difference between its two orientations. The next time one member overtakes the other, this difference affects the distance each one moves.

![The messenger passes two pairs. Their later encounters respond to the message. When receiver directions are randomized, only two of 4,096 preparations pass both settings.](../figures/shared-scattering.svg)

*The upper panel shows how the same field carries a signal and responds to it. Each test in the lower panel holds four receivers fixed while changing the signal. A pass requires both pairs to give the right answer for both settings.*

The first attempt succeeds with receivers prepared in a common direction. Rotating the entire arrangement preserves the result. Making the receivers independent and directionless leaves no information about this message in their relative polarizations. The two apparent successes in the last group are selected by comparing both settings. A reader gets only one setting at a time.

**What would it take to remember a sequence?** Three packets can collide in two different orders and leave exactly the same final polarizations. And reversing a complete encounter can remove both groups’ records together. A mechanism for keeping a trace of one event still leaves the origin of a shared direction of time open.

[Read the argument](22-shared-scattering.md) · [Run the test](../experiments/shared_scattering.py) · [Inspect the results](../experiments/shared_scattering.json) · [Release notes](../releases/v0.2.0-alpha.22.md) · [Join the discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

[Back to the guide](#an-illustrated-guide-to-the-research)

### Can matter learn the order of events without a prepared past?

Two marks arrive. Both leave. A later encounter can reveal which arrived first. How often does a structure that looks capable of doing this actually carry the history of events it lived through?

![Two orders lead to different probe responses. Of 4,196 candidates in random worlds, only 655 pass the past test alone.](../figures/ordered-memory.svg)

*The upper experiment deliberately changes the order. It can also be passed by remembering the final arrival alone. A second experiment in the study fixes both ends and swaps only the middle. The lower test begins with uniformly random states, finds every eligible window and traces where its marks came from. A window that passes neither test may have inherited some marks when it formed.*

In this world all sites obey the same reversible collision rule. A local pattern can form without an empty notebook and repair one kind of damage. It eventually breaks. The probability that all four recent marks were written during its present lifetime is about one in five for three colors. The opposite time direction gives exactly the same probability.

A deliberately shared current makes distant estimates of motion agree more than 96% of the time. It leaves the chance of agreement about the memory direction at one half among pairs where both signs are defined. To get a genuine common history, we follow five collisions at one location through to a pair of distant records and calculate what the intervening material must do.

[Read the argument](23-ordered-memory.md) · [Run the experiment](../experiments/ordered_memory.py) · [Inspect the counts](../experiments/ordered_memory.json) · [Release notes](../releases/v0.2.0-alpha.23.md) · [Discuss the test](https://github.com/CPTM511/time-observation-reality/issues/6)

[Back to the guide](#an-illustrated-guide-to-the-research)

### Can expansion keep memories alive and distant observers in touch?

Imagine replacing a damaged memory cell with a random cell. The old one carried away part of a pattern. How can the remaining material restore the pattern while also learning something new?

One possibility is for the device to exchange its errors with radiation. As the universe expands and its radiation cools, a mode at a fixed physical frequency becomes less likely to be occupied. The exchange gets more reliable. The same expansion also changes how far light from a new event can travel.

![Three expansion laws show the relation between the thermal cost of repairing recurrent damage and the distance light can cover in comoving coordinates.](../figures/expansion-repair.svg)

**Read the figure from left to right.** In the first two worlds light can keep reaching distant partners, but regular unannounced damage eventually exhausts any finite thermal budget for a fixed memory. In the third, the lower bound on the cost stays finite. Eventually even light leaving the midpoint cannot reach both partners. They might remember the same early past and have no way to learn about the same late events.

**How much agreement is enough?** Two recorders can give different names to the same pulses yet agree on whether the middle two arrivals changed order. Feeding both a fixed replay on the second occasion also makes them agree every time. Only half their joint answers are then correct. The external challenge exposes the difference.

[Read the derivation and the counterexample](24-expansion-repair.md) · [Compare the numbers](../experiments/expansion_repair.json) · [Test the assumptions](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can matter remember an event without choosing a direction of time?

Three occupied sites sit between two vacancies. Each stores a pair of colors. Read the pairs immediately after a wave passes each site. Which signals came in, and which will come out?

![The pairs 01, 20 and 11 encode the earlier inputs 00, 20 and 11 and the later outputs 01, 20 and 12. Stronger binding increases bond lifetime much more than the duration of local order evidence.](../figures/reversible-archive.svg)

**The same material answers both questions.** Start at the rightmost site to work back through the arrivals. Start at the leftmost site to work out what will leave. The first vacancy prevents new colors from overtaking the group. The waiting times and future messages from elsewhere remain unknown.

**What can a local reader do?** Swap two internal arrivals while keeping the first and last signals, counts and adjacent pair counts fixed. Every fully occupied site changes. If the sites began with independent random colors, even the complete final block gives no clue which order occurred. A pair of protected positions can retain the difference once an incoming signal finds a vacancy. Reading that relation while both positions stay occupied requires a further interaction and an input reference.

**Try breaking the boundary.** Allow a signal to pass through a vacancy. It reaches material previously out of contact. The group loses its guarantee of knowing what will come out next. This separates the effects of reversible dynamics and the particular barriers built into the model.

[Read the derivation](25-reversible-archive.md) · [Inspect the checks](../experiments/reversible_archive.json) · [Challenge the assumptions](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can a reversible universe give separate bodies a common past?

Two incoming waves, taken separately, leave a question unanswered. Are their first bits equal? A collision in this model writes that relation into two moving pairs. Each can pass its record into different material and leave the scene.

![Two new pairs hold the same answer after the original carriers move away. The delayed test finds both records at 75 of 8,265 candidate births.](../figures/disjoint-records.svg)

**Why insist on fresh material?** Two readings of one shared archive can agree for free. Here each of the two new structures can act on its own answer. Changing just one pair leaves the other readable. Inspecting all the variables reveals a further issue. The two records in a synchronized transfer share two hidden routing bits. An extra reversible interaction removes that dependence.

**How much do we know about the past?** An analyst following every encounter can identify exactly where those records came from. A reader with only one pair can easily mistake an unrelated pattern for the one of interest. The paper gives a quantitative limit on confidence in a source when readers must deal with events that never happened.

[Read the model and the proof](26-disjoint-records.md) · [Inspect the counts](../experiments/disjoint_records.json) · [Test the explanation](https://github.com/CPTM511/time-observation-reality/issues/6)

### How much history can two parts of a universe share?

Imagine asking two distant witnesses for a list of all the times a light changed, including the moments when it stayed still. Each witness can see a different part of a reversible line of spins. Both can reconstruct the whole list if the distant parts obey an exact reflection rule. They can even tell when the light will change next, provided the line continues undisturbed.

![One local switch changes a different bit on each side. Both readers miss the same flip. With 16 slots and one hidden switch the best probability of two correct complete reports is 12.45 percent.](../figures/common-history.svg)

**How can one change have such a large effect?** The two lists conceal where it happened. Both can stay almost completely right while the probability that both get every entry right becomes very small. If an outside party tells them the location, both can correct the history. The next physical question is where that information comes from.

**Does the size of a region matter?** It matters which physical variables couple the two regions. When fixing a small boundary makes their states independent, larger interiors alone cannot supply an ever longer common history of new random changes. The reflected universe evades this limit by imposing correlations throughout space.

[Read the proofs](27-common-history.md) · [Inspect the counts](../experiments/common_history.json) · [Challenge the result](https://github.com/CPTM511/time-observation-reality/issues/6)

### Where could a common past come from if no beginning is specified?

Imagine two witnesses who can each remember only two earlier encounters. Both remember B. Can they tell whether B came after a first event, or whether the sequence of events leads back to itself?

![An open history and a cyclic history can display the same two lists. The chart shows how shared memories depend on their length and the accuracy of storage.](../figures/shared-ancestry.svg)

**A shared fact and a beginning leave different evidence.** In this model, a witness who runs out of earlier events before filling a list has evidence for an open history. Two full lists can share an event without revealing where the sequence begins. A broken recorder could imitate a short list. The calculation assumes one knows when a list is complete.

**What keeps the records readable?** Changing an input can change both distant displays even when neither one tells us what the input was. To read it, the receiving material has to be in a suitable state. The study counts the initial preparation and tests what happens as errors accumulate.

[Read the full study](28-shared-ancestry.md) · [Inspect the counts](../experiments/shared_ancestry.json) · [Challenge the test](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can one encounter create two bodies and a memory in each?

One traveller returns from a circuit with a reversed compass. Another does the same on a completely separate loop. Can the two changes be traces of the same meeting?

![A loop divides into two. Parallel routes protect a comparison against individual errors and fail when an entire bundle reverses.](../figures/loop-records.svg)

**What determines whether the readings agree?** Each link can preserve or reverse a binary reference. If a trip round the original loop preserves it, the two new loops give the same answer about the contact where they separated. Otherwise one carries the opposite answer. Even a reader with perfect memory has to know which case applies.

**Can the material correct its own errors?** A single faulty route can be outvoted. A disturbance that changes all routes together leaves the votes unanimous and the result wrong. Overlapping circuits could reveal what happened if they remain independent enough to catch different errors. How such circuits could form and why their records should point the same way in time remain open.

[Read the full study](29-loop-records.md) · [Inspect the calculation](../experiments/loop_records.json) · [Challenge the assumptions](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can the geometry that protects a record also carry fresh news?

Imagine comparing two routes round a triangle. A change on one link can be detected by taking the detour. An entire surface can contain many such checks. It is possible for thousands of readings to use different links while their physical endpoints keep coinciding.

![Separate link readings can depend on a few sites. Changing the order of contacts improves event transmission and can also preserve quantum phase.](../figures/geometry-and-news.svg)

**A test of fresh news.** Challenge the readers with two different incoming values. Let one encounter pass the information onward each time. If every transfer introduces fresh neighbours, the answer soon approaches a guess. Reusing five neighbouring faces in a six-contact sequence carries the reading two steps without introducing another error. It preserves mistakes just as faithfully.

**What still has to be supplied?** Someone has arranged for the right encounters to occur. Even the two output positions are labelled by time. The next task is to account for the physical process that supplies that order. This study also asks whether a program that transfers the right classical bit preserves coherence in a quantum version.

[Read the argument](30-geometry-and-news.md) · [Inspect the finite checks](../experiments/geometry_news.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can clocks agree on a direction without sharing a history?

Watch a large number of clock hands take turns moving. Each hand can change direction and each influences the others. Most hands can keep moving the same way even though no individual sign lasts through the whole test. What could two parts of this clock tell us about its history?

![Two groups agree on a slowly changing label. They have much less information about new events beyond the shared direction.](../figures/internal-clocks.svg)

**Change the question.** The most recent extreme is easy for two small groups to identify. The next one is equally easy to predict. The law also generates an endless succession of events that either half could in principle record. Which half turned most recently? Even with every hand in view there is no information about this order at a stationary cut.

**Change the dynamics.** Let all the signs occasionally flip together. The shared label changes enormously faster. Each snapshot still contains exactly the same limited information about other shared facts, and the long runs of aligned motion largely disappear.

[Read the argument](31-internal-clocks.md) · [Inspect the finite checks](../experiments/internal_clocks.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can two bodies remember the order in which they formed?

A shared encounter adds bonds in the same order to two growing paths. Change the order once, then ask each path about it after they separate. If the layer was peeled off in between, both paths might give the same wrong answer.

![A shared error during growth, four rates of successful formation and two ways of sampling a population of matching records](../figures/assembly-order.svg)

**Test the strongest repair.** Let the contact carry its own direction of motion. An uninterrupted sequence can preserve every first encounter. A small fixed chance of reversing direction eventually spoils long sequences. When the bodies can find new partners, matching words can become common in the population even though most matches have different origins.

[Read the argument](32-assembly-order.md) · [Inspect the finite checks](../experiments/assembly_order.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can the shape of space reveal a shared past?

A link that forms too late to transmit an event looks like one that formed in time. Even someone who sees the entire present graph can lose almost all evidence about which pairs have a common source. This happens in a reversible model in which no site starts out as a source or a receiver.

![Two orders of contact on the same path, the cost of more recipients and a test of two clues](../figures/contact-history.svg)

**Let the objects form on their own.** Take all isolated two-site components. Ask whether one event after they formed could have reached several of them, even using contacts that have vanished. As the population grows, the best limiting fraction is about 13.53% for two recipients and 1.83% for three. These are ceilings within one family of contact laws. A structure that maintains its identity through replacement could escape them.

**Give each endpoint a clue.** In a separate test, unusually short-lived links help each reader tell whether a route exists. Both readers guessing correctly together is harder. Removing the connection between visible type and lifetime erases the advantage while preserving the appearance of every snapshot in distribution.

[Read the derivation](33-contact-history.md) · [Inspect the finite checks](../experiments/contact_history.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can a body remember an event after replacing every part?

Two versions of a reversible process have exactly the same distribution of visible configurations. In both, bodies form from free units, replace one member at a time and eventually dissolve. Change the lifetime and the same readings can describe inherited information or events the recipients lived through.

![An example of complete replacement, finite bounds for three recipients, and the stricter test with no incoming answers](../figures/renewed-bodies.svg)

**Stop bringing in new copies.** An object that recovered its word from the population on every replacement fails this test. Allow the remaining member to transfer the word locally. Too many outside updates interrupt storage. Too few make it unlikely that a new common event reaches everyone before a body dissolves.

**Reverse the actual encounters.** With an additional return channel the same three bodies can pass matching tests on both temporal sides. Keeping just one nominated donor under reflection exposes a statistical direction that was hidden in the movie of the visible states.

[Read the derivation](34-renewed-bodies.md) · [Inspect the finite checks](../experiments/renewed_bodies.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Which events reach distant readers?

A record samples history selectively. Events that leave many long-lived copies have many more chances to appear in two observations made at an ordinary instant. The same process can make nearly every pair of readings share a cause while nearly every new event fails to spread that far.

![Two ways of sampling events on a line. Shared origins are common, prospective spread and accurate order are rare, and the same rule fails on other contact graphs.](../figures/copying-geometry.svg)

**Could an older event leave a wider pattern?** A reader can use spatial contrasts to identify the older of two events about 53.72% of the time in one example, without a date written on either event. The gain can survive complete replacement of the units in an isolated region, on a very rare set of histories. Reversing all participating channels gives a matching signal on the other temporal side.

**Can the rule explain ordinary space?** Even on a ring, changing two possible labels to three breaks the symmetry on a four-step path. On a cubic grid a collective interaction restores equilibrium at a calculable price in the local odds. The emergence of the material carriers remains open.

[Read the derivation](35-copying-geometry.md) · [Inspect the finite checks](../experiments/copying_geometry.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### How often can a new event leave two distant records?

Two carriers can pass a record to two replacements. The farther apart the reports are, the longer their local sources must already have held information in common. Count all the places where a boundary could have separated those sources, then count how long each boundary had to do that work.

![Two particles transfer their record. Earlier dividing surfaces form a triangle. Three energy ratios yield very different readout accuracy.](../figures/shared-distance.svg)

**Where do most events go?** In the most reliable example, many pairs meet again before both replacement carriers can be read at the required distance. Lowering the density lets them travel farther. It also reduces the number of collisions that can give rise to new records.

**What parts of the history can the readers infer?** Motion supplies information about the order of the transfers even when the interaction that writes the common mark is switched off. The same observation taken at a specially selected time can turn uncertain order into perfect agreement.

[Read the derivation](36-shared-distance.md) · [Inspect the finite checks](../experiments/shared_distance.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can separate bodies recognize a common cause?

Suppose every piece of material in a connected group takes on the same new sign. Links break and form again. Some pairs now sit on their own. If changing an earlier input would have changed both signs on a pair, we count it as a genuine copy.

![Detached pairs can look identical even when only one responded to the event. A local flag makes the aggregate informative.](../figures/living-traces.svg)

**Why does looking at more pieces fail?** For the equilibrium in this example, the complete list of separate pieces has exactly the same distribution for either sign of the chosen event. The link needed to interpret a mark has disappeared.

**What if a pair remembers its last two links?** Many weak memories together can reveal a value that none of the readers can trace to an individual pair with confidence. The preparation required across all these memories grows even as the bias of each extra bit shrinks. A second mechanism can imitate those marks by guessing the former links from the present state.

[Read the derivation](37-living-traces.md) · [Inspect the finite checks](../experiments/living_traces.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can two moving boundaries remember a genuinely new event?

Consider two questions about a collision. What colour came out of it? Did the colour change? The first question depends on which way the movie runs. The second has the same answer under reversal.

![Two moving walls carry the recent colours. More frequent reverse steps erase the previous write even when the newest is easy to locate.](../figures/fresh-events.svg)

**Where is the memory?** A colour introduced at one contact spreads at finite speed. Two moving edges of the same domain can each read the latest two colours. The old value replaced at the contact has left the ring, so even a perfect picture cannot tell us whether that value changed.

**Where does the arrow come from?** A local direction of motion tells each reader which side to read first. Reversing the whole movie also reverses that direction. The model gives us no reason to favour one overall orientation.

[Read the derivation](38-fresh-events.md) · [Inspect the calculations](../experiments/event_memory.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can matter write a shared record and keep it after separation?

A shared dial becomes two local dials when a pair separates. Each carrier can later report the half of the circle its own pointer occupies. For a while the two readings can tell us what happened at the split.

![Directed, diffusive and locked contacts give the same detached readings. A check scheduled from the split can find reliable pairs that a random snapshot misses.](../figures/after-separation.svg)

**Did contact write the answer?** One possible rule admits only matching dials and keeps them locked. Another moves the pointer while the carriers are together. Watch either pair from the split until its next meeting and the two laws give identical statistics. Replaying the contact from the same entry state for the same duration exposes the difference.

**How does a reader know when to look?** Quick returns make up many meetings. Long journeys take up much of the time. The two ways of selecting a record give sharply different results even when a reader at an ordinary time can examine the whole system.

[Read the derivation](39-after-separation.md) · [Inspect the calculations](../experiments/after_separation.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can a reversible world give its records a direction?

Imagine replacing all the parts of a recorder. Each time a group of parts suffers damage, its remaining members can restore the reading. Now ask two recorders for the last two signals they encountered together. Could each recover the same sequence?

![A pair keeps a common word after repairs. The time direction of other records can align far away while their actual symbols remain independent.](../figures/oriented-memory.svg)

**Which way does the record point?** In one ordered phase, the same two readings are much better evidence for the last encounter than the next one. Reversing the phase reverses the advantage. The full mixture treats both directions equally.

**What did they share?** A pair can remember two events in the right order yet have almost no idea how long ago the encounter ended. A distant pair can favour the same time direction while knowing nothing about those events. This gives separate tests of order, age and shared origin.

[Read the derivation](40-oriented-memory.md) · [Inspect the calculations](../experiments/oriented_memory.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### How can two routes carry the same history?

Two paths take six and four ticks to return. A copy sent down the shorter path one tick later can reach its turn at exactly the same moment. Reversing the journey preserves this alignment.

![Two paths with a common turning time. At equal launch times a sharp example gives 62.5% matching, 37.5% direct transmission and 25% success for every alternative input.](../figures/return-times.svg)

**What makes a match convincing?** Two records can give the correct sequence when one quietly used an older value. Change each of the two original inputs in turn and sometimes the agreement disappears. A stronger test keeps the other physical conditions fixed and tries all four possible sequences.

**What would an observer know?** Even two observers comparing every reading cannot tell a noiseless fresh supply from an old sequence circulating for less than one complete trip. The model supplies the paths. The more independent events they carry together, the more information the arrangement of matter must support across the divide.

[Read the derivation](41-return-times.md) · [Inspect the calculations](../experiments/return_times.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can two objects tell that they share a past?

Four units meet and acquire a sequence of marks. They separate as two bound pairs that can replace their members independently. Long after the original parts have left, the same two bonds can still carry the same sequence.

![Two objects are formed, separate and meet again. Most matching pairs can be genuine even while almost every individual has lost its twin.](../figures/twin-origins.svg)

**Why does the answer depend on whom we ask?** Selecting two matching records overlooks the large population of individuals with no surviving partner. Restrict every possible shape to an even population and the difference almost vanishes in one example. That is a substantial extra condition on the universe.

**Which way is the past?** A rule that gives almost everyone a shared birth also predicts a future meeting with the same partner. The encounter can undo the marks one by one. Another rule gives identical snapshots while circulating old records. A test has to follow the earlier interaction.

[Read the derivation](42-twin-origins.md) · [Inspect the calculations](../experiments/twin_origins.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can separate observers recognize a common quantum event?

Two pairs of spins start in a product of singlets. Bring one spin from each pair into contact. With a suitable interaction, both pairs now give the same random answer to the question of whether their own spin is zero.

![A measurement on each of two pairs follows every exchange. A long history improves the credibility of a report much more than the frequency of finding two reports.](../figures/shared-spin.svg)

In a larger system the pairs need a way to recognize when that guarantee applies. Repeated measurements on both sides change the statistics and allow each side to make a reliable decision. With 100 spins and 384 earlier readings, 98.30% of one side’s reports have a partner. Only 6.64% of all windows yield a match.

Remove one recorder and randomly swap that pair instead. The other side sees exactly the same sequence probabilities. Ask for an old result after the next pulse to test whether the second record survived. All the stationary histories also work in reverse.

[Read the derivation](43-shared-spin.md) · [Inspect the calculations](../experiments/shared_spin.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### How often does matter acquire a new shared memory?

A record can be true even if the object that holds it formed much later. Can we tell whether the same piece of matter kept the record all the way through?

![Accurate records grow common as the start of a new episode becomes rare. Slowing the turnover of the material fails to protect the first memory.](../figures/shared-renewal.svg)

A rule that forbids opposite marks lets changing pairs share the same signal. In a 48-unit example, 99.86% of ordinary times have at least three records. Making the bonds last vastly longer leaves those odds unchanged. In the slowest example at least three original pairs have lost and recovered the signal at more than 97.51% of ordinary times.

Every recovered copy still responds correctly if we change the original input. The next question is whether a body can restore a memory after losing access to the population that supplies the answer.

[Read the derivation](44-reliable-past.md) · [Inspect the calculations](../experiments/shared_renewal.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Did the event write the records?

An encounter can favor bodies that already carry the right answer. Even if the encounter does nothing to them, they may later restore their exposed copies from internal evidence.

![Three chains and a donor. Force contact, cover the head of each chain and let each recover in isolation.](../figures/writing-repair.svg)

To test writing, change the donor sign while keeping the bodies fixed. Count the failed encounters. Under ordinary detailed balance with a preserved input, at most half the admitted cases can also succeed with the opposite input.

By opening the contact even in unfavorable cases, we can test actual writing and repair. In the strongest conditional example at least 65.93% of eligible trials succeed across both signals and both overwrites. The same intervention puts a direction into the joint records. The two endpoint signs of one chain alone cannot identify it.

[Read the derivation](45-writing-and-repair.md) · [Inspect the calculations](../experiments/writing_repair.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can three separate bodies tell when an event happened?

Let a unit turn while pairs form and lose connections. The effect travels to neighbours that were linked to it at that moment. Each pair can sometimes detect the overlap in isolation. The same device cannot tell whether an outside turn came before the entire meeting or after it.

![Three charges, two indistinguishable endpoint histories and a limit on records of timing.](../figures/collision-evidence.svg)

A second question can compete with the first. In a triangle the pairs can all read a common intermediate charge. Keeping one perfect record of that charge leaves the rest with no information about the timing in this phase experiment. A classical model with a disturbance on reading also passes these tests. The paper describes an extra set of measurement choices that could separate the explanations.

[Read the derivation](46-collision-order-and-evidence.md) · [Inspect the calculations](../experiments/collision_evidence.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can matter tell how old its records are?

A longer-lived structure is more likely to have been around for a long time. It is also likely to last longer from now on. Even an unchanging label can use this difference to put two events in order. Telling age from a single reading is a different task.

![Starting positions can hide two incoming bits. Larger dials improve the conditional order guarantee, while usable histories become rarer.](../figures/age-order.svg)

Give six parts persistent motion and let them form pairs. On selected histories, each pair can remember two events and tell which happened first. The difficult question is how a pair could recognize these histories. Without the condition on starting positions, even knowing what two pairs report and where every dial points cannot recover the two incoming bits in the last-collision test.

[Read the derivation](47-age-and-order.md) · [Inspect the calculations](../experiments/age_order.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### What must remain between two records of the same event?

Three groups form when neighbouring cells bind. They can lose physical contact and still recover two changes and their order. Check the gaps and the same word is there, even though the strong bonds have gone.

![Separate bonded groups, reliability of their records and the effect of additional independent intervals.](../figures/between-records.svg)

In a class of equilibrium models a complete separating region must contain evidence of a reliable shared history. The proof includes the decision to speak or stay silent. A reversible copying circuit with initially blank memories shows how to escape this conclusion at a quantified cost. The rate at which the model can write new facts and the time direction of the records require separate tests.

[Read the derivation](48-between-the-records.md) · [Inspect the calculations](../experiments/between_records.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can a reversible universe reuse yesterday’s records?

A carrier visits each display twice. Each time it passes a given spot, its value looks random. Compare the two passages and the change becomes visible. All participating displays can now agree on a new reading. They can just as easily preserve an old error.

![Two opposite histories have the same change pattern. Repairing faults costs spare space when the original disturbance never returns.](../figures/reuse-records.svg)

If the sides have no shared information beyond the current reading at each inspection, a complete record of classical exchanges between them must reveal every change under the stated reconstruction assumptions. For a common binary reading, knowing the value at any one inspection resolves every other value. The two histories in the figure illustrate how the direction can remain hidden without that information.

Maintaining six visible bits under independent 1% flips for 1,000 rounds is another test. Even with the correct answers supplied and a quantum memory available, 599 blank bits give at most 98.9869% probability of passing every inspection. A reversible controller with 600 can attain 99.0166%. This comparison assumes the disturbance carriers are lost. Bringing them back can cancel every flip.

[Read the derivation](49-reusing-records.md) · [Inspect the calculations](../experiments/reuse_records.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Did the same events build all three records?

Three strands of matter form at the same contact. Each can register a difference between the two incoming parts, using only the relationship between features within its own material. A different interaction can give the same record statistics while responding to a different cause.

![Two possible outcomes of a pause in growth. A film that sees both changes can distinguish the models.](../figures/common-assembly.svg)

Consider a change from a shorter to a longer strand. Did this assembly begin with the strands absent? Does the new row survive to full length? Two worlds can agree on the probability of every 101-frame film even though the answers to both questions are yes for 99.90% of changes in one and 0.10% in the other.

A pause lasts 100 frames. To catch the difference, observe both the incoming and outgoing change. A 102-frame film can do that. A random starting time gives an optimal chance of identifying the world only slightly above 50%. Starting just before a known interior pause raises the chance to nearly 75% under equal prior odds. One bit of the initial length suffices for the comparison at this delay. Two full length readings 10,099 ticks apart give 74.73% success even with a random starting time.

[Read the derivation](50-common-assembly.md) · [Inspect the calculations](../experiments/common_assembly.json) · [Challenge the model](https://github.com/CPTM511/time-observation-reality/issues/6)

### Can a shared past keep growing?

A contact between neighbors can leave a mark that travels with the next contact. Give each event a random priority. When two neighbors meet, each keeps the best candidate either has seen, including the mark of a predecessor. This lets the ends of a chain agree about two events even if their last encounters occurred in an unknown order.

![An ordered pair spreads through local encounters. A random inspection and an inspection starting at a new birth give very different answers.](../figures/local-pasts.svg)

A random inspection favors what has survived. In a deliberately tuned million-site model there is a probability above 98.51% that at least 15,625 disjoint pairs keep reading the same ordered pair over 256 local time units while no event makes its first arrival at both outer regions during that interval.

The storage required by this example is enormous. Reversing the whole history leaves its probability unchanged. Once every connecting contact has actually been undone, the separated pieces cannot still hold inherited copies under this rule.

[Read the proof](51-local-pasts.md) · [Inspect the bounds](../experiments/local_pasts.json) · [Propose a counterexample](https://github.com/CPTM511/time-observation-reality/issues/6)

### Two records or one message read twice?

Both objects give the right answer about a fair binary event on 99% of trials. Suppose that before looking at the answer the first object is statistically independent of the remaining material. Exchange it for an independent copy with the same distribution. Now the later answer can be right at most 51.02% of the time. This gives an intervention that can reveal a relay.

![The replacement test and two different return geometries. A matched path permits perfect repeated writing. One extra step can reduce direct reading almost to chance.](../figures/returning-carriers.svg)

Now let material on two paths share correlations. It can repeatedly acquire accurate copies at a junction and carry them away. With equal return times a pair can keep coming back together. Change the length of one path by a single slot and the same material faces a different partner after every return.

At 10,000 and 10,001 steps, even perfect knowledge of every second-arm sign throughout time leaves some opposite event histories indistinguishable. The ceiling is 87.5% for one event and 81.25% for two in order. A construction with a carefully prepared pattern of correlations comes close to both bounds. The reason for that preparation and a common direction of time remain open.

[Read the derivation](52-returning-carriers.md) · [Check the calculations](../experiments/returning_carriers.json) · [Discuss the model](https://github.com/CPTM511/time-observation-reality/issues/6)

## What makes a quantum record accessible?

Change what a device can measure and which parts of the output each reader can reach.

### How uniform can a clock remain?

Suppose a device receives a single unknown qubit and must write a complete classical record before learning which phase will be checked. How much information can the record reveal while leaving the qubit recoverable?

In one four-dimensional model, a clock-rate ratio of **0.965** would pass our earlier test and fail the sharper one. At phase contrast 0.4, retention 0.4 and minimum volume multiplier 0.5, the maximum lies between **0.95688891 and 0.95688894**. The result depends on an assumed relation between physical volume and clock rate. This prediction awaits an experiment.

[Read the proof and counterexample](01-clock-frontier.md) · [Inspect the bounds](../experiments/clock_frontier.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.1)

### Can one past record explain every later observation?

A complete table of histories can reproduce the records of a sequential experiment, even when an observer changes the next question in response to an earlier answer. How much of that table could the observer actually carry with them?

In a two-level clock model, an early energy reading and three possible phase questions give four observables. **Every three admit a common classical record. All four together exclude one.** At an early contrast of 0.60, a single record made from one qubit permits average phase contrast at most 8/15 (about 0.5333). The model reaches 0.56 by keeping the qubit available.

The same passive reports also arise from two different memory pathways. Selectively inverting one stored bit separates their predictions. This calculation shows what an experiment could distinguish. The origin of time and the experience of passage remain open.

[Read the argument across all eight directions](02-shared-record.md) · [Inspect the synthetic results](../experiments/shared_record.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.2)

### If all records point one way, can two observers read the same past?

Suppose a reversible interaction leaves information about an event entirely at one end of a history. Give two readers different parts of that record. Can they each tell whether the same fair coin landed heads?

**Even a record with two bits of quantum information about the full setting can be a poor source of shared answers.** In one model each reader gets one qubit. Across 11,520 equally likely joint operations, the best possible accuracy of the less successful reader is **60.31%**. That is after optimizing both local measurements and even which balanced question to ask.

A second model changes the weights of the operations and stores each logical bit in two carriers with opposite occupations. Now change only which carrier reaches the second reader.

![The first reader remains at 90% accuracy. Sending the second reader the opposite member of the same pair raises accuracy from 50% to 90%. Both then make the same mistakes.](../figures/shared-past.svg)

Two readers can now agree every time and be wrong together once in ten. The constraint allows both to access the same physical variable. Stronger constraints can also prevent local interactions from writing the record at all. These are finite mathematical models. Neither the spatial division into readers nor the origin of conscious experience is derived.

[Read the proofs](09-shared-past.md) · [Reproduce the calculation](../experiments/shared_past.py) · [Inspect the results](../experiments/shared_past.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.9)

[Back to the guide](#an-illustrated-guide-to-the-research)

## Where do models meet observations?

Compare a cosmological prediction with measured distances, then examine how people report the passage of time.

### A cosmological prediction that failed

Suppose a single function $f$ controls both the relative density of sampled events and a specified phase probability density. If the physical metric shares the reference light cones and sampling is uniform in physical volume, a conformal clock multiplier $A$ in $d$ spacetime dimensions obeys

$$
\widehat g=A^2g,\qquad dV_{\widehat g}=A^d\,dV_g,\qquad A=f^{1/d}.
$$

The volume element explains the exponent. The proposed equality between the event and phase densities is a separate physical assumption. That distinction matters when the model meets data.

![At each of three redshifts the DESI DR2 mean distance ratio lies below the lower limit of the first expansion model.](../figures/desi.svg)

*The horizontal segments show the gap between each observed ratio of means and its model floor. The uncertainty enters the calculation through the covariance of the original distance components.*

At redshift 0.510 the measured ratio of means is **0.6215**. The first extrapolation requires **at least 0.7699**. Across the six distance components at three redshifts, the distance to the region allowed by these inequalities is 27.115 in covariance units. The corresponding six-dimensional 95% Gaussian radius is 3.548.

That rules out this extrapolation under the fixed comoving ruler assumptions. This was a retrospective check against compressed DESI DR2 distances. We did not reconstruct the galaxy survey likelihood.

A revised expansion history accommodates six redshifts. Yet at the stated benchmark, removing the proposed clock coupling changes the entire prediction by less than $2.25\times10^{-6}$ in the covariance-weighted norm. **The revised fit survives the removal of the very mechanism it was meant to test.**

[Read the derivation](../paper/README.md#the-distance-test) · [Means](../evidence/sources/G.md#g24) · [Covariance](../evidence/sources/G.md#g25) · [First model](../experiments/arc_bao.py) · [Revised model](../experiments/arc_late.py)

### From physical time to experienced time

A clock reading, a durable measurement record and a person’s report answer different questions. The distinction becomes especially clear in a published dataset where people judged both **how much time had passed** and **how quickly it seemed to pass**.

Of 43 paired reports, at most 27 can fit one fixed monotone ordering across people, even allowing a 20% adjustment to each duration ratio, a one-point adjustment to each passage rating and the more favorable scoring direction. A feasible ordering establishes the lower bound. Groups of mutually incompatible reports establish the matching upper bound.

The dataset contains one such observation per person. Individual scales and noisy responses remain plausible. A meaningful follow-up would use repeated observations and independent memory measures to predict both reports in conditions held back from calibration.

[Original dataset](https://doi.org/10.24377/LJMU.d.00000195) · [Exact check](../tools/verify.py) · [Memory and time study](https://github.com/CPTM511/time-observation-reality/issues/4)

[Back to the guide](#an-illustrated-guide-to-the-research)

## Further reading

[Working paper](../paper/working-paper.md) · [Technical companion](../appendix/README.md) · [Hypotheses and rival explanations](../evidence/README.md) · [Open studies](https://github.com/CPTM511/time-observation-reality/issues)

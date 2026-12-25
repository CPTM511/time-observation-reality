# Time, Observation & Reality

[Full paper](paper/working-paper.md) · [PDF](paper/working-paper-en.pdf) · [49 earlier papers](history/README.md) · [227 technical sections](appendix/README.md) · [Evidence](evidence/README.md) · [Reproduction](REPRODUCING.md) · [Releases](https://github.com/CPTM511/time-observation-reality/releases)

## When can a universe rewrite a shared past?

A medium stable enough to keep a public record may be very hard to update. Suppose a new event must change a hundred displays. If they can change one at a time, the system must spend time with the displays divided. How often does the law of the universe allow that to happen?

**We can bound how long it takes to write a new answer from how rarely the readers disagree.** The bound applies to finite reversible systems and has a quantum version. It counts the cost of choosing a favourable moment to start. It needs no prior spatial metric.

A closed example gives the bound a concrete test. A mobile bit visits 100 displays on a ring, then waits at home. At the same distance in time on either side of a reading, change the source alone. At qualifying moments the change on one side reaches every display. On the other it reaches none.

![In a 10,000-step clock cycle, all readers recover the earlier source at 49.01% of positions and the later source at another 49.01%.](figures/record-window.svg)

The result has a catch. Hide the clock and even the entire board plus the current source give no clue to which side supplied the answer. The system reuses just two independent bits. Waiting longer increases the fraction of readable moments while slowing the arrival of the next record.

The model supplies an ideal clock and a highly ordered medium. It has no first moment. It still leaves open how observers learn the same direction of time or acquire a succession of genuinely new memories.

[Read the proof and challenges](research/11-record-window.md) · [Repeat the census](experiments/record_window.py) · [Check the fractions](experiments/record_window.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.11)

## When a change reaches everyone, who remembers it?

Imagine a universe in which two things can interact because they share a comparison. Keep just enough comparisons to relate every pair. Now allow one link to move at a time, carrying its comparison with it. This gives a changing network, a distance and a reversible rule for what happens to the matter on it. There is no preferred starting moment.

Flip one bit and repeat the same moves. In about half of long histories of large systems, **nearly every site changes its answer**. How many of those sites can tell what the original bit was from a single run?

![At 100 million sites two late signs agree 99.87% of the time. Either reader alone recovers the new bit about 50.001% of the time.](figures/moving-relations.svg)

With only about ten background disagreements among 100 million sites, a pair of distant readers is overwhelmingly likely to agree. Give each the full list of attempted moves. Either one still does barely better than a coin toss at identifying a fresh event. The information survives. Recovering the answer without error for every possible input requires reading **50 million signs on average**.

These are long-time predictions of a mathematical model. Treating all signs equally removes the agreement. The high degree of order in the example is an extra assumption, even though no end of time is preferred. A theory of our common past still needs to explain why the world keeps particular events accessible to many observers.

[Read the argument](research/10-moving-relations.md) · [Reproduce the census](experiments/moving_relations.py) · [Check the numbers](experiments/moving_relations.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.10)

## If all records point one way, can two observers read the same past?

Suppose a reversible interaction leaves information about an event entirely at one end of a history. Give two readers different parts of that record. Can they each tell whether the same fair coin landed heads?

**Even a record with two bits of quantum information about the full setting can be a poor source of shared answers.** In one model each reader gets one qubit. Across 11,520 equally likely joint operations, the best possible accuracy of the less successful reader is **60.31%**. That is after optimizing both local measurements and even which balanced question to ask.

A second model changes the weights of the operations and stores each logical bit in two carriers with opposite occupations. Now change only which carrier reaches the second reader.

![The first reader remains at 90% accuracy. Sending the second reader the opposite member of the same pair raises accuracy from 50% to 90%. Both then make the same mistakes.](figures/shared-past.svg)

Two readers can now agree every time and be wrong together once in ten. The constraint allows both to access the same physical variable. Stronger constraints can also prevent local interactions from writing the record at all. These are finite mathematical models. Neither the spatial division into readers nor the origin of conscious experience is derived.

[Read the proofs](research/09-shared-past.md) · [Reproduce the calculation](experiments/shared_past.py) · [Inspect the results](experiments/shared_past.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.9)

## Does a reliable past give us reason to trust the next record?

Imagine an observer inside a universe with no preferred direction of time. It can read sixteen records and check each one against its source. They all agree. The device even responds correctly when the source changes. How likely is it to record the next sixteen signals correctly?

**The same verified past permits every answer from zero to certainty.** In a closed model, a signal changes the route between two places. The route itself holds a record. We keep the laws of motion fixed and compare three ways to assign probabilities to entire histories. They give exactly the same odds for every possible display, including the original signal values.

![Sixteen correct entries have equal likelihood in three models, which give different chances of another perfect batch.](figures/record-forecasts.svg)

Each observer sees only half a track. The laws differ in how the unseen half is related to the visible half. One way to settle the forecast is to require that the probabilities themselves depend only on interactions within observed windows. That is a stronger physical assumption than requiring signals to move locally.

A local direction of recording survives. Access to an extra output removes its advantage. This distinction leaves open why distant observers agree on a past, why one particular history is experienced and whether any device in this example is conscious.

[Read the full argument](research/08-record-forecasts.md) · [Inspect the calculation](experiments/record_forecasts.py) · [Check the probabilities](experiments/record_forecasts.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.8)

## Can a universe earn a past by repeating its local interactions?

Imagine a closed universe that has to reuse the same six moving bits at every cell. Signals travel, collide and return. No one outside the system supplies a blank memory. Give extra weight to whole histories that leave accurate records. Would enough time produce a spatial world full of observers with a reliable past?

**The rule rewards repetition.** In one finite example, agreement alone makes a record match its reference at least 99.817% of the time, but a change to that reference affects at most 0.366% of the channel pairs. Giving a large reward for sensitivity nearly reverses the result. Now at least 99.701% of pairs respond, yet at least 95.49% of the ordered pairs repeat their state four steps later.

![Response bounds and examples of two-step, four-step and twelve-step histories.](figures/recurrent-records.svg)

Those are bounds for 1,000 cells and 1,000 reversible steps. The longer-run result is more revealing. Away from a precise tie between the two rewards, even a reader with access to **every moving register** has vanishing capacity per cell for additional independent bits at fixed accuracy. At the tie we found a twelve-step counterexample to universal four-step repetition. The spatial obstruction survives throughout.

The study tests one family of closed models. It leaves open other interaction laws, memories encoded in the network itself and the presence of conscious experience.

[Read the proofs and counterexample](research/07-recurrent-records.md) · [Reproduce the calculations](experiments/recurrent_records.py) · [Inspect the numbers](experiments/recurrent_records.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.7)

## Can the same law make space and a past?

Give each cell in a possible universe only three reversible moves and their inverses. Reward routes that meet and records that agree. Can one rule produce both a spatial neighbourhood and an arrow of time?

**Limiting the number of neighbours still leaves too many ways to connect them.** In the model we can count how unlikely it is to get a connected space in which the number of reachable cells grows at most as a fixed power of distance. Even a complete set of accurate records cannot make such a space typical at fixed comparison strength. Requiring every pair of moves to commute can restore local lattice volumes if we also require connectivity. Each restriction needs its own explanation.

![Four equally accurate records respond differently to a fresh bit. Two rival explanations of a directional history become hard to distinguish as records accumulate.](figures/space-records.svg)

A time-symmetric rule can produce a direction by giving extra weight to whichever end has more accurate records. The catch is that **choosing one special end by a coin toss makes almost the same predictions**. With 96 links in the example, the largest difference in event probabilities between the two complete history laws is about 0.0000000000324. Even a fresh input cannot reliably tell them apart under the same response rule.

These are proofs and finite calculations for specified ensembles. They leave the origin of physical time, observers and experience open.

[Read the study and its failure tests](research/06-space-and-records.md) · [Reproduce the counts](experiments/space_records.py) · [Inspect the results](experiments/space_records.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.6)

## Can a universe with no preferred future contain observers with a past?

Imagine a complete history that looks exactly the same when reflected, down to the contents of every memory. Could a device inside it still tell which way it has been recording?

**Yes, in a finite model with a recording mechanism.** We give more weight to histories in which adjacent records agree. Neither end is special. We then ask if a device can recover events that played no part in choosing its direction. A device in the reflected half succeeds in the opposite direction.

![The probability of 32 aligned steps rises to 93.88% with 12 independent cues on a balanced ring. The probability of correctly reconstructing all 32 events within a coherent run is 8.13%.](figures/history-arrows.svg)

A less restrictive test gives every history exactly as many forward as backward positions. With 12 independent cues per link, a random position has a **93.88%** chance of sustaining one direction for 32 steps. With the same bit copied 12 times, the chance is **2.69 in a million**. The calculation holds the number of registers and the elementary memory accuracy fixed. Requiring exact balance is itself a strong selection.

The most revealing failure comes when we let the **wiring of the observer** vary. For a broad class of memory trees the rule gives no extra weight to any wiring. If each slot chooses its input independently, both sides become equally predictive. The proposal also connects far too many sites when every pair can interact. A second model can reproduce the entire local snapshot while breaking the connection to the apparent past. Checking independent records could distinguish the two. Neither model explains why an observer has conscious experience.

[Read the derivation and counterexamples](research/05-neutral-histories.md) · [Reproduce the model](experiments/neutral_histories.py) · [Inspect the numbers](experiments/neutral_histories.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.5)

## Which changes are elementary?

Suppose the only new physical input is a rule for how strongly possible changes disturb each observable. Could that rule reveal what the universe is made of, which parts can affect each other and why memories point toward the past?

In a finite family of quantum models, **a joint change of two sites is elementary, while turning one site alone takes a sequence of joint changes**. We recover the sites and their connections even after removing their labels. The symmetry that makes this possible also prevents the law from selecting one nontrivial evolution by itself.

![Four equally accurate memories with opposite rates of change. Three improve while a fourth declines, even as total correlation grows.](figures/record-directions.svg)

Four devices start blank and learn the same bit. At the marked instant each gives the correct answer with probability 93.3%. Three are improving. The fourth is already losing information. This reversible model tests the idea that increasing total correlation aligns every local record. It makes no claim about how fast a person feels time passing.

[Read the proposed law and its failure tests](research/04-primitive-changes.md) · [Reproduce the results](experiments/primitive_changes.py) · [Check the ion evidence](data/README.md#five-ion-comparison-in-research-note-4) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.4)

## Could a universe derive its own parts from a single quantum state?

Imagine knowing the complete quantum state of a universe, but having no labels for places, clocks or observers. Could you predict whether a signal can travel from one end of that universe to the other?

Research note 3 gives two finite worlds with the **same abstract state, the same mathematical flow and the same three-site interaction graph**. One can transmit a bit from end to end. In the other, an intervention at one end has no influence on the other under uninterrupted evolution. The difference lies in which operations count as local.

A richer proposal supplies a family of physical changes that the universe allows. We recover the three sites even after scrambling their labels and bases. The recovery fails if every operation generated by composition is treated as elementary. Explaining which changes nature privileges is now a central test of the proposal.

[Read the argument and its limits](research/03-whole-state.md) · [Reproduce the examples](experiments/whole_state.py) · [Challenge the proposal](https://github.com/CPTM511/time-observation-reality/issues/6) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.3)

## Clocks inside a universe

**Could two universes leave exactly the same records of pairs of events, yet allow radically different amounts of time to elapse?**

In one four-dimensional construction, they can. Draw two events independently by physical volume. Their relative coordinates and causal order have the same distribution in both models. Yet between two specified slices, the longest possible proper time in one model is about **1.86 times** that in the other.

What would it take for an observer inside such a universe to tell which one they inhabit?

![Six synthetic three-clock tests. With 508 levels per clock, joint measurement reaches about 77.452 percent success. Reading each phase once permits at most 50.069 percent.](figures/clock-readout.svg)

*Each column represents a different construction. The green dot gives the optimal joint success probability. The amber diamond bounds the success of one specified phase readout. At 12 levels the markers almost coincide.*

In the final case, three clocks share an unknown initial phase. Each model is equally likely. Read each clock’s phase once and even the best use of the three answers barely improves on a coin flip. Preserve the quantum state of the three clocks and measure them together, and the optimal success probability rises to **77.452%**. Restrict the receiver to a short segment of each wave and almost all of that advantage disappears.

This is a mathematical example. It requires coherent access to the signal. The 1.86 ratio compares maximal proper times between slices, and says nothing about the ages of particular observers.

[Read the argument](paper/README.md#three-clocks) · [Inspect the integer bounds](experiments/arc_cert.json) · [Run the calculation](experiments/arc_cert.py) · [Challenge the result](https://github.com/CPTM511/time-observation-reality/issues/3)

## Can one past record explain every later observation?

A complete table of histories can reproduce the records of a sequential experiment, even when an observer changes the next question in response to an earlier answer. How much of that table could the observer actually carry with them?

In a two-level clock model, an early energy reading and three possible phase questions give four observables. **Every three admit a common classical record. All four together exclude one.** At an early contrast of 0.60, a single record made from one qubit permits average phase contrast at most 8/15 (about 0.5333). The model reaches 0.56 by keeping the qubit available.

The same passive reports also arise from two different memory pathways. Selectively inverting one stored bit separates their predictions. This calculation shows what an experiment could distinguish. The origin of time and the experience of passage remain open.

[Read the argument across all eight directions](research/02-shared-record.md) · [Inspect the synthetic results](experiments/shared_record.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.2)

## How uniform can a clock remain?

Suppose a device receives a single unknown qubit and must write a complete classical record before learning which phase will be checked. How much information can the record reveal while leaving the qubit recoverable?

In one four-dimensional model, a clock-rate ratio of **0.965** would pass our earlier test and fail the sharper one. At phase contrast 0.4, retention 0.4 and minimum volume multiplier 0.5, the maximum lies between **0.95688891 and 0.95688894**. The result depends on an assumed relation between physical volume and clock rate. This prediction awaits an experiment.

[Read the proof and counterexample](research/01-clock-frontier.md) · [Inspect the bounds](experiments/clock_frontier.json) · [Interim release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.2.0-alpha.1)

## Read the research

| Start with a question | Follow the argument | Check the evidence |
|---|---|---|
| What can an observer infer from local records? | [Six-page brief](paper/time-observation-reality-en.pdf) · [Complete working paper](paper/working-paper.md) | [Twenty studies and their programs](paper/STUDIES.md) |
| When does a rule for joining records imply a spacetime metric? | [Additivity theorem](appendix/M/3.md) · [Clock rates and physical volume](appendix/H/2.md) | [Which assumptions can we remove?](appendix/H/35.md) |
| Can joint access to three clocks reveal hidden information? | [Measurement setup](appendix/H/1.md) · [Integer bounds](appendix/H/23.md) | [Limited access](appendix/H/29.md) · [Numerical certificate](experiments/arc_cert.json) |
| Why did the first cosmological prediction fail? | [Original extrapolation](appendix/H/31.md) · [Revision](appendix/H/33.md) | [Distances](experiments/bao_mean.txt) · [Covariance](experiments/bao_cov.txt) |
| Do the same memories imply the same self? | [First paper](history/early/01.md) · [Continuity and agency](paper/agency.md) | [Historical library](history/README.md) · [Rival explanations](evidence/README.md) |

The [mathematical overview](paper/README.md) connects these results. The [current assessment](STATUS.md) explains what survived later tests. For offline reading, [download the v0.1.2 English library](https://github.com/CPTM511/time-observation-reality/releases/download/v0.1.2/english-library-v0.1.2.zip), extract it and open `index.html`. In the reader, [42 interactive figures](readers/README.md) let you vary clock bandwidth, measurement loss and cosmological assumptions alongside the derivations.


## The larger question

Do spacetime geometry, physical time, information, quantum measurement and conscious experience have a common mathematical origin? We approach the question by asking **what an observer can infer from a restricted set of physical operations**.

Three claims call for increasingly demanding evidence.

| Claim | What would support it? | Where the work stands |
|---|---|---|
| A shared mathematical structure | The same formal relation follows from explicit assumptions in different settings. | Conditional results connect the composition of records, elapsed time and measurement statistics. |
| A shared physical mechanism | Parameters calibrated on one observable predict another, and removing the proposed link spoils the prediction. | A concrete candidate exists. A key observational test has little power to distinguish it from simpler alternatives. |
| A common origin of matter and experience | The theory explains which systems have experiences and yields a test that separates rival accounts. | Open. The present models describe accessible records and reports. They leave the existence of experience unexplained. |

**Research status** · Working papers, mathematical constructions and reanalyses of published data. Selected calculations have been rerun internally. External replication and peer review remain open. No new instrument or human-subject experiments were conducted.

## When can a record determine a fact?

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

This gives a practical way to challenge a theory. Construct two models that agree on every available record. Make the proposed quantity differ. Then ask which new measurement would separate them. The opening example uses maximal proper time as the target. A different experiment might target a hidden spatial direction, a phase relation or a condition for observers to agree.

Even an identifiable quantity can require an impractical number of observations. [The short-window example](paper/README.md#finite-access) shows how large the gap between mathematical possibility and experimental access can be.

## A cosmological prediction that failed

Suppose a single function $f$ controls both the relative density of sampled events and a specified phase probability density. If the physical metric shares the reference light cones and sampling is uniform in physical volume, a conformal clock multiplier $A$ in $d$ spacetime dimensions obeys

$$
\widehat g=A^2g,\qquad dV_{\widehat g}=A^d\,dV_g,\qquad A=f^{1/d}.
$$

The volume element explains the exponent. The proposed equality between the event and phase densities is a separate physical assumption. That distinction matters when the model meets data.

![At each of three redshifts the DESI DR2 mean distance ratio lies below the lower limit of the first expansion model.](figures/desi.svg)

*The horizontal segments show the gap between each observed ratio of means and its model floor. The uncertainty enters the calculation through the covariance of the original distance components.*

At redshift 0.510 the measured ratio of means is **0.6215**. The first extrapolation requires **at least 0.7699**. Across the six distance components at three redshifts, the distance to the region allowed by these inequalities is 27.115 in covariance units. The corresponding six-dimensional 95% Gaussian radius is 3.548.

That rules out this extrapolation under the fixed comoving ruler assumptions. This was a retrospective check against compressed DESI DR2 distances. We did not reconstruct the galaxy survey likelihood.

A revised expansion history accommodates six redshifts. Yet at the stated benchmark, removing the proposed clock coupling changes the entire prediction by less than $2.25\times10^{-6}$ in the covariance-weighted norm. **The revised fit survives the removal of the very mechanism it was meant to test.**

[Read the derivation](paper/README.md#the-distance-test) · [Means](evidence/sources/G.md#g24) · [Covariance](evidence/sources/G.md#g25) · [First model](experiments/arc_bao.py) · [Revised model](experiments/arc_late.py)

## From physical time to experienced time

A clock reading, a durable measurement record and a person’s report answer different questions. The distinction becomes especially clear in a published dataset where people judged both **how much time had passed** and **how quickly it seemed to pass**.

Of 43 paired reports, at most 27 can fit one fixed monotone ordering across people, even allowing a 20% adjustment to each duration ratio, a one-point adjustment to each passage rating and the more favorable scoring direction. A feasible ordering establishes the lower bound. Groups of mutually incompatible reports establish the matching upper bound.

The dataset contains one such observation per person. Individual scales and noisy responses remain plausible. A meaningful follow-up would use repeated observations and independent memory measures to predict both reports in conditions held back from calibration.

[Original dataset](https://doi.org/10.24377/LJMU.d.00000195) · [Exact check](tools/verify.py) · [Memory and time study](https://github.com/CPTM511/time-observation-reality/issues/4)

## Explore the research

| Research direction | A question that could change the conclusion |
|---|---|
| [Spacetime and extra dimensions](evidence/claims/H01.md) | Which measurements distinguish a hidden dimension from a change in coupling or calibration? |
| [The origin of time](evidence/claims/H02.md) | Which assumptions turn ordered events into a measurable duration? |
| [Quantum measurement](evidence/claims/H08.md) | When do stable local records justify a claim about one global outcome? |
| [Mathematics of consciousness](evidence/claims/H06.md) | Which proposed measures generalize to new tasks, subjects and interventions? |
| [Memory and personal identity](evidence/claims/H05.md) | If two successors inherit exactly the same history, what selects a unique continuation? |
| [Access across time](evidence/claims/H10.md) | How could access to another time be distinguished from ordinary memory or inference? |
| [Causation and agency](evidence/claims/H11.md) | Can a future boundary condition make a prediction that an initial distribution cannot reproduce? |
| [Foundations of reality](evidence/claims/H16.md) | What observation would favor a common origin over separate explanations? |

The [evidence register](evidence/README.md) maps **18 hypotheses to 57 specific questions**. Each question has a competing explanation and a proposed test. The 509 source entries include datasets, theoretical precedents and unverified leads. They carry different evidential weight.

## Reproduce the calculations

The first check uses only the Python standard library and runs offline after cloning. Use Python 3.11 or later.

```sh
git clone https://github.com/CPTM511/time-observation-reality.git
cd time-observation-reality
python3 tools/verify.py
```

The check reconstructs the distance comparison, evaluates the clock bounds from stored integers and verifies the time-report result with exact rational arithmetic. To regenerate the selected simulations and numerical certificates, use Python 3.12.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python tools/replay.py --peaks
```

[Verification scope](REPRODUCING.md) · [Data provenance](data/README.md) · [Code and outputs](experiments/README.md) · [Analysis plans](plans/README.md)

## What would change the overall assessment?

Can observers in different regions infer the same temporal side from local evidence and learn independent events without a common clock signal? The [foundations study](https://github.com/CPTM511/time-observation-reality/issues/6) will compare an autonomous mechanism with an ordered boundary and a preloaded sequence. The distinction requires keeping track of the storage, waiting time and parallel changes each explanation needs.

### A separate test of the clock model

Can event counts at two locations predict the ratio of independently calibrated clock rates? In four dimensions, the candidate model predicts a fourth-power relation. A detector with variable efficiency could reproduce the same counts while leaving the clocks unchanged. The test needs independent estimates of source intensity, detector efficiency and clock drift **before** the target clock readings are examined.

[Independent clock test](https://github.com/CPTM511/time-observation-reality/issues/1) · [Quantum back-action](https://github.com/CPTM511/time-observation-reality/issues/2) · [Three-clock replication](https://github.com/CPTM511/time-observation-reality/issues/3) · [Time reports](https://github.com/CPTM511/time-observation-reality/issues/4) · [Hidden geometry](https://github.com/CPTM511/time-observation-reality/issues/5)

---

**About this edition** · The working paper, derivations, historical papers, research plans and source notes are available in English. The translations are provisional. [Edition notes](EDITION.md) describe the checks, the original archive and how to flag a disputed passage. H01 identifies a hypothesis, H.1 a technical section and H a study in the working paper.

[Current assessment](STATUS.md) · [Version history](CHANGELOG.md) · [Report a counterexample](CONTRIBUTING.md) · [Citation](CITATION.cff) · [Attribution](NOTICE.md)

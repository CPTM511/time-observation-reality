# Time, Observation & Reality

[Full paper](paper/working-paper.md) · [PDF](paper/working-paper-en.pdf) · [49 earlier papers](history/README.md) · [227 technical sections](appendix/README.md) · [Evidence](evidence/README.md) · [Reproduction](REPRODUCING.md) · [Releases](https://github.com/CPTM511/time-observation-reality/releases)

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

The [evidence register](evidence/README.md) maps **18 hypotheses to 57 specific questions**. Each question has a competing explanation and a proposed test. The 448 source entries include datasets, theoretical precedents and unverified leads. They carry different evidential weight.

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

## The next decisive test

Can event counts at two locations predict the ratio of independently calibrated clock rates? In four dimensions, the candidate model predicts a fourth-power relation. A detector with variable efficiency could reproduce the same counts while leaving the clocks unchanged. The test needs independent estimates of source intensity, detector efficiency and clock drift **before** the target clock readings are examined.

[Independent clock test](https://github.com/CPTM511/time-observation-reality/issues/1) · [Quantum back-action](https://github.com/CPTM511/time-observation-reality/issues/2) · [Three-clock replication](https://github.com/CPTM511/time-observation-reality/issues/3) · [Time reports](https://github.com/CPTM511/time-observation-reality/issues/4) · [Hidden geometry](https://github.com/CPTM511/time-observation-reality/issues/5)

---

**About this edition** · The working paper, derivations, historical papers, research plans and source notes are available in English. The translations are provisional. [Edition notes](EDITION.md) describe the checks, the original archive and how to flag a disputed passage. H01 identifies a hypothesis, H.1 a technical section and H a study in the working paper.

[Current assessment](STATUS.md) · [Version history](CHANGELOG.md) · [Report a counterexample](CONTRIBUTING.md) · [Citation](CITATION.cff) · [Attribution](NOTICE.md)

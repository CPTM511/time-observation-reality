# Reproducing the results

[Home](README.md) · [Data and licenses](data/README.md) · [Code map](experiments/README.md) · [Working paper studies](paper/STUDIES.md) · [Report a discrepancy](CONTRIBUTING.md)

## 1. Check the saved results offline

Use Python 3.11 or later in the repository root. Leave assertions enabled. For research notes 1–19 clone with `--branch v0.2.0-alpha.19`. The offline translation baseline remains at `v0.1.2`.

```sh
python3 tools/verify.py
```

The [verifier](tools/verify.py) checks English edition coverage, mathematical inventories, internal paths, source anchors, generated indexes, figure consistency, JSON and Python syntax, and the manifest inputs present on disk. It checks the stored clock bounds, common-record witness, state reconstruction, recording cost, five-ion comparison, history probabilities, graph counts, endpoint distributions, time windows, recurrence examples, conditional forecasts, bounds for two readers, physical sectors of the moving tree model, clock and writing bounds, pulse comparisons, clock conflicts, collision histories, exterior responses, the direction of records, bound pair distributions, orbital shifts, capture and release. It performs three additional checks with the standard library, without importing the original analysis programs.

| Study | Inputs and procedure | Expected result |
|---|---|---|
| [H.31](paper/README.md#the-distance-test) | Read three pairs of DESI DR2 means. Standardize each linear inequality using the covariance of both components. Combine only positive violations. | Distance 27.114779, above the six-dimensional 95% radius 3.548463. This statistic tests a specified region. |
| [H.23](paper/README.md#three-clocks) | Use integer sums, normalization mass, root bounds and a rounding correction. The next step regenerates the integers. | Optimal joint success about 0.77452049. One ideal phase readout per clock yields less than 0.500681. |
| [Study S](paper/README.md#direction-memory-and-experience) | Parse decimal inputs as rationals. Verify feasible chains and partitions of conflicting pairs independently. | At ±20% and ±1 rating point, the two orientations accommodate 27 and 23 of 43 pairs. |

## 2. Regenerate the core calculations

The recorded environment used macOS and CPython 3.12.16. Installing the pinned packages requires a package index or local mirror. The [replay](tools/replay.py) runs in disposable copies without fetching data. Do not enable `-O` or `PYTHONOPTIMIZE`.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python tools/replay.py --peaks
```

| Scope | Recomputed | Limits |
|---|---|---|
| [Research note 19](research/19-renewing-records.md) | Enumerate 35,088 classical states across six sizes, count complete reader transcripts, reverse the update, perturb both inputs and disconnect the reported source. Form full quantum branch matrices for one through three pairs, test the return with and without the halfway measurement, and enumerate four chain lengths. | The continuous result is analytical. The exact finite counts and rounded matrix summaries must match. The quantum comparison uses ideal operations and no external data. |
| [Research note 18](research/18-separating-groups.md) | Sample 256 four-body histories in each of three ranks. Check both arms at five times and two solver tolerances. Reproduce every classification, the analytical example and two quantum phase calculations. The verifier also integrates the phase by a separate series calculation. | The two-pair test is sufficient and can miss survivors. Numerical trajectories have no rigorous error enclosures. The quantum calculation grants localized states, perfect local control and a fixed number of particles. |
| [Research note 17](research/17-history-volume.md) | Recompute compressed grid energies, kinetic and time powers, then draw 256 eight-body histories. Test both orientations and two start times with rotated velocities and no-force controls. Repeat with a hundredfold tighter integration tolerance. All stored summaries must match. | The large-population proof is analytical. The numerical test concerns sampled pair energies, a supplied intervention and a per-history calibration. It cannot estimate frequencies of observers. |
| [Research note 16](research/16-capture-signals.md) | Integrate the velocity distribution for six grid sizes. Check displacement multiplicities against direct sums on the smaller grids. Run 30 capture histories, six comparisons with another integrator, displaced and uncoupled controls, and six fourteen-body systems. The replay allows 2e-6 absolute difference in stored trajectory and control floats. Other entries must match after rounding. | A common threshold distinguishes both new bonds at 21 sampled times. Both controls fail to bind. Some regions unbind while others capture on the same expanding branch. Grid results are conditional expected counts at one instant. |
| [Research note 15](research/15-relational-expansion.md) | Check the limiting bond distribution by quadrature in two different coordinates. Compare importance weights at two finite cutoffs. Run the seven-particle trajectories with two integrators, reverse velocities and remove source coupling. The replay allows an absolute difference below 2e-8 for stored trajectory extrema and method differences. Other fields must match after recorded rounding. | Under zero angular momentum the largest compact fractions at one, two and four equilibrium lengths occur at ranks two, three and four. Prepared signals are readable on both branches. Two revised potentials give equal radial coefficients and opposite angular shifts. The S2 comparison uses published results only. |
| [Research note 14](research/14-observer-dimension.md) | Check 23 hidden regions on six networks, six frequencies and two time models. Enumerate the reversible junction and test gain, delay and calibration errors. The verifier eliminates a single hidden site in 72 cases and checks count differences by polynomial multiplication. | All 276 frequency ratios are at most one. At 10% initial flag probability, 32 calibration pairs give 89.997% accuracy on a separate event. At 50%, the single packet gives chance performance and a matched reference permits perfect recovery. These are synthetic tests. |
| [Research note 13](research/13-collision-order.md) | Compare different orders of local exchanges with direct contact predictions. Check 1,920 sign arrangements and 597,248 binary reports. The verifier advances eligible contacts in parallel. Compare both boundary interventions in 3,224 cases. | For 100 balanced carriers a tracer returns after 50 local ticks. Random encounters with four incoming bits give 199/396 accuracy under the stated blank preparation. The quantum check counts bit flips and their traces. |
| [Research note 12](research/12-overlap-order.md) | Count pulse sequences and shifts, compare two routes, test four clock offsets and reverse all recording runs. The verifier independently counts completions of the second log and the zero-sum cases. | Square grid thresholds at 6, 7 and 8 readings for maximum shifts 1, 2 and 3 under the planted model. Six readings with shift bound one give a 77.19% conflict rate among squares with four unique matches. A separate 101-by-101 broadcast reaches every site at round 100. Synthetic checks. |
| [Research note 11](research/11-record-window.md) | Check reversible contacts, a symmetric comparison at a fixed lag, hidden clock information, stationary weights, noise and resource limits. The verifier counts home positions independently and checks count transitions through 13 displays. | The census covers 107,616 phase and sign states. The separate 100-display example has 49.01% earlier and 49.01% later records. These are model frequencies under a selected ordered law. |
| [Research note 10](research/10-moving-relations.md) | Enumerate tree and sign maps through five sites, compute four-site transients from integer path counts, and evaluate the distance distribution. A separate verifier enumerates 4,000 physical states and sums the tail probabilities. | At five sites the census covers 24,000 pairs of tree and map. The large examples evaluate the long-time formulas. They give no estimate of the time to converge. |
| [Research note 9](research/09-shared-past.md) | Generate 11,520 two-qubit Clifford operations, check conjugation moments, classify the orbit and optimize a common binary question. Change the allocation of four carriers. | The smaller optimal accuracy is 60.3078% in the uniform Clifford example. With different setting weights and a constrained encoding, routing alone changes the second reader from 50% to 90%. |
| [Research note 8](research/08-record-forecasts.md) | Compare three stationary laws on a rewritable grid. Check all error words through 14 slots, all sampling orders through eight slots and noisy audits. | Identical distributions on the displayed half allow any probability of a second perfect batch after the first. Results concern model histories. |
| [Research note 7](research/07-recurrent-records.md) | Test the reversible rule, two-mask reconstruction and response bounds. Trace 343,000 states on one four-cell network. | The 28,590 cycles include 64 cycles of length twelve with optimal score throughout at equal rewards. |
| [Research note 6](research/06-space-and-records.md) | Enumerate permutation triples through five cells and 1,024 gate histories. Compare two counts of the endpoint probabilities. | At 96 links the total variation is about 3.241 × 10⁻¹¹. The geometry bounds assume uniform moves before weighting. |
| [Research note 5](research/05-neutral-histories.md) | Sum sign fields, compare the reflected and balanced cases, test memory and counterfeit snapshots, reproduce plot data | In a balanced ring, 12 independent cues give 0.938821 for a 32-step run. One repeated cue gives 0.000002687. Results are conditional on the specified measure. |
| [Research note 4](research/04-primitive-changes.md) | Recover three weighted graphs and the triangle obstruction, propagate four memories and evaluate a five-ion summary | One of four equally readable records declines while total correlation grows. The 90% trigger has a 0.36 coherence ceiling at the published central population. |
| [Research note 3](research/03-whole-state.md) | Reconstruct subsystems in twelve hidden bases and compare two connected chains | Identical spectra allow endpoint changes of 0 and 0.8839795608. The extra directions generate 63 traceless dimensions. |
| [Research note 2](research/02-shared-record.md) | Construct all four three-observable parents, check 72 input-policy cases and compare two memory routes | Synthetic contrasts 0.60 and 0.56 give a witness of 1.032 above the common-record limit of 1. |
| [Research note 1](research/01-clock-frontier.md) | Regenerate seven clock bounds, test 175 curvature cases and compare remote preparations | Synthetic instruments. Continuous bound uses two analytic certificates with 128-bit interval arithmetic. |
| H.31 and H.33 | Distance bounds, integrals, benchmark fit and coupling removal | Compressed data, retrospective test |
| H.23 and H.29 | Seven integer records, interval bounds, short aperture and peaks | Omitting `--peaks` skips peak checks. No new instrument experiment was run. |
| K.11 and K.13c | Focusing criterion and 163 hidden-direction cases | Synthetic geometry |
| Three cases in K.21 to K.29 | Costs and limits of saved candidate schedules | The search for the schedules is not repeated. |
| Studies S and T | Monotone constraints and selected clock decision tables | Same data and implementation family |

[Core versions](requirements.txt) pin direct dependencies. Operating system, compiler and transitive dependency differences can affect the last few digits. Check the tolerances in the replay script and preserve mismatches.

## 3. Other studies

Use separate copies and follow the [study guide](paper/STUDIES.md) or [technical companion](appendix/README.md). [Additional dependencies](requirements-archive.txt) support parts of the historical archive. Some studies require solvers, larger inputs or intermediate files. The [external manifest](data/inputs.json) covers 37 items. Study Q lists ten separate optical-trap files in its own manifest.

Replaying the original program, implementing a calculation independently, analyzing a new sample and obtaining experimental confirmation are different forms of evidence. The archive reports internal replays. Offline checks do not establish that web citations remain accessible, that mathematical assumptions hold in nature or that a result is original.

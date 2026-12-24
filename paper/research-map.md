# Mathematics, observations and replication

Start with the [data inventory](../data/README.md) and the [reproduction guide](../REPRODUCING.md). Studies A–T in this volume and the [later technical companion](../appendix/README.md) have separate numbering systems. The [earlier papers](../history/README.md) document the preceding work.

Run calculations in a separate copy with the directory structure intact. The offline reader displays the text and equations on its own. For full access to the input tables, programs and original source files, use the tagged checkout and follow each study’s instructions. The English edition translates material that originally appeared in several languages.

## Geometry, propagation and physical clocks

| Study | Subject | Arguments, evidence and replication |
|---|---|---|
| A | Continuous fields and microscopic lattices | [Analysis](a-geometry/first-results.md) · [Methods](a-geometry/reproducibility.md) |
| B | Local observations on ions | [Analysis](b-ion-records/ion-reanalysis.md) · [Companion](b-ion-records/reversal.md) · [Methods](b-ion-records/reproducibility.md) |
| C | Relative directions in a network of readouts | [Analysis](c-orientation/network-theorem.md) · [Code](c-orientation/checks.py) |
| D | Reconstructing clock rates from entanglement | [Analysis](d-spacetime/entanglement-clock.md) · [Methods](d-spacetime/reproducibility.md) |
| E | From thermal response to geometry | [Analysis](e-propagation/thermal-geometry.md) · [Methods](e-propagation/reproducibility.md) |
| F | Optical clock comparisons at two scales | [Analysis](f-optical-clocks/clock-offsets.md) · [Methods](f-optical-clocks/replication.md) |
| G | Frequency networks and consistency around loops | [Analysis](g-clock-networks/european-network.md) · [Companion](g-clock-networks/cycle-consistency.md) · [Methods](g-clock-networks/replication.md) |
| H | What a state can tell us about its dynamics | [Analysis](h-dynamics/relative-entropy.md) · [Methods](h-dynamics/replication.md) |
| I | Information and direction of propagation | [Analysis](i-motion/counterpropagation.md) · [Methods](i-motion/replication.md) |
| J | Testing for a shared clock rate | [Analysis](j-common-clock/common-rate.md) · [Methods](j-common-clock/reproducibility.md) |
| O | Astronomical tests of spatial dimension | [Analysis](o-spatial-dimension/single-transition.md) · [Companion](o-spatial-dimension/multiple-scales.md) · [Methods](o-spatial-dimension/catalog.md) |

## Time, measurement and the observer

| Study | Subject | Arguments, evidence and replication |
|---|---|---|
| K | Relational time without an external phase reference | [Analysis](k-relational-time/relative-time.md) · [Companion](k-relational-time/four-clocks.md) · [Methods](k-relational-time/reproducibility.md) |
| L | Two observations and predictions for a third | [Analysis](l-sequential-observations/photon-data.md) · [Companion](l-sequential-observations/third-observation.md) · [Methods](l-sequential-observations/replication.md) |
| M | When two stages require quantum memory | [Analysis](m-quantum-memory/superconducting-qubits.md) · [Methods](m-quantum-memory/reproducibility.md) |
| N | Missing phases and observable histories | [Analysis](n-hidden-histories/inaccessible-history.md) · [Companion](n-hidden-histories/reconstruction.md) · [Methods](n-hidden-histories/reproducibility.md) |
| P | Detecting reversed movie sequences | [Analysis](p-reversed-video/shared-videos.md) · [Companion](p-reversed-video/multiple-readouts.md) · [Methods](p-reversed-video/reproducibility.md) |
| Q | Dissipation and time direction | [Analysis](q-thermodynamics/equal-dissipation.md) · [Companion](q-thermodynamics/sampling-audit.md) · [Methods](q-thermodynamics/reproducibility.md) |
| R | Records, motion and interference | [Analysis](r-interference/record-and-motion.md) · [Companion](r-interference/complementary-observables.md) · [Methods](r-interference/reproducibility.md) |
| S | Duration judgments and the passage of time | [Analysis](s-time-reports/source-audit.md) · [Companion](s-time-reports/monotonicity.md) · [Methods](s-time-reports/reproducibility.md) |
| T | Phase memory and the identification of three times | [Analysis](t-three-times/time-discrimination.md) · [Code](t-three-times/clock.py) · [Code](t-three-times/finite.py) |

## What has been reproduced?

For Q, R, S and T, the project copied the necessary files and ran each study again in the same environment. The resulting tables matched the originals byte for byte. The six tables for T contain 1,092 rows. For Q, the ten files in the [acquisition inventory](q-thermodynamics/data/files.csv) are stored separately. The archive omits the full external database.

Each remaining study has its own checks, limitations and data rights. These four reruns provide no evidence of independent replication by another researcher on another system.

[Research charter](charter-v1.md) · [Review of earlier claims](prior-work.md) · [Adversarial review](adversarial-review.md)

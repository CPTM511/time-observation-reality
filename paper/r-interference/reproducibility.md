# Reproduction and reading order

This group of results shares a common problem. When the same hidden record must be interpreted in multiple ways, can it simultaneously explain interference, direction, and local motion?

|Purpose of reading|Import|
|---|---|
|Do not derive first; see the example.|[R1: Classical records and interference](common-fringes.md)|
|How to separate quantum from classical?|[R2 Ideal measurement](optimal-direction.md) · [R3 Noise and Underreporting](noise.md) · [R4 Statistical and Calibration](measurement-count.md)|
|Which candidate was not accepted?|[R5: Single label for ion archives](rejected-models.md)|
|From information to physics: An Empirical Approach|[R6 direction recording, complementary reading, and rate of change.](record-and-motion.md) · [R7 re-reads the archive, counterexamples, and errors.](complementary-observables.md)|
|Can the measurement be assigned to different objects?|[R8 allows any correlation between any carriers.](separate-carriers.md) · [R9 Authentication of the same logical quantum bit](qubit-certification.md)|
|What kind of experiment is missing?|[R10 Independent re-examination of the three-qubit experiment and previous results](three-qubit-plan.md)|

## How to recompute

Copy this folder and the "Record and Time / Data" folder at the same relative level. Use Python 3.12.16, NumPy 2.3.5, SciPy 1.16.3, Clarabel 0.11.1, python-flint 0.8.0. Data are shown in [Source and Signature](../b-ion-records/data/sources-and-licenses.md), and CC BY 4.0 is retained. All scripts are loaded locally and do not require an internet connection. Run the following commands in the folder copy. Write the output into the "Results" directory, and do not run on the read-only original.

```sh
for task in pair_screen design elliptic imperfection shots bounds ion_audit joint verify_joint robust_joint carriers logical replication power_certificate
do
  python3 -B "$task.py" || exit 1
done
```

* pair_screen uses real-bit serial data and axis tables, and ion_audit shares sampling and adjacent model comparisons with the original candidate. joint and verify_joint separately use bitwise operations and binary strings to independently read five retained frequency values. robust_joint uses parsing and cone planning for pollution sensitivity. The calculation of R7 depends on the input directory of R5, and the method and conclusion are independent.
* design and elliptic use string recurrence and elliptic integrals to calculate the same extremum, and verify it through direct enumeration. imperfection: Another test with noise. shots and bounds test the given finite sample guarantee.
* carriers: Check the conical boundary of the partitioned model. logical: Verification of the control matrix and three-qubit controlled evolution. replication Calculate the number of times the new experiment is required. power_certificate verifies the arithmetic independence of the scale, exception budget range, and external guess rate in the interval 192.
* The candidate parameters for R4 can be reevaluated in the secondary run of `python3 -B shots.py --tune`. Use the fixed decimal places as specified, to avoid parameter tuning during the test data. Optimizer, random number library, and interval display format may change with version. The precise inequalities and intervals should be reviewed to ensure they do not cross the rounding points and to verify the consistency of the frequencies.

**This round inspection.** copies 14 program and necessary data into a new working directory and runs it. 42 sums CSV total of 12,145 bytes, matching the delivery result. The verification confirms reproducibility within the same computational environment, and does not imply the results of independent experimental repetitions, calibration of equipment, or external peer review.

# Q11 · Audit of the original samples

**Conclusion** has forward drive with short bursts of overshoot, and reverse return is rapid reset. Two half-periods are not mutually time-reversed control. It is essential to verify the pulses, sampling, and position response, and not consider the two segments as the required positive and negative path of [Q9](equal-dissipation.md). The parameters of Q9 were originally different from those in this batch of experiments.

## Traceable measurement

Origin is [Dago et al. 2020 years experiment](https://doi.org/10.21468/SciPostPhys.9.5.064) and [Public data from the same group](https://doi.org/10.5281/zenodo.4242922). [Sampling convention](optical-trap-plan.md) was finalized after viewing two prime-time slots, and the other eight slots were sampled in accordance with the archival numbering, without being replaced by the results. Each tier of 20,000,580 bytes, with a ten-tier size and full archive verification, has passed. [Source and License](data/sources.md) · [Filename and Checksum](data/files.csv)

Each 50 kHz, 500,000 sampling moment, quadrants voltage, and one drive signal. Ten channels take 100 seconds. Each block is detected 50 in a direct overflow and the median trigger interval is 10,000 points, 200 milliseconds, and the extreme interval 10,001 points. Author [Example:](data/Analyse_data_ESE_protocol.m) notes that the threshold must be manually adjusted, and the original value 7.3 has never been hit in zero occurrences during ten trials. Average over a cycle, two platforms are used to normalize to 0 and 1. Estimate the pulse width by calculating the peak-to-valley crossing from 0.01 to 1.012 before the peak and scanning nine threshold values. The threshold value is selected in this instance and is not claimed to have been preregistered.

|Group|Estimate, millisecond|Nine groups threshold range, milliseconds|Positive driving peak value|Reset near the highest point|
|---|---:|---:|---:|---:|
| indep | 2.50 | 2.46–2.50 | 3.920–3.929 |Within 1.076|
| sym3 | 3.48–3.50 | 3.46–3.50 | 3.824–3.840 |Within 1.072|

Recovery occurs approximately 100 milliseconds after the start, and the ten-band sampling averages only occupy one point between 0.9 and 0.1 in the vicinity of recovery. If the original control is reversed, the overshoot peak should also occur. The drive voltage recorded in this comparison does not need to be inferred from mechanical position fluctuations to determine the absolute laser power. [Statistics by tranche](results/drive.csv) · [threshold](results/trigger.csv) · [Control waveform](results/drive_sample.csv)

## To what extent can the position changes be verified?

By the author’s example, four roads and the denominator, the first two lines are x molecules and the first and fourth paths are y molecules. They are two different position directions of the same detector. Each linear trend removal is performed by selecting 45 middle-periods per phase, and calculating the sample variance at each time point. The data is then averaged separately over the intervals from −40 to −5 and from 20 to 55 milliseconds. Divide the former by the latter. The table retains the first page. The mean of each group, divided by the pooled variance, is used to answer different questions; both are listed.

|Group and axis|Five-band ratio range|The median.|Combining the ratio of|More than 1 levels|
|---|---:|---:|---:|---:|
| indep x | 1.147–2.542 | 1.569 | 1.449 | 5 |
| indep y | 1.059–1.693 | 1.258 | 1.275 | 5 |
| sym3 x | 0.855–1.488 | 1.251 | 1.221 | 4 |
| sym3 y | 0.971–1.637 | 1.306 | 1.321 | 4 |

The file contains 48,150 and 40,500 instances, and the drift-corrected sequence is calculated by grouping them into the same window, approximately 1.556 and 1.395. These numbers come from the complete processing results. The sampled data is consistent in general direction, and this cannot be used to confirm each line, effect precision, or file correspondence. The issue with [Q2](figure-guide.md) 's sym3 version remains unresolved. At each time point, a set of ten thousand points does not constitute ten thousand independent repetitions. [Platform and alternative methods](results/raw_plateau.csv) · [Summary](results/raw_check.csv) · [Endpoint elimination](results/plateau_check.csv) · [trajectory](results/raw_trace.csv)

**Abnormal retention.** indep First 31–35 cycle four-way and about −0.52, most of the nearby approximately −0.29 and x mean have moved. Remove the entire block containing this segment, where the value of x is increased from 1.147 to 1.619. This cannot be used to diagnose instrument faults. The average movement of approximately 40 ms was uniformly subtracted from all brackets, and the median of indep x was reduced to 1.282. This filter also alters the physical fluctuations. No method is selected that is closest to the summary file. [Periodic records](results/cycle_drift.csv) · [Block by Block](results/leave_block.csv)

## Three: Returning to the direction of time

The author's control is the study of rapid attainment of equilibrium. It can fully realize its original purpose, while it is insufficient to determine the identifiability of a set of different protocols. Uniaxial only provides one coordinate, and neither of the two axes provides the complete joint evolution of the positions of the two particles. Unless the reverse preparation, paired positions, and verifiable propagation models are increased, these original files cannot provide a physical confirmation of theoretical counterexamples. Programs are presented in [raw.py](raw.py) and [audit.py](audit.py).

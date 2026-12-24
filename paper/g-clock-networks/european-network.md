# Common time in a network of European clocks

**Experimental appendices G2, · H02, H03, H04, H08, H17, · E1, and E2 are subject to reanalysis under conditional inference.**

> Different laboratories can read consistent clock rates with each other every second, yet, after completing the average, they produce a set of results that cannot be simultaneously true. Conversely, even if each cycle can be explained individually, it may not be possible to find a single historical segment common to all cycles. Two experiments conducted in Europe showed the extent to which these tests differ.

## 1: What is the actual value of this measurement?

Use [Lindvall et al., Optica 12, 843–852 (2025)](https://doi.org/10.1364/OPTICA.561754) and [2022 year fiber optic data](https://doi.org/10.5281/zenodo.17107693), and [Pizzocaro et al., Phys. Rev. Research 8, 033250 (2026)](https://doi.org/10.1103/l4bh-ryxs) and [Year 2023 data](https://doi.org/10.5281/zenodo.16539534). Two sets of 17,523,747 comparison records, retaining 16,921,830 valid records. One is the comparison after processing a pair of clocks on a one-second grid. There are many rules at the same time, and there are no such independent experiments. The satellite link not open for 2022 year was not added to the package.

|Year|Public clock for|Effective operation|The primary components necessary to form a complete ring network.|Triangular numbers|
|---|---:|---:|---|---:|
| 2022 | 12 | 9,018,290 |5 group clock, 10 edges| 10 |
| 2023 | 16 | 7,903,540 |6 group clock, 15 edges| 20 |

Two-year period, reference point, clock, and participating institutions are not entirely the same. All cyclic, testable comparisons from the year were retained in the primary analysis. 2023 The author of the Year noted PTB that the thug clock DS was moved by the system caused by laser and that the comparison relating to the clock was not included in its final Table II. We conduct an analysis after the deletion of the clock, and re-calculate the original table within the scope of the 11 reported by the author. All abbreviations, permissions, calculation order, and all outputs are given in [Recover note](replication.md).

**Observation aperture.** uses [Light clock network standard form](https://arxiv.org/abs/2010.10324) and [Laboratory Shared Format](https://github.com/INRIM/optical-link-data-format). Archived comparator output is $\Delta_{A\to B}=(\hat\nu_B-\rho^0_{BA}\hat\nu_A)/s_B$. List B first, then list A. In each year, assign a nominal frequency $\nu_i^0$ to each node, and take the first-order normalized quantity.

$$
y_{BA}=10^{18}\left[\frac{s_B}{\nu_B^0}\Delta_{A\to B}
                 +\frac{\rho^0_{BA}\nu_A^0}{\nu_B^0}-1\right].
$$

Consistent with the form of [INRIM Normalization method](https://github.com/INRIM/tintervals/blob/2064db12777df78bc87f68f7710a47176192c2e1/src/tintervals/rocitlinks.py#L139-L156). This equation is only reversed in sign when units are unified. It is not precisely applicable to any large frequency difference. The closed-loop and window main analysis utilizes this recorded data, and no additional gravity corrections are applied at each station on this level. The fixed node correction is progressively canceled in the closed-loop, with the exclusive constants altering the closed-loop mean, but not affecting the difference between the two windows on the same edge. Section Six: Re-calculate according to the gravitational field provided in Table II as given in the materials.

The frequency differences are expressed in units of $10^{-18}$. The timestamp is aligned with the public Julian Day Number. Keep the rows with a non-zero value in the third column, and proceed to the nearest integer second. No effective isotope within each side. The second program uses the six decimal places of the time stamp from the text as a key, sums all the frequency differences multiplied by $10^{50}$ as integers, and then restores the unit. Each edge and each triangle in the two methods are consistent in number, and the mean, standard deviation, and peak difference of the triangles are all less than $5\times10^{-9}$ display units. [Each integer verification in sequence.](results/integer_check.tsv). These very small numbers are used for checking data processing consistency and should not be regarded as the absolute precision of the instrument.

## 2 is the difference between the same day and the same second.

Align the three clocks in sequence, and add the three averaged values in a circle. If the signals from the same group of fixed frequency are zero, then... Compare the three different calibers. The first is the average of each side's effective seconds. The second limitation involves the three pairs of dates, each calculated as the mean of the respective day's readings, and these are summed with equal day weights. Third, the exact second, using three sides simultaneously effective, is equally weighted.

|Sum of each triangle with symbol mean, then absolute value, medium number in the year|Each window|Matched date|Match to Second|
|---|---:|---:|---:|
| 2022 | 10.2765 | 5.6704 | 0.000206 |
| 2023 | 7.8847 | 8.0589 | 0.0000825 |

[30 triangle](results/triangles.tsv) at the same time has a smaller absolute mean value than 29. Exception occurs from 2022 to DY–FS–IT, and the symbol is reversed from $+3.797$ to $-4.148$. The matching date also adjusted the day-of-year, and the entire discrepancy cannot be attributed solely to the precision of the clock synchronization. The comparison of data at the same time instant reduces the data volume, and may specifically select time intervals where the equipment is more stable. No significance was calculated from 29/30, and a large number of original readings are shared among the triangles.

The active seconds for **A precise attribution equation.** with a side is $n_e$, the common seconds are $n_*$, the common average value after orientation is $a_e$, the average value remaining is $b_e$, and there is no remaining zero. Well...

$$
C_{\rm individual}-C_{\rm shared}
 =\sum_{e\ {\rm along cycle}}(1-n_*/n_e)(b_e-a_e).
$$

The equation is derived by weighted average on each side. [Each edge's actual contribution](results/by_edge.tsv) is completely preserved. 2022 year DI–DS–IT of 137,123 common seconds convert $23.9601$ to about $-5.85\times10^{-7}$. This difference can be completely expressed in statistical terms as a change in the sampling set. It did not allocate different shares for the shutdown of equipment, the processing of transmission, the actual oscillations, and random errors.

All direct comparisons of the second and third groups occur simultaneously in the **All over the net.**, 5, 6, 81,313, and 6,092 groups. It is not possible to combine the checks performed on each triangle at their respective intersections into a comprehensive network evidence. Let each edge be allowed to be modified by a maximum absolute value $r$, and determine the minimum $r$ such that all averages become the difference of a set of scalars. According to [A precise formula for all simple rings](../f-optical-clocks/common-rate.md), the results are as follows, and the nodes have been verified via linear programming.

|Year|Each side is averaged separately.|All edges are taken at the same second and averaged.|Average of changes requested by second|Max. Second by Second|
|---|---:|---:|---:|---:|
|2022 and 37 are simple cycles.| 8.7679 | 1.3822 | 1.4053 | 3.0004 |
|2023 and 197 are simple cycles.| 15.1728 | 0.01317 | 0.03524 | 0.15352 |

Convexity ensures that the third numerical column is not less than the second. Only after the average is taken are the consistency checks performed, which eliminates some opposing deviations. [Global and daily results](results/whole.tsv).

## 3 Each ring has its own explanation, and it's more demanding to spell a common history.

Only consider the original time windows of each side and their respective means, and disregard all per-second frequency differences. The effective frequency shift of each clock should vary at a uniform rate of $L$ within any given day, and the mean value should have an absolute error of $\delta$. Sequential verification involves using different historical records for the same clock in different cycles, and selecting the most stringent cycle. Combined verification requires that all rings on the same clock use the same historical data. The unit of result is daily $10^{-18}$.

|Processing|2022 Rings|2022 United|2023 Rings|2023 United|
|---|---:|---:|---:|---:|
|The mean is exact.| 2.9485 | 4.9964 | 4.5824 | 6.5544 |
| $\delta=1$ | 2.5793 | 4.0607 | 4.2803 | 5.9730 |
| $\delta=5$ | 1.1026 | 1.1026 | 3.0723 | 3.7642 |
| $\delta=20$ | 0 | 0 | 0 | 0 |
|Remove DS, the mean is exact.| 1.8120 | 1.8120 | 2.8987 | 4.1672 |
|Remove one of the common edges with the most prominent second-order deviation, and the mean becomes precise.| 2.9485 | 3.3434 | 4.5824 | 6.5218 |

When the mean is exact, the minimum value of 2022 occurs at $L$ in $[4.996412,4.996413]$, and at 2023 in $[6.554404,6.554407]$. [The expansion of the domain of proof by fractions](results/certified.tsv) provides the upper and lower bounds of the range coefficient, excluding the uncertainty of the instrument reading. After 2022 removes DS, the two required differences are less than $3\times10^{-8}$ units and cannot claim to be strict. See [All scenarios](results/joint_drift.tsv).

**This is the range of explanation permitted by the original average.** and $\delta$ are the sensitivity radius, not fitted in the error budget of the clock. The above $L$ does not detect a true drift rate, nor does it require that every second of frequency noise be explained. An unknown constant-type link deviation can replace part of the rate of change. Conversely, if more stringent dynamical or common error constraints are known, the mathematical historical construction in the table may not be physically realizable.

[Mathematical proof](cycle-consistency.md) explains what is omitted in each simple cycle and classifies the graph structure. For a graph with three internally disjoint paths connecting the same pair of endpoints, the underestimation factor can be arbitrarily large. Even just four clocks, each activated for a continuous period. This counterexample is independent of the actual data and cannot be substituted for any given observation by the multiple of extreme examples.

## 4 hides an edge, can other clocks reconstruct it?

According to [Rules for subsequent checks that were previously written down.](analysis-plan.md), sum the two paths from the same direct comparison, each weighted by the same second, and then take an equal-weight average. No target edge fitting operation rules. Each path may be generated from the same original signal. This test quantifies the algebraic redundancy in the data and does not constitute blind validation for future or independent physical verification.

- 2023 years UY–US is the direct comparison between NPL local ion E3 and the sturgeon clock. 359,173 particles with both direct and indirect values, with the root mean square of the difference between the indirect and direct values equal to 0.13158, have an average of 0.03593. If only the 351,040 seconds from the previous second are retained, with the value from the previous second as the benchmark, the root mean square is 139.80, and the rotation is 0.13161. The former is a naive prediction, and the latter can access other comparable events that occur simultaneously; the two have different information quantities. Separate the second half of the additional period by the midpoint of the time, and amend the second half by using the average difference in the first half, with the same square root down from 0.13328 to 0.12753.
- UY–US is missing direct comparison, but has an indirect path through 18,352. There are at least two paths during 14,090 seconds. Up to a maximum of 2.02% additional indirect coverage. The missing moment is unknown and is not supplemented by a physical measurement. The additional time is IT–US seconds, 2,035 seconds, US–DS seconds, 2,023 seconds, DY–US seconds, and 1,962 seconds. 2022 year does not have such extra seconds. The entire graph is connected and the number of years without direct measurement is 2023, with 124 in 2022 years and zero in the remaining years.
- [Overwrite](results/route_coverage.tsv), [Label validation](results/prediction.tsv), [Missing data cases where path divergence occurs.](results/unlabelled.tsv) The most important limitation is that homologous computation can make two paths highly consistent, even when both are biased. If the purpose is to test new physics, independent transmission paths and counters should be retained to avoid sharing the same input.

## 5: The region where the same second does not close.

2022 years after IT–FS 's three cycles, the mean value of the closed-loop is between −4.148 and −4.141. These rings respectively contain 86,084, 232,869, and 360,377 common seconds, with overlapping time intervals. Each residual at each second falls within a range around $-9,-8,\ldots,1$, with the maximum distance to the nearest integer being 0.001328. The last digit is rounded separately, and the sum of the three errors and their upper bounds does not exceed 0.0000015. The grid points cannot be derived solely from the unrounded complete closed value through this single step. Only from the current files, the distinction between upstream precision, processing order, equipment, or path effects cannot be made. After removing IT–FS, the maximum absolute residual per second for the remaining seven rings is 0.000848.

The four rings in the region of 2023 to 0.03788 have an average value of 0.03496 at time UY–US. After removing this edge, the peak values of the remaining sixteen rings do not exceed 0.01101 per second. The independent gravity correction from the local comparison differs from the corrections obtained from the two remote paths by $0.08$ units. Directly use local field $28.16$, and obtain $-1186.92-(-1215)=28.08$ at another station. Thus, the correction of the agreement can change the sign of the small mean. It cannot explain all the hourly fluctuations of this side.

All edge deletions were performed after reviewing the relevant data. If each edge is independently estimated, the identification of multiple non-closed-loop common edges can help determine the inspection order. If they are constructed by the same computational chain, the problem may arise from the common input of the other multiple edges. For details, see [All edges are checked.](results/drop_edge.tsv), [Lattice residual](results/integer_grids.tsv), [Date and Parity Check Verification](results/time_split.tsv). The residual is not interpreted as a violation of time invariance, reverse causation, or relativistic deviation.

## 6 independent of the author's printed table, 11 ratios, 1 of which are not reproducible.

[Table II of the papers from the activity in Year 2023](https://arxiv.org/pdf/2604.27963#page=10) provides 11 absolute frequency ratios. Average the effective seconds and incorporate the metadata provided for ${\rm grs}_B-{\rm grs}_A$, then multiply by the nominal frequency ratio $R_{\rm calc}=R_0[1+10^{-18}\bar y+{\rm grs}_B-{\rm grs}_A]$. [10: The ratio of the quantities.](results/tableII.tsv) is reproduced at the final position of printing. This check only recalculates the central value, and does not recalculate all reduced chi-squares, systematic uncertainties, and covariance matrices.

**DE–DY is an exception.** ratio for two transition s in the same ion caption, and table II, line 5 is converted to a relative nominal value of about $6.866\times10^{-18}$. The average of 2,640,555 effective seconds is $160339.986\times10^{-18}$. This edge is connected only to a single terminal in the main network and cannot form a cycle, thus not entering the numerical values of the first five loops.

- The maximum absolute frequency difference at MJD 60034.588414 is valid, and $2.8297544232\times10^{-8}$ was originally listed. The records with an absolute value exceeding $3\times10^{-14}$ are 287 in number, distributed over 19 days and 36 consecutive fragments. They all occurred within 50 seconds of the start. Such edge time accounts for 156,817 seconds, which constitutes 5.94% of the total effective number. The remaining 27 annual – clocks are not crossed by this absolute threshold. The threshold and width have been reviewed for anomalies; no significance is reported following this selection.
- Only rows exceeding the threshold are excluded; the mean is 6.973. Use the absolute threshold of $10^{-13}$ as 6.915. Excludes all 50 seconds at the beginning of each paragraph as 3.342. The median of the entire dataset is 7.772. The average of the entire quantity, when any single day is omitted, is at least 83,899. Different rules can yield similar print values, and thus cannot be used to determine which rule was employed by the author. See [Day by day](results/leaf_days.tsv), [threshold](results/leaf_threshold.tsv), [Time's Edge](results/leaf_guard.tsv), and [All out-of-boundary movement.](results/leaf_extreme.tsv).
- It has not been confirmed from the publicly available documentation that is no longer in use, whether sufficient to completely reconstruct the selection, correction, or version differences. **There is insufficient basis to determine the author's error, and it is inappropriate to consider unverified statements as physical anomalies.** requires the correspondence table between the final second index, original comparator quality mark, and post-processing steps. This has not been externally connected.

## 7 and the difference in the public clock network analysis.

Benjamin Brécheteau 's [CHRONON-1 Stage 00, v1.0](https://doi.org/10.5281/zenodo.18300382) has implemented a three-way time intersection with 2022 data for the year ROCIT, and has been checked using multiple windows and statistical settings. The approach of common time cannot be considered as the original innovation of this study. This reanalysis is a separate work from the original experimental paper.

1. All ten triple intersection samples published are consistent with the current instance. Directly add the three columns according to their original symbols from the discrete degree value in Table run00_sanity.tex, and take the standard deviation; all ten items conform to one decimal place as indicated in the table. If you change the number along the ring, Ten different items. For example, DI–DS–IT, under $10^{-17}$ units, the original table 89.1, with symbols and as 89.10846, has a directed sum of 0.00002441.
2. These two have different algebraic properties. Any variation in the node signal $x_i$, when recorded sequentially on each edge, will be canceled out by the directed summation. The directions in the three original files often do not form a closed loop when added directly, and adding them directly preserves twice the length of one edge. Even when a fixed bias is added to each input, the difference in standard deviation remains unaffected.
3. Check the main mean value of triangles_results.tex. If, at each time step, the same strictly public second is added in the direction, and then the result is averaged using non-negative weights that sum to one, the absolute value cannot exceed the peak value at each second. Even with the retention of printing rounding residuals, five out of ten items exceeded the limits. For example, DI–DS–DY, the second-by-second peak is not higher than $8.48\times10^{-5}$ $10^{-17}$ units, while table 0.02. If the three sides are subjected to nonlinear processing, employed different weights, and subjected to row-wise additional correction, the comparison object will differ.
4. [Value verification](results/prior_comparison.tsv) 's positioning with respect to the public table differs from the specific calculation criteria. Without reconstructing the author's complete execution process, without inferring their actual code branches, and without using these as a basis for refuting all of their statistical conclusions. The confidence upper bound from the previous iteration has not been reused. Only self-calculations and integer verification support the argument.

## 8: Return to the problem of unity.

- **Common mathematical structures.** has a common local state at each time, which may lose the character of a static whole when it is evenly averaged by different observation windows. In reverse, each observation contains a certain historical explanation and may not be merged into a single whole. For the clock web, these statements possess computable necessary and sufficient conditions and counterexamples.
- **Testable mechanisms.** determines which moments are preserved to alter the feedback loop, and can even reverse the sign. The same file can be recalculated. It supports the proposition that "the reality is reconstructable under altered observation conditions." There is no evidence that the reading altered the physical state of the past.
- **No conclusion.** Here $t$ is the common time agreement given. It cannot be inferred from the initial structural configuration of timelessness. The deviation of the clock, synchronization error, physical redshift, and instrument correction have not been replaced by a single mechanism. The compatibility phenomena are explained as resulting from the collapse caused by conscious observation or the effect of additional dimensions, without enhancing the quantitative explanatory power of this instance.

**Feasible refutation.** uses a predefined complete common second and independent links to measure the same loop, and then separates the common input link from the independent input link. Intentionally altering each side of the window, using the measured string to predict the changes, and fixing the allowable calibration and transmission errors in advance. The true verification of equation (1) requires the results of measurements not involved in the fitting, including node-by-node rate limits and error budgeting. If a circulation violates the mathematical criterion, then "node deviation, allowable rate of change, and the declared error are sufficient to explain all the average values" will be negated. Next, verify the independent equipment, transmission path, and time markers. Only by excluding these conditions can the model's external physical interpretations be discussed.

[All papers](../README.md) · [Current assessment](../../STATUS.md) · [Edition notes](../../EDITION.md)

# Can we tell when time runs backward?

**Paper L** · 16 original pages · Provisional English translation · Working paper

The section numbers below follow the source PDF. This paper records the arguments as they stood at the time of writing.

<details>
<summary>Contents by original page</summary>

- [1 · Can we tell when time runs backward?](#page-1)
- [2 · Both start from blank and can remember](#page-2)
- [3 · Precisely remembered in advance, what is to be sacrificed?](#page-3)
- [4 · Replace a later event with an earlier one](#page-4)
- [5 · Every single point is the same, and half the square is the opposite](#page-5)
- [6 · Three photographs connected in sequence](#page-6)
- [7 · Look a grid less, and the rest is of no use](#page-7)
- [8 · Single, reliable, and accumulated](#page-8)
- [9 · Just the whole point. Can you tell what's going on in the middle?](#page-9)
- [10 · Could that be used today and yesterday?](#page-10)
- [11 · All original data must be used up, and the decisive information must be preserved](#page-11)
- [12 · Three photons. Which exits can be seen to be positive or negative](#page-12)
- [13 · Allow each exit loss to vary](#page-13)
- [14 · How can a new experiment be considered to have resolution?](#page-14)
- [15 · Is time the condition after differentials and before integrals?](#page-15)
- [16 · From the original paper to the recalculated materials](#page-16)

</details>

## Page 1

*From the physical sequence to the first person.*

If the past, present, and future already exist, why can I only remember one side? Place two rows of memory in advance. Let them experience the same thing, changing according to the same completely identical rules.

![Paper L, page 1. Can we tell when time runs backward?](../figures/L-1.png)

<details>
<summary>Figure labels and values</summary>

Four meetings · 1 · 0 · 1 · 1 · A's left. · 1 · 0 · — · — · Eth from the right. · — · — · 1 · 1 · Current position · Two are recorded. · Two are recorded.

</details>

Short dash indicates the ready blank. At the left end, A is prepared, and at the right end, B is prepared. At the middle, Ma can check the matters to the left, and Ye can check the matters to the right. Combine them, the amount of information about the story remains the same throughout.

#### The closest discovery to the original problem

Integrating the multiple changes, it is still not specified which side was previously. The same reversible rule permits opposite record directions. To prepare the apparatus independently from one end, the other side must be aware of many details. The account can be calculated.

#### Along a line, or directly pick the most controversial step

[2 Page How the opposite of the two rows of memories can be written into a single history →](#page-2)

[Page 5: Why all integer points are the same, but half-integer points can be different →](#page-5)

[Page 8: Why is it necessary to circulate → in the same single score, 59, 55, or 44?](#page-8)

[Page 12: The most unfavorable pair of triple photon records in the real triple photon record →](#page-12)

[Page 15 on what can be retained for the time being →](#page-15)

This is a research draft of the empirical model and real-world data. New derivations have not been peer-reviewed. The complete conditions, proof, and operational examples are provided in the ninth chapter of the research draft.

## Page 2

### Both start from blank and can remember

*Reversible model / is specified at the preparation end.*

Each cell displays a single digit, which may be 0 or 1. It's 0, the AB that doesn't move. It's 1, the ABs flipped that one. Repeating the same operation brings one back to the original position.

| Have passed from the left. | Acet readout | Ethylene can detect. |
|---|---|---|
| 0 | —  —  —  — | 1  0  1  1 |
| 1 | 1  —  —  — | —  0  1  1 |
| 2 | 1  0  —  — | —  —  1  1 |
| 3 | 1  0  1  — | —  —  —  1 |
| 4 | 1  0  1  1 | —  —  —  — |

The following example is given as a story. The short horizontal is zero in the device. Which positions have been written to, determined by the position of the read/write head.

#### All possible stories combined

Four independent, fair, and reading move one step to the right. At each step, A gains one more bit of information, and B loses one bit of information. In reverse, from right to left, Yi is like Mi, and the more one moves, the more information is known.

![Paper L, page 2. Can we tell when time runs backward?](../figures/L-2.png)

<details>
<summary>Figure labels and values</summary>

0 · 2 · 4 · 0 · 1 · 2 · 3 · 4 · B 4 bit · A 4 bits · Each has 2 positions. · The number of meetings that pass through from the left.

</details>

The axis represents the mutual information regarding the story, with units in bits. If each grid has an independent 1/8 toggle probability, each contributes approximately 0.4564 bits. The midpoint has 0.9129 bits. The meeting rule has not been modified.

#### Why has it not modified the past?

At the same time, the endpoints are specified, and a history satisfying the conditions is determined. Without inserting a new event into the predetermined historical sequence from the left end, and then requiring the old records at the left end to automatically update.

## Page 3

### Precisely remembered in advance, what is to be sacrificed?

*Necessary condition / is pre-selected and post-selected.*

From left to right, prepare the experiment. B initially had a string of numbers. If it is completely independent of the 32 fair bits revealed later, what is the probability of guessing at least 30 bits correctly by chance?

#### Only 529 stories per answer

No matter which string of digits is initially sealed, there are 1 distinct stories that are completely identical to it. Only 1 errors have 32 occurrences. 2 errors exist at 496 positions. There are 529 total stories, but all possible stories are 4,294,967,296.

```text
independent guessing success   u = 529 / 2³² ≈ 0.00000012317
```

If pre-correlation is allowed, then at least 95% must be achieved in all stories. Compare the original records with those randomly paired using relative entropy, and retain only the outcomes of success and failure to obtain the following minimum mutual information.

| Independent and fair event | Allow a few errors. | Independent guess success rate | At least, pre-shared. |
|---|---|---|---|
| 8 bits | 1 | 3.5156% | 4.3048 bit |
| 32 bits | 0 | 1 / 2³² | 30.1136 bit |
| 32 bits | 2 | 529 / 2³² | 21.5188 bit |
| 100 bits | 5 | 6.26 × 10⁻²³ | 69.7835 bit |

The lower limit is s log₂(s/u) + and (1−s) log₂[(1−s)/(1−u)], where s = 0.95. Let the recording be made uniformly from the correct answers with probability s, and uniformly from the remaining answers otherwise, thereby achieving the joint distribution at the lower bound. The recording and the narrative remain uniform.

#### Only keep those who guess correctly

From independent pairs, the retention proportion multiplied by the success rate of the retained group does not exceed u. In the case of 32 allowed error 2, if the retention group has to 95% meet the target, on average an average of about 770 a million copies may be left only for up to one.

#### This 21.52 bit didn't say anything

It measures the degree of association between two datasets under a specified distribution. It does not specify the direction from which the connection originates. Common causes, pre-written, and selected according to the result, must be distinguished separately.

## Page 4

### Replace a later event with an earlier one

*Intervention / recording and prediction*

If B can say, "I remember," how do you know what it's connected to? Secure the old paper strip of B, and decide which individuals to replace only after it has been secured.

#### Insert a new independent position, leaving the original strip unchanged

Assume no noise. New digital formats and paper records and old stories are independent. At the time of meeting, he could still read them, so each corrected one was remembered correctly. Ethiopia was only able to guess at these new positions with the old answers.

| Number replaced | After the meeting, all were recalled correctly. | All the old paper strips are correctly recorded. |
|---|---|---|
| 1 | 100% | 50% |
| 2 | 100% | 25% |
| 4 | 100% | 6.25% |
| 8 | 100% | 0.390625% |

#### Why is it not possible to simultaneously uphold another requirement?

If the blank space at the right end of B is forced to remain, then the original content corresponding to the left end of B must also be changed with each shift. This question allows the reselection of the entire historical context. The problem requires that the original strip remains traceable. Two different questions will yield different answers.

Placing the independent input on the left side has already determined which side can apply a new change that is independent of the old records. If the same preparation is made from the right end, the roles of A and B can be interchanged. It is not permissible to redeclare the direction provided by the experimenter as the derived cosmic direction.

#### This page introduces a question to the original view

The question is whether a single experience can be continuous, and how much more is left, and which one of the things that really changes will be answered. In a completed story, various possible preparation methods can be considered regarding this matter.

The right end is ready for independent intervention and cannot be used without the left end. If the modification concerns the selection of which historical data enters the dataset, it is also necessary to verify the retention ratio of the previous page.

## Page 5

### Every single point is the same, and half the square is the opposite

*Physical model / missing direction*

Change to another question. Can one deny the direction in which the photos were played, given that only those with marked grid numbers are presented? There are two clocks. Even if they strike at every whole hour, it is impossible to determine which one is which.

#### Let the phase between two states turn by half a cycle

![Paper L, page 5. Can we tell when time runs backward?](../figures/L-5.png)

<details>
<summary>Figure labels and values</summary>

0 · ½ · 1 · Heading · 0 · ½ · 1 · Reverse

</details>

The figure shows the phase. The two paths coincide at 0 and 1; one is above and the other is below at the half-grid position. The 2 th grid returns to the starting point.

Construct a static clock and system composite state using weights p and 1−p. Let the energy of the clock and the system be opposite, and the total energy is fixed. Reading different clock positions, the system provides corresponding condition states. Two methods of distributing the same set of energy levels yield the following two columns.

```text
ψ±(t)  =  √p |0〉 + √(1−p) exp(±iπt) |1〉
```

When the integer t is given, the two exponents are equal. If one could look at a half-grid, and form a triangle with three moments, there would be a quantity that changes sign. z = 2p−1, positive (z−z³) / 2, reverse digit.

| Given the material | Each grid is a unit. | Maximum guess accuracy rate |
|---|---|---|
| Any number of integer points. | All possible copies. | 50% |
| 0, half-grail, 1 | Each one of them. | 11 / 18 ≈ 61.11% |

Take z = 1/√3. The prior distributions for the two candidates allow all states to be exchanged together into a single set of unknown quaternions. No additional control authority is granted for the evolutionary devices. If p = 1/2, then there is no advantage in the half-square.

#### Be careful of this figure

The global state, energy levels, and snapshot of the two clocks are identical. If it is known which energy level is assigned to which state, then additional information is already obtained for distinguishing them.

## Page 6

### Three photographs connected in sequence

*Where can the sign of / be found in the relative relationship?*

The degree of similarity between the two photographs is a numerical value without a sign. Three may still be left with a direction. First, clarify the difference between each quantum state and a conventional direction vector.

#### The phase of a single element can be arbitrarily modified

Multiplying a vector by a complex number with magnitude 1 does not change the pure state. The double integral will vary with this choice. Only its square modulus remains unchanged, and thus can be used to measure the degree of similarity. Three photographs are designated as Alpha, Beta, and Gamma.

```text
B  = 〈 A  |  B 〉 〈 B  |  C 〉 〈 C  |  A 〉
```

Each appears once on the right and once on the left. The phase of a single entity is exactly canceled by its conjugate. All photographs are replaced with a set of orthogonal coordinates, without changing B. Reverse the ring, B is conjugated, the real part remains unchanged, and the imaginary part is reversed in sign.

#### Do not make every photo completely clear

Place three states in three slots and measure their overall phase shift after a single grid shift. Only three, namely 0, 120°, and 240°, can be reported. The latter two are less likely to carry the void of a triangulation. Take one each, the best guess rate is:

```text
p = 1/2 + |Im B| / √3
```

The previous example, the absolute value of the imaginary part is 1 / (3√3). The additional chance of success is 1 / 9. How to interpret the positive and negative ideal light path is described in detail on page 12.

#### All equipment was overturned as well

If all states, measurement instruments, and reference frames for direction are simultaneously conjugate, then the probability is completely identical. Without an external positive scale, it is still possible to compare the directions of two clocks. This is the relative relationship within the system.

For two candidates for the reverse inner product matrix, which coincides with conjugate, the full text gives an arbitrary joint measurement ceiling that cannot be exceeded. When the measurement is restricted to a single direction, it depends on the availability of the auxiliary reference frame.

## Page 7

### Look a grid less, and the rest is of no use

*Shortest closed-loop / single optimal discrimination*

In some clocks, adjacent cells have non-zero inner products, and non-adjacent cells are orthogonal. To see the direction, one must complete an entire circle. Here are six examples.

![Paper L, page 7. Can we tell when time runs backward?](../figures/L-7.png)

<details>
<summary>Figure labels and values</summary>

One missing column · 50% · All other copies are arbitrary. · Six. · 50.9021% · Each page one copy.

</details>

Adjacent overlapping modes are labeled 1/2, and the phase is a quarter of a circle. The dashed line in the left figure represents the relationship without acquisition. Numerical values for two candidate test cases with the same unknown coordinate system and no other labels or control.

#### Why is the closed chain completely ineffective?

Starting from the lead image, adjust the overall phase of each photograph sequentially so that the inner products of adjacent images are all positive real numbers. No strings, no constraint at the end that wraps back. The two groups of internal products are completely identical, differing only by a single allowable common base. More copies cannot fill the gap.

#### To the maximum extent of the same ring, there is still a limit

| Shortest cycle length | At least a few dimensions. | Such a ring has the highest score. | The adjacent overlapping modes are denoted by 1/2. |
|---|---|---|---|
| 3 | 2 | 64.4338% | 57.2169% |
| 4 | 3 | 54.8113% | 53.1250% |
| 5 | 4 | 52.6402% | 51.9236% |
| 6 | 5 | 51.1594% | 50.9021% |
| 8 | 7 | 50.2816% | 50.2358% |
| 12 | 11 | 50.0170% | 50.0152% |

Only if the first ring exposed to direction is of such length, the non-negativity of the inner product matrix will force the edges not to be very strong. Multiply them, the signal decreases exponentially with length. If there is a shortcut, three can determine the direction, and this cannot be restricted by the table.

Each label in the table is given one copy. Chapter Two of the complete manuscript proves optimality under common rotation and constructs a clock that reaches the third column. The phase in the fourth column is taken as one-quarter of a cycle.

## Page 8

### Single, reliable, and accumulated

*Reiterate the discrimination of / what should be written into memory.*

The same four-panel clock, with each cycle independently resetting the common coordinate, maintaining a constant direction. When the circle is recorded, the highest scores for the three records are 53.125%.

![Paper L, page 8. Can we tell when time runs backward?](../figures/L-8.png)

<details>
<summary>Figure labels and values</summary>

50% · 60% · 70% · 75% · 1 · 15 · 30 · 44 · 55 · 59 · Only record the signs. · All exits · Jointly optimal · Number of loops to reset independently

</details>

The curve ends when it first reaches 75%. Each point is counted in integer likelihood. Allows random selection of directions in the normal course.

| Each loop retains what? | Two rounds accuracy rate | 44: Guessing accuracy rate | First achievement of 75% |
|---|---|---|---|
| Positive, negative, or tie. | 54.6875% | 72.1180% | 59 Circle |
| All photon exit counts | 54.8828% | 72.8363% | 55 Circle |
| Any joint measurement | 55.0781% | 75.1840% | 44 Circle |

#### Re-read the balanced and equitable debate

First round: vote for the strong, second round: vote against the weak. And those who keep their heads and their faces in the balance. Maintaining the reliability of each vote, it is still believed that the positive is more likely. A single decision of positive or negative, after a long accumulation, requires knowing why to believe this ticket.

In this case, by utilizing the symmetry of the four-pointer clock, a single ticket indicating the strength or weakness of each cycle can achieve the best possible score for multiple cycles.

#### The first correction to "integration" (integral)

First, compress the local judgment into a single conclusion, and then sum these conclusions; this may be too late. Should the content that is compressed be considered as affecting the subsequent merge?

## Page 9

### Just the whole point. Can you tell what's going on in the middle?

*When can the sampling / recover half a grid?*

The counterexample on page 5 has a precise boundary. The two fastest relative phases, separated by exactly a half-circle. Reduce the step size further, the answer will change.

#### Strictly less than a half-circle, precise photographs are sufficient to recover

Assume the evolutionary rules remain unchanged, and the initial state is limited to d different frequencies, with any two frequencies having a relative phase change of no more than half a cycle. d+1 distinct continuous integer points in a complete pure state ray can be uniquely recovered thereafter.

Because the adjacent two are not orthogonal, the phases can be aligned one by one. The first d directions have been fully occupied. One sheet reveals how each basis vector advances forward. Strictly less than a semicircle ensures no opposite frequency difference is generated for the same step phase.

#### Two important but often overlooked conditions

One less, even with an extremely narrow bandwidth, can still construct two models that initially read the same. Exactly half a circle, all integer points may be insufficient. "The 'complete' here refers to the known relative positions of each grid, and the quantum state typically cannot be found in each grid."

#### If only the imaginary part is to be estimated, no need to solve for all frequencies

Replace the half-cell triangle with a set of weighted integer triangles. Each group of three freshly prepared samples, randomly selected in accordance with their weight. In the ideal lossless condition, the required expenditure is sufficient when the probability of random error exceeding 0.01 is no more than 1%. Theoretical deviation further.

| Each step's maximum relative phase. | Read at the latest | Theoretical deviation upper limit | How many sets do you need? |
|---|---|---|---|
| 90° | 8 grid | 0.000365 | 18,640 |
| 135° | 13 grid | 0.001186 | 69,907 |
| 162° | 31 grid | 0.001184 | 169,080 |
| 178.2° | 301 grid | 0.001395 | 662,079 |

Chapter IV of the complete draft gives proof of error in weight, nuclear approximation and the entire band. These are the sufficient dose. If the interval contains zero, it cannot be used to determine the direction. There is no use of the uniqueness of a noiseless system in the reliability of limited data.

## Page 10

### Could that be used today and yesterday?

*References / Thirty-two*

A quarter of a circle has phase spread over many grid points. Adjacent overlapping modes are 1/2. Each loop receives a copy of each possessive. All samples point to the same direction to be guessed.

#### Scheme A, coordinates fixed but not disclosed

The preparer initially rotated all states together, and thereafter maintained this coordinate system. At any arbitrary joint measurement, 32 can achieve 75% with certainty using only 154. Even when measured individually, using the original, leaving only ordinary digits, 1,467 's region still possesses the same theoretical guarantee.

#### Scheme B, each time coordinates are changed independently once

Every relative relationship within each loop remains unchanged. Even if all original data are preserved for the best combined measurement, at least 268,435,456 circles must be conducted at 32 time. There is no available correspondence between the old coordinates and the new coordinates, and the original cannot be restored.

| Number of cells | Fixed, the joint reading is sufficient. | Fixed, read each one by one is sufficient. | Reset, at least. |
|---|---|---|---|
| 4 | 18 Circle | 133 Circle | 44 Circle |
| 8 | 38 Circle | 318 Circle | 16 Circle |
| 12 | 57 Circle | 507 Circle | 256 Circle |
| 16 | 77 Circle | 698 Circle | 4,096 Circle |
| 24 | 115 Circle | 1,082 Circle | 1,048,576 Circle |
| 32 | 154 Circle | 1,467 Circle | 268,435,456 Circle |

The reset cost for the four-line section is an exact value. The last columns are necessary lower bounds, and the first two are only sufficient conditions. The rows without separation of upper and lower bounds cannot be used for ranking the actual schemes. Multiplying by the number of units is the total preparation.

#### Why is it so difficult after resetting?

Even after randomizing the phase of each mode, the average results in only two very rare overall configurations remaining with a distinction of polarity. All other configurations are the same. The fifth chapter of the complete manuscript provides the transition between coordinates every certain number of cycles.

## Page 11

### All original data must be used up, and the decisive information must be preserved

*The ability to individually measure / digital records and its limitations.*

In the case of coordinate use, one reading of the 32 example requires 46,944 preparation. Read each one in turn, and compare only at the end.

#### How to reconnect each reading

Each time, a set of independent random orthogonal directions is selected, and the direction that is hit is recorded within the same coordinate system. Each grid is repeatedly used to synthesize an estimated matrix. Multiply the matrix in succession, take the trace, and extract the imaginary part to obtain an average unbiased direction signal.

One can extract the directions corresponding to the largest eigenvalues from each estimated matrix and multiply their inner products when rotated around a circle. Both methods have been verified with the measured numbers. Chapter Six of the complete manuscript provides the required order of magnitude and calculates the first-order moments directly.

#### Include the most difficult-to-see simulation results

| 16: How many copies per grid? | Total number | Direct matrix multiplication guess | Only the principal vector is guessed. |
|---|---|---|---|
| 32 | 800 | 373 | 413 |
| 128 | 800 | 480 | 669 |
| 512 | 800 | 787 | 797 |

According to the plan written in advance, 16,400 was composed for inspection. Only three lines are listed for the same grid number, and the complete text is retained for ten lines. Two reading directions use the same set of samples, with each direction comprising half of the samples.

Even the first line was correct in 46.625%. Directly normalize the signal to the true value, resulting in a theoretical mean of 1, but the sample yields −25.42. Under this condition, the variance exceeds one hundred eighty ten thousand, and the mean is approximately 0.56 standard errors away from the theoretical value. This line cannot explain the systematic nature of the algorithm.

#### The proposition that can be excluded

In this problem, combining the dispersed phase information is insufficient to conclude that the observer preserved the unmeasured quantum state between many moments. Common reference, measurement capability, and the records themselves are sufficient.

## Page 12

### Three photons. Which exits can be seen to be positive or negative

*Published physical data / reading and symbols*

Menssen et al. lets three photons enter three paths, changing the relative phase of the internal state. Each exit is given one. Only this one, with equal positive and negative phases.

#### Consider two events that occur through the same exit

210 indicates three exits with two, one, and zero respectively. Compare a quarter of a circle and a third of a circle. According to the phase and outlet agreement in the paper, the first two paths will rise, and the last two paths will fall.

![Paper L, page 12. Can we tell when time runs backward?](../figures/L-12.png)

<details>
<summary>Figure labels and values</summary>

210 Path · 8.32 · 10.01 · 102 Path · 4.49 · 6.21 · 012 Path · 6.82 · 6.32 · 201 Path · 8.81 · 6.23 · The hollow portion is a quarter-circle, and the solid portion is a three-quarter-circle. From left to right, the counting rate increases.

</details>

Appendix Figure 18, published in the open public report, is presented in units of average count per thousand seconds. Tri-photon experiments use polarization and delay to prepare and control. Only the phase sign in the output is compared. Do not reverse a segment of life.

#### Four central values are changing in the direction predicted

Divide the difference by the sum of the two readings, and assign the four values 9.3%, 16.0%, 3.8%, and 17.1% in sequence, then take an equal-weight average to obtain 11.55%. The ideal model is 21.65%. The paper only provided several outputs and did not obtain a sequential detection list.

#### One of the most important sets of counter-evidence

Compare the starting point and the points that complete a full circle. The algorithm for eliminating the efficiency of the exit, which should be zero, achieves approximately 7.76%. It exceeds the difference of opposite phases by even more. This makes it impossible to look at only four symbols on top.

[Menssen, /    Phys. Rev. Lett. 118, 153603, (2017), 18 are published in the open source graph.](https://arxiv.org/html/1609.09804v1#A6.F18)  
Seven phases, four channels with 28 marked values and error bars included. The sign conventions in the appendix and the main text are verified item by item in Chapter Seven of the complete manuscript.

## Page 13

### Allow each exit loss to vary

*Physical verification / provides the strongest simple alternative explanation.*

If the source flickers intermittently, and the efficiencies of the three exits drift individually, what further significance does the previous page's elevation and depression hold? After the diagram was reviewed, I added additional stringent checks.

#### By the number of photons, the three efficiencies are approximated

Take the logarithm of the average counting rate for four channels, multiply each by 1, 2, −1, and −2 respectively, sum them, and divide by 6. Mark as J. If individual photons are lost at the same exit, the three efficiency values and total brightness are all eliminated. The gain of the fixed channel is eliminated when comparing the two configurations.

```text
C = tanh [ ( J(2π−φ) − J(φ) ) / 2 ]
```

![Paper L, page 13. Can we tell when time runs backward?](../figures/L-13.png)

<details>
<summary>Figure labels and values</summary>

0% · 10% · 20% · Two opposite phases. · 13.25% · Smaller deviation · 4.69% · Start and Round · 7.76%

</details>

First, compare one-fourth of a circle with three-fourths of a circle. Second line is approximately 0.64 radians and its mirror image. Point is the central value, the rough line considers the pixel tolerance of the marking position and the axis, and the fine line is then relaxed to the respective error rods on the map.

The first line is relaxed from 13.25% to approximately 1.90% to 24.55%. Continued to a factor of 1.21 error bar, zero also entered. Second and third lines are zero within a factor of one. These intervals indicate the impact of the reading assumptions, without providing statistical significance.

#### Why is it still not possible to relax?

Polarization-related coupling, partial photon number resolution, high-order emission, and non-independent loss may not satisfy the multiplicative rule. Allow each phase and each mode to have additional independent deviation, and the zero-phase model will have more explanation space.

At the center, the allowable vertical range is 3 pixels, and at the ends, it is 1 pixels. Fitting the response with seven central data points for the zero-phase term requires an additional multiplicative tolerance of at least 15.02%. Including the bar and pixel range, the value is approximately 3.59%.

## Page 14

### How can a new experiment be considered to have resolution?

*Unexecuted plan / locks in the rejection condition.*

Replace the setup with each coin toss being independent. First, determine which four channels to receive and how many times each is received, then identify the source setting. Only evaluate the four relative rates.

#### The interference factors cannot be adjusted

Take the previous page order and only include the first few incidents by time, with additional logs retained after the full amount. Four settings, 1, are counted as a, b, c, and d. Fix a+c, b+d, and b−2a, and the variable is the number of steps taken along (1,2,−1,−2).

Each valid table remaining provides a precise relative weight. According to the predetermined 1% unilateral upper tail test. If the quota is not full, it cannot be rejected. Independent sampling, predetermined device deviation limits, and non-leakage settings must be verified separately.

| Total allocation within four quotas | Extra tolerance | Actual comparison is set to | Detected rate after full filling |
|---|---|---|---|
| 396 | 0 | 21.65% | Rough 96.25% |
| 396 | 0 | 13% | Rough 51.06% |
| 612 | 3% | 21.65% | 98.27% to 98.32% |
| 612 | 3% | 13% | 47.71% to 47.76% |
| 1,080 | 0 | 13% | 96.12% to 96.23% |

Four-rate quota ratios are 1, 2, 1, and 2. Actual comparison refers to the symmetric alternative distributions, where the first two routes set the probability as 1 compared to (1+, and the last two routes take the opposite of )/2. 21.65% is calculated according to √3/8. The additional tolerance applies only to the null hypothesis.

#### If you plan to do it according to the strength of the centre of the reading,

Set the comparison as 13%, and implement the arrangement of 396 repetitions, approximately half of the experiments will not be observed. According to the 1,080 plan, the detection rate exceeds 96%. Efficiency differences, missed deadlines, and additional calibration will alter the actual cost.

#### One try

Four quotas, 66, 132, 66, and 132, with zero tolerance. If the count of 1 is 37, 74, 29, and 58, then approximately 0.01636 is obtained. Take one step in the allowed direction, obtaining approximately 0.00301. Both tables are assumed examples, and can be verified in the eighth chapter of the web.

## Page 15

### Is time the condition after differentials and before integrals?

*Back to the original problem /, the current theoretical assessment.*

The most valuable aspect of your proposal is the separation of "change has occurred" and "change is organized as a segment of my past." Between them are at least three things.

#### The ability to restore the order

If the changes are two different steps from each other, they are directly added to the end. The events in the middle may all disappear. The stronger approach is to preserve the relative relationships at each step. At times only three are needed, at other times all must be collected in a circle. If the sampling interval is inappropriate, the sum of all the integer points cannot determine the middle step.

#### Can the changes of today be put back into the reference of yesterday?

Yesterday's “left” and today's “left” must know what is relative. Retaining each reference used in a judgment is sometimes more important than retaining all original documents. This problem allows for the recording of data across multiple measurements.

#### Finally, why do I only remember one side?

Can identify the direction of two orbits is not equal to one end already having readable notes. To determine which side is more likely to retain reliable records, one must examine which side possesses a feasible initial state, which inputs can independently alter the system, and whether old records can promptly reflect the changes.

If each of the two rows of memory were to be placed on a reporter that would say “I just saw”, these conditions still do not determine how many experienced people may have experienced. The number of times one can state a single sentence is considered as the first-person count, exactly skipping the step that needs to be proven.

#### The proposition supported at this stage

Within a complete static description, directional records can accumulate step by step, and reflection can also influence future actions. Only change and accumulation will not automatically provide a unique positive direction. To further explain human experience, one must identify the conditions that consistently link the recording of direction, action, and reporting.

This volume does not provide evidence that the universe is static, nor does it identify a particular phase, mutual information, or a sequence of storage as consciousness.

## Page 16

### From the original paper to the recalculated materials

*Original and Rechecking / Complete Draft, consisting of nine chapters.*

#### Now consider the real apparatus

[Menssen et al. /    Distinguishability and Many-Particle Interference](https://doi.org/10.1103/PhysRevLett.118.153603)  
Tri-photon experiment journal records. The 28 points mentioned in this work are from the public appendix, and the count records are still missing.

[Appendix Figure 18    /: Two photons traverse the same exit.](https://arxiv.org/html/1609.09804v1#A6.F18)  
View the four readings. Symbols should be compared with the text-form 9, 13, and the appendix-form 15, 17, 20, 21.

[BABAR collaboration group / neutral B meson and time reversal](https://arxiv.org/abs/1207.5832)  
Transition of the initial and final states by exchange. The sign of the phase, the direction of recording, and the verification of the fundamental laws under time reversal are three different problems.

#### Re-examine the relative relationships between quantum states

[Oszmaniec to / state relative information](https://arxiv.org/abs/2109.10006)  
For information on the relative volume of closed rings and measurable volumes, see chapters I and II of the complete draft.

[Shchesnovich and Bezerra    / multi-particle loop](https://arxiv.org/abs/1707.03893)  
Only the interference pattern of a full circle is left. It is known that the derivation of optimal scores is separated into two parts, as outlined in this manuscript.

[Huang, Kueng and Preskill    / were measured in sequence with their respective numerical records.](https://arxiv.org/abs/2002.08953)  
Chapter Six of the complete manuscript estimates the closed-loop product using this method, providing the relative variance.

#### Verification of memory and direction debate

[Mlodinow and Brun    / psychological direction and thermodynamic direction](https://arxiv.org/abs/1310.1095)  
If the device can record numerous different inputs, is it necessary to pre-tune for a specific outcome during preparation?

[Which of the memories Wolpert and Kipper    / can provide knowledge of another time?](https://www.mdpi.com/1099-4300/26/2/170)  
From existing records, inferences and the formation of a new record require distinction.

[Sason    / Data processing and candidate list](https://arxiv.org/pdf/1911.02436#page=31)  
Theoretical background of the lower bound of information quantity at page 3. The structure and accessibility of the uniform narrative are discussed in Chapter Nine of the complete manuscript.

#### How to verify

The web page includes nine chapters, four interactive examples, and hyperlinks to relevant literature. Offline package retains the points, plans, and original research drafts, as well as 15 item calculations. 12 is only used with the standard library. Synthetic inspection, proposed trial, and actual reading are listed separately.

[Return to the historical papers](../README.md)

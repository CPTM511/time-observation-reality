[All papers](../README.md) · [Current assessment](../../STATUS.md) · [Edition notes](../../EDITION.md)

# How much of the past can we recover from the present?

**Paper S** · 17 original pages · Provisional English translation · Working paper

The section numbers below follow the source PDF. This paper records the arguments as they stood at the time of writing.

<details>
<summary>Contents by original page</summary>

- [1 · How much of the past can we recover from the present?](#page-1)
- [2 · While accumulating, the old matters are fading away](#page-2)
- [3 · Finite number of present, can they contain any past?](#page-3)
- [4 · Two ten-grid histories, which are defined as "recognized" in the sense of being identified](#page-4)
- [5 · A historical account of the error propagation](#page-5)
- [6 · The reading can be assigned new names, but the entire thing cannot be arbitrarily combined](#page-6)
- [7 · Which positions are required and which can be omitted?](#page-7)
- [8 · How can it be proven that one less is impossible?](#page-8)
- [9 · Only reconstructable, and unreconstructable, between the distance](#page-9)
- [10 · Already four fragments are in hand, only the middle connection is missing](#page-10)
- [11 · The difference that disappeared in the first picture](#page-11)
- [12 · The total weight of each reading is fixed](#page-12)
- [13 · With real records, pose questions for the two wiring methods](#page-13)
- [14 · 53 of the above, 50 involving the same playback](#page-14)
- [15 · Same batch, but with a different accumulation method](#page-15)
- [16 · Which segment belongs to my past?](#page-16)
- [17 · According to, verification of the entrance, and the next question](#page-17)

</details>

## Page 1

*Research Summary /    01*

Remember a house, and remember a rain. Remembered was the person in this house, and what rain came thereafter. Can this event be discerned from the current evidence if the memories of two individuals are merged and then separated again?

#### The same four-phase experience, two wiring methods

![Paper S, page 1. How much of the past can we recover from the present?](../figures/S-1.png)

<details>
<summary>Figure labels and values</summary>

Five. · Earlier five grids · A 1 · 1 · 0 · 6 · 0 · 1 · 1 · 0 · 6 · 0 · 1 · A 2 · 0 · 4 · 0 · 4 · 0 · 0 · 4 · 0 · 4 · 0 · B 1 · 1 · 0 · 6 · 0 · 1 · 0 · 4 · 0 · 4 · 0 · B 2 · 0 · 4 · 0 · 4 · 0 · 1 · 0 · 6 · 0 · 1

</details>

Each line represents a historical event, with all values divided by eight. A connected the same fragment together, B connected a different fragment together. Two configurations can be renamed in whole, but the connection method remains different. Each half's activity position is completely offset.

#### Read all exponential decay rates, the difference is at most 0.000258

Each reading method provides two numbers, and the cross-reading method removes the source. The previous weight was one. For the above example, if a correct central point window is selected, the measurement difference will reach 0.375. Page 11 provides the rationale for manual calculation.

This volume first asks whether it is possible to reconstruct any two ten-grid historical events, and then narrows the question to the selection method. When there is no error, only 19 parameters are required. To ensure the worst-case error is as small as the continuous reading, the minimum number of 23 is required. Even if it reaches that limit, the worst amplification still exceeds 1.8 billion.

#### Read it by interest

[Page 2: Why does the same segment from the past leave a different present →](#page-2)

[Page 7 why 23 cannot be saved →](#page-7)

[Page 10 to recognize only two paragraphs as the same, how difficult it is to change →.](#page-10)

[Page 13: Introduce the two configurations into the real record, and examine how much of the theory remains valid →.](#page-13)

[Page 16: Return to direction, reflection, and first-person →](#page-16)

This volume provides proofs within the model and records of public documentation. No experiential experience of human beings. The formula, complete certificate, and interactive examples are available on the same-name web page and re-calculation package.

## Page 2

### While accumulating, the old matters are fading away

*Model /    02*

Even though the entire history has existed, those living within it may not have the right to read every page. He can only touch the things that remain at this moment.

#### A simplest recording rule

v is continuously accumulated, and the old records are omitted in proportion. Initial state is zero. Now T, the decay rate is λ.

```text
M′(t) = v(t) − λM(t)
M(T) = ∫₀ᵀ exp[−λ(T−t)] v(t) dt
```

Divide the input into equal time intervals, with the input remaining constant within each interval. Adjust the contribution of the previous grid to its own strength. The current value is the sum of the intensity of each grid multiplied by a weight. At each grid interval, multiply by the same proportion x.

```text
P(x) = a₀ + a₁x + … + a₉x⁹, x = exp(−λΔ)
```

![Paper S, page 2. How much of the past can we recover from the present?](../figures/S-2.png)

<details>
<summary>Figure labels and values</summary>

x = 0.2 is fast. · Near · Far · Middle x = 0.6 · Near · Far · Slow x = 0.95 · Near · Far

</details>

Left near, right far. The original integral is divided by (1−x)/λ, and in the case of zero decay, it is divided by the bandwidth Δ. The absolute error of the main model after calibration in this volume. The signal noise level is the same, and it cannot be directly concluded that the calibration error is the same.

#### Why is it worth investigating this reading?

Shankar and Howard investigated the accumulation of input using different time stamps and approximate inverting of the past. Bright observed different temporal responses during the monkeys' viewing of the images at different time scales. The related models also include reaction delay.

#### From "how long ago" to "what happened"

Estimating the age of a known event based on the traces it leaves behind is vastly different from recovering each change from the superposition of multiple unknown events. Here, the second matter is that the evidence from the first matter cannot be directly transferred.

x = 0 is the limit after normalization in the continuous model, only one grid away. x = 1 All reservations.

## Page 3

### Finite number of present, can they contain any past?

*Continuous history /    03*

Allowing the past first is an arbitrary smooth curve. At present, only a limited number of fixed decay rates are in effect. Even if each number is infinitely precise, there can be two distinct histories that are always positive and smooth everywhere, and yet they ultimately yield the same number.

#### A small segment of change is placed in all readings are not visible

Place a non-zero smooth small pulse φ within the history, and set it to zero outside this small segment. For each decay rate λ, perform the operation of taking the derivative and adding λ times itself. Operations can be performed in any order. Let the result of all operations be g, and the result of the omission of λ be h. So g = h′ + λh.

```text
∫ₐᵇ exp[−λ(b−t)] g(t) dt = h(b) − exp[−λ(b−a)] h(a)
```

The start and end points are outside the small pulse, and to the right is zero. No such operation can transform a non-zero non-zero support function into zero, as the corresponding homogeneous equation has only exponential solutions. Add a small amount of g to or from the ground state to obtain the example.

#### Read all parameters continuously, and reverse the situation

If it is possible to precisely read off the parameters of any interval, even if each instance of the source names is erased, the entire system can still be determined at the overall level. The terminal reading is an analytic function of the decay rate. Fix one, and the other has at least one coinciding with it at a point of accumulation; therefore, they coincide everywhere. Remove the pair that has been accounted for, and repeat.

The entry of the entry and the points of the time stubble are sought at zero points. It is known that polynomials can uniformly approximate continuous functions on compact intervals, and the input is determined to zero measure difference. Exact continuous reading is a strong privilege.

#### Another type of permission allows the selection of r windows

If the same measurement is obtained at the same window in different interrogations, the cross-verification is considered valid. Each known decay rate can be multiplied by exp(λb) for each window. This is equivalent to the weighted integral of the input variables. The number of bars that may be missing for the first time remains 4ʳ, in conjunction with the R album and the small pulse above. If the readings from different endpoints are added together, the conversion may not be applicable.

Counterexample details are presented in Chapter 3 of the web document. Take any 2r+1 mutually disjoint small pulses, and any r endpoints of windows are missing one.

## Page 4

### Two ten-grid histories, which are defined as "recognized" in the sense of being identified

*No-error /    04*

Now impose a restriction on the past. Each cell contains a non-negative real number. One x per question, two numbers. The same two values are recorded twice. At another x, it is unknown which number still originates from the same source.

#### When there is no error, nine different positions are sufficient

Fix the first set's historical record. Nineteen, There's always one of the two candidates in the other set, at least ten times the same. A polynomial of degree at most nine that is equal at ten distinct points is completely determined. Remove this one, and the other is also determined.

#### If only twelve, one could always construct a counterexample

The measurement point is divided into two groups. Take non-zero nine-degree polynomials p and q, and set them to zero at the nine corresponding points. Construct two worlds, each with a positive and a negative line.

```text
A     F± = B ± (p+q)/2
B     G± = B ± (q−p)/2
```

The read difference is positive or negative p when you pair two pairs and positive or negative q when you cross-reference. Each point can always be paired, yet the entire set offers no possible pairing. Half of the sum of each withdrawal p and q of the public baseline B and absolute value, the whole history is not negative.

#### After the allowable error, compare the two different distances

| Distance | How is pairing fixed? | What is measured? |
|---|---|---|
| E measurement difference | Each parameter is sorted in pairs separately. | All parameters, and the maximum difference between the two. |
| D Historical difference | Only the best in the direct or cross-cutting process | The sum of the larger absolute differences in each pair of consecutive values. |

#### What guarantees separation?

The error radius of each reading is η. To ensure that the same measurement cannot be explained by two different past interpretations, it is exactly E > 2η. Otherwise, taking the midpoint of the sorted readings for each parameter will yield a response acceptable on both sides.

The worst-case amplification factor K is the minimum value such that D ≤ K E holds for all two sets of candidate systems. If different candidates have the same reading, take infinity.

Here, the upper bound of the absolute error is fixed. Without assuming noise independence, and without treating the inability to guarantee separation as a recurring error each time.

## Page 5

### A historical account of the error propagation

*Plug value /    05*

Consider the difference between the historical and the candidate. Its reading is a polynomial p of degree at most d, and in the tens place, d = 9. The sum of the absolute values of the coefficients is equal to the total of the historical grid differences.

#### Why is the value taken at the negative side?

Arrange d+1 distinct non-negative positions in ascending order, numbered from zero to d. Lagrange interpolation expresses the unknown polynomial as a linear combination of the known values. Each root of a polynomial is nonnegative, so the signs of the coefficients alternate, and may be zero.

```text
Lᵢ(x) = ∏ (x−yⱼ)/(yᵢ−yⱼ)
Λ(Y) = ∑ᵢ |Lᵢ(−1)| = ∑ᵢ ∏ (1+yⱼ)/|yᵢ−yⱼ|
```

Both have been travelling through j except i. The interpolation is given by p(x) = ∑ᵢ p(yᵢ) Lᵢ(x).

For each basis polynomial, the absolute value at one negative point is equal to the absolute sum of the coefficients. Thus, if all measurement differences are at most one, the historical difference is at most Λ. The ascending order of the points alternates the sign of the readings, and the contributions of all terms at the negative side are of the same sign, thereby achieving equilibrium.

#### Will more positions lead to better results?

Yes. The precise answer is the combination of all d+1 positions in the given set, taking the smallest Λ. The only thing missing is that. The alternating interpolation on the minimal group can maintain an absolute value at most one at other points.

If a point is incorrectly excluded, replace it with a point of the same sign in its left and right neighbors. If the signs of the endpoints on both sides are necessarily the same, because d roots are used in the interior region with alternating signs.

```text
new  Λ −  old  Λ = | new  Lₖ(−1)| × [1 − (−1)ᵏ p(x)] < 0
```

It was previously minimal, leading to a contradiction. The formula is derived from the interpolation only requiring a single value change at the replacement point, k starts from zero.

#### The most useful step for the subsequent proof is the following

Replace the position with u = log(1+y). Each factor in the product is designated as 1/|1−exp(uᵢ−uⱼ)|. The whole translation invariant, if the adjacent space is not reduced, Λ will not increase.

The actual instrument reads only from zero to one. Negative one here is a tool for calculating coefficient errors, without the need for actual negative decay.

## Page 6

### The reading can be assigned new names, but the entire thing cannot be arbitrarily combined

*Two historical /    06*

Each reading has only two possible configurations. Mark the location red if direct pairing works better and blue if crossed pairing works better. Hatsutsumi takes. Thus, the question of whether a single procedure can be fully fixed becomes equivalent to determining how many errors each color can control.

#### The precise answer on a finite set X

```text
K₂(X) =  over all red and blue partitions , take  min{ K₁( red ), K₁( blue ) }  maximum
```

K₁ is the single constant from the previous page. Less than d+1 points is infinite. For the upper limit, red dots are jointly controlled for direct delivery, and blue dots are jointly controlled for cross-delivery; select the better option. For the lower boundary, one division is used, with two colours for the worst polynomial p, and q for non-negative construction on page 4. Thus, the difficulty of each color can be realized by real non-negative input.

#### Divide the entire interval into two equal parts, at which scale is the division made

Let T with index d denote the first kind Chebyshev polynomial. Within negative one to one, it rotates to positive and negative one by cosine formulae. Move the graph horizontally to the interval [a,b], and the extreme points will provide the optimal reading positions.

```text
T₀(z) = 1, T₁(z) = z, Tₖ₊₁(z) = 2z Tₖ(z) − Tₖ₋₁(z)
worst constant for a single path     T  index  d, evaluation points  (2+a+b)/(b−a)
```

From zero to one, divided into log(1+x) equal parts, the midpoint is c = √2−1. The single constants on both sides are exactly equal. Use the Chebyshev polynomials p from the left segment and q from the right segment to obtain a pair that ensures the maximum difference of values throughout the entire interval.

```text
p(x) = T₉((2x−c)/c)
q(x) = T₉((2x−c−1)/(1−c))
```

#### The difference is at least this large

The absolute sum of the coefficients of the two polynomials is the same. All ten grids are equal to K = T₉(3+2√2). No matter how many parameters are read, the worst-case complexity cannot be lower than it. The top line comes from the next page of the cloth.

The single formula above can be derived directly from the alternating interpolation presented on page 5. The two-color formula is valid for finite points, and the lower bound construction is effective for all continuous readings simultaneously.

## Page 7

### Which positions are required and which can be omitted?

*Finite pursuit continuous /    07*

A method for point placement applicable to any number of points is first presented, and then the question is raised whether ten points can be placed with fewer positions. All positions must be fixed in advance and cannot be selected based on unknown past choices.

#### A design that ensures at least one of the two methods is valid

Select d+1 extreme points from the left half. Replace each position with z = log(1+x). Allows the z group to be added to the list, allows repeats and returns the x. No more than 55 positions can be obtained from the ten grid.

Take ten, Both subscripts start at zero. The red dot increments the first index by one, and the blue dot increments the second index by one. At the tenth occurrence of a particular color, the points of that color are in sequential order and pass through their respective ten indices. For another color, the indices are non-decreasing only.

Thus, the logarithmic spacing of this color is no less than the original maximum group. Page 5 proves that these ten points are sufficient to achieve the required precision in a full-process method. The points traversed depend on the two sets of candidates; therefore, one cannot rely solely on nineteen readings.

#### Nineteen cannot be missed, due to a specific color separation

There must be a midpoint, c. If it is missing, then the color on each side is deficient by a single extremum, and all constants are strictly less than the target. If it exists, give it to the left; the right must be strictly suboptimal, and the left must contain all of its extreme points. Give it to the right in the same way.

![Paper S, page 7. How much of the past can we recover from the present?](../figures/S-7.png)

<details>
<summary>Figure labels and values</summary>

0 · 0.25 · 0.5 · 0.75 · 1 · Nineteen essential positions · The four below are additional positions.

</details>

```text
tⱼ = sin²(jπ/18), required positions  c tⱼ  and  c + (1−c)tⱼ
the four other positions are  131, 85, 19, 231  each divided by  256
```

j is shared between 0 and 9 at their common midpoint. If any extremum is missing, and the interval is interpolated using the remaining points, the absolute value of the result will be less than one, implying that the single boundary is worse.

#### The answer is 23

These four are not arbitrarily added. The next page not only confirms their sufficiency but also eliminates the possibility of adding only three real numbers.

## Page 8

### How can it be proven that one less is impossible?

*The calculation proves /    08.*

Given ten points, if the Λ on the 5 page does not exceed the target K, they are considered as a valid group. Only if every color has a valid group, the point distribution meets the standard.

#### Upper bound, nineteen necessary points plus four more

Use integers to enclose the extremum points and the objective. There are 92,378 possible ten-tuples and 81,156 valid ones. At each addition, verify whether the new color can pass with the nine existing colors of the same color.

| Number of positions | 19 | 20 | 21 | 22 | 23 |
|---|---|---|---|---|---|
| Failed coloration remains. | 23,910 | 8,508 | 4,822 | 434 | 0 |

Red and blue are separated in this table. Another route for verifying all 1,144,066 groups and 4,194,304 undirected partitions. Prove the equality using the integer bound. Just the table 434 This number, We can't rule out other options.

#### Lower bound: no matter how three points are selected, there is a counterexample

43 is a polynomial of degree at most nine, and it is explicitly defined within nine steps. The sum of the two coefficients in each pair exceeds the target. At each necessary point, the absolute value of a polynomial is no more than one. Therefore, in order to prevent a pair from forming a counterexample, at least one of the added points must cause both of its polynomials to exceed the boundary.

Divide the interval from zero to one into 4,096 equal subintervals. If one Bernstein coefficient is between positive and negative, the entire Gner will have no chance. Uncertain lattices may be calculated. List for each grid the possible counterexamples. The real numbers fall into these grids, and the actual ones that can be touched will be fewer.

```text
55  maximal lists     ·     triples allowing repetition  29,260  possibilities     ·     at most this many hits  42  for
```

At least one pair is always missed. Return it to the non-negative structure to obtain the actual historical process. Another set of integer programs uses 2,048 grid spaces and central expansion, but no feasible third grid is still available for enumeration of 138,007 necessary checks of the first two grid positions.

#### This step covers the entire real interval

Multiple trials on the lattice may still miss the intermediate solution. Here, the external environment covers the entire segment, allowing three points to possess more capability than the actual situation, yet they still fail to achieve it. Integer input and re-calculation methods are described in Chapter 9 of the web page and in the compressed package.

## Page 9

### Only reconstructable, and unreconstructable, between the distance

*Numerical scale /    09*

Ten grids, two, and no parameter retention between them. All index readings are available to you, and there may still be two sets of units half different from each other, which are covered by about one-third of the seven to four billion.

#### An increase in the number of groups leads to a change in the worst-case guarantee

| Each grid number | Reservation corresponding | Wipe it off the counter. | The two-way ratio. |
|---|---|---|---|
| 2 | 3 | 5.828 | 1.94 |
| 4 | 99 | 774.49 | 7.82 |
| 5 | 577 | 8,961.23 | 15.53 |
| 8 | 114,243 | 13,880,839 | 121.50 |
| 10 | 3,880,899 | 1,858,294,277 | 478.83 |
| 20 | 1.756 × 10¹⁴ | 7.991 × 10¹⁹ | 455,158 |

Two columns are each minimized over all candidates, and then divided. The cost of naming the same pair is not necessarily close to this ratio.

#### Even when restricting the total strength of each history

Insert the two extreme polynomial expressions from page 6 into the non-negative construction on page 4. Each individual strength does not exceed 2K. Four equations, when divided by 2K, have at most one total strength each. Full distance and maximum reading finite difference not to

```text
D = 1/2, E = 1/(2K)
error radius at which both sides first admit the same readings     1/(4K) ≈ 1.3453 × 10⁻¹⁰
```

This is a existence conclusion. If the possible past were limited in number or if there are independent noise models that can be repeatedly measured, then the common errors would not be as large as observed.

#### The real device must overcome the constraints of time scale and calibration

Round the interior point to six decimal places, and shift the endpoints inward by one millionth. The calculation demonstrates that the worst-case nominal parameters are only slightly higher than 0.002092%. But if one second, the shortest half-life is approximately 0.05 seconds, and the longest is nearly eight days. The drift and original noise should be calculated separately.

The precise constant in the decimal design is approximately 1,858,333,145.08. Given parameters, half-life, and integer bounds, see the complex package settings.csv.

## Page 10

### Already four fragments are in hand, only the middle connection is missing

*It is known that the candidate /    10.*

In reality, it is not necessary to reconstruct all of the past. Perhaps the house and the rain remember clearly, only wanting to know how they are connected. Now, provide both sets of complete candidates to the readers, and ask which one is compatible with the current evidence.

#### Two are cut at five seconds

```text
A     A | B      and      C | D
B     A | D      and      C | B
```

Each half contains m grids. Half of A and C are equal, and half of B and D are equal. Both internal sides exhibit differences; the difference in the near half is denoted as u, and the difference in the far half is denoted as v. At each weight, the difference after each is weighted is taken as the absolute value, denoted as a and b.

| The quantity to be determined | Method of calculation |
|---|---|
| Historical difference | u and v are each summed with their absolute values, and then the result is taken as the minimum. |
| Each parameter is individually named. | Each time, take the smaller of a and b, and then take the maximum with respect to the parameter. |
| Parameter-preserving correspondence | a and b are taken to their maximum values, and then taken to their minimum values. |

During direct supply, nearly half were completely identical, and during cross-supply, nearly half were completely identical. Therefore, only when the same parameter can be observed simultaneously in both halves can the effect be observed after independent naming. At all times, the corresponding times can be clearly discerned.

#### Zero-error reading, why only seven indices?

The difference between each half is a polynomial of degree at most m−1, with a root at every x = 1. Zero and one may each obscure at most m−2 positions. For any 2m−3 distinct internal parameters, there exists a view from both sides.

If one is omitted, divide the parameters into two groups, assign one root polynomial to each, and add the remaining root. The sum of the coefficients is zero, and the positive and negative parts are treated as two separate and normalized terms, which provide a valid counterexample.

#### At every fifth grid, seven indices are exactly sufficient

Look at all the continuous windows in reverse. Each side must take at least one square but not all sixteen squares. Omission of any one of them results in a non-zero cumulative difference at the specific location of the cut. 16 different types, no less.

## Page 11

### The difference that disappeared in the first picture

*Noisy contact /    11*

One-half and the other half have the same total, but the difference lies in the internal composition of each half. Sum the grid-wise differences from near to far, and record the maximum absolute value as A, B. The difference is still assumed.

#### The weights of each grid are within the range of zero and one

Continuous window can be taken as the last half of the end or the first half of the beginning. Since the half-difference is zero, the absolute value of the difference between the last one and the beginning of the omitted part is the same. Thus, the best window provides min(A,B).

If the weight is kept up from near to far, each time the weight falls, the accumulated difference before is given a little more. Only one unit of decline, with nearly half allocated to α and the remaining half to 1−α. Reduce the value at each of the two peak points by a single unit to equalize their contributions, resulting in AB/(A+B).

#### Two fragments from the first page are returned

```text
a = (1, 0, 6, 0, 1)/8, b = (0, 4, 0, 4, 0)/8
a  and  b  reading difference  = (1−x)⁴/8, multiply the far half again by  x⁵
```

Both peaks are equal to 3/8. The measured value must take into account the two halves, and the smaller difference is x⁵(1−x)⁴/8. Guide x, maximum in 5/9. The following figure shows three possible weights, with the numbers indicating the differential readings they can produce.

![Paper S, page 11. How much of the past can we recover from the present?](../figures/S-11.png)

<details>
<summary>Figure labels and values</summary>

Index, x = 5/9 · 0.000258 · Two descents · 0.187500 · Central point window · 0.375000

</details>

Green is near half, blue is far half. The middle part is halved at the 2 and 7 grids, and the right figure only includes the 3 to 7 grids. The axis remains from near to far.

#### Too fast or too slow, each presents a form of forgetting

Too fast will result in not reaching the first half, and too slow will cause the alternating changes to cancel each other out. The best single-index can only separate these two sets by approximately 0.000258. If the time window can be selected, it can be stopped before the cancellation is completed.

The optimal exponent is identical to the separation of all exponents, as the error is calculated based on the maximum value in each parameter.

## Page 12

### The total weight of each reading is fixed

*Equivalent conditions /    12*

A wide window may accumulate a much larger total. Will this comparison favor the window? First, provide the worst-case guarantee of at most one per cell, and fix the total weight of all cells to be one.

#### From the cumulative difference back to the original grid

At each end of the prefix with a signed symbol, add a zero, and take the difference of adjacent values. The total absolute difference per grid is at most twice the sum of the absolute values of the prefixes. Let the adjacent peaks alternate in sign with exactly equal magnitude.

| How do you read it? | Each half m grid has the worst D/E. | m = 5 |
|---|---|---|
| Each grid contains at most one, and all windows. | 2(m−1) | 8 |
| Each grid contains at most one item, and all non-increasing weights. | 4(m−1) | 16 |
| Total quantity one, all windows. | (m−1)(3m−2) | 52 |
| Total quantity one, all non-increasing weights. | 4m(m−1) | 80 |
| Total quantity, all non-negative weights. | The largest integer not exceeding m/2 is 4 ×. | 8 |

Only applicable to the exchange of the midpoint, equal total quantity, and independent each time naming. Each line states the guarantee for the entire set of readings.

#### Same weight can be placed in which place?

For the window, the separation quantity should be divided by the length. A decrease of one unit in the non-increasing weight after the i grid is accompanied by the consumption of i units of total weight. Divide the prefix difference by this cost and distribute it in the same manner as on the previous page.

If non-negative weights are placed at any position, each can take one cell. The maximum absolute difference of the two halves is U and V, and the measurement difference can be achieved as UV/(U+V). This method must be able to access the two selected grids.

#### The same numerical value does not necessarily imply the same implementation cost

Single-exponent only retains the previous state, multiplies by a number, and adds the new input. The sliding window must be aware of which one has just left. If it is known in advance when to ask questions, the recording can be switched on and off at fixed intervals. If the time for questioning is unknown, the required resources will be different.

Chapter 12 of the web presents three upper and lower bound proofs of total quantities. The reconciliation package verified each example from 2 to 12 inclusive up to the boundary.

## Page 13

### With real records, pose questions for the two wiring methods

*Materials and Methods /    13*

Use the processing file published in Lynn. The 53 cells from the retinas of juvenile Malacca gudgeon were recorded. Experimental materials include fish films and repeated movement strips. Fish is the animal in the film. All memory measurements were simulated post hoc.

#### Each time, only the first ten seconds are played

By the beginning of the document, one cell per second, with left and not the right. All recorded events are considered without distinction by cell. The first five seconds and the last five seconds are each divided by the total of the respective half. Thus, both sides are equal to one, and the clue "the total number is larger this time" is omitted.

| Materials | For selecting parameters | For description | Total events in the second half | Candidate pairs to be divided |
|---|---|---|---|---|
| Fish film | 1 to 51 | 52 to 102 | 24,010 | 1,275 |
| Motion line | 1 to 31 | 32 to 62 | 24,455 | 465 |

The second half provided one historical record each time. Swap the first five seconds of the segment to obtain another set of candidates. All records are sufficiently long, and the required half-segment is not zero in the total, and after rejoining, they are indeed different segments.

#### The main comparison is how to determine success

Each measurement's absolute error radius is taken as 0.01. The maximum difference in readings must strictly exceed 0.02 to ensure separation. Equality of threshold does not constitute success. No estimation of actual identification probability.

The scheme was verified by rational numbers and reclassified directly from the original file, with the results of the two sets of readings sorted and reviewed. For all indices, segment the range from zero to one repeatedly, and determine whether the entire segment can cross the threshold using polynomial bounds. Verify this using another central expansion.

```text
1,740  for  × 4  error radii  × 2  weight constraints  = 13,920  successive comparisons of intervals
```

Two results are consistent, with corresponding checks performed, and no undetermined items are present.

#### Keep the limitation, and do not treat the latter part as a new experiment

This series has been repeatedly analyzed with respect to the same document. At each step, the comparison plan is written down first, but subsequent questions are aware of the results from the previous steps. All performance results only indicate how these inputs will behave in conjunction with the specified reading.

## Page 14

### 53 of the above, 50 involving the same playback

*Result /    14*

First, consider all the results where each iteration was named and the most recent weight is one. Even when the decay time scale is increased from 23 to all possible values, the number of rejected pairs is only six.

| Radius of error | Fish, 23 species | Fish, all | bar, 23 | All of them. |
|---|---|---|---|---|
| 0.001 | 1,029 | 1,045 | 331 | 341 |
| 0.005 | 202 | 228 | 14 | 19 |
| 0.010 | 53 | 59 | 0 | 0 |
| 0.020 | 49 | 49 | 0 | 0 |

Fish films total 1,275 pairs, and moving strips total 465 pairs. If the parameters are retained in their correspondence, the radius 0.01 separates the exponents 83 and 0.

#### How many pieces of evidence can these analyses provide?

The 53 condition in the middle of the 69 playback is separated from the other 50 playbacks. Remove it, leaving only the pairs 53 and 70, 55 and 97, and 71 and 96. The radius becomes 0.02, and the remaining 49 affects all that is involved in it. No basis for judgment, the inside and outside remain unchanged.

From 53, four pairs of mutually exclusive playback examples can be selected. Add the 52 -th and 69 -th pairs to the three pairs mentioned above. Each pair has at least one endpoint in { 69, 53, 55, 71 }, so it is impossible to select five non-conflicting successful examples.

#### Only consider adjacent and non-reusable files

From the 52 th and 53 th trials, every two trials form a pair, and the fish film can be separated into 1/25 parts. Motion pair is also denoted as 0/15. Mutually exclusive and cannot guarantee statistical independence.

#### Reversing once, can one obtain the same result?

Reverse the order of all ten positions, and read the same group of 23 items, separating 5 and 0 when the radius is 0.01. The readers favor the side closer to the present, and the material exhibits temporal structure. This difference cannot determine the direction of time in the universe.

If the original count is preserved, another radius of 0.5 events is introduced, with 23 separate pairs of 1,223 and 461, and the total count also includes 1,177 and 443. The numerical units and errors changed together.

## Page 15

### Same batch, but with a different accumulation method

*Contrast /    15*

In the respective halves of each material group, select a reading that exhibits a double descent and a fixed window at the mid-point. At the latter half, no changes. The following numbers remain as the maximum number of candidate pairs that can be separated at a distance 0.01.

#### Each cell may contain at most one weight

![Paper S, page 15. How much of the past can we recover from the present?](../figures/S-15.png)

<details>
<summary>Figure labels and values</summary>

Fish film 1,275 · 23 Index · 53 · All exponents · 59 · Fixed staircase · 154 · Fixed window · 580 · All non-increasing · 835 · All windows · 1,101 · Motion line 465 · 23 Index · 0 · All exponents · 0 · Fixed staircase · 35 · Fixed window · 80 · All non-increasing · 184 · All windows · 347

</details>

The fixed window for playback from the starting point of the film is from 4 to 8 seconds, and the moving bar is from 2 to 6 seconds. Left-inclusive, right-exclusive. The orange in the figure is a fixed value selected in the upper half. All non-increasing and all windows can be assigned different members for different candidates.

The window of the film strip remains 530 pairs after removing the 69 -th instance. It will also lose. 71 and 96 times, the separation of the 23 term is 0.020583, with a window of 0.018896, and only the former passes. An example in opposition is 528.

#### Let the sum of the ten items be equal to one weight

| Reading | Fish film | Motion line |
|---|---|---|
| All exponents, whether retained or not. | 0 | 0 |
| Fixed window, both groups select the time interval from 4 to 6. | 82 | 1 |
| All non-increasing weights | 50 | 0 |
| All grid windows | 106 | 1 |
| All non-negative weights | 892 | 202 |

#### Alter the assumption, alter the strength of the conclusion

On the fish film, the fixed window difference remains. Replace the motion bar with a single successful example. Reduce the radius to 0.001, and the exponents can be separated into 353 and 49. No single score can be understood in isolation from reading, error, input, and candidate range.

All non-negative values can be assigned to any two appropriate cells. Cannot attribute the performance of the entire lineage to a single fixed value.

## Page 16

### Which segment belongs to my past?

*Back to the original problem /    16*

Remember the house and the rain, and also misattribute their origin. Here, even the individual fragments are given to the reader, and what is taken away is only the connection between the fragments. This small step will encounter two different levels of difficulty.

Some connections are indistinguishable across all allowed records. Other connections, which can be identified mathematically, can be explained with very small errors, and both sets of data can be accounted for with this explanation. The latter does not require that the past itself be vague.

#### Is time the condition that allows the differentiation to be reintegrated?

We can demonstrate a precise meaning. Which accumulation process determines which differences from the past are still sensitive to the present. However, the process must be described with specified order of steps, duration of each grid, and starting point from which the recording begins. It still cannot be inferred from things without order.

#### Why is there a direction?

Decay proceeds from the old to the new, entering the initial conditions and update rules. A complete static historical record may still exhibit an asymmetric recording relationship. Further inquiry into the reasons for such boundary conditions in nature requires independent physical explanations.

#### In the static overall, what can be reflected?

If the window for the next choice could be altered, or if multiple records could be saved together, this might affect the ability to judge in the future. To prove this, it must be possible to alter the recording strategy and observe that subsequent judgments are accordingly modified. Comparing several fixed reading methods that have not completed this causal verification.

#### Merged and separated, I went to which time line?

The ability to restore the physical connection later serves as a basis for localization. Failure to restore may still entail an objective unique connection. Recovery is not automatically indicative of the path along which consciousness continues. Connection, the ability to recognize connection, and first-person attribution are each subject to justification.

#### This assertion shall be retained

A segment that could be placed in a definite position within the overall historical context, without leaving evidence for the internal reader of the present. The determinacy of history and the things that can be determined by those who are present in history can be very far apart.

## Page 17

### According to, verification of the entrance, and the next question

*Verify /    17*

Click on the green title to open the original text. The web page lists general derivation, and the backup package retains precise input, verification procedures, the original comparison method, and all results.

[01    Shankar and Howard, · multiple decay time scales](https://people.bu.edu/marc777/docs/ShankarHoward12-NeuralComp.pdf#page=1)
Starting from the accumulation of different time constants, and attempting an approximate inverse. One of the starting points in the mathematical framework here.

[02    Bright and · and the time reaction of the sniffing cortex in the monkey.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7443936/)
The paper includes fits for reaction delay and decay, reporting the estimated times of occurrence of the stimulus during group activities.

[03    Balan, Casazza, and Edidin, · are removed from the symbols.](https://math.umd.edu/~rvbalan/PAPERS/MyPapers/AbsValFrame_ACHAarticle.pdf#page=7)
Proposition 2.5 and conclusion 2.6. Two unknowns are equivalent to the absolute values of the sum and difference, and are applicable in the counting method used in real-phase recovery.

[04    NIST Mathematical function manual · Chebyshev polynomials](https://dlmf.nist.gov/18.5)
Definition, triangular representation, and related formulas. The colour, limited layout and certificate are extrapolated.

[05    Lynn, Holmes, Bialek and Schwab – · are publicly recorded experiments.](https://arxiv.org/pdf/2203.01916#page=12)
Appendix G. The original author's question is different. The rejoining experiment in this volume addresses new questions concerning existing materials.

[06 Authors published the fixed version of ·.](https://github.com/ChrisWLynn/Decompose_irreversibility/blob/2ce26e84796b7cad41ebdb0dd9b21e5ac93bb1c9/Data_processed.mat)
Data_processed.mat, 803,297 bytes. Recompute the file summary for the entry point and do not distribute the original file within the package.

#### Rechecking the most critical step

The six mathematical checks in the recheck package do not require external files. The proof depends on the given integers and rational intervals. All fifteen groups of re-calculation will be reformatted, re-ordered, and rechecked for continuous parameter validation by the author's processing file.

#### The next question

Given a set of fitted time constants from real reactions, how far is it from estimating the age of a known event to reconstructing any arbitrary superposition in the past? The following assumptions must be verified separately: pure exponential, delay, calibration, and error.

Unpeer-reviewed, unapproved new conclusions have historical precedence. The time grid or parameter count in the model is not interpreted as the minimal unit of brain regions, cell numbers, or consciousness. returns the first page at the bottom left corner of any page.

[Return to the historical papers](../README.md)

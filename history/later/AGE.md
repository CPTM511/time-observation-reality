[All papers](../README.md) · [Current assessment](../../STATUS.md) · [Edition notes](../../EDITION.md)

# How much time can a clock accumulate between the same two events?

**Paper AGE** · 20 original pages · Provisional English translation · Working paper

The section numbers below follow the source PDF. This paper records the arguments as they stood at the time of writing.

<details>
<summary>Contents by original page</summary>

- [1 · How much time can a clock accumulate between the same two events?](#page-1)
- [2 · First, clarify which items are retained in the records](#page-2)
- [3 · A world line leaves two integrals](#page-3)
- [4 · Why do not lateral movements leave traces?](#page-4)
- [5 · All one-dimensional movement methods are excluded](#page-5)
- [6 · Only one axis is allowed; what numbers can the clock give?](#page-6)
- [7 · If one must start from rest?](#page-7)
- [8 · Will it continue to become shorter with additional space direction?](#page-8)
- [9 · In short time, why does going around a circle win?](#page-9)
- [10 · Gradually elongate the circle and attempt a counterexample](#page-10)
- [11 · How can one navigate from the candidate list to the unique answer?](#page-11)
- [12 · Three movement methods, precise matching of the speeds at both ends](#page-12)
- [13 · The shape drawn by velocity and the path traversed by the clock](#page-13)
- [14 · A pointer that is not subject to external torque](#page-14)
- [15 · If the reading is approximate, how can it be judged?](#page-15)
- [16 · How many directions can a needle record?](#page-16)
- [17 · At a fixed total motion, the direction becomes increasingly difficult to determine](#page-17)
- [18 · Did we have time arrow before the beginning of the first part?](#page-18)
- [19 · After the merging of the two, they separated again](#page-19)
- [20 · Which conclusions can be verified independently?](#page-20)

</details>

## Page 1

*/ Clock, Direction, and Memory*

There are three localizations. The first two times, the clock was in the same place. Thirdly, it has reached the right side. Eliminate all video records from the road, and retain only the location, acceleration limit, and clock reading. Can we prove that it must have left this straight line?

![Paper AGE, page 1. How much time can a clock accumulate between the same two events?](../figures/AGE-1.png)

<details>
<summary>Figure labels and values</summary>

Only along a straight line, the shortest time is 3.437071 seconds. · Permitting transverse motion, the shortest time is 3.418991 seconds. · First and Second Time · Positional overlap. · Third time

</details>

The figure shows spatial positions with equal horizontal and vertical scaling. Two paths both pass through the specified three events. The dashed line traverses the original axis and overlaps to appear as a single straight line. The solid line first rises, then returns along the original path, followed by a downward bend. No deviation was observed in any of the three positioning trials.

#### Among these numbers, one-dimensional movement requires an additional 18.08 milliseconds

If the clock only moved approximately 3.418991 seconds, regardless of how many times it traversed the original axis, it would not be able to move out. Adding a transverse direction, the record now possesses a complete physical interpretation.

#### A clock can reveal dimensions and conceal them

If only a single event, a single instant of velocity, and the total reading of the clock are retained, all possible results of finite-dimensional space can be reproduced in at most two spatial directions. Add a free pointer to the clock, and the boundary will be redefined.

[Page 4: Why must the exit speed be calculated from the original axis →?](#page-4)

[Page 14, only the last number of the read-only gyroscope, separating two identical chronicles →](#page-14)

[Page 18: Whether one can determine the direction of time by recalling the order of events →](#page-18)

The theoretical construction of flat spacetime. To facilitate the counting of time, the maximum intrinsic acceleration is taken as one speed of light per second. No real-time clock, aircraft, or human experiments were conducted. This work has not undergone external peer review.

## Page 2

### First, clarify which items are retained in the records

*01    / Observation and Reappearance*

A clock gives a number. It could carry the speed, direction, and memory of storage throughout. You decide which ones to retain, and thereby determine which past events were eligible for distinction.

#### The same phrase "return to the starting point" refers to three different events

| The remaining things | The replayer must perform the following tasks. |
|---|---|
| Meeting event | Accurately appears at the specified spatial location. |
| The speed at the moment of meeting. | Arrival at the station should be accompanied by the same direction and speed. |
| The cumulative time of the clock | Each actual traversed intrinsic time is summed as required. |
| Direction markers | No arbitrary reset during transit, and the final state must be consistent with the record. |

This work consistently allows time to advance in the future. The statement that the velocity around the starting point refers to the velocity of the clock being the same as when it departed. It returned to its original motion state, and the two events remained separated by a positive time interval.

#### Extract from the original hypothesis a testable proposition

You propose that time is a condition of a post-differential integral. Consider a historical event as a series of small segments. Add the displacements of each segment to obtain the final position. At each step, the time elapsed is calculated according to physical laws, and the resulting values are summed to obtain another number.

If these two numbers can retain all the historical data, any subsequent tests should not show differences for any route that matches the starting point, ending point, and total read count. The fourteenth page will be able to construct a counter-case.

#### A useful question

Adding a new record to the original data can exclude an entire class of records that were originally allowed in the historical context. If the answer is affirmative, it can be precisely stated that this item has achieved what.

This work treats the direction of motion as a verifiable quantity. It pertains to different issues concerning the total number of dimensions in the universe, the dimensionality of the quantum state space, and the richness of subjective experiences.

## Page 3

### A world line leaves two integrals

*02    / Model and Applicable Scope*

An example of one departure and one reunion. In the inertial frame in which two meetings occur at the same location, the stationary clock measures T, and the moving clock measures τ. The inertial path connecting two meetings is called a string.

#### We'll agree on the scale first

```text
H = AT / c                 L = Aτ / c
reference clock elapsed time  H               traveling clock elapsed time  L
```

A is a common upper limit for the magnitude of intrinsic acceleration, and c is the speed of light. Let c/A be the time unit, and all examples can be scaled uniformly. If A is zero, only uniform motion remains.

#### First spacetime rule, then clock

v is the ratio of ordinary speed to the speed of light. In coordinate time, each small mark dt is accumulated by the clock as √(1 − |v|²) dt. four-velocity u consists of time fractions γ and space fraction x, x equals γv and γ equals √(1 + |x|²).

```text
∫ u ds = H e                    ∫ ds = L
u(s) · u(t) = cosh d(u(s), u(t))
```

s is the time of the trip, and e is the unit time direction of the string. Time is taken as positive within the space-time. d is the relative speed between two velocities. Four-speed continuous, allowing instantaneous acceleration reversal. The intrinsic acceleration limit ensures that d is at most the absolute value of the difference between two intrinsic times.

#### If the end speed doesn't matter,

Take the inner product of the first integral with itself, resulting in a double integral. The integrand is minimal at 1 and maximal at cosh |s − t|. Both ends can achieve, corresponding to constant speed and constant acceleration in a fixed direction.

```text
2 arsinh(H / 2)   ≤   L   ≤   H
```

Assume that spacetime is flat, the direction of time is fixed, and the ideal clock is synchronized according to its proper time. No restrictions on fuel, acceleration rate, and intermediate obstacles. Motion constraints provide feasible intervals, and no conclusion can be drawn regarding the origin of time.

## Page 4

### Why do not lateral movements leave traces?

*03    / Three events*

Let the string along the time axis, H₁ = 3/2. The string in the second paragraph is inclined to the right, H₂ = 3√41/8. Using the units from the previous page, determine the direction of the two strings. The parentheses contain time, longitudinal, and transverse.

```text
e₁ = (1, 0, 0)                    e₂ = (5, 3, 0) / 4
```

#### This drawing involves the transfer of momentum, viewed from a different spatial perspective

![Paper AGE, page 4. How much time can a clock accumulate between the same two events?](../figures/AGE-4.png)

<details>
<summary>Figure labels and values</summary>

First paragraph · Second paragraph · The segment on the axis that is allowed. · Longitudinal momentum · transverse Dynamic

</details>

Two boundaries, along with the interior, each represent the allowable transfer of momentum in that segment. The horizontal axis is the original vertical axis, with a vertical axis of transverse which was not previously located. Black horizontal line segment is a one-dimensional region that can be joined. Black circular points are common points of the two boundaries.

Provided that both paths are traversable, the transition speed may be selected at a point where the two regions overlap. Each point within the black horizontal segment on the diagram.

In order for each segment to achieve its shortest reading, the transfer of momentum must occur simultaneously on both boundaries. The intersection points are only two, and both have left the x-axis. Motion can occur in the upward or downward direction. Only the cumulative time cannot separate the two mirrors.

#### Provide three velocities for verification

A set of workable four-velocity is divided by (40, 0, 24), (40, 0, −24), (85, 75, 24) and 32. The spacetime square of each is 1. Each paragraph is at a speed of two ends, which is exactly the same as the chord of the paragraph.

## Page 5

### All one-dimensional movement methods are excluded

*04    / counterexample and lower bound*

The two selected paths differ sufficiently. To eliminate one-dimensional effects, it must select the most favorable starting velocity, turning point, and arrival velocity.

#### Only the moment of handover is considered

The length of a segment is H. The speed in the direction of the string release is denoted as x. The speed at the other end is completely free. The shortest value among all possible moves is denoted as M(H, x). It strictly decreases with an increase in x until the critical radius r = arsinh(H/2).

The allowed radii are r₁ = log 2 and r₂ = arcosh(25/16). Two strings are separated by a distance of r₁. If the full radius of each can be simultaneously obtained, then one can reach the theoretical minimum of each segment.

```text
planar minimum  = 2(r₁ + r₂) = 3.418990554476698…
```

#### If the transfer of momentum is restricted to the horizontal axis

Harmonizes the inertial frame speed of the interface θ to only fall between r₁ − r₂ and r₁. Divide the interval into two parts from zero. The two maximum velocities on the left side are simultaneously at the most extreme positions. The loss is larger even when only the second segment is considered.

| Transition position | Which part must go more often? | At least go. |
|---|---|---|
| θ ≤ 0 | First, it is possible to reach the left end. | 0.01808025197 |
| θ ≥ 0 | Second, neglect the first segment. | 0.01902645535 |

```text
one-dimensional minimum  = 3.437070806449584…
```

#### It is recommended to use one theorem less

Without the exact solution of M, the integration of the difference in velocities between two instances remains valid, and it still proves that at least 0.005 units must be traversed in one dimension. The fifteenth chapter of the complete manuscript preserves this independent argument.

18.08 milliseconds is the conversion when c/A equals one second. The three events and the acceleration limit are given exactly in this example. If there are errors in positioning, synchronization, or upper bounds, the error range must be re-evaluated for the most favorable solution.

## Page 6

### Only one axis is allowed; what numbers can the clock give?

*05    /: Complete interval of readable values*

Let the symbolical momentum at the moment of departure and reunion be 0.5. Let the reference clock traverse 4 units. The graph shows the momentum as a function of the reference time. The absolute slope cannot exceed 1.

![Paper AGE, page 6. How much time can a clock accumulate between the same two events?](../figures/AGE-6.png)

<details>
<summary>Figure labels and values</summary>

The shortest path algorithm. · The longest reading method · -1 · 0 · 1 · 0 · 1 · 2 · 3 · 4

</details>

The axis is dimensionless momentum. Move in a positive direction above the zero line and reverse below the zero line. The net displacement of both paths is zero. To emphasize the turning point, the axis scale is placed at the bottom of the graph.

| Selection | Travel clock reading | How to achieve |
|---|---|---|
| Shortest | 3.525494348 | Between −1 and 1, the slope is fully utilized in both directions. |
| Maximum | 3.952950901 | Maintain a small negative momentum and return to the starting point. |

#### Two velocities are equal, and a rare simplification

Change the common momentum to zero, the maximum reading becomes 4. Set 1 to the shortest and longest overlap. If the magnitude of the common momentum is less than or equal to H/4, then the shortest value is equal to 4 arsinh(H/4). To minimize the timekeeping of the clock, select the starting point in different stages of the round trip.

#### No gap exists between the two extremes

Gradually mix the two momentum curves and shift the result overall up and down, with areas beyond the allowable range moving along the boundary. All net displacement can be adjusted back to zero, and the adjusted curve changes continuously with the mixing ratio. All intermediate readings were obtained.

The seventh to tenth chapters of the complete manuscript also addressed two different speeds. The minimum value is derived from calculating the minimum time required to be present in each momentum interval, while the maximum value is obtained by imposing a constant momentum at each point.

## Page 7

### If one must start from rest?

*06    /: A very small counterexample*

The journey on page four does not specify a speed. This regulation is more stringent. The clock remained stationary in place, then returned to its original position and remained stationary thereafter. The initial position and speed are the same.

#### Forty milliseconds

| Amount | The specified value, take c/A as one second. |
|---|---|
| Reference clock | 0.040000666680 sec |
| Travel clock | 0.040000000000 sec |
| The shortest of a dimension. | Strictly exceeding 0.040000000009 seconds |

The lower dimension of one dimension is obtained by the reverse hyperbolic string formula on the previous page. In the plane, there exists a path that provides a specified reading. Take the twelve momentum changes of the first half, reverse them in order for the second half, and reverse one component only.

Correct the slopes of each term so that they can smoothly connect at the midpoint and the lateral movement can counteract. Use a total proportionality adjustment to precisely align the reference clock under the condition that the travel clock reading remains constant.

#### Is the difference in the decimal places reliable?

The first twelve lines and all corrections can be expressed using integers and fractions. By enclosing the root in a second-order polynomial from below and a third-order polynomial from above, one can prove that the required ratio must exist. On the other side, the remaining terms are also enclosed by a positive series.

#### Combine the three errors together

Each timing process allows an ultimate absolute error of 1 picoseconds, with an upper limit of a millionth, and each endpoint velocity allows an error of 10⁻¹². Under these three additional assumptions, one-dimensional systems still cannot achieve it.

There is also a general version of this matter. Provided that the total momentum in the common direction is strictly less than H/4, increasing a transverse component will strictly improve the one-dimensional minimum. After reaching the boundary, the longitudinal acceleration has been exhausted entirely.

This is a mathematical error check. It did not verify the response of a real clock under the given acceleration, nor treat the display digit count as a measure of precision. See chapters IV, V and XI of the complete draft.

## Page 8

### Will it continue to become shorter with additional space direction?

*07    / plane reappears.*

Only consider the single segment's pair of events, the velocities at both ends, and the total reading. Regardless of the direction of velocities at either end, any such record in a finite-dimensional space can be reconstructed by at most two spatial directions.

#### Why is it not possible to directly remove extra directions?

Project the position orthogonally onto a plane using the same coordinate time, the velocity will only decrease. Strictly speaking, the intrinsic acceleration will not exceed the original upper limit. The problem lies in the clock, as the rate decrease causes it to advance more. To maintain the original reading, a simple projection is insufficient.

#### Find the shortest one among those that are connected

Group the allowed paths by connectivity. Take the original route. The velocity change is bounded, and the limit still satisfies the requirements; therefore, there must be a minimum in this group. Under small deformations, it is impossible to obtain shorter readings.

Under this necessary condition, all four speeds fall into the space spanned by at most three four-vectors. It contains two meeting times, so the spatial part is at most two-dimensional. The critical zero-point and terminal speed conditions are addressed in Chapter Thirteen and Fourteen of the complete manuscript.

#### All routes are projected together

Select the plane containing the shortest vector. It also includes the specified two terminal speeds. All routes in this group are projected into a plane, resulting in a set of still connected and feasible planar routes.

```text
shortest reading in this group    ≤    original reading    ≤    reading after projecting the original path
```

The two numbers are now able to be done in the plane. Connectivity and the continuity of the clock number guarantee that there is a value equal to the original one in between. The proof does not require that all feasible routes are inherently connected.

#### Reproducible only are the specified few items

If another direction marker, intermediate acceleration direction, or another position table is provided, the new replayer must simultaneously align with them. The argument does not incorporate new conditions.

## Page 9

### In short time, why does going around a circle win?

*08    /: The boundary of the optimal path*

The requirement is that the speed of departure and arrival must be completely identical, but the individual is allowed to choose this common speed. The objective is to minimize the reading of the travel clock. The following conclusions require at least two spatial directions.

#### First fix the travel clock, then reverse the reading

Define the travel clock as having advanced L, and determine the maximum time that the reference clock can count. Motion is always characterized by a constant acceleration, with the magnitude of momentum remaining equal to ρ = L/(2π) while its direction changes, and the motion completes a full circle exactly once.

```text
on a circle     H = L √(1 + ρ²)
one dimension     H  at most  4 sinh(L / 4)
```

When L is very small, the circle can maintain the same rate of height. Each time the one-dimensional clock comes back, it must first stop. This difference is sufficient to correspond to a larger H at the same L.

#### Precise division occurs at two values

| Condition | critical value | Approximately equal to |
|---|---|---|
| Read the time on the travel clock L | π√2 | 4.442883 |
| Read the value of the reference clock H. | π√3 | 5.441398 |

Below the critical value, the circle is the global optimal path. Above the critical value, the magnitude of velocity will also change. The optimal solution remains a planar route, with two successive cycles of descent from the slowest to the fastest and then a return.

#### A crucial premise that must be clarified

If it is stipulated that the two clocks start in relative rest, then the direct answer cannot be used. Here, the common initial velocity is allowed to be selected. Only if the optimal route indeed passes through the specified speed, can it be cyclically moved to the starting point.

By strictly increasing L with H, the problem can be reversed, leading to the minimum value of L given H. The global conclusion requires the simultaneous proof of the existence of this shape, the elimination of other shapes, and the determination of the length, in comparison with one dimension.

Separation, inverse function, and complete proof are presented in the interactivity manuscript chapters sixteen to twenty-four. The circle in the example corresponds to the circular trajectory of velocity and accurately represents uniform circular motion within the space.

## Page 10

### Gradually elongate the circle and attempt a counterexample

*09    / From local to global*

To refute the optimality of a circle, there is a direct method. With the same total time, stretch the opposite ends apart, then bring the vertical sides back together. If this allows the standard clock to gain time, the circle would lose.

#### The length of a fixed-speed curve

The direction of velocity is represented by angle φ, and the radial distance r is the speed. Maintain central symmetry so that the space on the two sides are strictly canceled. On the constant radius of a circle, add ε cos(2φ) and adjust the radius uniformly to maintain the length.

```text
H″(0) = πρ (2ρ² − 1) / √(1 + ρ²)
```

The second derivative of the reference clock reading with respect to the deformation amplitude is being examined. First derivative is zero. If ρ is greater than 1/√2, the second derivative is positive, and such a small deformation can cause H to strictly increase.

#### This is not so simple in reverse

If the second derivative is negative, this transformation will fail, but another curve with a shape significantly different from the previous one is not excluded. At the critical point, the second derivative is exactly zero, and this comparison cannot be relied upon alone.

#### The possibility of non-circularity is sequentially compressed

Every optimal solution must satisfy the same set of variational equations. It either moves along a shaft or smoothly turns within a plane while maintaining consistent direction changes. If the velocities at the two points are equal, reversing the path between them will result in an unpermitted turn. Therefore, the optimal planar curve can only turn once.

If the radius swings more than three times, reduce the period to a total of two swings. This allows the radius to be increased overall with a surplus, ensuring reunion, thereby improving the situation. If only one cycle is taken, the integral of the curvature derivative is simultaneously zero and strictly positive, and this is excluded.

#### The remaining candidates

A plane curve with a single direction of return and an amplitude that oscillates exactly twice. After shortening the list of candidates, it must be proven that the final one is not in competition with several others simultaneously.

## Page 11

### How can one navigate from the candidate list to the unique answer?

*10    / is the most difficult step in the proof.*

The optimal plane has two constants. A quantity designated as h determines how far the speed can travel. Another j is related to the direction. Given these, the radius oscillates between two turning points, and the angle traversed and the time consumed can be determined by integration.

#### A segment that has turned half a circle

Let a radial periodic time be P and an angle be Θ. The entire path must close, and this requires simultaneously satisfying Θ = π and 2P = L. The former half moves in the opposite direction to the latter half. The latter specifies the time shown by the travel clock.

#### First control the angle, then control the length

| Complete manuscript | The errors to be excluded. | The results obtained. |
|---|---|---|
| Chapters XIX and XX | The endpoint is missing one. | Determine the limiting values of the two ends. |
| Chapters XXI and XXII | Same h and a few j s. | If there's one inside, there's only one. |
| Chapter Twenty-Three | Different h s have the same length. | The period of the closed solution is strictly increasing. |
| Chapter Twenty-four | Solved the equation but was defeated by other candidates. | Item by item comparison for global optimality. |

The endpoint moves in conjunction with h and j. Repeated differentiation of direct real integrals can lead to non-integrable singularities. The complete version changes this step to a fixed closed loop differentiation, and then uses the divergence theorem to convert the convergent real integral.

With this set of relations, one can track the direction in which the angular derivatives pass through each possible zero point. It is essential to verify whether the trend of increasing periods is about to reverse abruptly. Only this check locks the length parameter.

#### Which areas should be independently rechecked?

The steps from finite-dimensional variational principles to any allowable path, the movement of the integral endpoints, and the monotonicity of the branches are the three most critical errors to be corrected. The computational program proceeds in a sequential elimination of the algebraic identities in 23, and cannot replace these analytical arguments.

For ρ ≤ 1/8 a shorter range, chapter XXVII of the complete draft is supported by a harmonic estimate that is the best for the round as a whole. Even without the general proof, there remains this independent result.

## Page 12

### Three movement methods, precise matching of the speeds at both ends

*11    /: Reversible numerical examples*

Now fix the initial and final velocities. In the rest frame of the two meetings, the three paths depart in the same direction at approximately 0.6389133025 times the speed of light and arrive at the same speed. Let H be approximately equal to 6.783507809414.

| Route | Travel clock reading L | The time taken extra. |
|---|---|---|
| Shortest in a dimension. | 5.194912294 | 0.002573316 |
| One round round at a flat speed. | 5.218408394 | 0.026069416 |
| Non-circular planar path | 5.192338978 | 0 |

#### How to align three reference points together

The magnitude of the momentum is approximately 0.830535491. It exactly equals the momentum required for uniform circular motion and lies within the momentum range of the one-dimensional shortest path. The magnitude of momentum along the third route changes from approximately 0.172901 to 1.556111, and necessarily passes through this value.

Select the starting phase for each velocity curve, align them in the same direction, and bring their starting positions to the same point. Each goes a circle, and the top spacetime position, end speed and acceleration ceiling are identical.

#### Could the gap be just a miscalculation?

Take the shape parameter 4/5 and replace the angular accumulation with an average over a full circle. The integrand has a complex band without singularities in the real axis. 8,192 number of uniformly distributed central points can be reduced to 10⁻²⁴. Each rounding step encloses the value on both sides.

```text
difference between one-dimensional and noncircular readings lies strictly  0.00257331612885  and  0.00257331612886  between
```

#### Evidence is two-tier

This specific route can be realized and surpasses one-dimensional and uniform circular motion, as verified by the root interval and the remaining terms on both sides. To assert that no other path is shorter, one must rely on the global proof presented on the previous page.

The exact value is defined by the integrals in chapters twenty-five and twenty-six of the complete manuscript. The table retains the decimal places for easy reading, and the approximate values displayed should not be considered as exact boundary conditions.

## Page 13

### The shape drawn by velocity and the path traversed by the clock

*12    / is determined from the equation.*

The same optimal route can be depicted in two diagrams. The left is the position of the clock in space, and the right is showing the movement at the time. Solid points correspond to each other, and hollow points correspond to each other.

![Paper AGE, page 13. How much time can a clock accumulate between the same two events?](../figures/AGE-13.png)

In the space, the road · Maximum magnitude 0.95318 · The change in momentum. · Maximum magnitude 1.55611

Take the non-circular path from the previous page. Two figures are independently scaled, with the two directions within each figure scaled proportionally. To contrast the fastest and slowest moments, select the solid point at the fastest position, not the phase selected in the previous page.

#### At the point farthest from the center of the path, the speed is minimal

The vector X is defined as the position vector relative to a fixed center. Along this optimal path, in addition to obtaining the total clock time through integration, one can derive a relationship that must be satisfied at every instant.

```text
|X|² = (h − γ)² + j²
```

Since h is greater than γ, γ is smaller and the distance from the center is greater. If someone claims that the motion recorded in the data is the optimal path, we can challenge it by measuring at the midpoint. The total count is still not the same.

#### Re-derive the motion equations for velocity

Another calculation involves the integration of velocity, position, and the following pointer. In the eight sets of examples, each group, comparing elements such as homogeneity, endpoints and location relationships, 8,192 the maximum absolute deviation in step 1.41 × 10⁻⁸. The most difficult group was changed to 32,768 after descending approximately 5.17 × 10⁻¹¹.

This is a consistency check for different computational pathways and should not be regarded as observational errors in a clock or a gyroscope.

## Page 14

### A pointer that is not subject to external torque

*13    /: A new reading*

The traveler's clock makes two complete revolutions. Each loop returns to the starting point at the same speed. Allow the second loop to be on a different plane. The first loop begins with the gyroscopic arrow aligned in the direction of motion, and it is never touched during the course.

#### Three clocks are exactly the same

The relativistic factor γ = 9/8, with each cycle of the clock traversing approximately 3.238280 units, and the standard clock traversing approximately 3.643065 units. This is within the optimal region on the ninth page and exactly attains the extremum, therefore requiring a circular path for each circle to match the recorded routes precisely.

![Paper AGE, page 14. How much time can a clock accumulate between the same two events?](../figures/AGE-14.png)

<details>
<summary>Figure labels and values</summary>

Laterally identical · cosine 0 · Laterally perpendicular · cosine 1/2 · Laterally opposite · cosine 1

</details>

The figure only depicts the two horizontal directions selected for the turn. An arrow is the first time, a colored arrow is the second time. The following numbers are the cosine of the angle between the final direction and the initial direction. Both are compared within the rest frame of the common velocity.

#### Why does the pointer rotate?

In relativity, continuous changes in velocity in different directions, even though the final velocity is restored to its original value, can cause a gyroscopic rotation that is maintained in relation to the original reference direction. This classical effect is called Thomas rotation. Each loop rotates by 45 degrees.

```text
final direction cosine  = (1 −  cosine between the two transverse directions ) / 2
```

If the two events are always in the same spatial plane, then their horizontal components must be equal or opposite. Therefore, only the last number should be read, and if it is equal to 1/2, then the third motion direction should be taken.

The deduction considered several directions. No assumption was made about the gyroscopic possessing experience, and no conclusion was drawn from this ideal construction regarding the existence of a fourth spatial direction in the universe.

## Page 15

### If the reading is approximate, how can it be judged?

*14    / direction error*

"Each loop reaches the extremum exactly once" is a very strong premise. Two relaxation methods are presented here. The required additional records are different, so the error figures cannot be directly interchanged.

#### Method One: Determine the speed range of a single route

The requirement remains that each cycle returns to the original position and maintains the same speed. Each circuit of the clock can move a maximum of 3.30 units. If independent measurement ensures that the value of γ remains between 1.124 and 1.126 throughout the entire process, then the direction of motion along a flat route is determined only by positive or negative rotation once per circuit.

The total angular displacement is insufficient by 6.5 radians. If the speed direction returns without surrounding the point, the zero shift requires it to cover at least half a circle and then return along the same path. The available space for reverse cancellation is insufficient to close.

Thus, the maximum angular deviation per revolution is ± 45 degrees, and the total angular displacement is 0.0065 radians. The direction cosine of the two loops must lie within 0 or 1, 0.013. If the observed value is 1/2, and even allowing for a cosine error of 0.4, this plane explanation can be excluded.

#### Method two, the angles between the three directions are preserved

Only three directional geometric directions are used. Take the three unit vectors after the first cycle, after the second cycle, and measure the inner product of each pair. If they are all in a plane, the determinant of the three-dimensional inner product table must be zero.

| The error of each off-diagonal element. | The minimum determinant of the error box. | Geometric verification |
|---|---|---|
| 0 | 0.125 | Elimination of planar |
| ±0.0600 | greater than 0.0000652 | Still excluded |
| ±0.0601 | Less than 0 | Allowing for a second-order term |

The ideal view table for the vertical turn of the fourteenth page is central. The determinant itself is not a valid direction, but it will pass through a valid zero point between positive and negative values. Geometrically, a second-rank permissible is not necessarily compatible with the motion conditions.

#### Two methods must be considered in the alternative explanation

Additional torques, gyroscopic drift, and misalignment of different rest frames will misinterpret other effects as direction memory. The real equipment must be independently verified against these conditions.

## Page 16

### How many directions can a needle record?

*15    / how to read history*

Continue the rotation many times. At each meeting, ensure that the different candidate routes align in terms of position, velocity, and the readings of the two clocks. Now compare the three methods of preserving the direction information.

| The preserved records | This set of models that reach extremum in each iteration requires several directions. |
|---|---|
| Only events, end speed and clocks | Two are sufficient, and each moves along the same plane. |
| The angle between the current and the initial direction. | Three is sufficient, sometimes indeed three is required. |
| Can compare any two directions. | In the ideal mathematical model, the lower bound can be progressively increased in each iteration. |

#### What is the reason for the presence of only three terms in the middle?

The axis is fixed, and only the component of the arrow on the axis is recorded each time. Knowing the components of the previous circle, one can determine how much of the arrow remains in the horizontal direction. Select the angle between this section and the direction of the bend in the next circle. By rotating through all possible inner products in two-dimensional plane. With the addition of the vertical axis, the three directions are sufficient.

#### Why does the last term continue to increase?

At each loop, a new axis is selected that is perpendicular to all previous horizontal axes. Record the horizontal component of the pointer each time, and subtract the previous horizontal component. Each column difference is confined to the new axis of the circle and is non-zero.

```text
minimum number of spatial directions required for motion    ≥   1 +  rank of the transverse difference table
```

Only the cosine of the angle can be verified. Subtract the product of the initial direction components from the inner products within each pair to obtain the inner product of the transverse component. Take the difference of the time indices on both sides to determine how many of the differences are linearly independent.

#### It appears that only one pointer is present, but in reality, it must be remembered

If no record remains of the past direction, one cannot retrieve the previous angle merely by examining the present pointer. Synchronization and calibration of the reference frame constitute the true cost of this inference.

The same clock number refers to the same value in each candidate circle. Repeatedly, events occur in chronological order, without repeating the same spacetime event.

## Page 17

### At a fixed total motion, the direction becomes increasingly difficult to determine

*16    / is an upper bound for distinguishable signals.*

The magnitude of the intrinsic acceleration is summed along the travel time, and divided by the speed of light, is denoted as b. The acceleration in different directions does not cancel each other out. This number is the double hyperbolic length traversed by the velocity curve.

#### How many turns can be left in a single loop?

```text
angle between first and last directions    ≤   √(4π² + b²) − 2π
```

The velocity at the beginning and end are the same, allowing any number of spatial directions. If the right end does not exceed π, the plane circle can reach. At each iteration of the multi-loop process, arrange the changes in the horizontal direction in a column, and examine the k -th independent signal in descending order of singular values.

```text
σₖ ≤ √(4π² + b²/k²) − 2π ≤ b² / (4π k²)
```

![Paper AGE, page 17. How much time can a clock accumulate between the same two events?](../figures/AGE-17.png)

<details>
<summary>Figure labels and values</summary>

Universal upper bound · Orthogonal construction · 1 · 0.01 · 0.0001 · 0.00001 · 2 · 8 · 32 · 128 · 512 · 1024

</details>

Two axes are marked on a logarithmic scale. The horizontal axis is k, the vertical axis is signal strength, and b is fixed at 6.47656. Each loop uses a new orthogonal horizontal, and as the number of loops increases, this construction gradually approaches the universal upper bound.

Derive by replacing each net direction change with the minimum total motion required for that segment, and then calculate all segments on the same inner product table. No matter how many times it is read, the k signal cannot surpass this upper bound.

#### To what extent does this restriction apply?

It constrains a reading without a specified direction of moment. If the device is designed to actively amplify, correct, replicate, or reset, corresponding rules must be explicitly stated. It cannot be directly regarded as a formula for consciousness or the capacity of human memory.

## Page 18

### Did we have time arrow before the beginning of the first part?

*17    / exchange and reversal*

Jean A, B Two laps with each other's vertical transverse, All other conditions are the same as page 14. Now, two times A and one time B, with the order changed.

![Paper AGE, page 18. How much time can a clock accumulate between the same two events?](../figures/AGE-18.png)

<details>
<summary>Figure labels and values</summary>

A → A → B · A → B → A · 0 · 0.5 · 1 · Start · First loop · Second ring · Third layer

</details>

The axis is the cosine of the angle between the direction of each reunion and the initial direction. First loop has two lines that are completely coincident. Last reading, the solid line is zero, and the dashed line is approximately −0.146447. Two pairs of clock numbers are given in each connection.

#### The same total number, but different consequences

Only once each of A and B, and the last cosine of AB and BA is 1/2. Their complete direction is different. Give them exactly the same A, and this difference that you cannot read is in a number.

#### Reverse the entire sequence, and there is a complete term that is identical

The final cosine of AAB is zero, and so is BAA. Generally, if each rotation contains the same vertical axis and only the cosine of the final position relative to this axis is read, then any sequence that is the reverse of the original will yield the same value.

The reason is that the reflection axis converts each rotation into its inverse. Multiply the sequence of rotation matrices together and transpose the result, which reverses the order. The two negative signs from the two reflections are canceled out.

#### Observation sequence and explanation time direction

The reversal only reorders the paragraphs without altering the direction of each paragraph. It is not possible to separate certain sequential arrangements, and this absence does not explain why we always have one side of memory. Further, the initial preparation, the preservation of records, and the accessibility of these records by individuals must be described.

## Page 19

### After the merging of the two, they separated again

*18    / returns to the subject.*

If both subsequent agents can fully recite the previously shared memory, does this indicate that they continue to refer to the same first-person perspective? There is one thing that can be directly learned from the previous physical examples. The current reading remains the same, and the reading remains the same after the subsequent operation, are two different requirements.

#### Break the three propositions into parts

First, there is a continuous physical medium. Take the quantity that must be retained, and determine how it may be transferred or accounted for, and verify this with actual records. A single carrier can sometimes be excluded.

Second, there is a continuous stream of information that can be used. Common memories can support this, but the two successors must determine how to apply these memories to new tasks. A common state, two replicas, and alternating access to the same record—all may provide a correct answer.

Third, the subsequent one is exactly the original "I". If the additional label is exchanged, all observable states, choices, recollections, and future actions remain unchanged, then the current experiments cannot distinguish between the two sets of assignments.

#### A promising hypothesis for exploration

Empirical continuity may require certain internal states to persist in common across different tasks. When comparing them, Yes as on page 18, Prepare to read the same number of words, Generate two groups of status with different histories, Then give the exact same operation.

#### The result that truly renders the hypothesis invalid

Use independent tasks to limit the internal states and update rules, thereby fixing the subsequent testing. If the model based on the common state does not provide the same predictions as those obtained, then it has not yet identified it. If the observation falls into a range explicitly prohibited by the model, the model should be modified or abandoned.

The following are the constraints for the subsequent research. No evidence exists to suggest that the human brain and an ideal gyroscope follow the same memory equation. The uniqueness of a path in space-time cannot be used to prove the uniqueness of a subject's identity.

No evidence has been presented for the emergence of time from entanglement, nor for mechanisms enabling communication with the past or selection of branches. It specifically explains which historical differences are preserved and lost in an integral.

## Page 20

### Which conclusions can be verified independently?

*19    / Evidence and source*

The full interactive text consists of thirty-four chapters and seven sets of graphs. The package retains eight procedures, a table of values and a formulae original. The following title can open the original source.

[01    Scott A. Hughes ·    MIT special relativity handouts](https://ocw.mit.edu/courses/8-033-introduction-to-relativity-and-spacetime-physics-fall-2024/mit8_033_f24_lec16.pdf#page=5)  
16 Why does the inertial path give the maximum intrinsic time?

[02    E. Minguzzi    ·    Differential aging from acceleration](https://arxiv.org/abs/physics/0411233)  
Calculate the one-dimensional clock difference using the acceleration history. What values are allowed after the given upper limit is the question that is addressed in this paper.

[Time difference re-engineering for 03    E. Minguzzi · dimensions](https://arxiv.org/abs/gr-qc/0611076)  
Discussion of closed-formulas in higher dimensions and reference frame.

[04    Pedro G. Henriques and José Natário ·    The rocket problem](https://arxiv.org/abs/1105.5235)  
In the theory of relativity, the optimal trajectory and acceleration limit. The purpose of this work is to determine clock readings and reproducibility.

[05    András Zsák and Leonard Tomczak · functional analytical workshops](https://math.berkeley.edu/~ltomczak/notes/Lent2023/FuncAna_Notes.pdf)  
Theorem 3.10 's convex set separation form. Chapter Thirteen of the complete manuscript addresses the Lagrange multipliers and end-effector freedoms.

[06    L. N. Trefethen and J. A. C. Weideman · periodic product](https://people.maths.ox.ac.uk/trefethen/publication/PDF/2014_149.pdf)  
Theorem 3.2 's analytic strip error bound. Chapter XXVI of the full draft gives a clear estimate of the case.

[07    T. Matolcsi, M. Matolcsi, T. Tasnádi, and · are the directions of the gyros.](https://wigner.hu/s/matolcsi/old/pdf/cikk/relphen.pdf#page=9)  
Page 9, section (21), Fermi–Walker: transport. The spacetime variables are taken with the opposite sign as in this paper.

[08    John A. Rhodes and Mark D. Semon · speed space and Thomas movement](https://arxiv.org/pdf/gr-qc/0501070#page=33)  
(124) gives the net angular displacement for a uniform circular motion.

#### This article does not omit any tests for the readers

List the mathematical constructions and existing physical laws separately. Regularity, the zeros of the angular equations, global monotonicity of the period, and high-dimensional direction bounds are still worth independent detailed review. This work does not advocate for the completion of originality verification or external peer review.

[Page 1: Back to the Enigma of Three-Point Localization →](#page-1)

[Page 7 place all numbers on the most favorable side of error →](#page-7)

[Page 12. See examples of the same speed that can be built between zones only →](#page-12)

[Page 17 upper bound of the direction signal and the construct that can approximate it →](#page-17)

[Return to the historical papers](../README.md)

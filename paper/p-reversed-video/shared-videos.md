# P1 · Why do ten people identify the same videos correctly?

**Direction Two, Four: Open calculation of charts H03, H05, H08, H17 E1, conditional combination domain E2, and small-scale enumeration of E4.**

Ten individuals view 360 segment in both normal and reversed playback. During reversal, all individuals in 85 judge correctly. In a model where the total number of correct answers for each individual is preserved and their abilities are different, the occurrence of multiple overlaps is extremely rare when each individual views the segments in a completely independent shuffling. If the rule of judgment is shared among no more than four individuals, the aggregated figures alone cannot exclude group coincidences. **Which individuals are constrained from collectively identifying the direction of certain video recordings. It does not experience the passage of time nor directly measure entropy.**

## 1: Data and dimensions

[Hanyu, Watanabe and Kitazawa, Royal Society Open Science 10, 230036 (2023)](https://doi.org/10.1098/rsos.230036), [Full text available.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10113813/), [Figure 2: Original and Transcribed Copy](data/sources.md). First experiment involved 10 participants, divided into two days, with 360 sessions each, and 180 sessions per direction, with participants randomly assigned. Each 3 second, the initial frame is displayed for 1.5 seconds before the film begins. The paper states that 98.8% responds within 5 seconds after the start, with the option to leave it unanswered. Another experiment in which 27 subjects viewed a portion of the film did not constitute an independent repetition of the first identification rate. This work did not use the personal sequential reaction file. Original [Dryad Index](https://doi.org/10.5061/dryad.cfxpnvx9q) registration requirements.

Copy the integer from Figure 2a in sequence. The cross-sectional axis is the impact rate at forward playback and reverse playback respectively, with a width of 0.1. The coordinate is represented by $f_i,r_i$ multiplied by 10. 58 non-empty combinations, total of 360 segments, consisting of 66 bidirectional full pairs and 63 of $f_i+r_i\le10$. The three samples in the forward direction have quartiles .9, 1, and 1, while the reversed samples are .3, .7, and .9, all of which are fully reproducible in the paper. 196 $f_i=10$, 85 $r_i=10$. [Sequential counting and paired range](results/counts.csv).

### A locatable, unexplained difference

The sum of the values is 3,263 / 3,600 and 2,167 / 3,600, that is, .90639 and .60194. The text should be written as .91 and .61. If the number of trials is correct, and the body excluded some unsolved cases, allowing up to 90 unsolved cases within the 5 seconds, as per the report's 98.8% and rounding boundary. These are all treated as an assumption that the denominator is not entered. The enumeration of 188 allows the denominator to simultaneously reproduce three ratios, thereby demonstrating that the visual differences do not constitute evidence of data error.

However, applying Eq. 2.2 in the paper directly to the two overall accuracy rates gives bias $[\Phi^{-1}(p_F)-\Phi^{-1}(p_R)]/2$. Even if the two accuracies are selected from [.905,.915] and [.605,.615] respectively, the bias is at least.

$$
[\Phi^{-1}(.905)-\Phi^{-1}(.615)]/2\simeq .50910 .
$$

This does not intersect with the usual rounding interval reported in the main text for 0.49. The minimum value of 188 for specific denominators is approximately .51865. The conversion of each individual or each sheet, as well as the replacement of terminal values, the rules for late responses, and the method of summation, may all influence the results. Without the original table and processing procedure, the cause is not identified, and the bias towards numerical values is not used in the subsequent text. [Denominator enumeration](results/denominators.csv) · [Re-calculation program](panel.py).

## 2 does not know everyone's total score, can one test for overlap?

Correctly identify the positive, negative, and both positive and negative directions as three distinct events. If the grid value corresponds to all 10 people, the correct number of persons in each film is set at the end of the year.

$$
\max(f_i+r_i-10,0)\ \le b_i\le\ \min(f_i,r_i).
$$

The two ends can be achieved by using the correct sets of alternating and nested structures. A total of 1,877 to 2,105 "participants and film" combinations were judged correct twice, and it is not possible to determine who they refer to from the figure.

**Omission of pressure testing.** is less than or equal to the actual number of correct responses divided by the effective denominator, which is at most 10, and the actual correct number is less than or equal to the grid coordinate multiplied by 10. Since $k/m\le f_i/10+0.05$, it follows that $k\le f_i$ is an integer. The cells at 1 must be answered by all respondents. All possible missing up to 90 times must be correctly completed, with the total successful cases for the three criteria not exceeding 3,353, 2,257, and 2,195 respectively. The perfect coinciding numbers must be at least 196, 85, and 66 respectively. Each correct upper bound, when used once, at most contributes to the success of a pair. If the discretization rule in the figure does not satisfy the aforementioned conditions or the missing data range is larger, the pressure test must be repeated.

### Conditional model and exact tail probability

Fix the number of correct answers per person as $h_1,\ldots,h_n$. Select $h_j$ elements from each of the $m$ subgroups uniformly. The condition is equivalent to shuffling the film titles separately after the total score of each individual. Allow for varying abilities among different individuals. For the two-way criterion, combine the two responses from the same individual without requiring the two answers to be independent. The independence of the individual from the system is an additional assumption, and the chart itself does not prove it.

Let $J$ be the size of the intersection of all these sets. The multiset hypothesis for the fixed marginal distributions has been widely studied. Use
$\mathbf1_{\{x\ge k\}}=\sum_{i=k}^x(-1)^{i-k}\binom{i-1}{k-1}\binom{x}{i}$
and double count available

$$
T_m(h;k)=P(J\ge k)=
 \frac{\displaystyle\sum_{i=k}^{\min h_j}(-1)^{i-k}
  \binom{i-1}{k-1}\binom mi\prod_j\binom{m-i}{h_j-i}}
 {\displaystyle\prod_j\binom m{h_j}}.
$$

Implement arbitrary precision integers to avoid the cancellation in the summation. Each time a set is added, the hypergeometric recursive calculation is independently repeated.

**Not knowing the boundaries of the individual, but knowing $\sum h_j\le H$, all threshold simultaneously worst case is trying to score the total success.** When individual pools become larger, the first several elements can be co-ordinated at random and therefore the budget can be exhausted. For any pair $a,b$ and $b\ge a+2$, replace them with $a+1,b-1$. The two sets of old and new probabilities for intersection to $x$ are compared to $(b-x)/(a+1-x)$ for common support, increasing with $x$, with the lower end constant and the higher end likely to expand only. Thus, the new intersection is random in dominance. Given the size of the intersection, the position of the intersection is uniformly distributed and independent of the other sets; the intersection remains dominant in the calculation. Repeated equilibrium is sufficient. The upper bound during equal sharing is denoted as $T^*_m(n,H;k)$. "The 'worst' here only refers to the two summaries of total success and alignment, and does not claim to reproduce all other counts simultaneously."
There is a fixed marginal algorithm available, see [Wang et al., Efficient Test and Visualization of Multi-Set Intersections](https://pubmed.ncbi.nlm.nih.gov/26603754/). The chapter focuses on the worst-case comparison when the individual marginal is not published, the allowance of exceptions in films, and the judgment regarding the scale limit of known groups.

## 3: Two different pressure test conditions

### A: Can a minority of special films explain all the coincidences?

Precede a group of $s$ films with any joint outcome. The remaining $m-s$ segments satisfy the above independent shuffling under the given exceptional results and individual marginal conditions. If all $e$ paragraphs are correctly answered, at least $ne$ success numbers are consumed. So the worst of all these models is that

$$
\max_{0\le e\le\min(s,k,\lfloor H/n\rfloor)}
 T^*_{m-s}\big(n,\min\{H-ne,n(m-s)\};\,k-e\big),
$$

The threshold value is not positive when the probability is one. Take $e$ as correct, and treat all other segments as incorrect. Distribute the remaining marginal errors as evenly as possible. Which fragments are exceptions are part of the model, and no determination of their names is required prior to their identification. Only explanations for mechanisms that existed prior to sampling can be considered for this boundary. Excluding the most similar case among the remaining samples and applying the same test to them will violate the conditions.

Preserve 90 instances of the maximum total missed responses, and use 0.05 as a descriptive facet for each individual comparison. Even if any common judgment rule is applied to the 82 segment of the film, the worst-case upper tail probability of the 85 segment being answered correctly by all, given that the remaining is independently shuffled, does not exceed .00628. When 83 is allowed, it reaches .05122. The corresponding boundaries for bidirectional full pairs are 63 and 64 segments, and the full pairs in positive orientation are 2 and 3 segments. The first three exceptions not rejected at the time of 0.05/3 were 83, 64 and 2. **Cannot be explained as the number of films necessarily containing thermodynamic clues.**. The common scenario, shooting technique, and prior experience may all influence the identification. This work has reviewed the abstract and figures of the original paper, and is an exploratory analysis.

[Enumerate each one.](results/exception.csv) · [Four-tier divide.](results/threshold.csv) · [Including integer Molecular denominator](results/rational.csv) · [Re-calculation program](overlap.py).

### B If the observer is grouped-related?

The model without special films. Divide $n$ individuals into fixed but unknown groups of at most $b$ individuals. Within the group, any correlation is allowed, provided that the size of the set of correct answers is uniform, and the groups are independent. The table presents the maximum posterior probabilities calculated with a maximum of 90 missed responses.

|Maximum number of persons per group|Full exposure of at least 196 segments is correct.|Reverse the entire text for at least 85 segments.|Unidirectional full pairs at least 66 segments|
|---:|---:|---:|---:|
| 1 | .000141 | $1.54\times10^{-121}$ | $2.45\times10^{-89}$ |
| 2 |Rough 1| $1.05\times10^{-23}$ | $6.84\times10^{-14}$ |
| 3 |Rough 1| .00882 | .485 |
| 4 |Rough 1| .99993 |Rough 1|

**Prove it.** If group size $s_j$, full log $u_j$, at least $\sum s_j u_j$ successful. All individuals within the group use the same correct set to achieve the minimum cost. In ascending order of $u_j$, shift as many members as possible to the front of the group, limiting them to $b$ individuals, and retain at most one group of at least $b$ members. The cost remains unchanged, removing the empty group constraints only increases the intersection. Therefore, only $\lfloor n/b\rfloor$ complete groups and one possible incomplete group need to be considered. After enumerating all the correct pairs $v$, divide the remaining budget by $b$ and take the floor of the result, then distribute the total among the complete groups. The previous result holds for any pair of equal groups. Maximize $v$. Construct completely related groups using these sets and prove that the upper bound is achievable.

This conclusion is not equal to the discovery of a four-person synchronized group. In the case of a reversed configuration, the worst arrangement allows for four individuals in each group who are exactly aligned with 192, and two individuals who are aligned with 360. It is extreme to conclude, solely based on the upper bound of the total quantity and the correct count of all, the risk of such a conclusion. Complete individual responses table imposes stronger constraints on this structure. Two types of pressure testing are conducted, and the direct application of the independent group conclusions to the exception count of A is not permissible.

[The worst-case group configuration](results/blocks.csv) · [Grouping program](groups.py) · [Small-scale full-group enumeration](results/small_blocks.csv). Independent verification of 390 ordinary marginal optimization, 1,002 group optimization, and 12 experimental scale recursive comparisons was conducted using integer ratios in a sequential, item-by-item comparison. [Common small example](results/small_nulls.csv) · [Recursive verification](results/recursion.csv).

## The distance between 4 and real time.

**Eliminate the stronger hypothesis.** observes 1.5 seconds of static frames at the beginning of each experiment, and on the following day, the same content is again observed. A system that can only determine whether the initial state conforms to common sense, identify editing practices, and remember previous answers may be able to distinguish between reversed and normal footage. Even without tracking the intermediate motion. Only when the answer sheet summary allows for a lookup table model where each starting frame's response probability can be specified, under the premise that these starting images are discernible, can the directional grid values be reproduced. This construction does not prove that humans are indeed doing this; it reveals the absence of a control group.

**The next piece of evidence that can alter the conclusion.** fixes the footage that has not been seen before. Provide single endpoint, random internal static frames, short dynamic windows without endpoints, and frames of equal quantity but with the order randomized, along with the complete film. Allocate the positive and negative stimuli to different observers to eliminate the possibility of repeated viewing, and fix the reaction time and response rules. First, verify whether the dynamic sequence introduces independent predictive gains to the static model. Then, separate the direction judgment from the estimated duration of the same subject and the subjective speed estimation. The following experimental design has not yet been implemented in new human trials.

This chapter's data only supports the existence of coinciding judgments within the same film. Even if there are indeed dynamic clues, they may still originate from gravitational forces, the target of the controller, or habitual recording practices. How to convert any biased ordinal number into a lower bound of visible time direction information, see [Biased observer](biased-observer.md). The following steps are executed in sequence: python panel.py, python overlap.py, python groups.py.

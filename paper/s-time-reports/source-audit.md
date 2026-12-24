# S1 · Checking the two time reports against the original table

**Supports a finite conclusion.**, in a virtual high place walking experiment, reported shorter estimated times after completing the task. There is a relationship between the two reports. The measured body signals and actions were found to be insufficient for stable prediction of another person's speed perception. The main regression table can be archived for reconstruction, but the valid samples for the two tables are different.

## 1 Data and Scope

From Fairclough, Ogden, and Baker, [LJMU: Public archive](https://doi.org/10.24377/LJMU.d.00000195). [Data page](https://opendata.ljmu.ac.uk/id/eprint/195/) indicates that the data is completely anonymized. Preserve [CSV](data/time_data.csv) and [Annotations](data/README.pdf) in their original form, and use them according to [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The results are independently calculated, with the transformations and selection conditions as follows. The archivist did not participate in the review of this work. See [PLOS ONE, e0313073](https://doi.org/10.1371/journal.pone.0313073) for the original text, and the clear table can be referred to at [The journal issue preserved by the university, page 7–9.](https://pureadmin.qub.ac.uk/ws/portalfiles/portal/621972617/journal.pone.0313073.pdf). [Plan recorded before examining the table](analysis-plan.md)

44: Each person once, the task takes self-determined time. Actual seconds, estimated seconds, time rating for block progression, time spent per block, number of falls, number of foot movements, and baseline-adjusted skin conductance and heart rate. Higher scores indicate that time feels faster. Only process publicly available anonymous numerical values. The following line numbers begin with row 1 after the header of the table. No real identity was added or external personnel data was used.

|Item|Available number|Average|Sample standard deviation|Scope|
|---|---:|---:|---:|---:|
|Actual seconds| 44 | 174.76 | 108.37 | 52.06–713.31 |
|Estimated seconds| 43 | 265.51 | 178.56 | 60–900 |
|Speed rating| 43 | 6.68 | 2.52 | 1.2–10.5 |

Two reports were missing in line 13. Two physiological readings are missing in line 36. There are 42 complete data rows. Table 1 is labeled 44 individuals, and all means cannot be treated as valid reports according to 44. 265.51 gets 90.75 seconds less with 174.76 and two-digit 43 lines minus one person-by-persons minus 91.20 seconds. The maximum value in the table is 10, and lines 30 and 31 in the file are 10.5. The main result is retained as is, and the text is divided into 10 and the two lines are removed. No data has indicated the cause of high values.

[Description Table](results/summary.csv) · [Each pair is correlated.](results/pairwise.csv). The original table 2 gives two or two 21 s associated, calculated as a pair of available samples, and the 19 s can be repeated in the last rounder, with a heart rate that does not match the symbols of the two reports. The archive consists of +0.045 and +0.024, and the paper includes −0.045 and −0.024. Both are small. Two reports of the original correlation are −0.503, restricted to the common complete sample, approximately −0.538.

## 2 what part can be accurately rebuilt?

Two regression tables include an intercept, actual time, decline, foot movement, skin conductance, and heart rate. The paper excludes cases where the standardized prediction values and residuals exceed ±3. For the 42 jointly complete data, the maximum absolute values of the initial standardized predicted values are 2.850 and 2.707. Divide the residuals by the standard error of the residuals or correct the leverage values self-optimally, neither algorithm exceeds 3 by a single row. The maximum absolute value of the external student residual is 2.551 and 3.052, and this is not sufficient to directly obtain the five equations and three lines presented in the text. [Common exclusion procedure](results/filters.csv) · [Line-by-line diagnosis](results/residual_check.csv)

Repeat the reverse reconciliation. Enumerate all candidate variables without altering the variables, without interpolation, without weighting, and by removing a specified number of samples from the complete dataset. Each time, five standardized coefficients, five values of t, and five tolerance values are compared, with the last digit of ±0.0005 allowed to vary. The results are as follows.

|Objective|The combination of checks|Matching number|Consistent with the original table.|
|---|---:|---:|---|
|Speed report, remaining 37 people| 850,668 | 1 | 20, 29, 31, 34, 40 |
|Time report, remaining 39 people.| 11,480 | 1 | 19, 42, 44 |

[One-to-one matching of numbers](results/set_audit.csv) · [Reconstruction coefficient](results/nearest.csv). Two groups have no intersection. By large-scale search tables, it is not equal to knowing how historical decisions were made to exclude, nor can it be used to assert the motive of selection bias. One effect is significant, and the other is not, and this cannot be interpreted as a difference in effect between the two models. To compare two reactions, a single batch of subjects should be used for the combined test.

### The difference that is independent of the data.

The ordinary least squares method for five variables with an intercept is denoted as $R^2=5F/(5F+n-6)$, and after adjustment, it is denoted as $1-(1-R^2)(n-1)/(n-6)$. The entire rounding of the F value is pushed back, and the adjusted value of the slow model is only about 0.2040–0.2049 and the estimated model is between 0.1815–0.1824. The text should be written as 0.28 and 0.24. Re-calculate the samples as 0.20424 and 0.18154. Another difference is that the text refers to the negative relationship between the estimation and the decline as significant, Table 4 shows a two-sided $p=0.054$, re-calculating 0.05422, and does not meet the 0.05 standard commonly used. [Arithmetic range](results/consistency.csv)

## 3: What remains on the same sample?

In 42, the five-factor combined speed model $R^2=0.2275$, adjusted 0.1202, constitutes $p=0.0854$. The standardized coefficient for skin conductivity, −0.341, the conventional bilateral $p=0.0278$, HC3 standard error of measurement, t, and reference is approximately 0.0159. Repeatedly omitting a line, the coefficients are approximately −0.403 to −0.272, and the conventional p value range is approximately 0.0109 to 0.0792. The model is adjusted $R^2=0.3292$, and the overall 0.2360 is considered $p=0.0106$. Fall coefficient −0.422, conventional $p=0.00668$, HC3 is approximately 0.0300. Each p value is described within the model and is not a confirmatory threshold after multiple choices. [Complete sample](results/ols.csv) · [Remove one line impact](results/omitting_one.csv)

**Replace the report with one that predicts the outcomes.**: one person is left each time, and the remaining 41 people are re-fitted, including the intercept. Comparison of the error of the unseen. Use the hat matrix and direct reparameterization to verify the intersection of two paths.

|Projected|Squared Error in Mean Speed|Average absolute error of speed and velocity.|The mean squared error at time ².|The average absolute error in seconds.|
|---|---:|---:|---:|---:|
|Only training of the mean| 5.980 | 2.003 | 33,440 | 147.31 |
|Only actual duration| 6.395 | 2.118 | 32,676 | 141.94 |
|Duration and two actions| 6.880 | 2.184 | 29,264 | 129.19 |
|Add two physiological readings.| 6.659 | 2.135 | 31,468 | 139.32 |

[Prediction results](results/prediction.csv) · [Move the line and leave it all to one.](results/prediction_loo.csv). In the speed and acceleration report, the addition of physiological quantities shows improvement compared to only action and real time, but it is still lower than the training mean. Recompute the five models after removing any one row, and the average absolute error of the five models was not superior to the mean benchmark in any of the 42 situations. The time when the action plus time exceeds the mean value, and with the physiological quantities, the average absolute error increases, and in 42 cases, the direction is consistent. The sample is very small, and the error is not independent between the samples; therefore, one cannot infer that the physiological quantity is useless in other populations.

**The effect on H03.** data supports the separation of the rate at which time passes and the estimated number of seconds elapsed. The physical signals here are statistically associated and cannot be reliably marked for individual use; they do not provide direct experiential control. The review of completed tasks in a virtual environment is not equivalent to experiencing the flow of the present. The next section directly tests [Is an internal clock sufficient?](monotonicity.md).

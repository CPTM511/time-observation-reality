# Reproduction instructions

[Prior explanation](analysis-plan.md) · [S1: Rechecking the original table](source-audit.md) · [S2 A limitation of a ruler](monotonicity.md)

Use Python 3.12.16, NumPy 2.3.5, SciPy 1.16.3, NetworkX 3.5. Copy the entire directory to a writeable working location, and run it sequentially in the copy directory, ensuring no internet connection. Results have been placed in the "Results" directory, and a re-run will recreate the same files in the replica.

```sh
python3 trials.py
python3 subsets.py
python3 one_clock.py
python3 dimension.py
python3 sensitivity.py
```

|Procedures|Role|
|---|---|
| [trials.py](trials.py) |Anonymized data integrity, pairwise correlation, ordinary least squares, deletion-one, and retention-one.|
| [subsets.py](subsets.py) |Rechecking the row set that satisfies the published table rounding values cannot prove the original screening motivation.|
| [one_clock.py](one_clock.py) |Use rational numbers to check whether two readings have a common monotonic ordering, and construct evidence for an upper and lower bound.|
| [dimension.py](dimension.py) |The rank-sum test for the two results, fixed seed parameters bootstrapping, and signal strength with deletion effect.|
| [sensitivity.py](sensitivity.py) |Posteriorly appended anti-aliasing self-reinforcement, constrained prediction, and student residual.|

The sources and attributions of [CSV Original](https://opendata.ljmu.ac.uk/id/eprint/195/1/time_data.csv) and [Original data description](https://opendata.ljmu.ac.uk/id/eprint/195/7/README%20Passage%20of%20Time%20Judgements%20and%20Psychophysiology.pdf) are provided in S1. CSV original SHA-256 is `7dccc90cb01893d91961740df1b1310637a37aafa5ea6286f0129f25579035f6`, indicating `50582a770107cd7081535fe4a81a1afd1135ebc37be83106cc1e75cfed526721`. Original data shall not be rewritten; all subsets and truncations are solely for verification. No access to non-public records or actual human subject experiments.

Five programs have been re-calculated in separate directories. 20 results table contains 3,778 data rows, consistent with the work copy in the same environment. Differences in linear algebra and bootstrapping results across different platforms may exist in the last digit; multiple optimal subsets may be selected, and the validity of the boundary and evidence should be compared first. The reanalysis was conducted using the same research procedure and was not independently verified by an external party.

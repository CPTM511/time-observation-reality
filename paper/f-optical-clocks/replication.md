# Data, attribution and reproduction

The calculations and exploratory analysis in [Design and Boundary](design.md) have been completed. The paper is described in detail in [Physical interpretation](clock-offsets.md) and [Figure and the Law of Large Numbers](common-rate.md).

## Enter

1. Jacopo Grotti, Ingo Nosske, Silvio B. Koller, Sofia Herbers, Heiner Denker, Ludger Timmen, Gulnara Vishnyakova, Gesine Grosche, Thomas Waterholter, Alexander Kuhl, Sebastian Koke, Erik Benkler, Michele Giunta, Lothar Maisenbacher, Arthur Matveev, Sören Dörscher, Roman Schwarz, Ali Al-Masoudi, Theodor W. Hänsch, Thomas Udem, Ronald Holzwarth, Christian Lisdat. Additional data for the publication “ Long-distance chronometric leveling with a portable optical clock ” , PTB, 2025. [PTB Archives](https://oar.ptb.de/resources/show/10.7795/720.20250315), [Research paper](https://doi.org/10.1103/PhysRevApplied.21.L061001). readme.yml in the bag and [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/) noted in the archive, with the fields retrieved under DataCite listed separately as [BY-ND 2.0](https://creativecommons.org/licenses/by-nd/2.0/). Keep [Downloaded, sealed, and compressed package](inputs/ptb-clock.zip) as is, and use local naming for indexing purposes; internal files, explanations, and signatures remain unchanged. The newly calculated values are stored separately, and the original author did not acknowledge or endorse this analysis. The main program matches 15 count value files based on the dates and event names in the table, and checks the integrity of the hash and compressed package.
2. Xin Zheng, Jonathan Dolde, Matthew C. Cambria, Hong Ming Lim, Shimon Kolkowitz, 2023. [Public data records](https://zenodo.org/records/8184043), [Research paper](https://doi.org/10.1038/s41467-023-40629-8). Use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Four CSV s are retained in their original form, with the file name prefixed by the record number. Save the regression results and verify the results. Ten clocks for frequency difference and standard uncertainty are retransmitted by [Author's supplementary table 1](https://arxiv.org/pdf/2207.07145#page=53) to integer, in reverse, in ten negative twenty-firsts. Original data are attributed to their respective authors, and any questions regarding the headers and statistical interpretations are the responsibility of this study.

## Execution order

This directory is running. Actual Python 3.12.16, NumPy 2.3.5, SciPy 1.16.3. Without internet connection, the main program only requires NumPy, and independent verification requires SciPy linear programming. The independence here refers to the separation of the algorithm and the equations, with the same input table, implemented by the same researcher, and no external independent replication.

```bash
mkdir -p results
python3 -B ptb.py
python3 -B wisconsin.py
python3 -B clock_network.py
python3 -B minimax.py
python3 -B verify_clock.py
```

- [Input and SHA-256](clock_io.py) and [Retranscruit](wisconsin_pair.py) are used by each program. Figure version, column names, and effective length are listed in [Field validation](results/figures.tsv). The range and column integrity do not replace the original event synchronization checks.
- [ptb.py](ptb.py) generates [Model comparison](results/ptb_models.tsv), [Variance decomposition](results/components.tsv), [Date weight](results/date_weights.tsv), [Drift coefficient](results/levers.tsv), error envelope, daily deletion, and stopwatch inspection. The estimated value is based on the published central table. GLS is a generalized least squares counterpart under the known covariance conditions, and is not the original method of the author.
- [wisconsin.py](wisconsin.py) generates [Each wheel estimates.](results/blinded_runs.tsv) (with omit=0 indicating retention of all rounds), [Grouped straight lines comparison](results/group_fit.tsv), [High conversion factor](results/height_check.tsv), and the field and calibration table. In the fitting process, u0 is given in the form of standard error based on the plotted vertical axis error.
- [clock_network.py](clock_network.py) generates feedback loops, order, relative clock rate, common gradient, and witness. Witness column x uses a negative twenty-first of ten and the remaining frequency difference sheet is a negative nineteenth of ten. [minimax.py](minimax.py) generates [Each node witnesses the lower bound of the worst-case precision.](results/robust_contrast.tsv), and the slope in each portion is within the specified bounds. The experiment with fixed seeds for random weight validation is conducted solely to test the algorithm.
- [verify_clock.py](verify_clock.py) recalculates two primary values using 45 decimal arithmetic from the original file, explicitly by day for covariance construction. Directly assign the daily unknown offset to linear programming and restrict the slope between adjacent dates, independent of the envelope proof. Directly estimate the five-node model and error bounds, and verify the scores and optimal weights for each anchor point. All 130 drift linear programming and 161 graph linear programming are compatible with the closed formula. Reruns from the empty result directory, 20 TSV is the same bytes as the delivery version. There may be differences at the end of the floating point across the machine.

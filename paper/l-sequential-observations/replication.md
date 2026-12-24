# Reproduction and review

**Original data** Ekaterina Moreva, Marco Gramegna, Giorgio Brida, Lorenzo Maccone, Marco Genovese. Quantum Time: experimental multi-time correlations. manuscript [v1](https://arxiv.org/pdf/1710.00707v1), [v2](https://arxiv.org/pdf/1710.00707v2), corresponding to [Phys. Rev. D 96, 102005](https://doi.org/10.1103/PhysRevD.96.102005). Two papers provided by the authors and the original publishers were not re-distributed. The following numerical data, derived tables, and analytical methods are retained in their minimal form. This study is independent of the author.

Two PDF of SHA-256 In descending order

```
0cc12ed5947da386f32dacdd6a31f4a5045c4e7fe38c85b4d5b7ab4297f8957a
b17ac403d683c6e92388b33df75f29532209f9b2efe79a64be324cb992605aaa
```

The initial analysis employed Python 3.12.16, NumPy 2.3.5, SciPy 1.16.3, pypdf 6.21.4, and Pillow 13.0.0. Run this version of the directory with assertions preserved. Place two publicly authored manuscripts within this copy, ensuring the file name matches the specified parameters. If the platform changes the PDF byte encoding, first check the version, page, and image for compatibility. The graphs in the tables are approximate, and the source data only support a recovery by the paper chart and cannot be recalculated by the photon.

```sh
python3 -B photon.py v1.pdf v2.pdf
python3 -B gain.py
python3 -B three.py
python3 -B four.py
python3 -B dimension.py
python3 -B ruler.py
python3 -B shots.py
```

|Text|Script and output|How to cross-check|
|---|---|---|
|[Photon experiment](photon-data.md)|[photon](photon.py) output panelI, fig3pixels, fig3, fig3fits, fig4|Table I, Figure 3: Count each pixel only once. Color centers are searched around the center of the 11×11 window. The initial green and purple high-threshold values eliminate the edge dark points, and the three common usable thresholds are adjusted to the third strongest pixel limit. Keep the three readings. Figure 4: The two-dimensional positions fitted by their respective axes. The number of 0 to 3 arguments is proposed to be the original, first reading bias, last bias accumulation, and four paths fixed relative gain. With logarithmic weights, angle groups are reserved.|
|[Fixed gain](photon-data.md)|[gain](gain.py) output gains_intervals, gains_witness, gains_pixels, gains_loo|The feasible radius of the interval intersection. The upper structure is relaxed by $2\times10^{-10}$ for two-phase solution, and the physical model is checked item by item. Pixel table and one-angle table are each calculated separately.|
|[Three times measured.](third-observation.md)|[three](three.py) output sharp, direct. [four](four.py) output sufficiency, fixed, maximal|Seeds 77713, 671452. In sequence, there are two sharp edges, general projection, projection constructed from vectors, fixed three numbers, and peak allocation. Check residual in polynomial form at the maximum value of K. The sum of TV omitted twice is sought by direct probability table, with positives and negatives by projection branching|
|[Fixed dimensional model](minimum-system.md)|[dimension](dimension.py) output states, centered, protocols, visibility, biased|Seeds 404739, 710223. Directly prepare the second line and compare the numerical results obtained from the experiment that ignores A. The central point is included in two rows corresponding to different v values. Realize the lowest dimensional pure state via pure state and reflection. All 26 grids of the protocol are compared to the transition model with a shared random number|
|[Random target](two-meters.md)|[ruler](ruler.py) output quantization, operators, leak, partition|Dynamic programming integer cost versus analytic quantization boundary. Directly calculate the same-sign probability for a real matrix by two projections. The leakage is read out separately by each controlled spectrum, and 770179 is used to check the discrete distribution. The floating-point value within $10^{-14}$ is rounded downward, and the exact value is non-negative.|

[Statistical design](statistical-cost.md) uses [shots](shots.py). tests is the sufficient number of trials for the tail of the binomial distribution, and game is the score rule derived from a fixed projection. four_classical is a full probability test for four classical states, and hard is a low-dimensional, difficult-to-distinguish model compared sequentially to the target. The relative entropy part is first precisely eliminated at the first-order term to reduce the floating-point elimination. All tables have been subjected to mathematical verification and have not undergone physical experimentation.

The seven entrances have been re-run from the public text in separate copies, 27 and CSV together 8,704 line-by-section data. The simulation did not use real measured points to fit the theoretical boundary. The code is read-only and writes to the directory "Results". All tables are presented with [ledger](ledger.py) significant figures in the range of 12. The final few bits of the floating-point and the optimizer results can vary with the platform.

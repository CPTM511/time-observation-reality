# Time, Observation & Reality

[中文](README.md) · [Working paper (Chinese)](paper/working-paper-20261223.pdf) · [Claim register](evidence/README.md) · [Reproduction guide](REPRODUCING.md) · [Versions](https://github.com/CPTM511/time-observation-reality/releases)

**Could a single mathematical structure account for spacetime, physical clocks, information, observation and conscious experience?** We ask which relations follow from explicit assumptions, which require additional physics, and what observations could decide between rival models. Time runs through all eight research directions.

This private working archive contains AI-assisted derivations, synthetic examples and reanalyses of published data. The results have not undergone external peer review. No new human or instrument experiments were conducted. The primary text is in Chinese.

## A test that failed

One [candidate](appendix/H/2.md) identifies relative volume density with a particular phase probability density $f$. In a conformally related four-dimensional geometry with uniform sampling by physical volume, the clock-rate multiplier is $f^{1/4}$. The exponent follows from the volume element. Identifying the two densities is an extra physical hypothesis.

![Distance ratios and conditional lower limits for three redshifts](figures/desi.svg)

At redshift 0.510, the ratio of the two reported means is 0.6215. The first late-time model requires at least 0.7699 under its fixed comoving ruler assumptions. Using the six distance components at three redshifts and their covariance, the distance to the relaxed admissible set is 27.115 against a 95% Gaussian radius of 3.548. The comparison is retrospective and uses compressed DESI DR2 distances. It tests that extrapolation, without reconstructing a galaxy survey likelihood.

A [revised background](appendix/H/33.md) accommodates six redshifts. At the stated benchmark, removing the new clock coupling displaces the complete prediction by less than $2.25\times 10^{-6}$ in the whitened norm. These data provide little leverage on the coupling. [The next test](https://github.com/CPTM511/time-observation-reality/issues/1) asks whether an independently calibrated event rate predicts a clock-rate ratio after controlling for source intensity and detector efficiency.

[Derivation](appendix/H/31.md) · [Means](evidence/sources/G.md#g24) · [Covariance](evidence/sources/G.md#g25) · [Code](experiments/arc_bao.py) · [Alternative mechanisms](appendix/H/35.md)

## Limits on what a record can tell us

- **Geometry.** In a [constructed pair of four-dimensional models](appendix/H/1.md), two independent volume samples yield identical distributions of relative coordinates and causal order. Maximal proper times between specified slices differ by a factor of about 1.86. Richer observations may distinguish the models.
- **Measurement.** For this binary task with equal priors, [three coherent 508-level clocks](appendix/H/23.md) sharing an unknown phase permit about 77.452% optimal joint success. Reading each ideal phase once and processing all results gives at most 50.069%. This bound concerns that specific readout. A [short receiving window](appendix/H/29.md) nearly erases the advantage.
- **Extra dimensions.** A [synthetic beam](appendix/K/13c.md) needs a hidden log-radius tolerance of about 0.405% in one model. Requiring no focus for the full transverse bundle over another affine unit raises the threshold to about 2.414%. Observing only the visible directions cannot certify the new condition.
- **Experience.** In [43 paired reports](paper/时间感与时长/是否只有一只主观钟.md), at most 27 fit a common monotone ordering even with ±20% duration-ratio error and ±1 rating point. A single observation per person leaves individual calibrations and stochastic explanations open.

None of these findings explains why an outcome is experienced or establishes a common ontology. A formal analogy, shared dynamics and identity of underlying entities require separate arguments.

## Recheck a result

With Python 3.11+ run `python3 tools/verify.py` from the repository root. It checks paths, generated indexes and selected numerical witnesses offline. To rerun the core calculations, use a clean Python 3.12 environment, install `requirements.txt` and run `python tools/replay.py --peaks`. Inputs outside the core set are [listed separately](data/inputs.json).

The [18 hypotheses](evidence/README.md) use H01–H18. H.1–H.35 are chapters in the [technical companion](appendix/README.md). The [earlier paper](paper/复核路径.md) has its own A–T numbering. Preserve the tag and commit when citing a result. [Open problems](https://github.com/CPTM511/time-observation-reality/milestone/1) · [Use and attribution](NOTICE.md)

# Reproduction and reading order

Read [Q9 Why is it hard to trade directions?](equal-dissipation.md) first, then compare with [Q11: What was recorded in the experiment?](sampling-audit.md). Two separate forecasts from physical models were evaluated against observational data.

|Research question|Evidentiary entry|
|---|---|
|Equations and curves in the paper can be aligned?|[Q1 Equation rederived.](optical-trap-audit.md) · [Q2: The meaning of the vertical axis.](figure-guide.md) · [Sampling convention](optical-trap-plan.md) · [Original source](data/sources.md)|
|Can an independent instantaneous state conceal a directed motion?|[Q3: Network and endpoint](hidden-motion.md) · [Q4: Minimum dissipation](minimum-dissipation.md) · [Q5: Relaxation of independence](transient-correlations.md)|
|The precision affects what?|[Q6 Endpoint](weak-coupling.md) · [Q7 Limits](resolution.md) · [Q8 increases the frame rate.](one-more-observation.md)|
|Which readings are sufficient?|[Q9 Determine the direction](equal-dissipation.md) · [Q10: Sampling position](sampling-time.md) · [Q11: Experimental range](sampling-audit.md)|

## recomputation

Python 3.12, NumPy 2.3.5, SciPy 1.16.3, NetworkX 3.5, python-flint 0.8.0, and pdfplumber 0.11.9 are to be used. Copy this directory and run it in the copy. The first 13 items are using the provided data or model parameters. The last two items require [File list](data/files.csv) of the large original files totaling 200,005,800 bytes. Place them in the same directory to archive the original name or add ese_ before the original name. Point ESE_ORIGINAL to the directory. The research area is work/universe/open. A complete review of the compressed package will place these ten files in the "Data" directory of the copy. Access to this copy does not require setting ESE_ORIGINAL. The program first verifies the length and archive validation value, and does not execute external examples. If only the verification of Q9 or T1 is required, no ten-point original data needs to be obtained.

```sh
for name in protocol figures network endpoint speed detour precision endpoint_power resolve two_frames path_test decision schedule
do
  python3 -B "$name.py" || exit 1
done
export ESE_ORIGINAL="/path/to/original/files"
python3 -B raw.py && python3 -B audit.py
```

Run all 15 items as separate copies, verifying that the 48 tables with 12,505 rows of data are identical to the original results byte-by-byte. The floating pool changes should be compared to the error reported with the interval. The check did not verify the independence of the operator or the repetition of the actual experiment.

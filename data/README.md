# Data provenance and restoration

The [external input manifest](inputs.json) records the path, source, size and SHA-256 digest for 37 files or byte ranges. It covers two bundled DESI inputs and 35 optional external inputs. Some smaller study datasets have their own notices. Source IDs link to primary records through the English bibliography.

| Sources | Contents |
|---|---|
| [G24](../evidence/sources/G.md#g24) and [G25](../evidence/sources/G.md#g25) | DESI DR2 compressed distance means and covariance at a pinned upstream revision. Bundled with the [reader](../experiments/bao_data.py). |
| [G89](../evidence/sources/G.md#g89) | Twenty-five FITS files available through the manifest. |
| [U18](../evidence/sources/U.md#u18) and [U28](../evidence/sources/U.md#u28) | Gravitational-wave posteriors and radio observations for [section J](../appendix/J/README.md). |
| [Q17](../evidence/sources/Q.md#q17) and [T26](../evidence/sources/T.md#t26) | Matter-wave archive and four ranges of a thermal-bath archive. The ranges require the exact original file and HTTP Range support. |
| [International clocks](../paper/g-clock-networks/replication.md) | External Zenodo records [16539534](https://doi.org/10.5281/zenodo.16539534) and [17107693](https://doi.org/10.5281/zenodo.17107693). Study files also document the bundled campaign archive. |
| [Human time reports](../paper/s-time-reports/source-audit.md) | [Fairclough, Ogden and Baker, LJMU](https://doi.org/10.24377/LJMU.d.00000195), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The unmodified anonymous table has 44 rows, 43 with both reports. |

## Five-ion comparison in research note 4

[U111](../evidence/sources/U.md#u111) · [Source table](https://arxiv.org/pdf/1009.6126v2#page=2) · [Transcribed input](../experiments/monz_five.json) · [Calculation](../experiments/primitive_changes.py)

The five-ion column in Table I has the size of the four-memory example including its source. The gate protocol differs. We chose this comparison retrospectively. Divide the published population, coherence and their quoted standard deviations by 100 to express them as fractions. The input file has SHA-256 `0688c9bcbeaa192222fa812041ea46e4cbb6dcf77861146b4a0b2c4d61a27e94`. The offline verifier checks it separately from the external manifest.

Only four published numerical facts and attribution are included. No trial records, figure or article is redistributed. No third-party license is asserted. The calculation assumes comparable preparations across measurement settings and uses reported uncertainty as a sensitivity range.

## Optional inputs

```sh
python3 tools/inputs.py
python3 tools/inputs.py --from-dir /path/to/mirror
python3 tools/inputs.py --require-all
```

The first command checks files already present and identifies optional omissions. The second restores missing files from a mirror rooted at `paper/` and `experiments/`. The third requires all entries. The mirror path has been tested with the recorded originals. Upstream HTTP availability can change.

For an explicit HTTPS request use `python3 tools/inputs.py --source Q17 --fetch`. Omit `--source Q17` to fetch the remaining manifest. All entries together occupy about 229 MB. The script neither unpacks nor executes downloads. If a source changes or a server ignores Range, retain the original manifest and report the discrepancy. Checksums establish byte identity with the registered inputs.

## Original notices

The original [optical clock attribution](../paper/f-optical-clocks/replication.md) documents the PTB archive's CC BY-ND 4.0 notice and a separate BY-ND 2.0 entry in the metadata. The original compressed file is unchanged. See also the [ion records](../paper/b-ion-records/data/sources-and-licenses.md), [optical traps](../paper/q-thermodynamics/data/sources.md), [ten additional files for study Q](../paper/q-thermodynamics/data/files.csv), [reversed video data](../paper/p-reversed-video/data/sources.md) and [two-stage dynamics license](../paper/m-quantum-memory/raw/LICENSE). Preserve all applicable terms and distinguish derived tables from original data. [Project notice](../NOTICE.md)

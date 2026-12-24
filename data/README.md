# Data provenance and restoration

The [external input manifest](inputs.json) records the path, source, size and SHA-256 digest for 37 files or byte ranges. It covers two bundled DESI inputs and 35 optional external inputs. Some smaller study datasets have their own notices. Source IDs link to primary records through the English bibliography.

| Sources | Contents |
|---|---|
| [G24](../evidence/sources/G.md#g24) and [G25](../evidence/sources/G.md#g25) | DESI DR2 compressed distance means and covariance at a pinned upstream revision. Bundled with the [reader](../experiments/bao_data.py). |
| [G89](../evidence/sources/G.md#g89) | Twenty-five FITS files available through the manifest. |
| [U18](../evidence/sources/U.md#u18) and [U28](../evidence/sources/U.md#u28) | Gravitational-wave posteriors and radio observations for [section J](../appendix/J/README.md). |
| [Q17](../evidence/sources/Q.md#q17) and [T26](../evidence/sources/T.md#t26) | Matter-wave archive and four ranges of a thermal-bath archive. The ranges require the exact original file and HTTP Range support. |
| [International clocks](../paper/%E8%B7%A8%E5%9B%BD%E9%92%9F%E7%BD%91/%E5%A4%8D%E7%AE%97%E4%B8%8E%E4%BE%9D%E6%8D%AE.md) | External Zenodo records [16539534](https://doi.org/10.5281/zenodo.16539534) and [17107693](https://doi.org/10.5281/zenodo.17107693). Study files also document the bundled campaign archive. |
| [Human time reports](../paper/%E6%97%B6%E9%97%B4%E6%84%9F%E4%B8%8E%E6%97%B6%E9%95%BF/%E4%B8%A4%E7%A7%8D%E6%97%B6%E9%97%B4%E6%8A%A5%E5%91%8A%E7%9A%84%E5%8E%9F%E8%A1%A8%E5%A4%8D%E6%A0%B8.md) | [Fairclough, Ogden and Baker, LJMU](https://doi.org/10.24377/LJMU.d.00000195), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The unmodified anonymous table has 44 rows, 43 with both reports. |

## Optional inputs

```sh
python3 tools/inputs.py
python3 tools/inputs.py --from-dir /path/to/mirror
python3 tools/inputs.py --require-all
```

The first command checks files already present and identifies optional omissions. The second restores missing files from a mirror rooted at `paper/` and `experiments/`. The third requires all entries. The mirror path has been tested with the recorded originals. Upstream HTTP availability can change.

For an explicit HTTPS request use `python3 tools/inputs.py --source Q17 --fetch`. Omit `--source Q17` to fetch the remaining manifest. All entries together occupy about 229 MB. The script neither unpacks nor executes downloads. If a source changes or a server ignores Range, retain the original manifest and report the discrepancy. Checksums establish byte identity with the registered inputs.

## Original notices

The original [optical clock attribution](../paper/%E7%9C%9F%E5%AE%9E%E7%9A%84%E9%92%9F/%E5%A4%8D%E7%AE%97%E4%B8%8E%E8%B5%84%E6%96%99.md) documents the PTB archive's CC BY-ND 4.0 notice and a separate BY-ND 2.0 entry in the metadata. The original compressed file is unchanged. See also the [ion records](../paper/%E8%AE%B0%E5%BD%95%E4%B8%8E%E6%97%B6%E9%97%B4/%E6%95%B0%E6%8D%AE/%E6%9D%A5%E6%BA%90%E4%B8%8E%E8%AE%B8%E5%8F%AF.md), [optical traps](../paper/%E7%89%A9%E7%90%86%E8%BD%A8%E8%BF%B9%E4%B8%AD%E7%9A%84%E6%96%B9%E5%90%91/%E6%95%B0%E6%8D%AE/%E6%9D%A5%E6%BA%90.md), [ten additional files for study Q](../paper/%E7%89%A9%E7%90%86%E8%BD%A8%E8%BF%B9%E4%B8%AD%E7%9A%84%E6%96%B9%E5%90%91/%E6%95%B0%E6%8D%AE/files.csv), [reversed video data](../paper/%E8%A7%82%E7%9C%8B%E6%97%B6%E9%97%B4%E5%80%92%E6%B5%81/%E6%95%B0%E6%8D%AE/%E6%9D%A5%E6%BA%90.md) and [two-stage dynamics license](../paper/%E4%B8%A4%E6%AE%B5%E6%BC%94%E5%8C%96%E7%9A%84%E8%AE%B0%E5%BF%86/%E5%8E%9F%E5%A7%8B/LICENSE). Preserve all applicable terms and distinguish derived tables from original data. [Project notice](../NOTICE.md)

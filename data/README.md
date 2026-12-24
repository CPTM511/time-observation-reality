# 数据来源与边界

首版的[外部输入清单](inputs.json)固定了 37 个文件或字节区间，记录路径、来源、字节数和 SHA‑256。清单覆盖需恢复的档案和首页 DESI 计算的两个输入。其他随卷的小型数据在各章内单独标注。

| 来源 | 内容与复核路径 |
|---|---|
| [G24](../evidence/sources/G.md#g24) / [G25](../evidence/sources/G.md#g25) | 固定到上游一次提交的 DESI DR2 压缩均值与协方差，随仓库提供。[列的意义](../experiments/bao_data.py) |
| [G89](../evidence/sources/G.md#g89) | 25 份 FITS 文件。由清单恢复。 |
| [U18](../evidence/sources/U.md#u18) / [U28](../evidence/sources/U.md#u28) | 引力波后验与射电观测压缩档案。[技术章节 J](../appendix/J/README.md) |
| [Q17](../evidence/sources/Q.md#q17) / [T26](../evidence/sources/T.md#t26) | 物质波档案及热浴档案中四段字节。后者依赖 HTTP Range 和原始压缩包的精确版本。 |
| [跨国钟网](../paper/跨国钟网/复算与依据.md) | 两份大型 Zenodo 输入按 DOI 恢复。其余档案以卷内说明为准。 |
| [时间报告](../paper/时间感与时长/两种时间报告的原表复核.md) | Fairclough、Ogden、Baker 的 [LJMU 数据](https://doi.org/10.24377/LJMU.d.00000195)，CC BY 4.0。保留原表 44 行，其中 43 行有两项报告。 |
| 综合卷其他材料 | [实验与记录](../paper/记录与时间/数据/来源与许可.md) · [光钟](../paper/真实的钟/复算与资料.md) · [光阱](../paper/物理轨迹中的方向/数据/来源.md) · [时间倒流](../paper/观看时间倒流/数据/来源.md) · [两段演化](../paper/两段演化的记忆/原始/LICENSE) |

## 可选恢复

```sh
python3 tools/inputs.py
python3 tools/inputs.py --from-dir /path/to/mirror
python3 tools/inputs.py --require-all
```

首条只检查现有文件，默认允许缺少可选输入。第二条从包含 `paper/`、`experiments/` 的本地镜像恢复缺失文件。第三条严格要求清单完整。优先采用离线镜像。可选在线模式举例为 `python3 tools/inputs.py --source Q17 --fetch`。全量下载时去掉 `--source Q17`。完整清单约 229 MB。不会解压或执行下载内容。

若上游文件已变、服务器忽略 Range 或校验失败，请记录版本差异并保留原清单。远端持续可用性没有保证。SHA‑256 只检查内容是否与登记版本一致。使用数据时需保留原作者、许可和适用范围。[权利说明](../NOTICE.md)

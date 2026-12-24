# 技术附录的计算

[附录目录](../appendix/README.md) · [章节、原始文件名与离线锚点](../appendix/catalog.json) · [数据](../data/README.md) · [复算范围](../REPRODUCING.md)

首版保存 183 个研究程序，含有相互引用的模块。每份数值结果的地位取决于产生它的计算。有些是搜索得到的候选参数，有些则给出严格上下界。不能把两者都当成证明。

| 计算 | 程序与保存的结果 |
|---|---|
| [H.31](../appendix/H/31.md)　最初的反例 | [读入数据](bao_data.py) · [下界与协方差](arc_bao.py) · [数值](arc_bao.json) |
| [H.33](../appendix/H/33.md)　更换背景后的预测 | [计算](arc_late.py) · [数值](arc_late.json) · [删除机制后怎样解释](../appendix/H/35.md) |
| [H.23](../appendix/H/23.md)　等先验的最优判别 | [整数与区间算法](arc_cert.py) · [整数证书](arc_cert.json) |
| [H.29](../appendix/H/29.md)　短窗口与峰值 | [窗口](arc_window.py) · [峰值](arc_peak.py) |
| [K.11](../appendix/K/11.md) / [K.13c](../appendix/K/13c.md)　聚焦与隐藏方向 | [聚焦](beam_focus_cert.py) · [参数扫描](beam_hidden.py) · [逐项检查](beam_hidden_cert.py) |
| K.21–29　路径代价 | [原约束](beam_cert.py) · [加入物质](beam_dust_cert.py) · [极限](beam_limit_cert.py) |

默认从仓库根目录调用 `python tools/replay.py --peaks`。单独运行某个研究程序前，应在临时目录准备完整的本目录副本。若程序向标准输出写 JSON，请保存到新文件。部分脚本还要先恢复大文件、准备中间结果、使用额外库或较多内存。没有将每个文件都作为可直接执行的脚本验收。

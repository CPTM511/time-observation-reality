# 时间、观察与现实
**Time, Observation & Reality**　·　[English](README.en.md)　·　[阶段评估](STATUS.md)　·　[工作论文 PDF](paper/working-paper-20261223.pdf)　·　[离线阅读](readers/README.md)　·　[版本记录](CHANGELOG.md)

> 如果两个宇宙给观察者留下完全相同的局部记录，它们经历的时间也必须相同吗？再多测一个量，能否区分它们？

这个问题可以计算，也能构造反例。它是一个更大问题的入口。**宇宙的物理结构、时间、信息、观察行为和意识，能否从同一组数学关系中得到解释？**

目前找到了一些有条件的联系。它们能限制哪些观测足以恢复几何、哪些读法会丢失时间信息。它们还没有说明为什么一次观测会出现确定的结果，也没有说明主观体验如何产生。**统一理论仍是开放问题。** 这里保存工作论文、计算、失败的预测和准备接受的反驳。尚未经过外部同行评议。

## 先看一次失败的预测

假定同一个函数 $f$ 同时决定事件的相对体积密度与特定相位的概率密度。在[给定的物理条件](appendix/H/2.md)下，四维物质钟的速率倍率是 $f^{1/4}$。四次方来自体积缩放。让两种密度相同，则是额外的物理假设。

![第一版晚期膨胀模型在三个红移处要求的最低距离比均高于 DESI DR2 的观测均值之比](figures/desi.svg)

在红移 0.510 处，观测均值之比约为 **0.6215**，模型要求至少 **0.7699**。图中的线连接观测值与模型下界。正式比较使用三个红移处的六个距离量及其协方差。固定共动标尺等前提下，第一种晚期膨胀外推与这组数据冲突。这是看过数据后的检验。

[修改背景动力学](appendix/H/33.md)后，模型可以容纳六个红移点。但删去新增钟率耦合，给定基准下的整组预报沿观测误差折算后的位移小于 $2.25\times10^{-6}$。**这些数据能排除第一种外推，却不能证明新增机制有必要。**

[前提与证明](appendix/H/31.md) · [均值](evidence/sources/G.md#g24) · [协方差](evidence/sources/G.md#g25) · [计算](experiments/arc_bao.py) · [删除试验](appendix/H/35.md) · [下一次检验 ↗](https://github.com/CPTM511/time-observation-reality/issues/1)

## 另外四个可以追问的问题

| 问题 | 目前能说到哪里 | 最重要的限制 |
|---|---|---|
| [局部记录能决定整体历时吗？](appendix/H/1.md) | 一个四维构造中，两事件相对坐标和先后关系的分布相同，两张指定切片间的最长固有时之比却约为 1.86。 | 比较的是最长路径。不能据此推断个人年龄，或把两事件扩展为全部观测。 |
| [读取的方式有多重要？](appendix/H/23.md) | 在同一对合成模型、等先验下，三只 508 能级钟各读一次理想相位，成功率至多 50.069%。相干联合测量可达约 77.452%。 | 比较的两类操作有明确限制。[缩短接收窗口](appendix/H/29.md)会让优势几乎消失。 |
| [高维解释能否被约束？](appendix/K/13c.md) | 合成光束中，对不可见方向的对数半径偏差要求从约 0.405% 升至 2.414%。 | 新增条件要求知道全部横向方向是否聚焦。没有观测到额外维度。 |
| [“过了多久”和“过得多快”共用一把尺吗？](paper/时间感与时长/是否只有一只主观钟.md) | 放宽估时比 ±20%、评分 ±1 分后，43 人中至多 27 人可服从同一固定单调排序。 | 一人一次。个人刻度、额外噪声或其他机制仍有可能。 |

## 怎样阅读和复查

- **第一次来**　[五分钟简报](paper/研究简报.md) → [全局判断和缺口](STATUS.md) → [综合卷](paper/README.md)
- **想找反例**　[18 项假说与 57 个子问题](evidence/README.md) → [竞争解释及实验](paper/反方审查与实验.md) → [新建议](CONTRIBUTING.md)
- **核对推导**　[从记录到时长](appendix/M/3.md) → [技术附录 227 节](appendix/README.md) → [实验及数值证书](experiments/README.md)
- **追溯来源**　[研究约定 V1.0](paper/研究约定-V1.0.md) · [分析计划](plans/README.md) · [数据出处](data/README.md) · [历史稿](history/README.md) · [引用与权利](NOTICE.md)

```sh
git clone https://github.com/CPTM511/time-observation-reality.git
cd time-observation-reality
python3 tools/verify.py
```

需要仓库访问权限和 Python 3.11 以上版本。以上检查离线运行。要从原始输入重算选定模型，请看[复算指南](REPRODUCING.md)。

## 下一版要做什么

[v0.2.0 研究里程碑](https://github.com/CPTM511/time-observation-reality/milestone/1)优先寻找能区分两种解释的新观测。每次改变判断，都要说明旧说法、改变判断的证据、剩余的竞争解释，以及什么结果会让我们再次改判。

[钟率独立预报 #1](https://github.com/CPTM511/time-observation-reality/issues/1) · [量子态与几何 #2](https://github.com/CPTM511/time-observation-reality/issues/2) · [三钟复算 #3](https://github.com/CPTM511/time-observation-reality/issues/3) · [记忆与时间报告 #4](https://github.com/CPTM511/time-observation-reality/issues/4) · [隐藏维度 #5](https://github.com/CPTM511/time-observation-reality/issues/5)

[版本与下载](https://github.com/CPTM511/time-observation-reality/releases)　·　[引用本版本](CITATION.cff)　·　[后续研究流程](CONTRIBUTING.md)

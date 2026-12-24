# 一次研究迭代怎样进入版本历史

[研究约定 V1.0](paper/研究约定-V1.0.md) · [下一版里程碑](https://github.com/CPTM511/time-observation-reality/milestone/1) · [提交反例或复现](https://github.com/CPTM511/time-observation-reality/issues/new/choose)

## 先确定什么能改变判断

每次选择一项可以具体反驳的命题。写出原版标签、假说编号、数学或物理前提、最强竞争解释和最小区分试验。假如两种解释在现有材料下严格等价，把等价证明或资料缺口作为本轮结果。写明对总问题的影响。

对于未见的数据，在查看结果前提交分析方案、排除规则、误差预算和失败条件。已知数据上的分析明确标为探索性。每个结论标注研究约定中的证据类别。E1 至 E7 描述依据类型，不构成单一强弱排名。加入新机制时保留拿掉它的对照。若结论撤回，请把旧主张、反例及仍成立的范围一起写入记录。

## 保存证据与结果

1. 来源写入 [sources.jsonl](evidence/sources.jsonl)，给出原始出处、精确位置、能支持什么和不能推出什么。沿用已分配的编号。不要静默挪用旧编号。公开数据注明许可、筛选、原件校验值和必要变换。
2. 综合卷记录历史判断。新的数学章节更新 [catalog.json](appendix/catalog.json)，修改子问题或竞争解释时核对 [questions.json](evidence/questions.json) 和 [competition.json](evidence/competition.json)。若需更改综合判断，说明新旧差异，保留历史版本链接。
3. 改变结论时，更新 [STATUS.md](STATUS.md)、首页与相应论据。保持论文假说 H01–H18 与附录 H.1 等编号分开。记录复现环境、失败情形和限制。禁止把模拟或同一环境重跑写成实验发现或第三方复现。
4. 运行下面的命令。仅在修改数据源或图形源时重建相应文件。检查变更尤其是输入文件和既往数值，避免意外覆盖。

```sh
python tools/index.py --write
python tools/figure.py
python tools/verify.py
python tools/replay.py --peaks
git diff --stat
```

## 每次实质研究迭代都留一个版本

原始研究约定版本 V1.0 独立于仓库版本。每次形成新判断、新的反例或可复核的模型增量时递增研究版本，修正表述或计算错误时递增补丁版本。标签只追加。版本号不表示统一理论的完成比例。

- 同步更新 `VERSION`、`CITATION.cff`、`CHANGELOG.md`。首个二级标题格式为 `## vX.Y.Z · YYYY-MM-DD`。在 `releases/vX.Y.Z.md` 说明改变的判断、证据、疑点、复算与关联议题。引用固定标签。
- 在 `releases/vX.Y.Z.json` 登记实际要上传的附件。每条包含 `path`、`bytes`、`sha256`。只可选用 `paper/` 或 `dist/` 下的 PDF、ZIP。无新附件可写空数组并引用上一版。历史下载不必重复上传。Git 源码包不含 `dist/`。重验首版发布包时，请先从首版下载两份 ZIP 到 `dist/`。
- 从仓库根目录执行 `python tools/release.py`。默认只进行离线检查并生成附件校验表。查看将提交的文件，排除凭据、对话、非授权原件和私人资料。提交后推到同一私有仓库的 `main`。
- 在已核对的干净版本上运行 `python tools/release.py --publish`，需要 Git、已认证的 GitHub CLI 和[核心环境](REPRODUCING.md)。程序重跑核心复算、核对私有远端与提交、创建标签及 GitHub Release，并对照上传结果。已有版本不能覆盖。若中断，先核实标签、草稿和附件状态。
- 从 GitHub 重新取得该标签，核对远端提交和附件指纹，再运行离线检查。把结论链接回对应议题。保留未解决的假说和下一次检验。

日常草稿可直接用 Git 提交保存。版本流程按研究迭代执行，无定时任务，不自动访问外部数据或发布到公开渠道。

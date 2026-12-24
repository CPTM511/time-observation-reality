"""Compile the navigable research register, without any network or third-party library."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
E = ROOT / "evidence"
CATEGORIES = {
    "G": "时空、引力与宇宙学", "T": "钟、时间与热力学", "Q": "量子测量与记录",
    "F": "因果、边界与决策", "C": "意识、记忆与自我", "O": "本体、计算与解释",
    "U": "跨领域联系与候选机制",
}
CHAPTERS = {
    "A": "从先后关系恢复几何", "B": "膨胀史与有限阶资料", "C": "实测光钟与量子钟",
    "M": "记录、几何和读出", "D": "宇宙学距离与历时", "E": "物质波干涉",
    "F": "热浴中的时间方向", "G": "整体历时与局部历史", "J": "双信使与射电源",
    "H": "一个场能否同时解释钟率和相位", "K": "光束聚焦与标量场的路径",
}
BRIDGES = {
    "H01": ["A.1","A.3","J.1","K.13b","K.13c"],
    "H02": ["B.2","C.1","M.3","G.1","H.2"],"H03":["F.1","M.7"],
    "H04":["G.1","H.5"],"H05":["F.1","G.1"],"H06":[],
    "H07":["E.1","E.21","H.35"],"H08":["C.7","M.3","H.23","H.29"],
    "H09":[],"H10":["C.7"],"H11":["C.7","C.8"],"H12":[],"H13":[],"H14":[],"H15":[],
    "H16":["H.2","H.35"],"H17":["M.3","H.1","H.31","H.33","H.35","K.11"],
    "H18":["A.1","B.1"],
}

def indexed():
    files = {}
    q = json.loads((E/"questions.json").read_text())
    rivals = json.loads((E/"competition.json").read_text())
    src = [json.loads(l) for l in (E/"sources.jsonl").read_text().splitlines()]
    reg = {v["id"]:v for v in src}
    cat = json.loads((ROOT/"appendix/catalog.json").read_text())
    lookup = {v["code"]:v for v in cat}
    sections = re.split(r"^## (H\d{2})　[^\n]+\n", (ROOT/"paper/十八项假说的裁决.md").read_text(),flags=re.M)
    judgments = dict(zip(sections[1::2], sections[2::2]))
    keys = [x["key"] for t in q for x in t["questions"]]
    assert len(src)==len(reg) and set(s[0] for s in reg)==set(CATEGORIES)
    assert [v["id"] for v in q]==[f"H{i:02}" for i in range(1,19)]
    assert set(judgments)==set(BRIDGES) and len(keys)==len(rivals)==len(set(keys)) and set(rivals)==set(keys)
    assert len(lookup)==len(cat)==len(set(z['chapter'] for z in cat))
    assert all((ROOT/v["chapter"]).is_file() for v in cat)
    assert all(set(r["refs"])<=set(reg) and r["pro"] and r["con"] and r["test"] for r in rivals.values())
    assert all(s['url'].startswith('https://') and s['location'] and s['support'] and s['limit'] for s in src)
    index = ["# 假说与证据  ·  Hypotheses & evidence",
         f"原始 18 项猜想拆成 {len(keys)} 个子问题。每个子问题都保留支持理由、最强反例或竞争假说、检验条件和文献入口。阶段判断来自[综合卷](../paper/十八项假说的裁决.md)，后续更新见[进展合刊](../STATUS.md)。",
         "E1–E7 区分证据性质，L1–L9 标明具体子命题的工作层次。两者都不表示为真的概率。参见[研究约定](../paper/研究约定-V1.0.md)。",
         "## 研究问题\n\n|编号|原始猜想|阶段判断|\n|---|---|---|"]
    rows=[]
    for i,item in enumerate(q):
        hid=item["id"]
        verdict=judgments[hid].strip().split('\n\n')[0]
        verdict=re.sub(r"\]\((?!https?://)", "](../../paper/",verdict)
        short=verdict.split("**")[1].rstrip("。")
        rows.append(f"|[{hid}](claims/{hid}.md)|{item['title']}|{short}|")
        head = ["[全部假说](../README.md) · [最新判断](../../STATUS.md)",
                f"# {hid}　{item['title']}", "## 综合卷的阶段判断", verdict]
        if BRIDGES[hid]:
            head += ["技术附录中的相关问题　"+" · ".join(f"[{k}　{lookup[k]['title']}](../../{lookup[k]['chapter']})" for k in BRIDGES[hid]),
                     "这些章节可能只涉及物理前提或信息访问，不能直接充当意识的证据。"]
        for x in item["questions"]:
            key=x["key"]
            v=rivals[key]
            links=" · ".join(f"[{k}](../sources/{k[0]}.md#{k.lower()})" for k in v["refs"])
            head += [f"## {key}　{x['question']}",x["check"],"**支持理由**　"+v["pro"],
                     "**最强挑战**　"+v["con"],"**区分方法**　"+v["test"],"来源　"+links]
        head += ["## 删去新增假设后",item["cut"]]
        files[f"evidence/claims/{hid}.md"]="\n\n".join(head)
    index[-1]+="\n"+"\n".join(rows)
    index += ["## 文献与数据",f"{len(src)} 条记录。编号用于追溯，包含数据、预印本、理论先例、相邻工作和未核实线索。每条注明所支持的范围与不能推出的结论。未按独立证据数计数。"]
    for c,name in CATEGORIES.items():
        refs=sorted((r for r in src if r['id'][0]==c),key=lambda x:x['id'])
        index.append(f"- [{c}　{name}](sources/{c}.md)　{len(refs)}")
        group = ["[返回索引](../README.md)",f"# {c}　{name}"]
        for r in refs:
            tags=" · ".join(f"[H{k}](../claims/H{k}.md)"for k in r["scope"].split())
            group.extend(["## "+r["id"],f"**[{r['title']}]({r['url']})**  \n{r['author']}　·　{r['year']}　·　{r['kind']}",
                          r["location"],r["support"],"**边界**　"+r["limit"],tags])
        files[f"evidence/sources/{c}.md"]="\n\n".join(group)
    files["evidence/README.md"]="\n\n".join(index)+"\n\n## 可复用数据\n\n[问题](questions.json) · [竞争解释](competition.json) · [逐条文献记录](sources.jsonl) · [生成程序](../tools/index.py)"
    toc=["# 数学与技术附录  ·  Technical companion",
         f"{len(cat)} 节。这里的 A–K 及 M 是技术附录编号，和[综合卷 A–T](../paper/复核路径.md)分开。H.1 是技术章节，H01 是研究假说。B.0、B.7 对应离线版 B 组的导言与算例。",
         "从[拼接定理](M/3.md)到[新增物理假设](H/2.md)，再看[数据排除](H/31.md)、[相容性](H/33.md)与[删除试验](H/35.md)。[交互图](../readers/README.md) · [计算程序](../experiments/README.md) · [文献](../evidence/README.md)"]
    for k,title in CHAPTERS.items():
        subs=[r for r in cat if r['code'][0]==k]
        lines=[f"## {k}　{title}\n"]
        lines.extend("- [{}　{}]({})　{}".format(x["code"],x["title"],x["chapter"][9:],x["topic"])for x in subs)
        files[f"appendix/{k}/README.md"]="[返回附录目录](../README.md)\n\n"+"\n".join(lines).replace('## ','# ',1).replace(']('+k+'/','](')
        toc+=["\n".join(lines)]
    files['appendix/README.md']="\n\n".join(toc)
    return {ROOT/k:v.rstrip()+"\n" for k,v in files.items()}

def main(write=False):
    for path,s in indexed().items():
        if write:
            path.parent.mkdir(exist_ok=True,parents=True)
            path.write_text(s)
        elif not path.is_file() or s!=path.read_text():
            raise SystemExit(f"Stale index {path.relative_to(ROOT)}. Run python3 tools/index.py --write")
    print("Evidence and chapter indexes agree with source records.")

if __name__=="__main__":
    main('--write' in sys.argv)

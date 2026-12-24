"""Build the English research guides from the stable source identifiers."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
E = ROOT / "evidence"
ARCHIVE = "https://github.com/CPTM511/time-observation-reality/blob/v0.1.0/evidence"
CATEGORIES = {
    "G": "Spacetime, gravity and cosmology",
    "T": "Clocks, time and thermodynamics",
    "Q": "Quantum measurement and records",
    "F": "Causation, boundary conditions and decisions",
    "C": "Consciousness, memory and the self",
    "O": "Ontology, computation and explanation",
    "U": "Connections across fields and candidate mechanisms",
}
CHAPTERS = {
    "A": "Geometry from causal order",
    "B": "Expansion history and finite-order data",
    "C": "Optical clock measurements and quantum clocks",
    "M": "Records, geometry and readout",
    "D": "Cosmological distances and elapsed time",
    "E": "Matter-wave interference",
    "F": "The arrow of time in a thermal bath",
    "G": "Global duration and local histories",
    "J": "Multimessenger observations and radio sources",
    "H": "Can one field govern clock rate and phase?",
    "K": "Beam focusing and scalar field excursions",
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


def citation(r):
    author = r["author"]
    for term, english in (
        ("田纳西大学数学系所载讲义", "Lecture notes hosted by the University of Tennessee, Department of Mathematics"),
        ("，标注 DESI DR2 来源", " (DESI DR2)"),
        ("，粒子数据组", " (Particle Data Group)"), (" 署名提交", " (submitter)"),
        ("、", ", "), (" 与 ", " and "), ("等", "et al."),
    ):
        author = author.replace(term, english)
    parts = [author]
    year = re.search(r"\b(?:19|20)[0-9]{2}", r["year"])
    if year:
        parts.append(year.group())
    if r["id"] in ("G24", "G25"):
        parts.append("revision bb0c1c9")
    if "未核实" in r["kind"]:
        parts.append("**Unverified lead. Excluded from evidential support.**")
    elif "预印本" in r["kind"] or "预印本" in r["year"]:
        parts.append("Preprint in archive")
    elif "未评审" in r["kind"]:
        parts.append("Unreviewed manuscript")
    elif "数据" in r["kind"] or r["id"] in ("G24", "G25"):
        parts.append("Data record")
    return " · ".join(parts)


def indexed():
    files = {}
    q = json.loads((E / "questions.json").read_text())
    rivals = json.loads((E / "competition.json").read_text())
    src = [json.loads(line) for line in (E / "sources.jsonl").read_text().splitlines()]
    reg = {v["id"]: v for v in src}
    cat = json.loads((ROOT / "appendix/catalog.json").read_text())
    lookup = {v["code"]: v for v in cat}
    titles = json.loads((ROOT / "appendix/titles.en.json").read_text())
    guide = json.loads((E / "register.en.json").read_text())
    paper = (ROOT / "paper/十八项假说的裁决.md").read_text()
    judgments = re.findall(r"^## (H\d{2})　", paper, flags=re.M)
    keys = [x["key"] for t in q for x in t["questions"]]
    assert len(src) == len(reg) and {s[0] for s in reg} == set(CATEGORIES)
    assert [v["id"] for v in q] == [f"H{i:02}" for i in range(1, 19)]
    assert set(judgments) == set(BRIDGES) == set(guide)
    assert len(keys) == len(rivals) == len(set(keys)) and set(rivals) == set(keys)
    assert len(lookup) == len(cat) == len({z["chapter"] for z in cat})
    assert set(lookup) == set(titles) and {c[0] for c in lookup} == set(CHAPTERS)
    assert all((ROOT / v["chapter"]).is_file() for v in cat)
    assert all(set(r["refs"]) <= set(reg) and r["pro"] and r["con"] and r["test"] for r in rivals.values())
    assert all(s["url"].startswith("https://") and s["location"] and s["support"] and s["limit"] for s in src)

    overview = [
        "# Hypotheses and evidence",
        f"[Home](../README.md) · [Current assessment](../STATUS.md) · [Research standards](../paper/README.md#evidence-standards)",
        f"Each of the {len(guide)} hypotheses opens into a set of questions. The {len(keys)} entries distinguish a supporting argument, a rival explanation and a test that can separate them. A possible test is a proposal unless a calculation or an observation is explicitly reported.",
        "## Research questions",
        "| ID | Question | Present assessment |\n|---|---|---|",
    ]
    for item in q:
        hid = item["id"]
        g = guide[hid]
        assert [v["key"] for v in item["questions"]] == list(g["questions"])
        overview[-1] += f"\n| [{hid}](claims/{hid}.md) | {g['title']} | {g['verdict']} |"
        page = [
            "[All hypotheses](../README.md) · [Current assessment](../../STATUS.md)",
            f"# {hid} · {g['title']}", f"**Assessment** · {g['verdict']}",
        ]
        if BRIDGES[hid]:
            sections = " · ".join(
                f"[{k} — {titles[k]}](../../{lookup[k]['chapter']})" for k in BRIDGES[hid])
            page += ["**Technical sections in the original manuscripts**", sections,
                     "A constraint on physical records or access to information alone cannot establish the presence of experience."]
        for key, text in g["questions"].items():
            assert all(text[v] for v in ("question", "support", "rival", "test"))
            links = " · ".join(f"[{k}](../sources/{k[0]}.md#{k.lower()})" for k in rivals[key]["refs"])
            page += [f"## {key} · {text['question']}", text["support"],
                     "**Competing explanation** · " + text["rival"],
                     "**Discriminating test** · " + text["test"], "Sources and context · " + links]
        page += ["## Removing the extra assumption", g["control"],
                 f"[Original assessment and detailed notes in Chinese]({ARCHIVE}/claims/{hid}.md)"]
        files[f"evidence/claims/{hid}.md"] = "\n\n".join(page)

    overview += ["## Source register",
                 f"{len(src)} entries include datasets, theory, reviews and research leads. Several entries can refer to the same observations. The count measures the size of the catalog. It cannot measure independent confirmation."]
    for code, name in CATEGORIES.items():
        refs = sorted((v for v in src if v["id"][0] == code), key=lambda x: x["id"])
        overview += [f"- [{code} · {name}](sources/{code}.md) · {len(refs)}"]
        group = ["[All hypotheses and sources](../README.md)", f"# {code} · {name}",
                 "The title opens the primary record. Hypothesis links identify where each source is discussed. The original Chinese notes give the precise location, scope of support and limits of each citation."]
        for r in refs:
            rid = r["id"]
            tags = " · ".join(f"[H{k}](../claims/H{k}.md)" for k in r["scope"].split())
            url = r["url"].replace("(", "%28").replace(")", "%29")
            title = r["title"].replace("[", r"\[").replace("]", r"\]")
            group += [f"## {rid}", f"**[{title}]({url})**", citation(r),
                      tags + f" · [Evidence notes]({ARCHIVE}/sources/{code}.md#{rid.lower()})"]
        files[f"evidence/sources/{code}.md"] = "\n\n".join(group)
    overview += ["## Source files",
                 "[English register](register.en.json) · [Index generator](../tools/index.py)",
                 "Original records in Chinese · [Questions](questions.json) · [Competing accounts](competition.json) · [Annotated sources](sources.jsonl)"]
    files["evidence/README.md"] = "\n\n".join(overview)

    toc = ["# Technical companion",
           "[English overview](../paper/README.md) · [Evidence](../evidence/README.md) · [Programs](../experiments/README.md) · [Offline editions](../readers/README.md)",
           f"The {len(cat)} entries below open the original mathematical manuscripts in Chinese. Each English title describes the question or calculation in that section. H.1 is a section, H01 is a hypothesis and study H belongs to the earlier paper. B.0 and B.7 index the introduction and worked example in the offline edition.",
           "## A short reading sequence",
           "Start with [additivity](M/3.md), identify the [extra physical assumption](H/2.md), then examine the [failed extrapolation](H/31.md), [revised model](H/33.md) and [removal test](H/35.md). For a separate route through the three-clock example, see [the physical setup](H/1.md), [integer bounds](H/23.md) and [limited access](H/29.md).",
           "## Browse by subject",
           "\n".join(f"- [{k} · {v}]({k}/README.md)" for k, v in CHAPTERS.items())]
    for k, heading in CHAPTERS.items():
        subs = [r for r in cat if r["code"].startswith(k + ".")]
        def section_list(prefix):
            return "\n".join(f"- [{v['code']} · {titles[v['code']]}]({v['chapter'][len(prefix):]})" for v in subs)
        files[f"appendix/{k}/README.md"] = "\n\n".join([
            "[Technical companion](../README.md) · [English overview](../../paper/README.md)",
            f"# {k} · {heading}", "Each title opens the original technical section in Chinese.",
            section_list(f"appendix/{k}/")])
        toc += [f"## {k} · {heading}", section_list("appendix/")]
    files["appendix/README.md"] = "\n\n".join(toc)
    for path, content in files.items():
        assert not re.search(r"[\u3400-\u9fff]", content), path
    return {ROOT/k: v.rstrip() + "\n" for k, v in files.items()}


def main(write=False):
    for path, content in indexed().items():
        if write:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(content)
        elif not path.is_file() or content != path.read_text():
            raise SystemExit(f"Stale index {path.relative_to(ROOT)}. Run python3 tools/index.py --write")
    print("Evidence and chapter indexes agree with source records.")


if __name__ == "__main__":
    main("--write" in sys.argv)

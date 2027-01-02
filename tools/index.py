"""Build the English research guides from the stable source identifiers."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
E = ROOT / "evidence"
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
    paper = (ROOT / "paper/assessments.md").read_text()
    judgments = re.findall(r"^## (H\d{2})\b", paper, flags=re.M)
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
        if hid in ("H07", "H08", "H16", "H17"):
            page.append("[Research note 1 · The clock-rate bound and its assumptions]"
                        "(../../research/01-clock-frontier.md)")
        if hid in ("H03", "H04", "H05", "H08", "H16", "H17"):
            page.append("[Research note 2 · Static histories, access and memory]"
                        "(../../research/02-shared-record.md)")
        if hid in ("H01", "H02", "H04", "H16", "H17"):
            page.append("[Research note 3 · What must a universe contain to have an inside?]"
                        "(../../research/03-whole-state.md)")
        if hid in ("H01", "H02", "H05", "H06", "H07", "H08", "H16", "H17"):
            page.append("[Research note 4 · Elementary changes and the direction of records]"
                        "(../../research/04-primitive-changes.md)")
        if hid in ("H02", "H04", "H05", "H16", "H17"):
            page.append("[Research note 5 · Internal arrows in a time-neutral universe]"
                        "(../../research/05-neutral-histories.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17"):
            page.append("[Research note 6 · Can the same law make space and a past?]"
                        "(../../research/06-space-and-records.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 7 · Repeated interactions and finite memory]"
                        "(../../research/07-recurrent-records.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 8 · What does a reliable past predict?]"
                        "(../../research/08-record-forecasts.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 9 · Direction and shared evidence]"
                        "(../../research/09-shared-past.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 10 · Reversible interactions on changing trees]"
                        "(../../research/10-moving-relations.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 11 · When can a universe rewrite a shared past?]"
                        "(../../research/11-record-window.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 12 · Can distant observers agree on the order of events?]"
                        "(../../research/12-overlap-order.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 13 · Can collisions make a clock and a common past?]"
                        "(../../research/13-collision-order.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 14 · Do observers need three dimensions?]"
                        "(../../research/14-observer-dimension.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 15 · Can expansion give observers a past?]"
                        "(../../research/15-relational-expansion.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 16 · Can a signal create the matter that records it?]"
                        "(../../research/16-capture-signals.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 17 · Can a universe fill itself with recorders?]"
                        "(../../research/17-history-volume.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 18 · Can distant survivors keep sharing news?]"
                        "(../../research/18-separating-groups.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H11", "H16", "H17", "H18"):
            page.append("[Research note 19 · Can an isolated world keep making memories?]"
                        "(../../research/19-renewing-records.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H11", "H16", "H17", "H18"):
            page.append("[Research note 20 · Does expanding space create information?]"
                        "(../../research/20-growing-space.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 21 · Can an expanding universe count its own degrees of freedom?]"
                        "(../../research/21-internal-standards.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 22 · Can the force that binds matter give it a common past?]"
                        "(../../research/22-shared-scattering.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H11", "H16", "H17", "H18"):
            page.append("[Research note 23 · Can matter learn the order of events without a prepared past?]"
                        "(../../research/23-ordered-memory.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 24 · Can expansion keep memories alive and distant observers in touch?]"
                        "(../../research/24-expansion-repair.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 25 · Can matter remember an event without choosing a direction of time?]"
                        "(../../research/25-reversible-archive.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 26 · Can a reversible universe give separate bodies a common past?]"
                        "(../../research/26-disjoint-records.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 27 · How much history can two parts of a universe share?]"
                        "(../../research/27-common-history.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 28 · Where could a common past come from if no beginning is specified?]"
                        "(../../research/28-shared-ancestry.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 29 · Can one encounter create two bodies and a memory in each?]"
                        "(../../research/29-loop-records.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 30 · Can the geometry that protects a record also carry fresh news?]"
                        "(../../research/30-geometry-and-news.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 31 · Can clocks agree on a direction without sharing a history?]"
                        "(../../research/31-internal-clocks.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 32 · Can two bodies remember the order in which they formed?]"
                        "(../../research/32-assembly-order.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 33 · Can the shape of space reveal a shared past?]"
                        "(../../research/33-contact-history.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 34 · Can a body remember an event after replacing every part?]"
                        "(../../research/34-renewed-bodies.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 35 · What kind of space can carry reversible copies?]"
                        "(../../research/35-copying-geometry.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 36 · How often can a new event leave two distant records?]"
                        "(../../research/36-shared-distance.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 37 · Can separate bodies recognize a common cause?]"
                        "(../../research/37-living-traces.md)")
        if hid in ("H02", "H04", "H05", "H07", "H08", "H16", "H17", "H18"):
            page.append("[Research note 38 · Can two moving boundaries remember a genuinely new event?]"
                        "(../../research/38-fresh-events.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 39 · Can matter write a shared record and keep it after separation?]"
                        "(../../research/39-after-separation.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 40 · Can a reversible world give its records a direction?]"
                        "(../../research/40-oriented-memory.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 41 · How can two routes carry the same history?]"
                        "(../../research/41-return-times.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 42 · Can two objects tell that they share a past?]"
                        "(../../research/42-twin-origins.md)")
        if hid in ("H01", "H02", "H04", "H05", "H07", "H08", "H16", "H17", "H18"):
            page.append("[Research note 43 · Can separate observers recognize a common quantum event?]"
                        "(../../research/43-shared-spin.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 44 · How often does matter acquire a new shared memory?]"
                        "(../../research/44-reliable-past.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 45 · Did the event write the records?]"
                        "(../../research/45-writing-and-repair.md)")
        if hid in ("H01", "H02", "H04", "H05", "H07", "H08", "H16", "H17", "H18"):
            page.append("[Research note 46 · Can three separate bodies tell when an event happened?]"
                        "(../../research/46-collision-order-and-evidence.md)")
        if hid in ("H01", "H02", "H04", "H05", "H08", "H16", "H17", "H18"):
            page.append("[Research note 47 · Can matter tell how old its records are?]"
                        "(../../research/47-age-and-order.md)")
        if hid in ("H01", "H02", "H04", "H05", "H07", "H08", "H16", "H17", "H18"):
            page.append("[Research note 48 · What must remain between two records of the same event?]"
                        "(../../research/48-between-the-records.md)")
        if hid in ("H01", "H02", "H04", "H05", "H07", "H08", "H16", "H17", "H18"):
            page.append("[Research note 49 · Can a reversible universe reuse yesterday’s records?]"
                        "(../../research/49-reusing-records.md)")
        if hid in ("H01", "H02", "H04", "H05", "H07", "H08", "H16", "H17", "H18"):
            page.append("[Research note 50 · Did the same events build all three records?]"
                        "(../../research/50-common-assembly.md)")
        if hid in ("H01", "H02", "H04", "H05", "H07", "H08", "H16", "H17", "H18"):
            page.append("[Research note 51 · Can a shared past keep growing?]"
                        "(../../research/51-local-pasts.md)")
        if hid in ("H01", "H02", "H04", "H05", "H07", "H08", "H16", "H17", "H18"):
            page.append("[Research note 52 · Two records or one message read twice?]"
                        "(../../research/52-returning-carriers.md)")
        if BRIDGES[hid]:
            sections = " · ".join(
                f"[{k} — {titles[k]}](../../{lookup[k]['chapter']})" for k in BRIDGES[hid])
            page += ["**Technical sections**", sections,
                     "A constraint on physical records or access to information alone cannot establish the presence of experience."]
        for key, text in g["questions"].items():
            assert all(text[v] for v in ("question", "support", "rival", "test"))
            links = " · ".join(f"[{k}](../sources/{k[0]}.md#{k.lower()})" for k in rivals[key]["refs"])
            page += [f"## {key} · {text['question']}", text["support"],
                     "**Competing explanation** · " + text["rival"],
                     "**Discriminating test** · " + text["test"], "Sources and context · " + links,
                     "<details>\n<summary>Full argument and proposed test</summary>\n\n"
                     + "**Case for the hypothesis** · " + rivals[key]["pro"]
                     + "\n\n**Alternative account** · " + rivals[key]["con"]
                     + "\n\n**Test** · " + rivals[key]["test"] + "\n\n</details>"]
        page += ["## Removing the extra assumption", g["control"],
                 "[Full assessments](../../paper/assessments.md) · [Question register](../questions.json)"]
        files[f"evidence/claims/{hid}.md"] = "\n\n".join(page)

    overview += ["## Source register",
                 f"{len(src)} entries include datasets, theory, reviews and research leads. Several entries can refer to the same observations. The count measures the size of the catalog. It cannot measure independent confirmation."]
    for code, name in CATEGORIES.items():
        refs = sorted((v for v in src if v["id"][0] == code), key=lambda x: x["id"])
        overview += [f"- [{code} · {name}](sources/{code}.md) · {len(refs)}"]
        group = ["[All hypotheses and sources](../README.md)", f"# {code} · {name}",
                 "The title opens the primary record. Hypothesis links identify where each source is discussed. Each note identifies the relevant passage, the claim it supports and its limits. The translations of these notes are provisional."]
        for r in refs:
            rid = r["id"]
            tags = " · ".join(f"[H{k}](../claims/H{k}.md)" for k in r["scope"].split())
            url = r["url"].replace("(", "%28").replace(")", "%29")
            title = r["title"].replace("[", r"\[").replace("]", r"\]")
            group += [f"## {rid}", f"**[{title}]({url})**", r["citation"],
                      tags, "**Location** · " + r["location"],
                      "**Supports** · " + r["support"], "**Limits** · " + r["limit"]]
        files[f"evidence/sources/{code}.md"] = "\n\n".join(group)
    overview += ["## Source files",
                 "[English register](register.en.json) · [Index generator](../tools/index.py)",
                 "Detailed records · [Questions](questions.json) · [Competing accounts](competition.json) · [Annotated sources](sources.jsonl)"]
    files["evidence/README.md"] = "\n\n".join(overview)

    toc = ["# Technical companion",
           "[English overview](../paper/README.md) · [Evidence](../evidence/README.md) · [Programs](../experiments/README.md) · [Offline editions](../readers/README.md)",
           f"The {len(cat)} entries below open the full mathematical sections in English. The [edition notes](../EDITION.md) explain the translation checks and limitations. H.1 is a section, H01 is a hypothesis and study H belongs to the earlier paper. B.0 and B.7 index the introduction and worked example in the offline edition.",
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
            f"# {k} · {heading}", "Each title opens the corresponding derivation, calculation or test in English.",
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

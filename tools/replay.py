"""Recompute selected research results in a disposable isolated copy. No downloads."""
import csv
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from time import monotonic

ROOT = Path(__file__).resolve().parents[1]
if not __debug__:
    raise SystemExit("This replay requires assertions. Remove -O and PYTHONOPTIMIZE.")

def rows(file):
    with file.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def run(folder, stem):
    started = monotonic()
    res = subprocess.run([sys.executable, "-B", stem+".py"], cwd=folder, check=True,
        stdout=subprocess.PIPE, text=True, env={**os.environ,"OPENBLAS_NUM_THREADS":"1",
        "OMP_NUM_THREADS":"1", "VECLIB_MAXIMUM_THREADS":"1","PYTHONHASHSEED":"0"})
    print("  {:22s} {:.2f}s".format(stem, monotonic()-started),flush=True)
    return res.stdout

def midpoint(s):
    return float(s.lstrip("[").split()[0])

def main(tmp):
    base = ROOT/"experiments"
    copy = tmp/"models"
    copy.mkdir()
    for file in base.glob("*.py"):
        shutil.copyfile(file,copy/file.name)
    for f in ("bao_mean.txt","bao_cov.txt","bao_table4.csv","beam_menu.json","beam_matter.json","beam_limit.json"):
        shutil.copyfile(base/f,copy/f)

    def model(code):
        out=run(copy,code)
        (copy/(code+".json")).write_text(out)
        return json.loads(out)

    shutil.copyfile(base/"monz_five.json", copy/"monz_five.json")
    returns = model("returning_carriers")
    assert returns == json.loads((base / "returning_carriers.json").read_text())
    print("Research note 52 | replacement, return cycles and delayed records reproduced")
    local = model("local_pasts")
    assert local == json.loads((base / "local_pasts.json").read_text())
    print("Research note 51 | separate pairs, retained reports and fresh arrivals reproduced")
    assembly_law = model("common_assembly")
    assert assembly_law == json.loads((base / "common_assembly.json").read_text())
    print("Research note 50 | trajectories, interventions and hidden reversals reproduced")
    reuse = model("reuse_records")
    assert reuse == json.loads((base / "reuse_records.json").read_text())
    print("Research note 49 | carrier histories, controller limits and two bases reproduced")
    bridge = model("between_records")
    assert bridge == json.loads((base / "between_records.json").read_text())
    print("Research note 48 | separating regions, ordered intervals and extra cuts reproduced")
    age = model("age_order")
    assert age == json.loads((base / "age_order.json").read_text())
    print("Research note 47 | dating visits, frozen labels and moving records reproduced")
    turns = model("collision_evidence")
    assert turns == json.loads((base / "collision_evidence.json").read_text())
    print("Research note 46 | stationary encounters, three records and order tests reproduced")
    repair = model("writing_repair")
    assert repair == json.loads((base / "writing_repair.json").read_text())
    print("Research note 45 | passive contact, material assembly and repair after isolation reproduced")
    shared = model("shared_renewal")
    assert shared == json.loads((base / "shared_renewal.json").read_text())
    print("Research note 44 | independent reports, reversible matches and ages of records reproduced")
    spin = model("shared_spin")
    assert spin == json.loads((base / "shared_spin.json").read_text())
    print("Research note 43 | disjoint spin measurements and recognition histories reproduced")
    twins = model("twin_origins")
    assert twins == json.loads((base / "twin_origins.json").read_text())
    print("Research note 42 | reversible assembly, shared origins and reverse encounters reproduced")
    routes = model("return_times")
    assert routes == json.loads((base / "return_times.json").read_text())
    print("Research note 41 | return times, independent relays and counterfactual records reproduced")
    oriented = model("oriented_memory")
    assert oriented == json.loads((base / "oriented_memory.json").read_text())
    print("Research note 40 | time orientation, repair and common origin reproduced")
    separated = model("after_separation")
    assert separated == json.loads((base / "after_separation.json").read_text())
    print("Research note 39 | stationary contact, release, distance and memory reproduced")
    memory = model("event_memory")
    assert memory == json.loads((base / "event_memory.json").read_text())
    print("Research note 38 | innovation bounds, kinetic reversal and two-event histories reproduced")
    traces = model("living_traces")
    assert traces == json.loads((base / "living_traces.json").read_text())
    print("Research note 37 | cluster dynamics, local flags and origin bounds reproduced")
    distance = model("shared_distance")
    assert distance == json.loads((base / "shared_distance.json").read_text())
    print("Research note 36 | collision law, separated records, damage and handoff order reproduced")
    geometry = model("copying_geometry")
    assert geometry == json.loads((base / "copying_geometry.json").read_text())
    print("Research note 35 | graph classification, currents, cubic sweeps and chronology reproduced")
    renewal = model("renewed_bodies")
    assert renewal == json.loads((base / "renewed_bodies.json").read_text())
    print("Research note 34 | marked balance, origins, turnover and lifetime limits reproduced")
    histories = model("contact_history")
    assert histories == json.loads((base / "contact_history.json").read_text())
    print("Research note 33 | isolated trees, shared events, transition and local evidence reproduced")
    assembly = model("assembly_order")
    assert assembly == json.loads((base / "assembly_order.json").read_text())
    print("Research note 32 | paired assembly, event order, kinetic reversals and origin reproduced")
    hands = model("internal_clocks")
    assert hands == json.loads((base / "internal_clocks.json").read_text())
    print("Research note 31 | active currents, collective motion, history and prediction reproduced")
    news = model("geometry_news")
    assert news == json.loads((base / "geometry_news.json").read_text())
    print("Research note 30 | random geometry, disjoint readers, event rates and reversible routing reproduced")
    loops = model("loop_records")
    assert loops == json.loads((base / "loop_records.json").read_text())
    print("Research note 29 | signed cuts, selection, thermal repair and correlated damage reproduced")
    ancestry = model("shared_ancestry")
    assert ancestry == json.loads((base / "shared_ancestry.json").read_text())
    print("Research note 28 | common ancestry, anonymous records, reversible transfer and loop rival reproduced")
    history = model("common_history")
    assert history == json.loads((base / "common_history.json").read_text())
    print("Research note 27 | wall histories, mirror interventions and spectral example reproduced")
    disjoint = model("disjoint_records")
    ref = json.loads((base / "disjoint_records.json").read_text())
    window = disjoint["limits"].pop("window")
    target = ref["limits"].pop("window")
    assert all(abs(x-y) < 1e-14 for x,y in zip(window,target,strict=True)) and disjoint == ref
    print("Research note 26 | separate transfers, controls, conditional independence and provenance reproduced")
    archive = model("reversible_archive")
    assert archive == json.loads((base / "reversible_archive.json").read_text())
    print("Research note 25 | two-way decoding, binding, blind responses and protected reading reproduced")
    repair = model("expansion_repair")
    archived = json.loads((base / "expansion_repair.json").read_text())
    for trial, ref in zip(repair.pop("optics"), archived.pop("optics"), strict=True):
        assert trial["f"] == ref["f"]
        for row, saved in zip(trial["grids"], ref["grids"], strict=True):
            assert row[0] == saved[0] and all(abs(a-b) < 1e-9 for a,b in zip(row[1:], saved[1:], strict=True))
    assert abs(repair["damage"].pop("least_excess_nats")-archived["damage"].pop("least_excess_nats")) < 2e-7
    assert repair == archived
    print("Research note 24 | random losses, turnover, heat and diffraction budgets reproduced")
    order = model("ordered_memory")
    assert order == json.loads((base / "ordered_memory.json").read_text())
    print("Research note 23 | exhaustive collisions, field histories and paired routes reproduced")
    scattering = model("shared_scattering")
    saved = json.loads((base / "shared_scattering.json").read_text())
    def compare_fields(x, y):
        if isinstance(y, dict):
            assert x.keys() == y.keys()
            for key in y:
                compare_fields(x[key], y[key])
        elif isinstance(y, list):
            assert len(x) == len(y)
            for xx, yy in zip(x, y):
                compare_fields(xx, yy)
        elif isinstance(y, float):
            assert abs(x-y) < 2e-7, (x, y)
        else:
            assert x == y
    compare_fields(scattering.pop("field"), saved.pop("field"))
    assert scattering == saved
    print("Research note 22 | pulse records, field evolution and reversed encounters reproduced")
    standards = model("internal_standards")
    assert standards == json.loads((base / "internal_standards.json").read_text())
    print("Research note 21 | relational histories, occupation coding and internal references reproduced")
    growing = model("growing_space")
    assert growing == json.loads((base / "growing_space.json").read_text())
    print("Research note 20 | reversible growth, separated ports and selective returns reproduced")
    renewal = model("renewing_records")
    assert renewal == json.loads((base / "renewing_records.json").read_text())
    print("Research note 19 | finite transcripts, intervention controls and quantum returns reproduced")
    groups = model("separating_groups")
    assert groups == json.loads((base / "separating_groups.json").read_text())
    print("Research note 18 | both arms of 768 histories, certificates and two phase protocols reproduced")
    history = model("history_volume")
    assert history == json.loads((base / "history_volume.json").read_text())
    print("Research note 17 | energy grids and 256 histories with two integration settings reproduced")
    capture = model("expansion_signals")
    def check_capture(a, b, tol=0.):
        if isinstance(a, dict):
            assert a.keys() == b.keys()
            for key in a:
                check_capture(a[key], b[key], 2e-6 if key in ("packets", "controls") else tol)
        elif isinstance(a, list):
            assert len(a) == len(b)
            for row, reference in zip(a, b):
                check_capture(row, reference, tol)
        elif isinstance(a, float) and tol:
            assert abs(a-b) <= tol, (a, b)
        else:
            assert a == b, (a, b)
    check_capture(json.loads((base / "expansion_signals.json").read_text()), capture)
    print("Research note 16 | controlled density, capture, path controls and mixed histories reproduced")
    expansion = model("relational_expansion")
    expected = json.loads((base / "relational_expansion.json").read_text())
    assert expansion.keys() == expected.keys()
    for key in expected:
        assert len(expansion[key]) == len(expected[key])
        for old, new in zip(expected[key], expansion[key]):
            if key == "readers":
                for field in ("lower", "upper", "peak_pair_energy", "second_method_error"):
                    assert abs(old.pop(field)-new.pop(field)) < 2e-8, (key, field)
            assert old == new, (key, old, new)
    print("Research note 15 | history weights, prepared signals and competing orbital shifts reproduced")
    dimensions = model("observer_dimension")
    assert dimensions == json.loads((base / "observer_dimension.json").read_text())
    print("Research note 14 | exterior signals, long drives and internal records reproduced")
    collisions = model("collision_order")
    assert collisions == json.loads((base / "collision_order.json").read_text())
    print("Research note 13 | collision order, winding times, record phases and interventions reproduced")
    overlap = model("overlap_order")
    assert overlap == json.loads((base / "overlap_order.json").read_text())
    print("Research note 12 | pulse overlap, orientation, clock conflicts and fresh writes reproduced")
    window = model("record_window")
    assert window == json.loads((base / "record_window.json").read_text())
    print("Research note 11 | reversible contacts, clock positions and writing limits reproduced")
    moving = model("moving_relations")
    assert moving == json.loads((base / "moving_relations.json").read_text())
    print("Research note 10 | tree moves, sign maps, transient response and late memory reproduced")
    readers = model("shared_past")
    assert readers == json.loads((base / "shared_past.json").read_text())
    print("Research note 9 | two-qubit orbit, optimal local readouts and changed access reproduced")
    forecasts = model("record_forecasts")
    assert forecasts == json.loads((base / "record_forecasts.json").read_text())
    print("Research note 8 | link memory, orbit selection and conditional forecasts reproduced")
    recurrent = model("recurrent_records")
    assert recurrent == json.loads((base / "recurrent_records.json").read_text())
    print("Research note 7 | closed dynamics, counts and exhaustive four-cell census reproduced")
    spaces = model("space_records")
    assert spaces == json.loads((base / "space_records.json").read_text())
    print("Research note 6 | move triples, gate challenges and boundary comparisons reproduced")
    histories = model("neutral_histories")
    assert histories == json.loads((base / "neutral_histories.json").read_text())
    print("Research note 5 | history sums, tape controls and figure data reproduced")
    primitive = model("primitive_changes")
    assert primitive == json.loads((base / "primitive_changes.json").read_text())
    print("Research note 4 | graph inversion, memory slopes and ion comparison reproduced")

    whole = model("whole_state")
    assert whole == json.loads((base / "whole_state.json").read_text())
    print("Research note 3 | spectra, transfer and scrambled-basis reconstructions reproduced")

    shared = model("shared_record")
    assert shared == json.loads((base / "shared_record.json").read_text())
    print("Research note 2 | classical subsets, static histories and memory routes reproduced")

    frontier = model("clock_frontier")
    saved = json.loads((base / "clock_frontier.json").read_text())
    assert frontier == saved, "Clock bounds differ from the archived enclosures"
    print("Research note 1 | seven clock bounds and remote preparations reproduced")

    old=model("arc_bao")
    late=model("arc_late")["fit"][0]
    assert 27.11 < old[0]["distance"] < 27.12 and old[1]["distance"] > 24
    assert abs(late["dist"]-3.20070011)<1e-7 and late["worst_delta"]<2.25e-6
    assert late["dist_upper"] < 4.58542
    print("H.31–33  rejection and deletion test reproduced")

    proof=model("arc_cert")
    saved=json.loads((base/"arc_cert.json").read_text())
    assert len(saved)==len(proof)==7
    for row,ref in zip(proof,saved):
        for field in ("q","h","degree","common","denominator","floor","ceil","sum_of_squares"):
            assert row[field]==ref[field],(field,row["q"])
    big=next(x for x in proof if x["q"]==509)
    assert midpoint(big["trace_low"])>.549040981 and midpoint(big["trace_high"])<.549040984
    assert midpoint(big["pure_phase_TV_upper"])<.001362
    w=model("arc_window")
    assert w["m"]==508 and 6.8271e-35<midpoint(w["windows"][0]["lo"])<6.8272e-35
    assert midpoint(w["windows"][0]["hi"])<6.8272e-35
    if "--peaks" in sys.argv:
        peaks=model("arc_peak")
        assert midpoint(peaks["minus"]["upper"])<3.886
        assert midpoint(peaks["plus"])>13.8236
    print("H.23, H.29  integer decision bounds and short aperture reproduced")

    foc=model("beam_focus_cert")
    assert foc["counts"][".02"]==34 and all(midpoint(x)>0 for x in foc["pair"])
    scan=model("beam_hidden")
    h=model("beam_hidden_cert")["bounds"]
    saved=json.loads((base/"beam_hidden.json").read_text())
    assert len(h)==len(saved)==len(scan)==163
    for lo,ref,actual in zip(h,saved,scan):
        assert lo[0]==ref["index"]==actual["index"]
        assert midpoint(lo[2])<ref["d"]<midpoint(lo[3]) and min(lo[4:])>0
    print("K.11, K.13c  Gaussian threshold and all 163 optical bounds reproduced")
    cost=model("beam_cert")["main"]
    dust=model("beam_dust_cert")
    limit=model("beam_limit_cert")
    assert .8959167626<midpoint(cost["lower"])<=midpoint(cost["upper"])<.8959167637
    m=next(x for x in dust if float(x["m"])==.00034)
    assert .22129354<midpoint(m["lower"])<=midpoint(m["upper"])<.22129355
    assert abs(midpoint(limit["mu_scale"])-360.52327)<.00001
    print("K.21–29  input schedules recertified, no refit of schedules")

    for section,files in [("t-three-times",["clock","finite"]),("s-time-reports",["one_clock"])]:
        src=ROOT/"paper"/section
        dst=tmp/section
        dst.mkdir()
        for f in src.glob("*.py"):
            shutil.copyfile(f,dst/f.name)
        if (src/"data").is_dir():
            shutil.copytree(src/"data",dst/"data")
        for stem in files:
            run(dst,stem)
        if section=="s-time-reports":
            expected=rows(src/"results/monotone.csv")
            found=rows(dst/"results/monotone.csv")
            cols=["version","sign","percent","rating_error","n","conflicts","max_kept","min_outside"]
            assert len(found)==len(expected)>0
            for a,b in zip(found,expected):
                assert all(a[k]==b[k] for k in cols)
        else:
            for name in ("levels","decision","paired_finite"):
                a=rows(src/"results"/(name+".csv"))
                b=rows(dst/"results"/(name+".csv"))
                assert len(a)==len(b)>0
                for x,y in zip(a,b):
                    assert x.keys()==y.keys()
                    for k,v in x.items():
                        if v!=y[k]:
                            assert math.isclose(float(v),float(y[k]),abs_tol=1e-10,rel_tol=1e-9),(name,k,v,y[k])
        label = "Study S" if section == "s-time-reports" else "Study T"
        print(label, "archived comparisons agree")

if __name__=="__main__":
    with tempfile.TemporaryDirectory() as d:
        main(Path(d))
    print("Selected core replays passed. This is not an external replication.")

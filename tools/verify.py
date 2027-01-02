"""Offline structural checks and three independent checks of the stored numbers."""
import ast
import csv
from fractions import Fraction
from itertools import combinations
import json
from math import isclose, sqrt
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

import record_figure
import history_figure
import space_figure
import window_figure
import orientation_figure
import collision_figure
import dimension_figure
import expansion_figure
import capture_figure
import volume_figure
import separation_figure
import returning_carriers_figure
import local_pasts_figure
import common_assembly_figure
import reuse_records_figure
import between_records_figure
import age_order_figure
import collision_evidence_figure
import writing_repair_figure
import shared_renewal_figure
import shared_spin_figure
import twin_origin_figure
import return_time_figure
import phase_memory_figure
import separation_memory_figure
import event_figure
import trace_figure
import distance_figure
import copying_figure
import renewal_body_figure
import contact_figure
import assembly_figure
import hands_figure
import news_figure
import loop_figure
import ancestry_figure
import common_figure
import disjoint_figure
import archive_figure
import repair_figure
import order_figure
import scattering_figure
import standards_figure
import growth_figure
import renewal_figure
import relations_figure
import past_figure
import forecast_figure
import recurrent_figure
import clock_figure
import figure
import index
import edition
import inputs

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"
if not __debug__:
    raise SystemExit("Remove -O and PYTHONOPTIMIZE. Checks require assertions.")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def documents():
    missing = []
    links = 0
    sources = {json.loads(s)["id"].lower()
               for s in (ROOT / "evidence/sources.jsonl").read_text().splitlines()}
    allowed_absent = {v["path"] for v in inputs.manifest() if v["mode"] != "included"}
    for p in ROOT.rglob("*"):
        if any(k in {".git", "dist", ".venv", "__pycache__"} for k in p.relative_to(ROOT).parts):
            continue
        if p.is_symlink():
            raise ValueError(f"Unexpected symlink: {p}")
        if not p.is_file():
            continue
        if p.suffix == ".json":
            read(p)
        elif p.suffix == ".py":
            ast.parse(p.read_text(), filename=str(p))
        elif p.suffix == ".md":
            text = re.sub(r"\$\$.*?\$\$|```.*?```|`[^`\n]*`", "", p.read_text(), flags=re.S)
            for raw in re.findall(r"\]\(([^)\n]+)\)", text):
                url = urlsplit(raw)
                if url.scheme or url.netloc:
                    continue
                target = (p.parent / unquote(url.path)).resolve() if url.path else p
                links += 1
                if not target.is_relative_to(ROOT):
                    missing.append((p.relative_to(ROOT), raw))
                elif not target.exists() and str(target.relative_to(ROOT)) not in allowed_absent:
                    missing.append((p.relative_to(ROOT), raw))
                elif url.fragment and target.parent == ROOT / "evidence/sources":
                    assert url.fragment in sources and url.fragment[0] == target.stem.lower(), raw
    if missing:
        raise SystemExit("\n".join(f"Missing link in {p}: {s}" for p, s in missing))
    print(f"Checked {links} internal Markdown paths and source anchors.")
    assert figure.render() == figure.OUT.read_text(), "Regenerate with python3 tools/figure.py"
    assert returning_carriers_figure.render() == returning_carriers_figure.OUT.read_text(), "Run python3 tools/returning_carriers_figure.py"
    assert local_pasts_figure.render() == local_pasts_figure.OUT.read_text(), "Run python3 tools/local_pasts_figure.py"
    assert common_assembly_figure.render() == common_assembly_figure.OUT.read_text(), "Run python3 tools/common_assembly_figure.py"
    assert reuse_records_figure.render() == reuse_records_figure.OUT.read_text(), "Run python3 tools/reuse_records_figure.py"
    assert between_records_figure.render() == between_records_figure.OUT.read_text(), "Run python3 tools/between_records_figure.py"
    assert age_order_figure.render() == age_order_figure.OUT.read_text(), "Run python3 tools/age_order_figure.py"
    assert collision_evidence_figure.render() == collision_evidence_figure.OUT.read_text(), "Run python3 tools/collision_evidence_figure.py"
    assert writing_repair_figure.render() == writing_repair_figure.OUT.read_text(), "Run python3 tools/writing_repair_figure.py"
    assert shared_renewal_figure.render() == shared_renewal_figure.OUT.read_text(), "Run python3 tools/shared_renewal_figure.py"
    assert shared_spin_figure.render() == shared_spin_figure.OUT.read_text(), "Run python3 tools/shared_spin_figure.py"
    assert twin_origin_figure.render() == twin_origin_figure.OUT.read_text(), "Run python3 tools/twin_origin_figure.py"
    assert return_time_figure.render() == return_time_figure.OUT.read_text(), "Run python3 tools/return_time_figure.py"
    assert phase_memory_figure.render() == phase_memory_figure.OUT.read_text(), "Run python3 tools/phase_memory_figure.py"
    assert separation_memory_figure.render() == separation_memory_figure.OUT.read_text(), "Run python3 tools/separation_memory_figure.py"
    assert event_figure.render() == event_figure.OUT.read_text(), "Run python3 tools/event_figure.py"
    assert trace_figure.render() == trace_figure.OUT.read_text(), "Run python3 tools/trace_figure.py"
    assert distance_figure.render() == distance_figure.OUT.read_text(), "Run python3 tools/distance_figure.py"
    assert copying_figure.render() == copying_figure.OUT.read_text(), "Run python3 tools/copying_figure.py"
    assert renewal_body_figure.render() == renewal_body_figure.OUT.read_text(), "Run python3 tools/renewal_body_figure.py"
    assert contact_figure.render() == contact_figure.OUT.read_text(), "Run python3 tools/contact_figure.py"
    assert assembly_figure.render() == assembly_figure.OUT.read_text(), "Run python3 tools/assembly_figure.py"
    assert hands_figure.render() == hands_figure.OUT.read_text(), "Run python3 tools/hands_figure.py"
    assert news_figure.render() == news_figure.OUT.read_text(), "Run python3 tools/news_figure.py"
    assert loop_figure.render() == loop_figure.OUT.read_text(), "Run python3 tools/loop_figure.py"
    assert ancestry_figure.render() == ancestry_figure.OUT.read_text(), "Run python3 tools/ancestry_figure.py"
    assert common_figure.render() == common_figure.OUT.read_text(), "Run python3 tools/common_figure.py"
    assert disjoint_figure.render() == disjoint_figure.OUT.read_text(), "Run python3 tools/disjoint_figure.py"
    assert archive_figure.render() == archive_figure.OUT.read_text(), "Run python3 tools/archive_figure.py"
    assert repair_figure.render() == repair_figure.OUT.read_text(), "Run python3 tools/repair_figure.py"
    assert order_figure.render() == order_figure.OUT.read_text(), "Run python3 tools/order_figure.py"
    assert scattering_figure.render() == scattering_figure.OUT.read_text(), "Run python3 tools/scattering_figure.py"
    assert standards_figure.render() == standards_figure.OUT.read_text(), "Run python3 tools/standards_figure.py"
    assert growth_figure.render() == growth_figure.OUT.read_text(), "Run python3 tools/growth_figure.py"
    assert renewal_figure.render() == renewal_figure.OUT.read_text(), "Run python3 tools/renewal_figure.py"
    assert separation_figure.render() == separation_figure.OUT.read_text(), "Run python3 tools/separation_figure.py"
    assert volume_figure.render() == volume_figure.OUT.read_text(), "Run python3 tools/volume_figure.py"
    assert capture_figure.render() == capture_figure.OUT.read_text(), 'Run python3 tools/capture_figure.py'
    assert expansion_figure.render() == expansion_figure.OUT.read_text(), "Run python3 tools/expansion_figure.py"
    assert dimension_figure.render() == dimension_figure.OUT.read_text(), "Run python3 tools/dimension_figure.py"
    assert collision_figure.render() == collision_figure.OUT.read_text(), "Run python3 tools/collision_figure.py"
    assert orientation_figure.render() == orientation_figure.OUT.read_text(), "Run python3 tools/orientation_figure.py"
    assert window_figure.render() == window_figure.OUT.read_text(), "Run python3 tools/window_figure.py"
    assert relations_figure.render() == relations_figure.OUT.read_text(), "Run python3 tools/relations_figure.py"
    assert past_figure.render() == past_figure.OUT.read_text(), "Run python3 tools/past_figure.py"
    assert forecast_figure.render() == forecast_figure.OUT.read_text(), "Run python3 tools/forecast_figure.py"
    assert recurrent_figure.render() == recurrent_figure.OUT.read_text(), "Run python3 tools/recurrent_figure.py"
    assert space_figure.render() == space_figure.OUT.read_text(), "Run python3 tools/space_figure.py"
    assert history_figure.render() == history_figure.OUT.read_text(), "Run python3 tools/history_figure.py"
    assert record_figure.render() == record_figure.OUT.read_text(), "Run python3 tools/record_figure.py"
    assert clock_figure.render() == clock_figure.OUT.read_text(), "Run python3 tools/clock_figure.py"
    for v in inputs.manifest():
        path = ROOT / v["path"]
        if v["mode"] == "included" or path.exists():
            inputs.verify(path, v)


def bao():
    means = [l.split() for l in (EXP / "bao_mean.txt").read_text().splitlines()
             if l.strip() and not l.startswith("#")]
    cov = [list(map(float, l.split())) for l in (EXP / "bao_cov.txt").read_text().splitlines() if l]
    assert len(means) == len(cov) == 13 and all(len(row) == 13 for row in cov)
    assert all(cov[i][j] == cov[j][i] for i, j in combinations(range(1, 7), 2))
    assert all(cov[i][j] == 0 for i, j in combinations(range(1, 7), 2)
               if (i-1)//2 != (j-1)//2)
    ref = read(EXP / "arc_bao.json")[0]
    total = 0
    assert len(ref["entries"]) == 3
    for i, row in enumerate(ref["entries"]):
        u, v = 2*i+1, 2*i+2
        z = float(means[u][0])
        assert z == float(means[v][0]) == row["z"]
        assert (means[u][2], means[v][2]) == ("DM_over_rs", "DH_over_rs")
        dm, dh = float(means[u][1]), float(means[v][1])
        f = z*(1+z)*(1-sqrt(3)/8000-9/(32*10**6*z))
        score = (f*dh-dm)/sqrt(cov[u][u] + f*f*cov[v][v] - 2*f*cov[u][v])
        for key, val in (("min_ratio", f), ("point_ratio", dm/dh), ("score", score)):
            assert isclose(val, row[key], rel_tol=1e-11), key
        total += max(score, 0)**2
    assert isclose(sqrt(total), ref["distance"], rel_tol=1e-11)
    assert 27.1147 < sqrt(total) < 27.1149 and 3.5484 < ref["radius"] < 3.5485
    print(f"H.31 | Gaussian distance {sqrt(total):.6f} > 95% radius {ref['radius']:.6f}")


def decision():
    r, = [x for x in read(EXP / "arc_cert.json") if (x["h"], x["q"]) == (2, 509)]
    n = int(r["denominator"])
    err = 6 * sqrt(508 / n)
    low = int(r["floor"]) / n**3 - err
    high = int(r["ceil"]) / n**3 + err
    tv = sqrt(2 * int(r["sum_of_squares"]) / n**6) / 2 + err
    assert .549040981 < low <= high < .549040984 and 0 < tv < .001362
    print(f"H.23 | joint {(1+low)/2:.8f} vs phase-only < 0.500681 (equal priors)")


def monotone():
    s = ROOT / "paper/s-time-reports"
    with (s / "data/time_data.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))[1:]
    data = {i: (Fraction(r[1]), Fraction(r[0])/Fraction(r[2]))
            for i, r in enumerate(rows, 1) if "NaN" not in r[:2]}
    assert len(data) == 43

    def retained(name, sign):
        with (s / "results" / f"{name}.csv").open(newline="") as handle:
            return [r for r in csv.DictReader(handle) if r["version"] == "all"
                    and int(r["sign"]) == sign and int(r["percent"]) == 20
                    and Fraction(r["rating_error"]) == 1]

    for sign, optimum in ((-1, 27), (1, 23)):
        bounds = {i: (sign*x-1, sign*x+1, 4*y/5, 6*y/5) for i, (x, y) in data.items()}
        groups = [list(map(int, r["rows"].split())) for r in retained("dual", sign)]
        assert sorted(n for group in groups for n in group) == sorted(data)
        for group in groups:
            for i, j in combinations(group, 2):
                a, b = bounds[i], bounds[j]
                assert (a[1] < b[0] and a[2] > b[3]) or (b[1] < a[0] and b[2] > a[3])
        chain = retained("primal", sign)
        assert len(groups) == len(chain) == len({r["row"] for r in chain}) == optimum
        last = (float("-inf"), float("-inf"))
        for i, r in enumerate(chain):
            assert i == int(r["position"])
            l, h, lo, hi = bounds[int(r["row"])]
            x, y = Fraction(r["oriented_speed"]), Fraction(r["ratio"])
            assert l <= x <= h and lo <= y <= hi and x >= last[0] and y >= last[1]
            last = (x, y)
    print("S | exact rational witnesses, ±20% and ±1 point: 27/43 or 23/43")


def clock_frontier():
    result = read(EXP / "clock_frontier.json")
    assert result["bits"] == 128 and result["half_circle_bins"] == 8192
    assert result["curvature_checks"] == 175 and len(result["bounds"]) == 7
    nominal, = [v for v in result["bounds"] if
                (v["d"], v["b"], v["contrast"], v["retention"]) == (4, "0.5", "0.4", "0.4")]
    for v in result["bounds"]:
        s2 = float(v["contrast"])**2/(1-float(v["retention"])**2)
        assert s2 < (1-float(v["b"]))**2
        assert abs((1-s2)**(1/(2*v["d"]))-v["previous"]) < 5.1e-9
        assert 0 < v["upper"]-v["lower"] < 1e-6
    assert nominal["lower"] == 0.95688891 and nominal["upper"] == 0.95688894
    assert nominal["upper"] < 0.965 < nominal["previous"]
    gap = 1-(0.5**0.25+1.5**0.25)/2
    assert abs(result["steering"]["branch_gap"]-gap) < 5.1e-10
    print("Research note 1 | stored clock interval and remote branch gap checked")


def shared_record():
    result = read(EXP / "shared_record.json")
    c, q = Fraction(3, 5), Fraction(7, 10)
    residual = Fraction(4, 5)
    assert c**2 + residual**2 == 1
    eta = q * residual
    assert result["early"] == float(c) and result["late"] == float(eta)
    assert q < sqrt(3)-1 and eta < Fraction(2, 3)
    assert isclose(result["pair_construction_limit"], (sqrt(3)-1)*float(residual))
    assert isclose(result["common_limit"], float(residual*2/3))
    assert eta - residual*2/3 == Fraction(2, 75)
    witness = c*c + 3*residual*eta/2
    assert result["witness"] == float(witness) > result["witness_limit"] == 1
    assert result["subsets_of_three"] == 4 and result["static_policy_checks"] == 8*3**2
    assert result["report_correlations"] == [0.98, 0.98, -0.98, 0.98]
    assert c*c + 3*residual*eta*Fraction(49, 50)/2 == Fraction(101856, 100000)
    print("Research note 2 | witness, subset thresholds and memory contrasts checked")


def whole_state():
    from math import tanh
    result = read(EXP / "whole_state.json")
    subset_sums = sorted(sum(t) for r in range(4) for t in combinations((2, 3, 4), r))
    assert result["spectrum"] == subset_sums and len(set(subset_sums)) == 8
    m = result["models"]
    assert [m[k]["edges"] for k in ("isolated", "diagonal", "transfer")] == [0, 2, 2]
    assert m["isolated"]["endpoint_change"] == m["diagonal"]["endpoint_change"] == 0
    assert m["diagonal"]["endpoint_singular_values"] == [0, 0, 0]
    assert m["transfer"]["endpoint_singular_values"] == [1, 0, 0]
    gain = (tanh(1)+2*tanh(1.5)+tanh(2))/4
    assert abs(gain-m["transfer"]["endpoint_change"]) < 5.1e-11
    lo, hi = result["reference_gaps"]
    assert lo == [2, 3, 4] and hi == [3, 4, 5]
    assert Fraction(lo[-1], lo[0]) != Fraction(hi[-1], hi[0])
    assert result["expanded_dimension"] == 8**2-1 and result["mixed_basis_cases"] == 12
    print("Research note 3 | spectrum, transfer and reference dependence checked")


def primitive_changes():
    from hashlib import sha256
    from math import log, pi
    raw = (EXP / "monz_five.json").read_bytes()
    assert sha256(raw).hexdigest() == "0688c9bcbeaa192222fa812041ea46e4cbb6dcf77861146b4a0b2c4d61a27e94"
    data = json.loads(raw)
    result = read(EXP / "primitive_changes.json")
    for name in ("path", "weighted_star", "complete"):
        assert result["graphs"][name] == {"symmetry_dimension": 12, "recovered": True}
    assert result["graphs"]["triangle"] == {"symmetry_dimension": 36, "recovered": False}
    r = result["records"]
    assert abs(r["weighted_perfect_length"]-pi*sqrt(1+4+9)/4) < 5.1e-11
    assert r["four_to_one_ratios"] == [4, 2, 1]
    assert abs(r["readout_success"]-(2+sqrt(3))/4) < 5.1e-11
    assert r["contrast_slopes"] == [0.5]*3+[-1]
    assert abs(r["total_correlation_slope"]-sqrt(3)*log(3)/4) < 5.1e-11
    assert [v["sd_shift"] for v in result["ions"]] == [0, 3]
    for case in result["ions"]:
        def lower(key):
            return Fraction(data[key])-case["sd_shift"]*Fraction(data[key+"_sd"])
        a, b = lower("agreement"), lower("coherence")
        bound = 9*(1-a)
        assert Fraction(str(case["dephasing_ceiling"])) == bound < b
        assert Fraction(str(case["coherence"])) == b
        assert Fraction(case["critical_threshold"]) == b/(1-a+b)
        assert Fraction(case["retained_fraction_min"]) == (b-bound)/(a-bound)
    print("Research note 4 | weighted cost, diverging slopes and five-ion bounds checked")


def neutral_histories():
    from math import prod, comb
    d = read(EXP / "neutral_histories.json")
    assert d["parameters"] == {"sites": 1024, "depth": 32, "bits": 12, "strength": "0.99"}
    c, n, length = 0.99, 1024, 32

    def match(value, actual):
        assert isclose(float(value), actual, rel_tol=2e-12), (value, actual)

    # Independent recurrence for relative weights, normalized to two walls.
    for name, R in (("independent", (1+c**3)**12),
                    ("repeated", 2/(1+((1-c**3)/(1+c**3))**12)),
                    ("conditional_normalization", 1)):
        row = d[name]
        match(row["ratio"], R)
        m = n//2
        w, h = 1., (m-length+1)/m
        z, hits = w, h
        for r in range(1, m):
            w *= ((m-r)/R)**2/(r*(r+1))
            h *= max(0, m-length+1-r)/(m-r)
            z += w
            hits += w*h
        match(row["run_balanced"], hits/z)
        match(row["two_walls_given_balance"], 1/z)
        match(row["oldest_accuracy_balanced"], (1+c**length*hits/z)/2)
        # Choose even sets of domain walls, excluding the internal window edges.
        def partitions(count):
            # Scale both partition functions by 1/4 to keep 2**1024 finite.
            return sum((comb(count, j)/2)*((1/R)**j) for j in range(0, count+1, 2))
        match(row["run_free"], partitions(n-length+1)/partitions(n))
        match(row["mass_balanced"], (n/(4*R**2))*z/partitions(n))
    best = prod((1+c**i)/2 for i in range(1, length+1))
    match(d["coherent"]["best_exact_past"], best)
    match(d["coherent"]["all_match_likelihood_ratio"], best*2**length)
    cp = 2*c/(1+c*c)
    match(d["mirror"]["safe_and_coherent"], (1-4*length/n)/(1+(1+cp**3)**-12)**(length-1))
    assert d["routes_checked"] == 64
    match(d["free_routing"]["either_side_accuracy"], (1+(c/2)**length)/2)
    match(d["optional_link"]["equal"], 1/(1+4*(1+c**3)**-12))
    print("Research note 5 | balanced runs, mirror condition and past probabilities checked")


def space_records():
    from math import comb, factorial, fsum, log2
    d = read(EXP / "space_records.json")
    assert d["weight"] == 9
    for row in d["small"]:
        n = row["n"]
        assert sum(row["by_closed_square_count"]) == factorial(n)**3
        if n in (2, 3, 5):
            assert row["connected_commuting"] == factorial(n-1)*(n*n+n+1)
    for row in d["prime"]:
        n = row["p"]
        bits = 2*fsum(log2(i) for i in range(1, n+1))+log2(n/(n*n+n+1))
        assert abs(bits-row["bits_for_connected_commuting"]) < 6e-9
        bound = 1/(1+Fraction(n*n*(n*n-1), 12*(n*n+n+1)))
        assert Fraction(row["any_weight_upper_bound"]) == bound
        assert abs((1+2**((bits-1-log2(n))/(3*n)))**-1 -
                   row["connected_prior_half_mass_error_ceiling"]) < 5.1e-11
    case = d["three_links_per_cell"]
    deficit = 0.9*log2(1.8)+0.1*log2(0.2)
    assert abs(case["record_cost_one_end"]-3027*deficit) < 6e-9
    assert isclose(float(case["maximum_mixture_tv_upper"]), (4/5)**3027/2, rel_tol=1e-10)
    assert d["gates"]["designs"] == 64 and d["gates"]["histories"] == 1024
    # Sum directly over numbers of matches at the two ends, preserving
    # multiplicities. This avoids the signed-difference recurrence in the model.
    for row in d["comparison"]:
        n = row["links"]
        cells = [(comb(n, i)*comb(n, j), 9**i, 9**j)
                 for i in range(n+1) for j in range(n+1)]
        z = sum(count*max(a, b) for count, a, b in cells)
        norm = 2*20**n
        tv = Fraction(sum(count*abs(norm*max(a, b)-z*(a+b))
                          for count, a, b in cells), 2*z*norm)
        assert isclose(float(tv), float(row["tv"]), rel_tol=6e-10)
        assert tv <= Fraction(4, 5)**n/2
        if n == 3:
            assert tv == Fraction(d["gates"]["max_vs_mixture_tv"])
    print("Research note 6 | graph counts, entropy budget and two-end distributions checked")


def recurrent_records():
    from math import comb, factorial, fsum, log2
    d = read(EXP / "recurrent_records.json")
    for item in d["counts"]:
        n = item["n"]
        assert item["quiet_triples"] == factorial(n//2)**6
        assert item["active_triples"]*(n//2) == item["quiet_triples"]
        assert item["cycle_moment_sum"] == factorial(2*n-1)//factorial(n-1)
    for row in d["bounds"]:
        n, f = row["n"], row["frames"]

        def central_bits(k):
            return fsum(log2(k+i)-log2(i) for i in range(1, k+1))

        cost = 3*(central_bits(n//2)+central_bits(n))
        higher = cost + log2(n//2)
        quiet = (2*(f-1)+cost)/(3*n*f)
        assert abs(row["quiet_cost"]-cost) < 5.1e-10
        assert abs(row["active_cost"]-higher) < 5.1e-10
        for name, value in (("quiet_response_upper", quiet), ("quiet_error_upper", quiet/2),
                            ("active_response_lower", 1-higher/(3*n*f)),
                            ("active_lag_four_lower", max(0, 1-5*higher/(n*(f-4)))),
                            ("active_agreement_upper", .5+higher/(6*n*f))):
            assert abs(value-row[name]) < 5.1e-13

    # Pull incoming bits from their two senders rather than pushing from each cell.
    ex = d["examples"]
    tie = ex["tie"]
    graph = tie["graph"]
    state = tuple(map(int, tie["bits"]))
    seen = []
    for t, (m, a) in enumerate(zip(tie["m"], tie["d"])):
        assert sum(b != int(j >= 12) for j, b in enumerate(state)) == m
        assert sum(x ^ y for x, y in zip(state[::2], state[1::2])) == a == m
        seen.append(state)
        def send(v, i, side):
            ones = sum(state[6*v:6*v+6])
            flip = ones >= 4 if v >= 2 else ones <= 3
            return state[6*v+2*i+(side ^ flip)]
        state = tuple(send(p[v] if side else p.index(v), i, side)
                      for v in range(4) for i, p in enumerate(graph) for side in (0, 1))
    assert len(set(seen)) == tie["period"] == 12 and seen[-1] == seen[0]
    assert len(seen) == 13
    census = d["census"]
    assert census["states"] == comb(8, 4)**3
    assert sum(int(p)*k for p, k in census["all_tie_optimal_by_period"].items()) == 2304
    assert d["perturbations"]["with_lag_four_change"] == 240
    for case in ex["families"]:
        low, high = case["aligned"], case["responsive"]
        assert low["period"] == 2 and high["period"] == 4
        assert all(k == case["n"]*3 for k in high["d"])
        assert sum(low["m"][:6]) == sum(low["m"][1:7])
        assert 2**(sum(low["m"][1:8])-sum(low["m"][:7])) == 16
    print("Research note 7 | time windows, twelve-step exception and finite response bounds checked")


def record_forecasts():
    from math import comb, factorial
    d = read(EXP / "record_forecasts.json")
    assert d["laws"] == ["stop", "uniform", "continue"]
    assert d["graph"] == {"vertices": 192, "graph_bits": 32, "settings": 18}
    assert d["dynamics"] == {"states": 8**4, "single_bit_changes": 2*8**4,
                             "readouts": 2048, "entrance": 2048, "exit": 1024, "hidden": 2048}
    assert [r["k"] for r in d["audit"]] == list(range(1, 8))
    for r in d["audit"]:
        k = r["k"]
        n = 2**k
        mass = n*factorial(k)
        assert r["word_count"] == n*n and r["mass_denominator"] == mass*n
        assert r["display_mass"] == [mass]*3
        assert r["all_next_ok_mass"] == [0, factorial(k), mass]
        assert r["next_ok_mass"] == [mass*(k-1)//(2*k), mass//2, mass]
        assert r["ever_mass"] == [(k+1)*mass, k*mass+factorial(k), mass]
    # Condition on the number of true defects given a clean, noisy report.
    # With h>0 defects the first coupled 11 has mean rank (k+1)/(h+1).
    eta = Fraction(d["noise"])
    assert eta == Fraction(1, 10)
    half = Fraction(1, 2)
    for r in d["audit"]+[d["display_example"]]:
        k = r["k"]
        p = (1-eta)**k
        errors = sum(comb(k, h)*eta**h*(1-eta)**(k-h) *
                     (1+half*(k-Fraction(k+1, h+1))) for h in range(1, k+1))
        assert list(map(Fraction, r["noisy_next"])) == [half+(eta-half)/k, half, 1-errors/k]
        assert list(map(Fraction, r["noisy_all"])) == [2*eta*half**k, half**k, p]
    example = d["display_example"]
    assert example["tracks"] == 2**example["k"] == 65536
    assert list(map(Fraction, example["all_next"])) == [0, Fraction(1, 65536), 1]
    for r in d["distances"]:
        k = r["k"]
        stop, ref, keep = map(Fraction, r["tv"])
        assert stop == Fraction(comb(k, k//2), 2**(k+1))
        assert ref == 0 and 0 < keep <= 1
        assert r["bits"][1] == 0 and 0 < r["bits"][2] <= 2
    assert [r["k"] for r in d["odds_thousandths"]] == [8, 16, 64, 1024]
    for r in d["odds_thousandths"]:
        k, lo, hi = r["k"], r["low"], r["high"]
        assert hi-lo == 1
        assert Fraction(lo, lo+1000)**k < Fraction(9, 10) <= Fraction(hi, hi+1000)**k
    print("Research note 8 | occurrence, conditional success, noisy reports and odds checked")


def shared_past():
    from math import comb, log2
    d = read(EXP / "shared_past.json")
    c = d["clifford"]
    assert c["states"] == 60 and c["products"] == 36
    assert c["operations"] == c["states"]*c["multiplicity"] == 11520
    assert d["first_moment"] == ["3/4", "3/4"]
    # Inspect all edges. Along each edge the two objectives are a+(m+t)^2
    # and b+(n-t)^2. Test feasibility at the claimed threshold by the sum
    # of required lengths. There is a strict improvement only if both can
    # exceed the threshold with one and the same t in [0,1].
    cut = Fraction(c["certificate"]["best_squared"])
    assert cut == Fraction(153, 16)
    ties = edges = 0
    for mask in range(512):
        rows = [(mask & (7 << (3*i))).bit_count() for i in range(3)]
        cols = [3-(mask & (73 << i)).bit_count() for i in range(3)]
        for pos in range(9):
            if mask & (1 << pos):
                continue
            edges += 1
            i, j = divmod(pos, 3)
            a = sum(v*v for u, v in enumerate(rows) if u != i)
            b = sum(v*v for u, v in enumerate(cols) if u != j)
            m, n = rows[i], cols[j]
            if a+(m+1)**2 < cut or b+n*n < cut:
                continue
            # sqrt(max(0,cut-a)) + sqrt(max(0,cut-b)) >= m+n
            # checked by squaring nonnegative quantities twice.
            x, y = max(0, cut-a), max(0, cut-b)
            diff = (m+n)**2-x-y
            assert diff <= 0 or 4*x*y >= diff*diff
            ties += int(diff >= 0 and 4*x*y == diff*diff)
    assert edges == 9*c["certificate"]["edges"] and ties == 9*c["certificate"]["fixed_cell_optima"]
    bias2 = cut/225
    assert bias2 == Fraction(c["squared_bias"]) == Fraction(17, 400)
    for v in c["signed_sums"]:
        assert sum(a*a for a in v) == bias2*c["operations"]**2
    assert abs(c["success"]-(0.5+sqrt(17)/40)) < 1e-12
    for row in d["routing"]:
        f = Fraction(row["full_fraction"])
        assert Fraction(row["first"]) == Fraction(row["partner_after_inversion"]) == 1-2*f/5
        assert row["other_pair"] == "1/2" and row["partner_agreement"] == "1"
    for row in d["sectors"]:
        n = row["n"]
        assert row["states"] == comb(n, n//2)
        assert Fraction(row["baseline_agreement"]) == Fraction(n, 2*(n-1))
        assert Fraction(row["pair_upper"]) == Fraction(3*n-2, 4*(n-1))
    for row in d["input_cost"]:
        x = 2*Fraction(row["error"])
        assert Fraction(row["required_agreement"]) == 1-x
        assert abs(row["bits"]-1-sum(t*log2(t) for t in (x, 1-x) if t)) < 1e-12
    print("Research note 9 | all 2,304 cube edges, access and input information bounds checked")


def moving_relations():
    """Independent counts and a direct check of physical sectors without linear maps."""
    from math import comb, exp, factorial, fsum, log1p, perm
    from itertools import product

    d = read(EXP / "moving_relations.json")
    assert [c["n"] for c in d["census"]] == [3, 4, 5]
    for c in d["census"]:
        n = c["n"]
        m = n - 1
        total = c["states"]
        assert c["trees"] == n**(n-2) and total == c["maps_per_tree"] * c["trees"]
        assert c["maps_per_tree"] >= factorial(m) * 2**(m-1)
        assert c["inverse_counts_by_size"] == [
            (k % 2)*comb(n, k)*total // 2**m for k in range(1, n+1)]
        assert c["fixed_w_mean_squared_bias"] == [str(Fraction(1, comb(m, k))) for k in range(n)]
        for k in range(1, n):
            assert c["distance_counts"][k-1] * n**k == c["trees"]*(k+1)*perm(n-2, k-1)
            pairs = comb(n, k) * k**(k-1) * (n-k)**(n-k-1)
            assert c["changed_counts"][k-1]*2*m*c["trees"] == total*pairs

    # Enumerate concrete edges and signs, without using the experiment program.
    # Adding feedback with positive probability retains all unconditional moves.
    n = 5
    nodes = range(n)
    unseen = set()
    for es in combinations(combinations(nodes, 2), n-1):
        reached = {0}
        for _ in nodes:
            for a, b in es:
                if a in reached or b in reached:
                    reached.update((a, b))
        if len(reached) == n:
            unseen.update((frozenset(es), signs) for signs in product((0, 1), repeat=n))
    assert len(unseen) == 4000
    # All uniformly marked edges. Tally proposals and successful crossings.
    trees = {e for e, z in unseen}
    marked_leaf = accepted = crossings = 0
    for tree in trees:
        degree = [sum(x in e for e in tree) for x in nodes]
        for mark in tree:
            marked_leaf += int(1 in (degree[mark[0]], degree[mark[1]]))
            for x in nodes:
                if degree[x] != 1:
                    continue
                edge, = (e for e in tree if x in e)
                b, = set(edge)-{x}
                for step in tree:
                    if step != edge and b in step:
                        accepted += 1
                        crossings += int(step == mark)
    ell = Fraction(n-1, n)**(n-2)
    marks = len(trees)*(n-1)
    assert Fraction(marked_leaf, marks) == n*ell/(n-1)
    assert Fraction(accepted, 2*n*comb(n-1, 2)*marks) == 2*ell/(n-1)**2
    assert accepted == crossings*(n-1)
    components = []
    while unseen:
        first = unseen.pop()
        w = sum(first[1][a] != first[1][b] for a, b in first[0])
        frontier, size = [first], 0
        while frontier:
            edges, z = frontier.pop()
            size += 1
            assert sum(z[a] != z[b] for a, b in edges) == w
            adj = [set() for _ in nodes]
            for a, b in edges:
                adj[a].add(b)
                adj[b].add(a)
            for x in nodes:
                if len(adj[x]) != 1:
                    continue
                b, = adj[x]
                for c in adj[b] - {x}:
                    new = list(z)
                    new[x] = z[c] if z[x] == z[b] else 1-z[c]
                    links = (edges - {tuple(sorted((x, b)))}) | {tuple(sorted((x, c)))}
                    nxt = (links, tuple(new))
                    if nxt in unseen:
                        unseen.remove(nxt)
                        frontier.append(nxt)
        components.append((w, size))
    assert sorted(components) == [(0, 125), (0, 125), (1, 1000), (2, 1500), (3, 1000), (4, 250)]
    result = d["transient_n4"][-1]
    assert (result["passive"], result["fresh"], result["pair_agreement_fresh"],
            result["changed_reader"]) == ("91/128", "41/64", "115/192", "1/2")
    # Summation by parts using the survival function, independent of the saved mass sum.
    assert [r["n"] for r in d["late"]] == [100, 10**4, 10**6, 10**8]
    for row in d["late"]:
        n, p = row["n"], row["p"]
        assert p == 10/n and row["inverse_mean"] == n//2
        m = n-1
        survival = [1.]
        while survival[-1] > 1e-25:
            survival.append(survival[-1] * (1-(len(survival)+1)/n))
        mean = fsum(survival)
        assert abs(row["mean_distance"]-mean) < 1e-7
        assert abs(row["response_ge_99pct_bound"]-max(0, .5-mean/(.0396*n))) < 1e-9
        for label, fresh in (("passive", 0), ("fresh", 1)):
            mix = fsum(t*exp(j*log1p(-2*p))*(2*p*(1-fresh*j/m)+fresh*(1-2*p)/m)
                       for j, t in enumerate(survival))
            assert abs(row[label+"_agreement"] - (1-mix/2)) < 1e-11
            assert abs(row[label+"_accuracy"] - (.5+exp((m-fresh)*log1p(-p))/(2+2*fresh))) < 1e-11
    print("Research note 10 | physical components, inverse parity, response and accuracy checked")


def record_window():
    """Independent phase and band counts, plus exact tests of one-step bounds."""
    from math import comb
    d = read(EXP / "record_window.json")
    census = d["census"]
    assert len(census) == 24
    assert sum(r["full_states"] for r in census) == 107616
    assert sum(r["ordered_states"] for r in census) == 1992
    for row in census+d["windows"]:
        n, w = row["n"], row["wait"]
        period = w+n
        lag = period//2
        assert 2*lag == period
        # Count pairs of home phases geometrically, with no gate simulation.
        times = set(range(w+1))
        paired = {r for r in times if (r+lag) % period in times}
        early = sum(r < lag for r in paired)
        assert len(paired) == 2*early
        a = row.get("a", (n+1)//4)
        m = n-2*a
        q = Fraction(m+1, 2*period)
        assert q == Fraction(row["band_frequency"])
        if "earlier" in row:
            assert row["earlier"] == row["later"] == early
            assert row["excluded"] == period-len(paired)
        else:
            assert row["lag"] == lag
            assert Fraction(row["either"]) == 2*Fraction(row["one_side"]) == Fraction(2*early, period)
            assert Fraction(row["lower_time"]) == Fraction(m*early, m+1) <= lag
            assert Fraction(row["nonoverlap_rate"]) == Fraction(1, period)
            assert Fraction(row["rate_ceiling"]) == Fraction(m+1, m*period)
            assert row["period_with_two_values"] == 2*period
    row = d["comparison"]
    n, a, error = row["n"], row["a"], Fraction(row["error"])
    # Form the display law as a sum over both weighted phases.
    band = sum(Fraction(comb(n,k)*(99**k+99**(n-k)), 2*100**n)
               for k in range(a, n-a+1))
    assert band == Fraction(row["ordered_band"])
    assert Fraction(row["fair_tail"]) == 1-Fraction(sum(comb(n,k) for k in range(a+1,n-a)), 2**n)
    assert Fraction(row["endpoint_mass_required"]) == 1-n*error/(a+1)
    delta = Fraction(row["delta"])
    assert delta == Fraction(13, 30)
    assert Fraction(row["classical_time_at_density_1"])*band == delta*(n-2*a)
    assert 2*Fraction(row["quantum_time_at_density_1"])*band == delta*(n-2*a)

    # Enumerate all count transitions for small thresholds. Include b > m.
    for size in range(3, 14):
        for cut in range((size-1)//2+1):
            width = size-2*cut
            ramp = [Fraction(min(width, max(0, k-cut)), width) for k in range(size+1)]
            for k, g in enumerate(ramp):
                assert 1-ramp[size-k] == g <= Fraction(k, size-cut)
                for step in range(1, size+1):
                    count = sum(j-step <= k < j+step for j in range(cut+1, size-cut+1))
                    inside = cut+1-step <= k <= size-cut+step-1
                    assert count <= min(2*step, width)*inside
                    for end in (max(0,k-step), min(size,k+step)):
                        assert abs(ramp[end]-g) <= Fraction(step*inside, width)

    for row in d["noise"]:
        p = Fraction(row["p"])
        even = sum(comb(99,k)*p**k*(1-p)**(99-k) for k in range(0,100,2))
        assert row["best"] == "1" and Fraction(row["worst"]) == even
        assert Fraction(row["all_correct"]) == (1-p)**99
    for row in d["queue"]:
        assert row["distinct_transcripts"] == 2**row["total_bits"]
        assert row["additional_values_next_round"] == 0
    print("Research note 11 | clock coverage, count bands, noise and presentation limits checked")


def overlap_order():
    from collections import Counter
    from math import comb

    d = read(EXP / "overlap_order.json")
    grid = {}
    # Hold the first log fixed. Fill only the bits missing at either end
    # of the second, without constructing the generating tape.
    for row in d["channels"]+[d["cycle"]["link"]]:
        w, a = row["w"], row["d"]
        weight = (2*a+1) * 2**(w+a)
        forced = tv = unique = 0
        shifts, pairs = Counter(), Counter()
        for x in range(2**w):
            mass = Counter({x: 2**a})
            candidates = {x: [0]}
            for k in range(1, a+1):
                for extra in range(2**k):
                    for y, sign in [((x >> k) | (extra << (w-k)), -1),
                                    (((x << k) % 2**w) | extra, 1)]:
                        mass[y] += 2**(a-k)
                        candidates.setdefault(y, []).append(sign*k)
            for y, m in mass.items():
                other = mass[int(format(y, f"0{w}b")[::-1], 2)]
                pairs[m, other] += 1
                tv += max(m-other, 0)
                if not other:
                    forced += m
                    if len(candidates[y]) == 1:
                        unique += m
                        shifts[candidates[y][0]] += m
        r = sum(Fraction(m*(m-b)*n, weight*(m+b)) for (m, b), n in pairs.items())
        q = Fraction(forced, weight)
        assert [q, r, Fraction(tv, weight), Fraction(unique, weight)] == [
            Fraction(row[k]) for k in ("forced", "squared", "tv", "unique")]
        grid[a, w] = q, r
        if (a, w) == (1, 6):
            assert [Fraction(shifts[i], weight) for i in (-1, 0, 1)] == [
                Fraction(v) for v in d["single_clock"]["shift_mass"]]
    assert len(grid) == 25 and len(d["square_thresholds"]) == 4
    for row in d["square_thresholds"]:
        a = row["d"]
        assert row["impossible_through"] == min(a+4, 7)
        assert row["possible_from"] == a+5
        for w in range(a+1, a+7):
            q, r = grid[a, w]
            assert (r <= Fraction(1, 2)) == (w <= row["impossible_through"])
            assert (q > Fraction(1, 2)) == (w >= row["possible_from"])
    gap = d["single_clock"]
    # A zero sum on four edges requires equal counts of positive and negative shifts.
    good = sum(comb(4, 2*k)*comb(2*k, k)*7**(2*k)*5**(4-2*k) for k in range(3))
    assert Fraction(19**4-good, 32**4) == Fraction(gap["forced_conflict"])
    assert Fraction(19**4-good, 19**4) == Fraction(gap["conflict_given_forced"])
    assert Fraction(gap["conflict_given_forced"]) == Fraction(100590, 130321)
    assert Fraction(d["controls"][1]["filtered_close"]) == Fraction(19, 45)
    assert d["transport"]["inputs"] == d["transport"]["changed_downstream"] == 3072
    board = d["dissemination"]
    n = board["side"]
    assert n == 101 and board["all_reached"] == n-1
    for row in board["samples"]:
        t = row["rounds"]
        assert row["reached"] == sum(abs(i-50)+abs(j-50) <= t for i in range(n) for j in range(n))
        assert row["separated"] == max(1+(t < n-1), (1+(n-1)//(2*t+2))**2)
    print("Research note 12 | completions, grid thresholds, clock conflicts and propagation checked")


def collision_order():
    from itertools import combinations
    from math import comb, factorial

    d = read(EXP / "collision_order.json")
    assert [v["choices"] for v in d["cycles"]] == [factorial(n-1) for n in range(3, 7)]
    assert {tuple(g) for g in d["binary"]} == {(0,1,2,3), (0,2,1,3), (3,1,2,0), (3,2,1,0)}
    assert [v["sites"] for v in d["clocks"]] == list(range(4, 11))
    for row in d["clocks"]:
        n = row["sites"]
        assert row["cuts"] == 2**n-2*n-2
        assert row["encounters"] == 2*n*(n-1)*(2**(n-2)-2)
        assert row["phase_readable"] == 2*n*(2**(n-2)-2)
        # Advance every available contact at once. Stop after each bond
        # has fired n times. The numbers below count individual visits.
        for k in range(2, n-1):
            for pos in combinations(range(n), k):
                cells = list(range(n))
                signs = {i: i in pos for i in cells}
                ticks = [0]*n
                first = {}
                for _ in range(n*n):
                    free = [i for i in range(n) if ticks[i] < n and
                            signs[cells[i]] and not signs[cells[(i+1) % n]]]
                    if not free:
                        break
                    for i in free:
                        j = (i+1) % n
                        for a in (cells[i], cells[j]):
                            if (i, a) in first:
                                assert ticks[i]-first[i, a] == (k if signs[a] else n-k)
                            first[i, a] = ticks[i]
                        ticks[i] += 1
                        cells[i], cells[j] = cells[j], cells[i]
                assert set(ticks) == {n} and len(first) == n*n
                assert [signs[a] for a in cells] == [i in pos for i in range(n)]
    for row in d["transcripts"]:
        n = row["sites"]
        assert row["cases"] == comb(n, n//2)*2**n*n*n//2
        assert Fraction(row["correct"], row["cases"]) == Fraction(2*n-1, 4*(n-1))
    for row in d["examples"]:
        n = row["sites"]
        assert row["each_return"] == n//2 and row["sweep"] == n*n//4
        assert Fraction(row["local"]) == Fraction(2*n-1, 4*(n-1))
        assert Fraction(row["informed"]) == Fraction(n, 2*(n-1))
        assert Fraction(row["pairs_at_sweep"]) == Fraction(n*n, 4*(n-1))
    for row in d["preparation"]:
        assert row["ready"]**2 == row["tried"] == 2**row["sites"]
        assert row["any_opposite_pair"] == 2
    for row in d["reversal"]:
        n = row["sites"]
        assert row["responses"] == comb(n, n//2)*n
    t = d["challenge"]
    assert t["readers"] == 6*6*2**13 == 2*t["intervention"]
    assert 12*t["current_parity"] == 11*t["readers"]
    assert all(Fraction(row["blank_purity"]) == Fraction(row["mixed_purity"]) == Fraction(1, 4)
               for row in d["probes"])
    print("Research note 13 | parallel contacts, circuit clocks, phase counts and parity scores checked")


def observer_dimension():
    d = read(EXP / "observer_dimension.json")
    q = d["networks"]
    assert len(q["cuts"]) == 23 and q["samples"] == 276
    a = {"path": 1, "branch": 5, "cycle": 2, "cube": 3, "square": 4, "intersecting circuits": 4}
    last = {}
    for row in q["cuts"]:
        graph = row["graph"]
        tail = Fraction(row["tail"])
        assert tail > 0 and (graph not in last or tail < last[graph])
        last[graph] = tail
        for version in ("continuous", "discrete"):
            assert len(row[version]) == 6 and row[version][0] == 1
            assert all(0 <= gain <= 1 for gain in row[version])
            if len(row["hidden"]) == 1:
                # Eliminate the one missing trajectory using the precision
                # of the full path. No exterior matrix inversion is needed.
                diag = a[graph]
                g = tail + Fraction(1, diag)
                step = Fraction(row["step"])
                for freq, value in zip(q["frequencies"], row[version]):
                    w = Fraction(freq)
                    c, s = 0, w
                    if version == "discrete":
                        c, s = -2*w*w/(1+w*w)/step, 2*w/(1+w*w)/step
                    expected = diag/(diag+2*c+(c*c+s*s)*g)
                    assert abs(value-float(expected)) < 6e-13
    assert set(last) == set(a)
    assert d["finite_path_tails"] == list(range(8, 0, -1))
    assert d["exposure"][0]["fraction"] == 0 and d["exposure"][-1]["fraction"] > 0.99
    for row in d["shells"]:
        assert Fraction(row["static_ratio"]) == 4*Fraction(row["response_gap_ratio"])
    for row in d["junctions"]:
        p = Fraction(row["error"])
        assert Fraction(row["best"]) == 1-p and Fraction(row["both_first"]) == (1-p)**2
        assert row["paired_both"] == "1" and row["bypass_first"] == "1/2"
        for obs in row["lane_error"]:
            # Probability generating polynomial for the difference in
            # counts on the two lanes, with exponents shifted up by k.
            k = obs["window"]
            poly = [1]
            for _ in range(k):
                tmp = [0]*(len(poly)+2)
                for i, v in enumerate(poly):
                    for j, coef in enumerate((p.denominator-p.numerator, p.denominator, p.numerator)):
                        tmp[i+j] += v*coef
                poly = tmp
            prob = Fraction(2*sum(poly[k+1:])+poly[k], 2*(2*p.denominator)**k)
            assert prob == Fraction(obs["probability"])
            if k == 32:
                assert Fraction(row["blind_score_32"]) == (1-prob)*(1-p)+prob/2
    assert all(r["restored"] == 128 and r["return_step"] == 2*r["lap"] for r in d["delays"])
    print("Research note 14 | exterior precision, dimension ratios and record direction checked")


def relational_expansion():
    from math import sin, cos, asin, pi
    data = read(EXP / "relational_expansion.json")
    assert len(data["limits"]) == 6
    winners = {}
    for r in data["limits"]:
        d = r["rank"]
        p = (6*d-1-(d*(d-1)//2 if r["fixed"] else 0))/2
        assert p == r["p"] and r["m"] == 6*d and p > d
        # Substitute x = sin(t)^2 and integrate with Simpson's rule. No scipy.
        def integral(start):
            def f(t):
                return sin(t)**(2*(p-d)-1)*cos(t)**(2*p-1)
            h = (pi/2-start)/800
            return (f(start)+f(pi/2)+sum((4 if j%2 else 2)*f(start+j*h)
                                          for j in range(1,800)))*h/3
        base = integral(0)
        values = [integral(asin(1/sqrt(k)))/base for k in [2, 4, 8]]
        assert max(abs(x-y) for x, y in zip(values, r["compactness"])) < 2e-9
        assert r["compactness"][1] == r["within_four"]
        if r["fixed"]:
            winners[d] = values
    assert [max(winners, key=lambda d: winners[d][j]) for j in range(3)] == [2, 3, 4]
    assert len(data["samples"]) == 6
    for r in data["samples"]:
        assert r["draws"] == 65536 and len(r["estimates"]) == 4
        for row in r["estimates"]:
            assert 0 <= row["any_close"] <= 1 and row["effective_count"] > 0
            assert 0 <= row["omit_block_range"][0] <= row["omit_block_range"][1] <= 1
    assert {(x["rank"], x["branch"], x["bit"]) for x in data["readers"]} == {
        (d, t, b) for d in (2, 3, 4) for t in (1, -1) for b in (1, -1)}
    for x in data["readers"]:
        threshold = .002 if x["branch"] == 1 else .0003
        assert x["lower"] <= x["upper"] and x["peak_pair_energy"] < 0
        assert (x["lower"] > threshold if x["branch"] == x["bit"] else x["upper"] < threshold)
        assert x["second_method_error"] < 1.2e-6
    for d in (2, 3, 4):
        # Hide the branch, then include both time conventions. Allow bounded error.
        counts = {}
        for row in data["readers"]:
            if row["rank"] != d:
                continue
            def label(value):
                return int(value > .0003)+int(value > .002)
            obs = label(row["lower"]-.0001)
            assert obs == label(row["upper"]+.0001)
            bucket = counts.setdefault(obs, [[0, 0], [0, 0]])
            for convention in (1, -1):
                bucket[0][int(row["bit"] > 0)] += 1
                bucket[1][int(row["branch"]*convention > 0)] += 1
        assert [sum(max(v[i]) for v in counts.values()) for i in (0, 1)] == [6, 4]
    for x in data["preparation"]:
        d = x["rank"]
        exponent = (6*d-3-d*(d-1)//2)/2
        bound = 1-(1-2*x["epsilon"]/x["kinetic"]/(1-4/x["inertia"]))**exponent
        assert abs(bound-x["upper"]) < 2e-11 and bound < .0015
    bare, pos, neg = data["apsides"]
    assert abs(2*pi*(sqrt(939/940)-1)-bare["shift_radians"]) < 1e-11
    assert pos["radial_coefficient"] == neg["radial_coefficient"]
    assert pos["shift_radians"] < 0 < neg["shift_radians"]
    ratio = (2*pi+pos["shift_radians"])/(2*pi+neg["shift_radians"])
    k = pos["radial_coefficient"]
    assert abs(ratio-sqrt((k-1)/(k+1))) < 1e-11
    print("Research note 15 | integrated bond fractions, readiness, signals and apsidal angles checked")


def expansion_signals():
    from math import exp, lgamma, log1p, pi
    from itertools import product
    x = read(EXP / "expansion_signals.json")
    assert [row["side"] for row in x["cubes"]] == [4, 8, 16, 32, 64, 128]
    for row in x["cubes"]:
        s = row["side"]
        n = s**3
        assert row["particles"] == n
        k = row["kinetic_per_n53"]*n**(5/3)
        if s <= 8:
            # Direct pair enumeration instead of displacement multiplicities.
            sites = list(product(range(s), repeat=3))
            energy = 0
            for i, j in combinations(sites, 2):
                r2 = sum((u-v)**2 for u, v in zip(i, j))
                energy += 1/sqrt(r2)-.5/r2
            assert isclose(energy, k, rel_tol=1e-10)
        for fixed in (0, 1):
            inertia = n*(s*s-1)/4
            m = 3*n-4-3*fixed
            prefactor = 2*exp(lgamma(m/2)-lgamma(1.5)-lgamma((m-3)/2))
            def radial(lam):
                # Substitute t = sqrt(x) in the incomplete beta integral.
                step = sqrt(.5/(k*lam))/128
                def f(t):
                    return t*t*exp(((m-5)/2)*log1p(-t*t))
                total = f(128*step)+sum((4 if j%2 else 2)*f(j*step) for j in range(1,128))
                return 3*(s-1)*s**2*step*total*prefactor/3
            lo, hi = sorted([radial(1-1/(2*inertia)), radial(1-3*fixed/(4*inertia))])
            assert lo-1e-7 <= row["fixed" if fixed else "free"] <= hi+1e-7
    assert len(x["scaling"]) == 24
    for row in x["scaling"]:
        n, d, p = (row[k] for k in ("particles", "rank", "core"))
        exponent = (2*p-(d-1)**2)/(2*p*d)
        assert isclose(row["encounters"], n**exponent, rel_tol=2e-9)
        assert isclose(row["filtered"], n**(exponent-(d-1)/2), rel_tol=2e-9)
        time = 2**.75*n**((3-d)/(2*d))/(1-1/n)**.75
        assert abs(time*(p-1)*sqrt(2)/(2*pi)-row["cycles"]) < 1e-8
    assert len(x["packets"]) == 30
    assert {(r["rank"], r["input"], r["speed"]) for r in x["packets"]} == set(
        product((2, 3, 4), (-1, 1), (64, 256, 1024, 4096, 16384)))
    for row in x["packets"]:
        sign = row["input"]
        offset = (3-sign)/2
        assert all(abs(z-offset) < .012 for z in row["scaled_b"])
        kick = pi/(2*offset**2)
        for tilt in range(max(0, row["rank"]-3), min(2, row["rank"]-1)):
            # Final speed from the axial and transverse components.
            speed2 = (1.5*sqrt(1-.04*tilt)-kick)**2+.09*tilt
            prediction = speed2/4-.5
            assert row["min_energy"]-row["max_error"]-2e-7 <= prediction
            assert prediction <= row["max_energy"]+row["max_error"]+2e-7
        assert row["max_error"] < .6/sqrt(row["speed"])
        assert row["max_energy"] < -.1
        assert row["max_energy"] < -.4 if sign == 1 else row["min_energy"] > -.25
    assert len(x["controls"]) == 6
    for r in x["controls"]:
        assert r["miss_min"] > .06 and r["removed_min"] > .06
        assert r["E"] > 8000 and r["D"] > 120000
        assert min(r["forward"][0], r["backward"][1]) > .06
        assert max(r["forward"][1], r["backward"][0]) < -.1
    print("Research note 16 | density bounds, sphere integrals, impulse energies and opposite events checked")


def history_volume():
    from math import log
    data = read(EXP / "history_volume.json")
    assert data["relative_tolerances"] == [2e-9, 2e-11]
    assert [(r["d"], r["p"]) for r in data["rates"]] == [
        (d, p) for d in range(1, 5) for p in (2, 3)]
    for r in data["rates"]:
        d, p = r["d"], r["p"]
        cost = Fraction(r["cost"])
        # Balance attraction and repulsion in the compressed group.
        if d == 1:
            assert r["base"] == "log N"
            assert cost*2*(p-1) == p and Fraction(r["clock"]) == -cost
        else:
            assert r["base"] == "N"
            assert 2*cost == min(d, Fraction(p*(d-1), p-1))
            assert d*Fraction(r["clock"])+cost == 1
        assert 2*cost == d*Fraction(r["kinetic"])
        assert 2*Fraction(r["regular"]) == max(d-1, 1)
        assert len(r["grid_energy"]) == 3 and min(r["grid_energy"]) > 0
        if d == 1:
            for n, saved in zip((4, 8, 16), r["grid_energy"]):
                step = 8/log(n)**(1/(p-1))
                xs = [1/((j-i)*step) for i, j in combinations(range(n), 2)]
                gain = sum(x-x*x/2 if p == 2 else x+x*x-x**3 for x in xs)
                assert abs(gain-saved) < 5.1e-8
    x = data["diagnostic"]
    assert x["seed"] == 172905 and x["independent"] == 256
    assert x["section"] == {"accepted": 262, "proposals": 65536}
    assert [r["start"] for r in x["arms"]] == [0, .5]
    keys = ("initial", "approach", "capture", "two_inputs", "one_bit", "two_bits", "shared")
    expected = (((1786, 160, 44, 10, 0), (1746, 137, 49, 12, 2), (1786, 160, 5, 1, 0)),
                ((1846, 144, 40, 13, 1), (1745, 134, 36, 8, 2), (1846, 144, 0, 0, 0)))
    for i, r in enumerate(x["arms"]):
        for j, label in enumerate(("law", "rotation", "free")):
            assert tuple(sum(r[key][label]["counts"]) for key in keys) == expected[i][j]+(0, 0)
            for key in keys:
                v = r[key][label]
                assert len(v["counts"]) == 2 and 0 <= v["histories"] <= min(256, sum(v["counts"]))
            for a, b in zip(keys[2:], keys[3:]):
                assert r[a][label]["histories"] >= r[b][label]["histories"]
                assert all(u >= v for u, v in zip(r[a][label]["counts"], r[b][label]["counts"]))
        s = r["capture"]
        assert s["law"]["histories"] == (36, 34)[i]
        diff = sum(s["law"]["counts"])-sum(s["rotation"]["counts"])
        assert round(sqrt((256*s["difference_square_sum"]-diff**2)/255), 2) == (10.46, 8.26)[i]
    assert round(1-.05**(1/256), 5) == .01163
    print("Research note 17 | checked time and cost powers, line energies and finite trial counts.")


def separating_groups():
    """Check the stored roots, work bound and two phase regimes without the simulation."""
    from math import exp, fsum, log, pi, sin
    data = read(EXP / "separating_groups.json")
    assert data["samples"] == 256 and data["times"] == [0, 4, 16, 64, 128]
    assert data["tolerance"] == [1e-8, 1e-10]
    assert data["radii"] == [1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256]
    assert [r["rank"] for r in data["census"]] == [2, 3, 4]
    assert [r["core"] for r in data["witness"]] == [2, 3]
    for row in data["witness"]:
        c = 2 if row["core"] == 2 else 11/4
        threshold = sqrt(1/18 if c == 2 else 5/27)
        a = sqrt(31.75-1.5**2)
        bound = c*1.5*a/((a-1.5)**3*sqrt(4/3))
        assert abs(threshold-row["escape_threshold"]) < 6e-11
        assert abs(bound-row["excitation_bound"]) < 6e-11 and bound < threshold
    for j, row in enumerate(data["census"]):
        assert row["seed"] == 260020+j
        assert row["proposed_accepted"] == [[8192, 318], [20480, 265], [57344, 270]][j]
        assert row["drift_below"] == [1e-6, 1e-8]
        assert row["first_loose"] == row["first_tight"] and row["changed_arms"] == 0
        arms = [[int(c, 16) for c in s] for s in row["first_tight"]]
        assert len(arms) == 2 and all(len(x) == 256 for x in arms)
        cumulative = []
        for t in range(5):
            ns = [sum(0 < x <= 3*(t+1) for x in pair) for pair in zip(*arms)]
            cumulative.append([256-ns.count(0), ns.count(2)])
        assert cumulative == row["at_least_one_and_both"]
        assert cumulative[:2] == [[0, 0], [0, 0]]
        assert cumulative[2:] == [[[1, 0], [18, 4], [32, 7]],
                                  [[0, 0], [7, 2], [16, 3]],
                                  [[0, 0], [5, 1], [14, 3]]][j]
    fixed = data["phases"]["fixed"]
    assert [r["start"] for r in fixed] == [16, 32, 64, 128, 256]
    for r in fixed:
        t = r["start"]
        # Sum the integrated geometric series for the fixed offsets.
        theta = fsum((4**k-2*3**k+2**k-2)*(.5/t)**k*(2/k-1/t) for k in range(4, 42, 2))
        assert abs(theta*t**4-r["phase_scaled"]) < 6e-10
        assert abs(.5*sin(.5*theta)-r["advantage"]) < 6e-18
    # Independently integrate the widening protocol in u = log(t).
    # The attractive part has elementary integrals. Only the small correction
    # from the inverse-square term needs Simpson quadrature.
    terms = [(k, 2*(1-2*(.75)**(2*k)+(.5)**(2*k)-2*(.25)**(2*k))) for k in range(2, 37)]
    def phase(a, b):
        leading = fsum(c*(log(b/a) if k == 2 else (a**(1-k/2)-b**(1-k/2))/(k/2-1))
                       for k, c in terms)
        if a >= 64:
            return leading
        step = min(b-a, 40)/800
        def correction(u):
            return .5*exp(-u)*fsum((2*k+1)*c*u**(-k/2) for k, c in terms)
        return leading-step/3*fsum((1 if i in (0, 800) else 4 if i % 2 else 2)*correction(a+i*step)
                                   for i in range(801))
    windows = data["phases"]["widening"]
    assert [r["log_start"] for r in windows] == [16., 64., 256.]
    for r in windows:
        a, b, c = r["log_start"], r["log_first"], r["log_second"]
        assert a < b < c and abs(phase(a, b)-pi) < 1e-9 and abs(phase(b, c)-pi) < 1e-9
    print("Research note 18 | checked both arms, pair bounds and two successive phase readings.")


def renewing_records():
    """Compare enumeration and branch matrices with the closed-form predictions."""
    from math import log2
    data = read(EXP / "renewing_records.json")
    rows = data["classical"]
    assert [(r["length"], r["cells"]) for r in rows] == [
        (1, 1), (2, 2), (2, 3), (3, 2), (4, 3), (3, 4)]
    assert sum(r["roots"] for r in rows) == 35088
    for r in rows:
        length, m = r["length"], r["cells"]
        count = 2**(2*length+m)*4**m
        assert r["roots"] == 4**(length+m) and r["weight"] == count
        assert [Fraction(s) for s in r["transcript_tv"]] == [
            1-Fraction(1, 2**max(0, n-2*length)) for n in range(2*length+4)]
        pair, chance = ["1", "3/4"], ["1/2", "1/2"]
        assert r["oriented_scores"] == [[pair, chance], [chance, pair]]
        assert r["changes"] == [[[count]*2, [0, 0]]]*2
    assert [r["cells"] for r in data["quantum"]] == [1, 2, 3]
    for r in data["quantum"]:
        m = r["cells"]
        assert r["echo"] == [1, 2**(-m)] and r["bypass"] == [1, 1]
        assert (r["first_row_error"], r["second_row_error"]) == (0, .25)
        assert len(r["rows"]) == 2*m+2
        for t, s in enumerate(r["rows"], 1):
            rank = min(2**t, 4**m)
            assert s["steps"] == t and s["rank"] == rank
            assert s["trace_distance"] == 1-rank/2**t
    assert [r["links"] for r in data["separation"]] == [1, 2, 4, 8]
    for r in data["separation"]:
        p = (1-Fraction(1, 2**r["links"]))/2
        assert Fraction(r["mismatch"]) == p
        assert abs(r["shared_bits"]-(1+p*log2(p)+(1-p)*log2(1-p))) < 5.1e-13
    print("Research note 19 | checked information, two directions and finite history thresholds.")


def growing_space():
    """Check note 20 against rank counts, analytic bounds and transfer constraints."""
    from math import comb, log2
    d = read(EXP / "growing_space.json")
    n = d["top"]
    assert n == 4 and d["dimension"] == 2*sum(4**i for i in range(n+1))
    h = 2-.75*log2(3)
    predictions = {"Bell": (1, 1, 1, 1, .5), "biased": (h, h, 1, sqrt(.75), .625),
                   "product": (0, 0, .5, 1, .25), "rotated": (1, 0, .5, 0, .25),
                   "fixed": (0, 0, 1, 0, 1)}
    assert [p["pair"] for p in d["pairs"]] == list(predictions)
    for p in d["pairs"]:
        assert p["ranks"] == [3*4**i for i in reversed(range(n))]+[1]
        keys = ["local_entropy", "shared_z", "equal_z", "xx", "return_after_z"]
        assert all(abs(p[key]-x) < 6e-13 for key, x in zip(keys, predictions[p["pair"]]))
    assert [r["bits"] for r in d["codes"]] == list(range(1, n+1))
    for r in d["codes"]:
        b = r["bits"]
        assert r["t"] == n and [row["order"] for row in r["codes"]] == ["oldest", "newest"]
        for j, row in enumerate(r["codes"]):
            costs = [min(b, k) if j else max(0, k+b-n) for k in range(1, n+1)]
            assert row["survival"] == [2**(-a) for a in costs]
            assert row["depth"] == 1-2**(-b)+(n-b)*(2**(-b) if j else 1)
    assert [r["t"] for r in d["partitions"]] == [1, 2, 3]
    for r in d["partitions"]:
        t = r["t"]
        assert r["binary_maps"] == comb(2**t, 2**(t-1)) and r["at_maximum"] == 2
        assert r["minimum"] == t/2 and r["maximum"] == t-.5 and r["parity"] == [.5]*t
    assert [(r["bits"], r["error"]) for r in d["weak"]] == [
        (b, e) for b in (1, 2, 4) for e in (0, .01, .25, .5)]
    for r in d["weak"]:
        f, e = 2**(-r["bits"]), r["error"]
        assert r["t"] == n and abs(r["full_return"]-(sqrt(f*(1-e))+sqrt(e*(1-f)))**2) < 6e-13
    assert [r["transitions"] for r in d["direction"]] == list(range(1, 13))
    for r in d["direction"]:
        assert r["ambiguous"] == [4, 4] and r["strings"] == 2**(r["transitions"]+2)
    assert [r["period"] for r in d["replay"]] == [1, 2, 4, 6]
    for r in d["replay"]:
        w = r["period"]
        assert r["changed_ports"] == [2*w*2**w, 0]
        assert [Fraction(x) for x in r["transcript_tv"]] == [
            1-Fraction(1, 2**max(0, j-w)) for j in range(1, 2*w+2)]
    print("Research note 20 | checked size sectors, record bounds and both orders of transport.")


def internal_standards():
    """Independent identities for note 21, without using the simulation package."""
    from math import comb, cos, exp, pi
    d = read(EXP / "internal_standards.json")
    assert d["seed"] == 210026
    example = d["example"]
    assert example["minima"] == [-1, round(4/3, 10)]
    assert example["charge_cost"] == round(26/9, 10) and example["residual"] == 0
    assert example["lag_fraction"] == round(84/97, 10)
    times = [-1.5, -1, -.5, 0, .5, 1, 4/3, 2]
    assert [r["t"] for r in example["frames"]] == [round(t, 10) for t in times]
    for r, t in zip(example["frames"], times):
        assert r["size_squared"] == [round(8*(t+1)**2+2, 10), round(6*(t-4/3)**2+8/9, 10)]
        assert r["dilation"] == [round(8*(t+1), 10), round(6*t-8, 10)]
    assert [r["n"] for r in d["histories"]] == [2, 3, 4]
    for r in d["histories"]:
        n = r["n"]
        assert r["samples"] == 256 and r["charged"] == (0 if n == 2 else 256)
        assert 0 <= r["mean_lag_fraction"] <= 1
        assert r["opposite"] == {2: [228, 224], 3: [132, 143], 4: [84, 92]}[n]
    assert [r["sites"] for r in d["equivalent"]] == [2, 3, 4]
    for r in d["equivalent"]:
        assert r["dimension"] == 3**r["sites"] and r["occupied"] == [1, 1.5, 2, 1.5, 1]
    assert len(d["readouts"]) == 22
    for r in d["readouts"]:
        n = r["levels"]
        a = [sqrt(k*w) for k, w in zip(r["dims"], r["weights"])]
        assert r["m"] == 8 and sum(r["dims"]) <= 8
        if len(a) == 2:
            coh = 0 if r["mixed"] else cos(pi/(n+1))
            expected = (a[0]**2+a[1]**2+2*a[0]*a[1]*coh)/8
            assert abs(r["optimum"]-expected) < 6e-11
        else:
            from math import sin
            c = [sqrt(2/(n+1))*sin(pi*j/(n+1)) for j in range(1, n+1)]
            expected = sum(sum(x*c[k-j] for j, x in enumerate(a) if 0 <= k-j < n)**2
                           for k in range(n+len(a)-1))/8
        assert abs(r["score"]-expected) < 6e-11 and r["score"] <= r["optimum"] <= 1
    assert d["matched"] == [.375, .25, .5625, .375] and d["assisted"] == .5
    assert abs(d["error_ceiling"]-exp(-2048*(1/16-.01)**2)) < 6e-11
    for p, ran, tail in zip((.25, .375), (range(320, 1025), range(320)), d["binomial"]):
        lo, hi = min(ran), max(ran)
        a, b = Fraction(p).as_integer_ratio()
        term = Fraction(comb(1024, lo)*a**lo*(b-a)**(1024-lo), b**1024)
        value = term
        for j in range(lo, hi):
            term *= Fraction((1024-j)*a, (j+1)*(b-a))
            value += term
        assert isclose(float(tail), float(value), rel_tol=1e-7)
    print("Research note 21 | checked size minima, conversion, clock limits and trial errors.")


def shared_scattering():
    """Independent scalar recursion, marks, delays, controls and refinement checks."""
    from math import log
    d = read(EXP / "shared_scattering.json")
    assert [r["z"] for r in d["predictions"]] == [0, .5]
    for row in d["predictions"]:
        # Column ratio of the source in an aligned frame, independent of its phase.
        w = complex(row["z"]/(1-row["z"]))**.5
        outputs = []
        for v, remaining in zip((-1, -3, 2, 0), row["remaining"], strict=True):
            delta = (4-v)/2
            outputs.append(2j*w/(delta*(1+abs(w)**2)+2j))
            w *= delta/(delta+2j)
            assert abs(remaining-abs(w)**2/(1+abs(w)**2)) < 6e-9
        for j in range(2):
            p, q = outputs[2*j:2*j+2]
            mark = abs(p-q)**2/((1+abs(p)**2)*(1+abs(q)**2))
            assert abs(mark-row["contrast"][j]) < 6e-9
            assert abs(.5*log(5*(5-4*mark))-row["advance"][j]) < 6e-9
    assert [r["cap"] for r in d["preparation"]] == [0, .001, .01, .1, 1]
    assert [r["both_respond"] for r in d["preparation"]] == [4096,4096,2825,99,2]
    for r in d["preparation"]:
        assert r["draws"] == 4096 and 0 <= r["both_respond"] <= min(r["both"])
        for count, (a, b) in zip(r["both"], r["correct"], strict=True):
            assert max(0, a+b-r["draws"]) <= count <= min(a,b)
    assert all(abs(m-.5) < .02 for row in d["preparation"][-1]["means"] for m in row)
    assert d["ordering"] == {"samples":1024, "projector_difference_below_1e_10":True}
    assert [r["mark"] for r in d["isolated"]] == [0]+d["predictions"][1]["contrast"]
    for r in d["isolated"]:
        assert abs(r["advance"]-.5*log(5*(5-4*r["mark"]))) < 4e-5
        assert r["reversed_error_below_1e_7"]
    runs = d["field"]
    assert [(r["dx"],r["dt"],r["scale"],r["z"]) for r in runs] == [
        (dx,dt,scale,z) for dx,dt,scale in [(.25,.02,1),(.125,.01,1),(.125,.005,1),
                                          (.125,.01,1.5),(.125,.005,1.5)] for z in (0,.5)]
    for r in runs:
        assert list(map(len, r["contrast"])) == [3, 2]
        assert all((x>.02) == bool(r["z"]) for seq in r["contrast"] for x in seq)
        assert r["mass_error"] < .01 and r["energy_error"] < .0003 and r["charge_error"] < 1e-6
    for z in (0, 1):
        expected = d["predictions"][z]
        errors = [max(abs(a-b) for a,b in zip(r["advance"],expected["advance"],strict=True))
                  for r in runs[z:6:2]]
        assert errors[0] > errors[1] > errors[2] and errors[2] < .0011
        assert runs[z+4]["ray_gap"] < .00018
        for seq, target in zip(runs[z+4]["contrast"], expected["contrast"], strict=True):
            assert max(abs(a-target) for a in seq) < 2.4e-5
    print("Research note 22 | checked binding-channel predictions, records and calibration controls.")


def ordered_memory():
    """Check rates using an independent killed-chain recurrence and exact arithmetic."""
    from math import comb
    d = read(EXP / "ordered_memory.json")
    s = d["exhaustive"]
    assert s["gas"]["total"] == 6**8
    for rule, row in s.items():
        born, lost, stay = row["enter_exit_stay"]
        assert born == lost and lost+stay == row["ready"] == 18000
        assert row["possible_intakes"] == 6000
    assert s["gas"]["enter_exit_stay"] == [3000, 3000, 15000]
    assert s["gas"]["repaired"] == 3000 and s["gas"]["correct_and_ready"] == 6000
    assert [s[x]["correct_and_ready"] for x in ("straight", "mixed", "bypass")] == [0, 2016, 0]
    assert d["sectors"]["changed"] == {"gas":0, "straight":72, "mixed":672, "bypass":72}
    assert d["growth"] == [0,1,1,2,2,3,3,4,4,5,5,6]
    cases = d["reversal_tests"]["cases"]
    assert d["reversal_tests"]["interiors"] == 3000
    assert cases["gas"] == {"bc":[3000,3000,0],"cb":[3000,3000,3000],"ca":[3000,3000,0]}
    assert all(test[1] == 0 for name in ("straight", "mixed", "bypass") for test in cases[name].values())
    assert [(row["q"], row["k"]) for row in d["whole"]] == [(q,k) for q in (3,4,8,16) for k in (4,6)]
    for row in d["whole"]:
        q, k, t = row["q"], row["k"], row["steps"]
        assert (row["rings"],row["width"],t) == (4096,96,32)
        r = Fraction(q-1, q)
        hold = (1+r)/2
        pk = Fraction(1,2)*(r*hold/2)**(k-1)
        cumulative = [Fraction(1)]+[Fraction(0)]*k
        for _ in range(t-k+1):
            cumulative = [Fraction(1)]+[(cumulative[i]+r*cumulative[i-1])/2 for i in range(1,k+1)]
        past = joint = infinite = 0
        for h, (wh, bh, ah) in enumerate(row["predictions"]["history_by_h"]):
            w = comb(k-1, h)*r**h/(1+r)**(k-1)
            b = hold**(k-1)*cumulative[k-h]
            a = hold**(k-1)*r**(k-h)
            assert max(abs(float(x)-y) for x, y in ((w,wh),(b,bh),(a,ah))) < 6e-11
            past += w*b
            joint += w*b*b
            infinite += w*a
        assert infinite == r**k
        for name, val in dict(ready=pk, entry=pk/(2*q), full=r**k,
                              first_two_distinct=Fraction(2*(q-2),q*q)).items():
            assert abs(float(val)-row["predictions"][name]) < 6e-11
        counts = row["counts"]
        cols = ("ready", "past", "future", "both")
        assert [sum(col) for col in zip(*row["by_h"])] == [counts[n][0] for n in cols]
        for key, x in dict(ready=pk, survive=hold**t, back=hold**t, past=past, future=past, both=joint).items():
            n, obs, expected, se = counts[key]
            den = row["rings"]*row["width"] if key == "ready" else counts["ready"][0]
            assert abs(n/den-obs) < 6e-10 and abs(expected-float(x)) < 6e-10 and se >= 0
    assert [d["whole"][0]["counts"][x][0] for x in cols] == [4196,851,848,196]
    from collections import Counter
    mid = d["middle"]
    assert mid["total"] == mid["representatives"]*mid["outer"] == 648000
    groups = mid["guards"]
    assert set(groups) == {a+b+c for a in "abc" for b in "abc" for c in "abc"}
    assert groups["aaa"]["switches"] == 0 and groups["aab"]["switches"] == 16992
    for entry in groups.values():
        assert sum(entry["modes"]) == mid["total"]
        assert sum(entry["modes"][1:3]) == entry["switches"]
    assert Counter(e["switches"] for e in groups.values()) == {0:17,16992:8,33984:2}
    pos = d["currents"]
    assert [(row["right"],row["seed"],row["rings"],row["width"],row["steps"]) for row in pos] == [
        (.25,230425,4096,64,16),(.75,230475,4096,64,16)]
    good = sum(comb(15,j)*3**j for j in range(8,16))/4**15
    assert abs(good**2+(1-good)**2-.9659988921) < 1e-10
    assert [sum(row[x] for row in pos) for x in ("same_current","same_side","both_one_sided")] == [7908,265,530]
    pair = d["remote"]
    assert sum(map(sum, pair["turn_pairs"])) == sum(map(sum, pair["sign_pairs"])) == pair["rings"] == 8192
    assert sum(row[i] for i,row in enumerate(pair["turn_pairs"])) == pair["equal_turns"] == 2122
    matrix = pair["sign_pairs"]
    assert matrix[0][0]+matrix[2][2] == pair["same_side"] == 349
    assert sum(matrix[i][j] for i in (0,2) for j in (0,2)) == pair["both_one_sided"] == 729
    assert [row["distance_parameter"] for row in d["routes"]] == [10,16,32]
    for row in d["routes"]:
        distance = row["distance_parameter"]
        assert row["trials"] == {"10102":256, "12010":256, "silent":256}
        # q=3. Each side has 2,000 compatible interiors out of 6**7.
        hit = Fraction(12,6**10)*Fraction(1,4)**(distance-5)*Fraction(2000,6**7)**2
        for name, p in (("route", hit), ("guarded", hit*Fraction(2,9)**(distance-5))):
            assert f"{float(p):.9g}" == row[name]
    print("Research note 23 | checked ordered updates, two-sided origin rates and shared histories.")


def expansion_repair():
    """Independent formulas for reliability, integrated weights and pupil overlap."""
    import math
    d = read(EXP / "expansion_repair.json")
    assert d["orders"] == dict(word_and_replacements=16, active=16, disconnected=8,
                               no_repair=8, reversed=1024, always_clean=16,
                               wrong_final_majority=384)
    assert d["unknown"] == dict(total=864, old_restored=864, uncorrected=624,
                                complete_turnover=192, probe=864, reversed=864)
    assert [row["policy"] for row in d["labels"]] == ["fixed", "redrawn", "disconnected"]
    for row, rate, agreement, joint in zip(d["labels"], [64, 32, 32], [64, 32, 64], [64, 16, 32]):
        assert row["total"] == 64 and row["first_correct"] == 32
        assert row["change_correct"] == [rate, rate]
        assert row["agree"] == agreement and row["both_correct"] == joint
    a = d["damage"]
    assert a["boundary_counts"] == {"4":6, "6":32, "8":30, "12":2}
    assert a["random_matrices"] == 128 and a["least_excess_nats"] >= 0
    assert a["one_erasure_bits"] == [1, 2] and a["hazards"] == [.2, .45, .75]
    assert [r["x"] for r in d["repair"]] == [0, .5, 1, 2, 4, 8, 16]
    for r in d["repair"]:
        p = 1/(math.exp(r["x"])+1)
        w = (1-p)**2
        assert abs(r["odd"]-p) < 6e-11 and abs(r["optimum"]-w) < 6e-11
        assert [row[0] for row in r["checkpoints"]] == [1,3,9]
        for t, clean, final, logical in r["checkpoints"]:
            v = math.prod(w+(p**2 if i%3 == 2 else p*(1-p)) for i in range(1,t))
            assert abs((1+v)/2-logical) < 6e-11
            assert abs(w**t-clean) < 6e-11 and abs(w*(1+v)/2-final) < 6e-11
    assert len(d["schedules"]) == 12
    for i, row in enumerate(d["schedules"]):
        n = 10**(i//3+1)
        p = [2/3,1,4/3][i%3]
        a, b = row["reach"], row["thermal_weight"]
        assert n == row["n"] and abs(row["exponent"]-p) < 1.e-6
        assert a+n**(-p)-1.e-7 <= b <= a+1+1.e-7
        exact = math.log(n) if p==1 else math.expm1((1-p)*math.log(n))/(1-p)
        assert isclose(a, exact, rel_tol=1e-9)
    assert [r["f"] for r in d["optics"]] == [.125,.25,.5,1,2,4,8]
    for row in d["optics"]:
        f = row["f"]
        x = math.pi*f/2
        # Si(x)/x from a series independent of the field quadrature.
        z = math.fsum((-1)**k*x**(2*k)/((2*k+1)*math.factorial(2*k+1)) for k in range(46))
        assert [a[0] for a in row["grids"]] == [16,32,64]
        for n, flat, best, hs in row["grids"]:
            assert abs(hs-f*f) < 1.e-9 and abs(flat-f*f*z**4) < 1.e-9
            if n >= 32:
                assert flat <= best <= min(1,f*f)+1.e-9
        assert abs(row["grids"][1][2]-row["grids"][2][2]) < 1.e-9
    assert d["optics"][3]["grids"][-1][1] > .5
    assert [r["sigma"] for r in d["limits"]] == [0,.5,.75,1]
    for series in d["limits"]:
        sigma = series["sigma"]
        rows = series["selected"]
        assert [r["j"] for r in rows] == [0,4,8,16,32,64,127]
        acc = scaled = 0.
        for j in range(128):
            a = 2.**j
            rho = (1+1/(3*sqrt(a)))**2
            x = (a*a*rho)**(1-sigma)
            e = x*(8*(j+8)+34/rho)/a
            acc += e
            scaled += x*(8*(j+8)+34)
            for row in rows:
                if row["j"] == j:
                    for name, expected in dict(rho=rho,x=x,send=x/a,receive=x/(rho*a),stage=e,
                                               local_sum=acc,conformal_sum=scaled).items():
                        assert isclose(row[name], expected, rel_tol=7e-10)
    print("Research note 24 | verified repair losses, light travel, mode overlaps and budget scales.")


def reversible_archive():
    """Cross-check the saved enumerations against analytic formulas."""
    from math import log
    d = read(EXP / "reversible_archive.json")
    assert d["shortest"] == [0, 0, 12]
    assert d["site"] == dict(permutation_sizes=[110]*4, paired=60, full_change=60,
                             equality_switch=42, passive_change=0, targets=54,
                             relay_changes=36, relay_equality=24)
    for row, m in zip(d["thermal"], [1, 4, 100, 10000], strict=True):
        u = 1/(1+9*m)
        bond = 1+99*m
        duration = bond/(1+6*m)
        assert (row["m"], row["mean_pass"], row["mean_bond"]) == (m, 9*m, bond)
        assert isclose(row["order_sum"], duration)
        assert isclose(row["switch"], u*bond/duration)
        assert [t for t, _ in row["contrast"]] == [0, 1, 8, 16, 32, 64]
        for t, score in row["contrast"]:
            assert isclose(score, u*(1-1/duration)**t)
    for (n, total, changed), j in zip(d["intervals"], range(1, 6), strict=True):
        assert n == j and total == 9**n and 0 <= changed < total
    assert sum(t for _, t, _ in d["intervals"]) == 66429
    assert [r["m"] for r in d["cuts"]] == [1, 4, 100]
    assert sum(r["checked"] for r in d["cuts"]) == 448
    assert sum(r["decoded_sites"] for r in d["cuts"]) == 7387
    assert sum(r["shared_suffixes"] for r in d["cuts"]) == 416
    assert sum(r["shared_symbols"] for r in d["cuts"]) == 3781
    for r in d["cuts"]:
        assert r["checked"] <= r["gaps"]-1 and 0 < r["longest"] <= 128
        assert 4096-r["edge_sites"]-r["gaps"]-r["decoded_sites"] >= 129*r["too_long"]
    for a in d["rings"]:
        assert a["recovered"] and a["loaded_contacts"] > a["resident_changes"] > 0
    assert d["broadcast"]["ready_cases"] == [2*10**n for n in range(1, 5)]
    for n, changes, states in d["broadcast"]["neutral"]:
        assert 3*changes == 2*n*states and states == 9**n
    p = d["protected"]
    assert p["cases"] == p["probe"] == 2*p["base"] == 6*2*10*9**2*3
    assert (p["bypass_changes"], p["base_after_vacancy"]) == (36, 81)
    assert d["stability"] == dict(color_behind_gap=[0,6], tagged=18, original_gone=18)
    for bias, hi, mid, lo, cost in d["price"]:
        assert abs(hi-lo-bias) < 1e-9 and abs(hi+mid+lo-1) < 1e-9
        assert abs(hi*lo-mid*mid) < 1e-9
        if bias < 1:
            y = hi/mid
            optimum = bias*log(y)-log((1+y+1/y)/3)
        else:
            optimum = log(3)
        assert abs(cost-optimum) < 1e-9
    print("Research note 25 | checked kinetic identity, reversible records and preparation costs.")



def returning_carriers():
    """Check the probability inequalities and follow complete streams separately."""
    from decimal import Decimal as D, localcontext
    from itertools import product
    from math import log2
    d = read(EXP/"returning_carriers.json")
    f = Fraction
    loc = d["local"]
    e = f(1, 100)
    assert loc["cases"] == 16 and loc["both_respond"] == [16, 0]
    assert f(loc["target_minus"]) == f(1, 2)
    assert f(loc["first"]) == f(loc["later"]) == 1-e
    assert f(loc["after"]) == f(1, 2)+e+2*e**2
    assert f(loc["changed"]) == 1-e-f(loc["after"])

    def entropy(probs):
        return -sum(p*log2(p) for p in probs if p > 0)

    # Include biased reports and all overlaps of the error sets at fixed grid size.
    for steps in (10, 24):
        counts = [(a, b, c, steps-a-b-c) for a in range(steps+1)
                  for b in range(steps-a+1) for c in range(steps-a-b+1)]
        lowest = [10.0]*(steps+1)
        for one in counts:
            if one[2]+one[3] > 0.415*steps or one[1]+one[3] > 0.415*steps:
                continue
            for two in counts:
                bad = max(one[2]+one[3]+two[2]+two[3], one[1]+one[3]+two[1]+two[3])
                if bad*1000 > 415*steps:
                    continue
                joint = [(a+b)/(2*steps) for a, b in zip(one, reversed(two))]
                p, q = joint[0]+joint[1], joint[0]+joint[2]
                mi = entropy([p, 1-p])+entropy([q, 1-q])-entropy(joint)
                lowest[bad] = min(lowest[bad], mi)
        for i in range(int((sqrt(2)-1)*steps)+1):
            r = i/(2*steps)
            bound = 2*entropy([.5+r, .5-r])-entropy([.5, r, r, .5-2*r])
            assert abs(lowest[i]-bound) < 1e-12

    for c in d["census"]:
        n, m = c["n"], c["m"]
        assert sum(a*b for a, b in c["periods"]) == c["states"] == 2**(2*n+m)
        assert sum(b for _, b in c["periods"]) == c["orbits"]
        assert f(c["uniform"]) == f(1, 2)
        if m == n:
            assert f(c["best_direct"]) == 1
            continue
        assert m == n+1 and f(c["same_history_opposite_target"]) == f(1, 4)
        # For every possible 2n-bit history, propagate one free initial sign
        # along a single returning carrier. Its opposite reverses every error.
        total = 0
        for x in product((-1, 1), repeat=2*n):
            b, match = 1, 0
            for step in range(2*n):
                t = step*m % (2*n)
                b *= x[t]*x[(t+n) % (2*n)]
                match += b == x[t]
            assert b == 1
            total += max(match, 2*n-match)
        assert f(total, 2*n*4**n) == f(c["best_direct"])

    for c in d["necklace_checks"]:
        n = c["n"]
        kinds = [0, 0]
        for w in product((0, 1), repeat=n):
            orbit = {t[i:]+t[:i] for t in (w, w[::-1]) for i in range(n)}
            if len(orbit) == 2*n:
                kinds[sum(w) % 2] += 1
        assert [b//(2*n) for b in kinds] == c["classes_by_parity"]
        assert c["views"] == sum(kinds)*2**n//n
        assert c["covered"] == c["views"]*2*(n+1-n.bit_length())
        assert c["paired_inputs"] == 2*c["covered"]

    row = d["bounds"]
    n, k = row["n"], row["k"]
    assert n == 10000 and 2**k*(n+1) <= 2**(n+1) < 2**(k+1)*(n+1)
    assert (3*n-1)*10**24 < 2**(n//2)
    for r, key, extra in [(1, "one_lower", f(n-k, 2*n)), (2, "two_lower", f(n-k+1, n))]:
        exact = f(3, 4)+f(1, 2**(r+2))-extra
        assert f(1, 10**24) <= exact-f(row[key]) <= f(1, 10**15)
    with localcontext() as ctx:
        ctx.prec = 50
        def h(x):
            return (-x*x.ln()-(1-x)*(1-x).ln())/D(2).ln()
        a, half = D("0.01"), D("0.5")
        info = 2*h(half+a)-h(2*a)-(1-2*a)*h(half/(1-2*a))-2*a
        assert 0 <= info-D(row["info_floor"]) < D("1e-15")
        assert 0 <= n*(1-h(a))-D(row["aligned_information"]) < D("1e-15")
        assert row["needed_for_99"] == 9193
        central = half
        for i in range(1, n+1):
            central *= D(2*i-1)/(2*i)
        for value, key in [(half+central, "slot_direct_upper"),
                           (half+(8*D(2).ln()/n).sqrt(), "window16_upper"),
                           (1-(D(2).sqrt()-1)/2, "threshold")]:
            assert 0 <= D(row[key])-value < D("1e-15")
    print("Research note 52 | biased reports, returning signs, cyclic classes and memory bounds checked")


def local_pasts():
    """Independent series coefficients, small walks and real arithmetic for note 51."""
    from decimal import Decimal as D, localcontext
    from math import comb, fsum
    d = read(EXP/"local_pasts.json")
    width = 8

    def add(*terms):
        return [sum(col) for col in zip(*terms)]

    def mul(a, b):
        return [sum(x*y for x, y in zip(a, b[i::-1])) for i in range(width)]

    def sub(a, b):
        return [x-y for x, y in zip(a, b)]

    def derivative(a):  # z d/dz
        return [i*v for i, v in enumerate(a)]

    def inv(a):
        assert a[0] == 1
        r = [1]
        for i in range(1, width):
            r.append(-sum(x*y for x, y in zip(a[1:], reversed(r))))
        return r

    def q(n):
        return [(-1)**i * comb(n-i, i) if i <= n//2 else 0 for i in range(width)]

    def z(n):
        return inv(q(n))

    def mean(n):
        return mul(derivative(z(n)), q(n))

    def a(r):
        return mul(q(r-1), z(r)) if r else [0]*width

    for n in range(2, 7):
        absent = add(*(mul(sub(a(r), a(r-1)), a(n-r)) for r in range(1, n)))
        shared = sub(z(n), mul(z(n-2), absent))
        volume = mul(z(n), sub(add(mean(n), mean(n-2)), add(mean(n-1), mean(n-1))))
        maxima = [0]+[(n-1)*v for v in z(n)[:-1]]
        j = n//2
        without = mul(z(j), z(n-j))
        ratio = mul(without, mul(q(j-1), q(n-j-1)))
        one = [0]+mul(without, ratio)[:-1]
        outside = add(derivative(without), mul(mul(z(n), inv(without)), derivative(one)))
        columns = [z(n), shared, volume, maxima, outside]
        assert d["heaps"][str(n)] == list(map(list, zip(*columns)))
    for m, (count, moves) in enumerate(d["cones"], 1):
        assert 2*count == comb(2*m, m) and moves-count == 4**m//2

    # For cap 4 enumerate legal histories as ordered words, without merging
    # commuting orders. A deletion can take any currently exposed letter.
    for cap, size, lo, hi in d["five_sites_edge_one_quarter"]:
        lower, upper = map(Fraction, (lo, hi))
        assert 0 < lower < upper < 1
        if cap > 4:
            assert lower > last_lo and upper < last_hi
        else:
            assert size == 8
        last_lo, last_hi = lower, upper
    live = {(0,): Fraction(1)}
    hit = cut = Fraction(0)
    for _ in range(120):
        nxt = {}
        for word, mass in live.items():
            up = [word+(i,) for i in range(max(word)+2)]
            down = [word[:i]+word[i+1:] for i, v in enumerate(word)
                    if all(abs(w-v) > 1 for w in word[i+1:])]
            unit = mass/(len(up)+4*len(down))
            for k in up+4*down:
                if 3 in k:
                    hit += unit
                elif len(k) == 4:
                    cut += unit
                elif k:
                    nxt[k] = nxt.get(k, 0)+unit
        live = nxt
    rest = sum(live.values())
    assert rest < Fraction(1, 10**15)
    lo, hi = map(Fraction, d["five_sites_edge_one_quarter"][0][2:])
    assert hit <= lo <= hit+rest and hit+cut <= hi <= hit+cut+rest

    s = d["inspection"]
    assert d["intervention"] == dict(selected=24*32, responses=[768, 0], detached_successes=[4]*4)
    last = d["fresh"][-1]
    assert (last["sites"], last["end_width"]) == (s["sites"], s["block"])
    rate = Fraction(last["rate_upper"])
    arrivals = Fraction(d["same_interval"]["arrivals_upper"])
    combined = Fraction(d["same_interval"]["persistence_without_first_arrival_lower"])
    assert arrivals == rate*s["duration"] and combined+arrivals == Fraction(s["joint_success_lower"])
    assert combined > Fraction(9851, 10000)
    n = s["sites"]
    harmonic = fsum(1/i for i in range(1, n+1))
    p = 2*(harmonic-1)/((n-1)*(n+2))
    assert abs(float(s["quarter_common_upper"])-p) < 1.1e-24
    assert int(1/(3*p)) == s["quarter_conditional_mean_floor"]
    assert (n, s["block"], s["blocks"], s["rank"], s["duration"]) == (10**6, 64, 15625, 1024, 256)
    den, k = 10**18*(n+1)**3, 15*10**12*(n+1)**3
    assert Fraction(s["tuned_gap"]) == Fraction(1, den) and s["cutoff"] == k
    assert s["priority_bins"] == 2**192 and s["mean_volume_lower"] == den-1
    assert Fraction(s["uncovered_upper"]) == Fraction(15625*65, 2**64)
    assert Fraction(s["small_upper"]) == Fraction(k, den)
    with localcontext() as c:
        c.prec = 70
        pi = D("3.141592653589793238462643383279502884197169399375105820974944592")
        base = (n+1)**3/(2*pi*pi)
        suffix = ((n-1)*2048*(2*base+1)+n//2)/k
        tie = (den-1+base)/2**192
        churn = (n-1)*D(384).exp()/2**1024
        assert s["churn_below_1e_minus_130"] and churn < D("1e-130")
        assert 0 < D(s["suffix_upper"])-suffix < D("1e-24")
        assert 0 < D(s["tie_upper"])-tie < D("1e-30")
        prob = 1-D(k)/den-suffix-tie-D(15625*65)/2**64-churn
        assert 0 < prob-D(s["joint_success_lower"]) < D("1e-15")
        for row in d["fresh"]:
            n, w = row["sites"], row["end_width"]
            r = (n-1)//2-w
            m = int(r*r/(4*D(n).ln()))
            assert (r, m) == (row["r"], row["cutoff"])
            x, u = pi/(n+1), D(r)/m
            term = cosine = D(1)
            for i in range(1, 16):
                term *= -x*x/((2*i-1)*2*i)
                cosine += term
            first = (-2*m*cosine.ln()).exp()/m
            exponent = -m*(2*cosine.ln()+(1-u*u).ln())+r*((1-u).ln()-(1+u).ln())
            second = exponent.exp()*(1-u)/(2*u)
            total = first+second
            rate = (n-1)*total/(4*cosine*cosine)
            for key, value, places in [("volume", first, 25), ("extent", second, 25),
                                       ("probability", total, 23), ("rate", rate, 20)]:
                assert 0 < D(row[key+"_upper"])-value < D(10)**(-places)
    print("Research note 51 | heap, suffix, walk and probability bounds checked")


def common_assembly():
    """Independent finite passage, movie and phase-space checks for note 50."""
    from decimal import Decimal as D, localcontext
    from itertools import product
    d = read(EXP/"common_assembly.json")
    F = Fraction
    assert d["contact"] == dict(letters=2**8,controlled_changes=[2**8,0],
                                packing=[[w,16*w] for w in (4,8,12,16)])
    for n,final,first in d["even"]:
        assert F(final)==F(1,n) and F(first)==F(1,2)**(n-1)
    assert [i[0] for i in d["even"]]==[2,4,8,16,32]

    # Directed links of a line. Solve all return equations simultaneously
    # using Gaussian elimination, also for unequal transmission at the stops.
    def check(through):
        h = len(through)+1
        edges = [(i,i+1) for i in range(h)]+[(i+1,i) for i in range(h)]
        rows = []
        for i,j in edges:
            row = [F(int(e==(i,j))) for e in edges]+[F(j==h)]
            if j not in (0,h):
                t = through[j-1]
                row[edges.index((j,i))] -= 1-t
                row[edges.index((j,2*j-i))] -= t
            rows.append(row)
        for j in range(len(edges)):
            row = rows[j]
            rows[j] = [a/row[j] for a in row]
            for k in range(len(edges)):
                if k!=j:
                    rows[k] = [a-rows[k][j]*b for a,b in zip(rows[k],rows[j])]
        f = 1/(1+sum((1-t)/t for t in through))
        assert rows[0][-1]==f
        for k in range(h):
            past = 1-rows[h+k][-1]
            future = F(1)/(1+sum((1-t)/t for t in through[k:]))
            assert past*future==f
        return f
    for t in product((F(1),F(1,2),F(1,5),F(7,8)),repeat=3):
        check(t)

    for r,(h,l,s) in zip(d["matched_movies"],((3,2,1),(3,2,3),(2,1,4)),strict=True):
        assert (r["intervals"],r["length"],r["hold"])==(h,l,s)
        gap = F(h-1,h*(s+l-1))*abs(F(7,8)-F(1,3))
        endpoints = [k*gap for k in range(1,l+1)]
        assert list(map(F,r["variation"])) == [0]*(s+1)+endpoints
        assert list(map(F,r["endpoint_variation"])) == endpoints
        assert F(r["first_bit_variation"]) == gap
        assert all(((n//2)^((n+2)//2))%2==1 for n in range(4))
        # A short movie contains part of one monotone run. Count all its
        # words by sweeping the unreflected passages in both directions.
        line = [j for j in range(h*l) for _ in range(s if j%l==0 else 1)]
        cycle = line+[h*l-n for n in line]
        samples = {tuple((cycle*2)[i:i+s+1]) for i in range(len(cycle))}
        assert sum(2**max(v) for v in samples)==r["common_films"]

    def dec(x):
        return D(x.numerator)/D(x.denominator)
    def close(v,x):
        assert abs(D(v)/(x if isinstance(x,D) else dec(x))-1)<D("1e-16"),(v,x)
    with localcontext() as ctx:
        ctx.prec=80
        h,l,s = 1000,10000,100
        period = l+s-1
        for r,t in zip(d["comparison"],(F(999999,10**6),F(999,1000),F(1,2)),strict=True):
            assert (r["stations"],r["steps_per_interval"],r["station_frames"])==(h+1,l,s)
            assert t==F(r["transmit"])
            f = 1/(1+(h-1)*(1-t)/t)
            close(r["visible_changes"],F(l,period))
            close(r["past_only"],(1+f)/2)
            close(r["last_interval_past"],f)
            close(r["certified_per_change"],f)
            close(r["certified_per_inspection"],f*l/period)
            close(r["passages_per_tick"],f/(2*h*period))
            close(r["last_half_and_certified"],f*l/(2*period))
        assert d["first_distinct_frames"]==s+2
        close(d["variation"],F(h-1,h*period)*F(499999,1000000))
        close(d["selected_variation"],F(499999,1000000))
        assert d["long_delay"]==period
        close(d["long_success"],(1+F((h-1)*l,h*period)*F(499999,1000000))/2)
        assert abs((1-D(d["max_independent_error"]))**(3*h*l)-D(".99"))<D("1e-18")
        w = d["weighting"]
        assert (w["rows"],w["branching"])==(100,256)
        z = (2**800-1)//255
        close(w["equal_word_ceiling"],F(100,z))
        # Find the clipping multiplier by bisection instead of sorting states.
        q = [D(2**(8*j))/z for j in range(100)]
        for row,f in zip(w["costs"],(F(1,100),F(1,2),F(99,100),F(1)),strict=True):
            assert F(row["target"])==f
            low = dec(f/100)
            a,b = D(0),D(1)
            for _ in range(140):
                c=(a+b)/2
                if sum(max(low,x*c) for x in q)>1:
                    b=c
                else:
                    a=c
            p=[max(low,x*a) for x in q]
            assert sum(x==low for x in p)==row["pinned"]
            close(row["bits"],sum(x*(x.ln()-y.ln()) for x,y in zip(p,q))/D(2).ln())
    print("Research note 50 | crossing rates, movie lengths and counting costs checked")


def reuse_records():
    """Check note 49 from word counts, binomial recurrences and two rotations."""
    from decimal import Decimal as D, localcontext
    from itertools import product
    from math import comb, factorial
    F = Fraction
    data = read(EXP/"reuse_records.json")
    assert data["route"] == dict(all_inputs=2**11,ready_inputs=2**5,rolling_pairs=2**9)
    for row,scale in zip(data["timing"],(1,10,100),strict=True):
        assert row["sites"] == [i*scale for i in (90,92,94)]
        assert row["length"] == 100*scale and row["ticks"] == 2*row["length"]+1
        d = [2*j-1 for j in row["sites"]]
        assert row["declared"] == d and row["joint"] == min(d)
        assert abs(F(row["frequency"])-F(min(d),row["ticks"])) < F(1,10**17)
        assert abs(F(row["precision"])-F(min(d),max(d))) < F(1,10**17)
    # Three free wheel positions, a carrier and three independent displays.
    # A view fixes the initial carrier, two changes and each visible display.
    r = data["recognition"]
    assert r["runs"] == 4**7
    for h,v in enumerate(r["coalitions"],1):
        assert v["readers"] == h and v["views"] == 4**(3+h)
        assert v["compatible"] == 4**4
        assert F(v["maximum"]) == F(1,4**(4-h))
    assert len(r["coalitions"]) == 3
    t = data["trajectories"]
    w = t["example"]
    assert w == "001011" and t["changes"] == "".join(str(int(x!=y)) for x,y in zip(w,w[1:]+w[:1]))
    assert w[::-1] not in w+w and all(x!=y for x,y in zip(w,w[::-1]))
    # Burnside counts for necklaces, then remove the reflection-invariant ones.
    from math import gcd
    for n,k in enumerate(t["oriented_rings"],1):
        total = sum(2**gcd(i,n) for i in range(n))//n
        sym = 2**((n+1)//2) if n%2 else 3*2**(n//2-1)
        assert total-sym==k
    assert len(t["oriented_rings"])==6 and t["crossing_classes"]==2**6 and t["paths_per_class"]==2
    assert data["online"]==dict(bijective_inputs=4**4,perfect_paths=4,
                                mixed_controller_pairs=factorial(4)**2,mixed_optimum="0.5625")
    # Arbitrary orthogonal controllers with rational entries, real amplitudes.
    # Order the working basis by visible bit then auxiliary index.
    def rotate(i,j,x):
        a = list(x)
        a[i],a[j] = (3*x[i]-4*x[j])/5,(4*x[i]+3*x[j])/5
        return a
    weights = []
    for a,u,v in product(range(2),repeat=3):
        x = [F(i==a) for i in range(2)]
        for fault,j in ((u,1),(v,0)):
            y = [F(0),F(0)]
            z = x+y if not fault else y+x
            x = rotate(0,2+j,rotate(1,3-j,rotate(0,1,z)))[:2]
        weights.append(sum(t**2 for t in x))
    assert sum(weights)==2 and all(0<t<1 for t in weights)
    assert sum(x*y for x,y in zip(weights,[21,3,9,15,7,1,3,5]))<=36

    def close(v,x):
        assert abs(D(v)/x-1)<D("1e-16"), (v,x)
    def h(p):
        return -(p*p.ln()+(1-p)*(1-p).ln())/D(2).ln()
    with localcontext() as c:
        c.prec=70
        for r,m in zip(data["biased"],(2,9,17,33,65),strict=True):
            assert r["readings"]==m
            tail = entropy = D(0)
            for j in range(m+1):
                prob = D(comb(m,j))*D(3)**(m-j)/4**m
                tail += prob*(int(j*2>m)+D("0.5")*int(j*2==m))
                entropy += prob*(1+D(3)**(2*j-m)).ln()/D(2).ln()
            close(r["error"],tail)
            close(r["uncertainty_bits"],entropy)
            close(r["changes_bits"],m*h(D(".25"))-entropy)
        for r,n,b in zip(data["repair"],(1,10,100,1000),(3,15,82,600),strict=True):
            m = n*6
            assert (r["rounds"],r["bits_for_99"],r["perfect_bits"])==(n,b,m)
            assert r["including_formation_bits"]==b+6
            def mass(bits,unprepared=0):
                slots = 1<<bits
                same = 1<<unprepared
                unit = D(".99")**m/same
                result = D(0)
                for j in range(m+1):
                    result += min(same,slots)*unit
                    slots -= same
                    if slots<=0:
                        return result
                    same = same*(m-j)//(j+1)
                    unit /= 99
                return result
            close(r["six_blank_bits"],mass(6))
            close(r["one_bit_less"],mass(b-1))
            close(r["attained"],mass(b))
            assert mass(b-1)<D(".99")<=mass(b)
            assert mass(b+5,6)<D(".99")<=mass(b+6,6)
            close(r["mean_error_floor_bits"],m*(h(D(".01"))-h(D(".001"))))
        for r,e in zip(data["probe"],map(D,("0",".001",".01",".05",".125",".25")),strict=True):
            assert e==D(r["outward_error"]) and D(r["final_error"])==0
            close(r["best_change_score"],(1+(1-(1-4*e)**2).sqrt())/2)
    print("Research note 49 | history ambiguities, finite repair thresholds and spin test checked")


def between_records():
    """Verify note 48 by eliminating resistors and counting weighted strings."""
    from decimal import Decimal as D, localcontext
    from itertools import combinations, combinations_with_replacement, product
    F = Fraction
    data = read(EXP/"between_records.json")

    def dec(x):
        return x if isinstance(x,D) else D(x.numerator)/D(x.denominator)

    def close(v,x):
        assert abs(D(v)/dec(x)-1)<D("1e-16"), (v,x)

    def conductance(n,s,g):
        # Wire every target to node R and every return to node L.
        net = {"L": {}, "R": {}}
        mid = (n+1)//2

        def key(i,j):
            return "R" if i<=mid-s and j>=mid+s else (i,j)

        def edge(i,j,w):
            if i!=j:
                for a,b in ((i,j),(j,i)):
                    nb = net.setdefault(a,{})
                    nb[b] = nb.get(b,F(0))+w

        for i in range(1,n+1):
            edge("L",key(i,i),g)
            for j in range(i+1,n+1):
                for a,b in [(i+1,j),(i,j-1)]:
                    edge(key(i,j),key(a,b),F(1))
        # Star-mesh reduction in order of increasing interval length.
        for k in sorted((k for k in net if isinstance(k,tuple)),key=lambda p:p[1]-p[0]):
            e = net.pop(k)
            z = sum(e.values())
            for a in e:
                net[a].pop(k)
            for a,b in combinations(e,2):
                edge(a,b,e[a]*e[b]/z)
        return net["L"]["R"]

    def chain(n,den,positions):
        # Integer counts ending in each of five classes, restricting the
        # given positions to one specified word. Sum over cuts at each step.
        start = (8,8,8,1,7)
        v = start
        for i in range(1,n+1):
            if i>1:
                l,r,p,w,u = v
                mass = sum(v)
                extend = (8*l,8*mass,8*l,l+8*w,7*l+8*u)
                v = tuple((den or 1)*x+(mass*y if den else 0) for x,y in zip(extend,start))
            if i in positions:
                v = (0,0,0,v[3],0)
        return sum(v)

    # Directly check that local activation and pairwise grammar agree on
    # the possible strings, without using the construction by intervals.
    labels = "LRabcd01234567"
    legal = {"L":labels,"R":"R",**{b:"R" for b in "abcd"},
             **{b:b+"R" for b in "01234567"}}
    strings = ["L"]
    for _ in range(6):
        strings = [s+a for s in strings for a in legal[s[-1]]]
    assert len(strings)==199 and data["swaps"]==8**3
    assert len(data["balance"])==6
    for a in data["balance"]:
        alpha = F(a["alpha"])
        z = sum(F(1,4)**sum(i in "abcd" for i in x)
                * F(1,8)**sum(x[k-1]=="L" and x[k].isdigit() for k in range(1,7))
                * alpha**sum(x[k-1]==x[k] and x[k].isdigit() for k in range(1,7))
                for x in strings)
        assert F(a["partition"])==z and a["states"]==199
        assert a["flows"]==2*(6+2*4*6+8*6+2*8*15)
    assert len(data["first_hit"])==4
    for a in data["first_hit"]:
        g = F(a["gamma"])
        cap = conductance(a["n"],a["spacing"],g)
        assert cap==F(a["capacity"])
        close(a["fraction_of_first_entries"],cap/(a["n"]*g))

    with localcontext() as ctx:
        ctx.prec = 60
        def surprise(p):
            return -dec(p)*dec(p).ln()/D(2).ln() if p else D(0)

        def erased(c,rates):
            h = surprise(1-c)+8*surprise(c/8)
            return (len(rates)-1)*h-sum(surprise(c)+surprise(d-c)-surprise(d) for d in rates)

        assert [t["readers"] for t in data["bridge"]]==[2,3,5]
        for row in data["bridge"]:
            r = row["readers"]
            p = D(2)**(-D(1)/r)
            close(row["equalizing_rate"],p)
            close(row["factor"],1/(p**(1-r)-1))
            close(row["honest_95_erased_bits"],erased(F(19,20),[F(1)]*r))
            # Conditional product laws with silence, two words and a
            # fractional chance that a unanimous answer is authentic.
            probs = [(D(i)/4,D(j)/4) for i in range(5) for j in range(5-i)]
            for table in combinations_with_replacement(probs,r):
                d = sum(x+y for x,y in table)/r
                a,b = D(1),D(1)
                for x,y in table:
                    a,b = a*x,b*y
                for f,g in product([D(0),D("0.5"),D(1)],repeat=2):
                    t,u = f*a,g*b
                    e = 1-max(t,u,1-t-u)
                    assert (2*p-1)*e <= d-t-u+D("1e-56")

        assert [t["n"] for t in data["inspections"]]==[101,1001,10001,1001,1001]
        for row in data["inspections"]:
            n,s,g = row["n"],row["spacing"],F(row["gamma"])
            k = n//2+1
            z = 2*n+1+sum(range(1,n+1))
            assert z==row["partition"]
            # Count possible placements of the start for each length.
            def cover(a,b):
                return F(sum(max(0,min(a,n-l+1)-max(1,b-l+1)+1) for l in range(1,n+1)),z)
            d,m,b = cover(k-s,k-s),cover(k,k),cover(k-s,k+s)
            beta = 1/(1+g/2)
            c = beta*b
            for field,val in dict(edge=d,center=m,all_active=b,authentic=c,
                                  precision=c/m,both_directions=beta*c,first_word=c+(b-c)/2,
                                  middle_error=m-c,pair_bound=dec(d-c)*(1+D(2).sqrt()),
                                  erased_bits=erased(c,[d,m,d]),first_entries=2*n*g/(2+g)/z,
                                  successes_lower=beta*g*(2*s+1)/z/(1+4*s*g),
                                  successes_upper=beta*g*n/z/(1+s*g)).items():
                close(row[field],val)
        # Resolve each gap by the two end bonds and one bit telling
        # whether every intermediate bond is present. No inclusion-exclusion.
        assert len(data["bodies"])==5 and len(data["links"])==2
        def gap(s,p):
            h = p**(s-2)
            for u,v,w in product((0,1),repeat=3):
                yield u,v,u*v*w,p**(u+v)*(1-p)**(2-u-v)*(h if w else 1-h)
        def mass(s,p,out):
            good,lost = F(0),F(0)
            for x,y in product(gap(s,p),repeat=2):
                prob = x[3]*y[3]
                if x[2] or y[2]:
                    lost += prob
                elif x[1] or y[0]:
                    good += prob*(x[0] or out)*(y[1] or out)
            return good,lost
        for t in data["links"]:
            assert t["interval_states"]==247 and t["balanced_edges"]==889
            assert mass(3,F(t["p"]),F(0))[0] == F(t["three_bodies_given_cover"])
        for t in data["bodies"]:
            n,s,p,g = t["n"],t["spacing"],F(t["bond"]),F(t["gamma"])
            k = (n+1)//2
            z = 2*n+1+n*(n+1)//2
            def active(i):
                # Sum over rectangles by whether each outer bond can exist.
                return sum(F((i-1 if u else 1)*(n-i if v else 1),z)*(1-(1-p)**(u+v))
                           for u,v in product((0,1),repeat=2))
            a,d = active(k-s),active(k)
            passed,same = mass(s,p,p*F(k-s-1,k-s))
            prob = F((k-s)**2,z)
            c = passed*prob/(1+g/2)
            for field,v in dict(edge=a,center=d,authentic=c,precision=c/d,
                                both_directions=c/(1+g/2),same_component=prob*same,
                                erased_bits=max(D(0),erased(c,[a,d,a]))).items():
                if v==0:
                    assert D(t[field])==0
                else:
                    close(t[field],v)
        assert [F(a["cut"]) for a in data["cuts"]]==[F(0)]+[F(1,10**p) for p in (10,8,6,4,2,0)]
        for row in data["cuts"]:
            k = F(row["cut"])
            den = k.denominator if k else 0
            n,s = row["n"],row["spacing"]
            m = (n+1)//2
            z = chain(n,den,set())
            mid = 8*chain(n,den,{m})
            same = 8*chain(n,den,{m-s,m,m+s})
            no_cuts = chain(n,0,set())*(den or 1)**(n-1)
            for field,v in dict(no_cut=F(no_cuts,z),center=F(mid,z),agree=F(same,z),
                                precision_ceiling=F(same,mid)).items():
                close(row[field],v)
    print("Research note 48 | calibrated reports, conductances and intervening states checked")


def age_order():
    """Independent checks on the age limits and note 47's equilibrium law."""
    from decimal import Decimal as D, localcontext
    from itertools import product
    from math import comb
    F = Fraction
    data = read(EXP/"age_order.json")
    age = data["age"]

    def close(value, ref):
        assert abs(D(value)/ref-1) < D("1e-16"), (value, ref)

    def above(value, ref, digits=12):
        assert 0 <= D(value)-ref <= D(10)**(-digits), (value, ref)

    # Enumerate directed partial matchings by choosing a partner or leaving
    # the first vertex out. Confirm the conditional count for one known edge.
    def graphs(vertices):
        if not vertices:
            yield ()
            return
        i, others = vertices[0], vertices[1:]
        yield from graphs(others)
        for j in others:
            for rest in graphs([a for a in others if a!=j]):
                for e in [(i,j),(j,i)]:
                    yield (e,)+rest

    gs = list(graphs(list(range(6))))
    counts = [sum(len(v)==k for v in gs) for k in range(4)]
    assert counts == data["directed_matchings"] and len(set(gs))==331
    known = [v for v in gs if (0,1) in v]
    prob = F(counts[-1],len(gs))
    joint = F(sum(len(v)==3 for v in known),len(known))
    assert joint == F(12,25)
    # Competing continuous rates h=g=1 in units of 3/lambda. Integrate
    # T^2 exp(-3T) and (1-exp(-T))^2 exp(-T) over the matching age.
    once = F(2,3**3)
    both = 1-2*F(1,2)+F(1,3)
    assert F(data["once_fraction"])==prob*once and F(data["both_fraction"])==prob*both
    assert F(data["comparison_fraction"])==prob*once/64/27

    # Reconstruct input bits from the output, varying just one missing bit.
    contexts = 0
    ready = []
    for w,c in product(range(8),repeat=2):
        b = w ^ (7*(c.bit_count()%2))
        u = c ^ (7*(b.bit_count()%2))
        if u==0:
            ready.append((b,w,c))
        for i in range(3):
            if c & (1<<i):
                continue
            d = c | (1<<i)
            alt = w ^ (7*(d.bit_count()%2))
            assert b^alt == 7 and (b.bit_count()+alt.bit_count())%2 == 1
            contexts += 1
    assert len(ready)==8 and set((w,c) for b,w,c in ready)==set(product([0,3,5,6],[0,7]))
    assert data["collision"] == dict(band_states=64,blind_contexts=contexts,reflection_states=1000,
                                     parity_flips=24,input_pairs=64,clockless_words=[1,2])
    # Reversing a stride and applying the rule again includes n=2, where
    # both phase levels belong to the special band.
    for n in (2,3,4,6):
        def move_then_reverse(k,b):
            if any(i<n-2 for i in k):
                return tuple(n-1-(i+2)%n for i in k),b
            u = sum((j+2-n)<<i for i,j in enumerate(k))
            c = u ^ (7*(b.bit_count()%2))
            w = b ^ (7*(c.bit_count()%2))
            return tuple(n-2+((w>>i)&1) for i in range(3)),c
        for k,b in product(product(range(n),repeat=3),range(8)):
            assert move_then_reverse(*move_then_reverse(k,b))==(k,b)

    with localcontext() as ctx:
        ctx.prec=65
        pi = D("3.14159265358979323846264338327950288419716939937510582")
        close(age["log_mse_even"],pi*pi/6)
        close(age["log_mse_odd_hidden_floor"],pi*pi/12)
        limit = age["terms"]-1
        assert limit==128
        s = sum(D(comb(2*j,j))/4**j/D((4*j+1)**3).sqrt() for j in range(limit+1))
        hi = 4*(s+1/(8*limit*D(3).sqrt()))/D("3.14159").sqrt()**3
        above(age["coefficient_upper"],hi)
        above(age["factor_1_1_upper"],hi*D("1.1").ln())
        assert D(age["factor_1_1_upper"]) < D("0.07422")
        y = D("1.21")
        close(age["exponential_success"],y**(-1/(y-1))*(1-1/y))
        assert [t["classes"] for t in data["fixed"]]==[2,32]
        for row in data["fixed"]:
            n = row["classes"]
            assert row["ratio"]==100
            rates = [D(100)**i for i in range(n)]
            chances = [max(a,b)/(a+b) for a,b in product(rates,repeat=2)]
            close(row["accuracy"],sum(chances)/n**2)
            tau = sum((2*x-1)**2 for x in chances)/n**2
            close(row["kendall"],tau)
            close(row["accuracy_ceiling"],(1+tau.sqrt())/2)
        assert [t["n"] for t in data["wheels"]]==[2,8,64,256,1024,4096,16384]
        H = [D(0)]
        for row in data["wheels"]:
            n = row["n"]
            while len(H)<n:
                H.append(H[-1]+D(1)/len(H))
            diff = sum((x-y)**2 for x,y in zip(H,reversed(H)))
            close(row["log_mse"],pi*pi/6-diff/(2*n))
            close(row["hidden"],pi*pi/6-diff/(4*n))
        assert [t["n"] for t in data["trials"]]==[64,256,1024,4096,16384]
        for row in data["trials"]:
            n = row["n"]
            k = n.bit_length()-1
            assert F(row["rate"]) == F(k,n)
            lam = D(k)/n
            q = 1/(1+lam)
            r = 2/(2+lam+(lam**2+4*lam).sqrt())
            # Condition on the signed noise instead of the excess ticks.
            c = (1-r)/(1+r)
            fail = c*r*(1-q)+1/(1+r)-c*q*q/(1-r*q)
            # Sum the negative binomial probabilities from the other end.
            term = (1-q)**2
            wrap = D(1)
            for j in range(n-1):
                wrap -= (j+1)*term
                term *= q
            above(row["insufficient_margin_upper"],fail)
            above(row["wrap_upper"],wrap)
            bound = D(row["all_three_lower"])
            assert 0<=1-3*(fail+wrap)-bound<=D("1e-12")
            def decimal(x):
                return D(x.numerator)/x.denominator
            p = decimal(prob*once/n**6)
            close(row["prepared_fraction"],p)
            close(row["certified_fraction_rounded"],p*bound)
            above(row["local_posterior_ceiling"],decimal(joint*once/n**4),36)
    print("Research note 47 | age, order, missing reports and stationary weights checked")


def collision_evidence():
    """Check note 46 by the Boolean cube resolvent and complex amplitudes."""
    import cmath
    from itertools import product
    from math import comb, pi
    F = Fraction
    data = read(EXP/"collision_evidence.json")
    gas = data["stationary"]

    def hits(n,rate=F(5,7)):
        # Walsh eigenvalues of the unrestricted, killed hypercube walk.
        def g(j):
            return sum(F((-1)**a*comb(j,a)*comb(n-j,b),1)/(1-rate*(n-2*(a+b))/15)
                       for a in range(j+1) for b in range(n-j+1))
        return [g(j)/g(0) for j in range(n+1)]

    def near(s,exact):
        assert abs(F(s)/exact-1)<F(1,10**17), (s, exact)

    h, e = hits(12), hits(8)
    assert h == list(map(F,gas["first_hits"])) and e == list(map(F,gas["restricted_hits"]))
    match = F(5*3,2**15)
    assert match == F(gas["matching"])
    # Enumerate all unsigned graphs at the turn. Integrate the two
    # independent signs by their conditional zero probabilities.
    W = dict.fromkeys(gas["classes"],F(0))
    by_size = [F(0)]*13
    for mask in range(1,4096):
        j = mask.bit_count()
        u,v = (mask & 3).bit_count(), ((mask>>2) & 3).bit_count()
        no = (F(1),F(0),F(1,2))
        during = (1-no[u])*(1-no[v])/2
        partial = 1-no[u]*no[v]-during
        by_size[j] += during
        W["during"] += during*h[j]**2
        W["partial"] += partial*h[j]**2
        if u+v:
            W["cancel"] += no[u]*no[v]*h[j]**2
        else:
            W["never"] += e[j]**2
            W["early"] += e[j]*(h[j]-e[j])
            W["late"] += e[j]*(h[j]-e[j])
            W["gap"] += (h[j]-e[j])**2
    total = sum(W.values())
    near(gas["local_nonzero_precision"],3*W["during"]/(3*W["during"]+2*W["partial"]))
    for key,x in {**W,"one_turn":total,"aligned_triangle":h[3]**2/3,
                  "balanced_comparison":2*min(W["early"],W["during"])}.items():
        row = gas["classes"][key] if key in W else gas[key]
        mass = 2*x/7
        assert F(row["mass_given_matching"]) == mass
        near(row["per_tick"],match*mass)
        near(row["given_one_turn_return"],x/total)
        near(row["neutral_per_tick"],match*mass/27)
    assert F(gas["one_more_intact_step"])==F(2,7)
    near(gas["survival_ten_quiet_steps"],F(2,7)**10)
    for row in gas["lifetime"]:
        t, rate = row["steps"], F(row["rate"])
        q = hits(12,rate)
        core = sum(m*x*x for m,x in zip(by_size,q))
        near(row["per_tick"],match*core*(1-rate)**(t+1)/27)
        near(row["leading_ratio"],core/(8*(rate/15)**4))

    # Fourier transform the physical interaction directly and work in
    # momentum space with arbitrary incoming momenta. All tests are local.
    w = cmath.exp(2j*pi/3)
    states = list(product(range(3),repeat=3))
    def close(x,y):
        assert abs(x-y)<2e-12, (x,y)
    def vector(o):
        phase = [w**sum((x[i]-x[(i+1)%3]-o[i])%3==0 for i in range(3)) for x in states]
        return {q:sum(a*w**(-sum(i*j for i,j in zip(x,q))) for x,a in zip(states,phase))/27
                for q in states}

    shifts = [(j,)*3 for j in range(3)]
    twirl = [[0j]*3 for _ in range(3)]
    for a,b in product(range(3),repeat=2):
        amplitudes = vector((a,b,(-a-b)%3))
        f = [amplitudes[q] for q in shifts]
        for i,j in product(range(3),repeat=2):
            twirl[i][j] += f[i]*f[j].conjugate()/9
            close(abs(f[j])**2,1/3)
        for k in states:
            for site in range(3):
                for turn in (0,1,2):
                    for result in range(3):
                        paths = [f[i]*w**(-turn*(k[site]+i))*f[(i-result)%3].conjugate()
                                 for i in range(3)]
                        close(abs(sum(paths))**2,int(result==turn))
                        close(sum(abs(v)**2 for v in paths),1/3)
    for i,j in product(range(3),repeat=2):
        close(twirl[i][j],int(i==j)/3)
    base = vector((0,0,0))
    f = [base[q] for q in shifts]
    def correlation(ny):
        return -abs(f[0])**2+2*(f[2].conjugate()*f[1]*1j**ny).real
    close(correlation(0)-3*correlation(2),float(F(data["tests"]["mermin"])))
    assert data["contacts"] == dict(contact_patterns=343, support_counts={"1":1,"3":72,"9":270},
                                     aligned=18, signed_turns=2058)
    for row in data["tests"]["timing_limits"]:
        p = float(F(row["witness"]))
        v = (1-p)/2
        neutral = (sqrt(p)+2*sqrt(v))**2/3
        close(float(row["ordinary"]),(1+3*neutral)/4)
        # The positive eigenvalue of the off-diagonal branch matrix.
        d = (float(row["best_with_side_information"])-0.5)*4/3
        close(d*d-v*d-2*p*v,0)
        assert 0 <= d <= 2/3+1e-12 and float(row["ordinary"]) <= float(row["best_with_side_information"])+1e-12
    print("Research note 46 | first returns, reversed turns, triangle phases and timing tradeoffs checked.")


def writing_repair():
    """Recount by marking rings. Solve spin means by tridiagonal elimination."""
    from decimal import Decimal as D, localcontext
    from math import comb, factorial
    from itertools import product
    data = read(EXP/"writing_repair.json")
    assert data["units"] == 257 and data["digits"] == 24 and data["freshness_window"] == 16
    assert (data["alignment"], data["proposal"], data["release"], data["inspection"],
            data["bond_rate"]) == ("9999999/10000000", "1/100000", "1/1000000", "1/100000", "1/10000000000000000")
    with localcontext() as ctx:
        ctx.prec = 72
        r, b, c = D("0.9999999"), D("1e-6"), D("1e-5")
        one, zero = D(1), D(0)
        h, a, d = r/(1+r*r), D("1e-5"), D("1e-16")

        def check(row, key, value, tol="1.01e-24"):
            assert abs(D(row[key])-value) < D(tol), (key, row[key], value)

        def solve(rate, start, contact=False):
            n = len(start)
            if n == 1:
                return [(rate*start[0]+(r if contact else zero))/(1+rate)]
            rhs = [rate*x for x in start]
            diag = [1+rate]*n
            if contact:
                rhs[0] += h
            off = [-h if contact else -r]+[-h]*(n-2)
            for j in range(1,n):
                q = (-h if j < n-1 else -r)/diag[j-1]
                diag[j] -= q*off[j-1]
                rhs[j] -= q*rhs[j-1]
            rhs[-1] /= diag[-1]
            for j in reversed(range(n-1)):
                rhs[j] = (rhs[j]-off[j]*rhs[j+1])/diag[j]
            return rhs

        responses = {}
        for n in range(1,255):
            start = solve(b,[zero]*n,True)
            responses[n] = (solve(c,[zero]+start[1:])[0],
                            solve(c,[zero]+[r**i for i in range(2,n+1)])[0],
                            solve(c,[one]+[zero]*(n-1))[0], start[0])
        for row in data["lengths"]:
            for key,v in zip(("forced_response","passive_correlation","damage_response","before_damage"),
                             responses[row["length"]],strict=True):
                check(row,key,v)

        # Construct the full 16-state spin law, invert both stopped generators
        # and compare two opposite damage pulses against the linear method.
        states = list(product((-1,1), repeat=4))
        def equilibrium(s, x):
            w = one if x is None else 1+r*x*s[0]
            for u,v in zip(s,s[1:]):
                w *= 1+r*u*v
            return w/16

        def evolve(rates, x, initial):
            p = [equilibrium(s,x) for s in states]
            q = [[zero]*16 for _ in states]
            for i,s in enumerate(states):
                for j,t in enumerate(states):
                    if sum(u != v for u,v in zip(s,t)) == 1:
                        q[i][j] = p[j]/(p[i]+p[j])
                q[i][i] = -sum(q[i])
            assert all(abs(p[i]*q[i][j]-p[j]*q[j][i]) < D("1e-68")
                       for i in range(16) for j in range(16))
            M = [[(rates if i==j else zero)-q[j][i] for j in range(16)]
                 + [initial[i]*rates] for i in range(16)]
            for i in range(16):
                M[i] = [v/M[i][i] for v in M[i]]
                for j in range(16):
                    if i != j:
                        M[j] = [v-M[j][i]*u for v,u in zip(M[j],M[i])]
            return [row[-1] for row in M]

        m,f,y,w = responses[4]
        mean = lambda p: sum(t*s[0] for t,s in zip(p,states))
        for x in (-1,1):
            written = evolve(b,x,[equilibrium(s,None) for s in states])
            assert abs(mean(written)-x*w) < D("1e-55")
            for pulse in (-1,1):
                for distribution,k in ((written,m),([equilibrium(s,x) for s in states],f)):
                    damaged = [zero]*16
                    for s,p in zip(states,distribution):
                        damaged[states.index((pulse,)+s[1:])] += p
                    assert abs(mean(evolve(c,None,damaged))-(x*k+pulse*y)) < D("1e-55")

        gates = data["gates"]
        err = (1-r)/2
        check(gates,"accept_given_eligible",1/(1+r)**3)
        check(gates,"passive_correct_at_each_margin",(1-err)**3)
        check(gates,"both_inputs_ceiling_per_admission",6*err**2-4*err**3)
        check(gates,"minimum_gate_probability",(err/(1-err))**3)
        assert D(gates["balanced_three_at_release"]) == one/8
        assert [row["activity"] for row in data["ensembles"]] == [1,5,20]
        for row in data["ensembles"]:
            z = row["activity"]
            # Expand the excess weight of a ring by marking that ring.
            # Marked vertices carry an arbitrary permutation. On the remaining
            # vertices choose the domain and range of the partial map.
            def counts(k):
                base = [0]*258
                for m0 in range(k,258):
                    base[m0] = sum(comb(m0,j)*comb(m0-k,j)*factorial(j)*z**j
                                   for j in range(m0-k+1))
                power = [(r*z)**j for j in range(258)]
                return [sum((comb(m0-k,j)*factorial(j)*base[m0-j]*power[j]
                             for j in range(m0-k+1)),zero) for m0 in range(258)]

            Z, two, three = (counts(k) for k in (0,2,3))
            mass = {n: (factorial(253)//factorial(254-n))*z**(n-1)*two[256-n]/three[256]
                    for n in range(1,255)}
            assert abs(sum(mass.values())-1) < D("1e-65")
            m,f,y,w = (sum(p*responses[i][j] for i,p in mass.items()) for j in range(4))
            pe = three[256]/Z[257]
            admitted = pe/(1+r)**3
            hz = d*(257+2*z*257**2)
            loss, stale = hz*(1/b+1/c), D(1)/8000000+16*(a+hz)
            both = 3*(w+m)-5-loss-stale
            all_four = both-3*y
            check(row,"eligible",pe)
            check(row,"admitted",admitted)
            check(row,"singleton_given_eligible",mass[1])
            check(row,"passive_flux_per_time",1/(1/(a*admitted)+1/b))
            check(row,"graph_loss_upper",loss)
            check(row,"freshness_loss_upper",stale)
            check(row,"forced_before_damage",w)
            check(row,"forced_head_response",m)
            check(row,"passive_head_correlation",f)
            check(row,"damage_response",y)
            check(row,"contact_direction_lower",(D("1.875")-D("1.5")*(1-w)-hz/b)/2,"2e-24")
            check(row,"three_heads_without_donor_lower",(D("1.75")-D("1.5")*(1-w)-hz/b)/2,"2e-24")
            assert D(row["one_head_without_donor"]) == one/2
            for key,v in (("forced_both_three_lower",both),("forced_all_four_lower",all_four),
                          ("passive_three_lower",1-D("1.5")*(2-f-r)-loss-stale),
                          ("forced_both_per_attempt_lower",pe*both),
                          ("forced_all_four_per_attempt_lower",pe*all_four)):
                assert 0 <= v-D(row[key]) < D("1.01e-23"), (key,v)
    print("Research note 45 | marked cycles, independent spin equations and full state recovery checked.")


def shared_renewal():
    """Check note 44 by an independent-state Green function, with no killed matrix solve."""
    from decimal import Decimal as D, localcontext
    from math import comb
    data = read(EXP/"shared_renewal.json")
    assert data["grid"] == dict(truth=[256]*2, reports=[512-7**3]*2, three=[1]*2)
    assert data["changed_bit_paths"] == 2**7
    assert data["controls"] == dict(no_transfer="1/8", hidden="1/2", erased_states_per_input=64)

    # Compare all pairs of snapshots for the row and column reports.
    rows = [0b111 << (3*i) for i in range(3)]
    cols = [0b001001001 << i for i in range(3)]
    assert sum((r & c).bit_count() == 1 for r in rows for c in cols) == 9
    for p in range(512):
        for q in range(512):
            conflicts = sum((r & c & p & ~q) != 0 for r in rows if p & r == r
                            for c in cols if not q & c)
            assert conflicts <= (p ^ q).bit_count()
    # A line with equal edge conductances has crossing rate 1/L^2.
    for length in (2,3,9,25):
        p = [Fraction(0), Fraction(1,length)]
        for _ in range(1,length):
            p.append(2*p[-1]-p[-2])
        assert p[-1] == 1 and p[1]/length == Fraction(1,length**2)
        assert sum((p[i+1]-p[i])**2 for i in range(length))/length == p[1]/length

    def weights(n):
        # Recursion on the partner of one specified atom.
        prev, cur = [1], [1]
        for k in range(2, n+1):
            nxt = cur+[0]*(k//2+1-len(cur))
            for i,v in enumerate(prev):
                nxt[i+1] += (k-1)*v
            prev,cur = cur,nxt
        return cur

    m = data["microscopic"]
    assert m["n"] == 6 and m["proposals"] == 90*m["states"]
    assert m["states"] == sum(c*(2*5**i-2**i) for i,c in enumerate(weights(6)))
    assert [r["n"] for r in data["sizes"]] == list(range(12,57,4))
    for row in data["sizes"]:
        n = row["n"]
        counts = weights(n)
        z2 = sum(c*2**i for i,c in enumerate(counts))
        z5 = sum(c*5**i for i,c in enumerate(counts))
        z = 2*z5-z2
        assert z == int(row["z"])
        # Mark the two atoms of a distinguished unmarked bond.
        starts = 2*comb(n,2)*sum(c*2**i for i,c in enumerate(weights(n-2)))
        # Reverse flux from two marks, with at least one of them exposed.
        reverse = 2*comb(n,2)*comb(n-2,2)*3*sum(c*2**i for i,c in enumerate(weights(n-4)))
        expected = dict(empty=z2, rate=starts, spacing=Fraction(z*z,starts),
                        uninterrupted_cap=min(z,Fraction(2*(n//2)*starts,3)),
                        second_rate=reverse, varied_rates_cap=min(z,(n//2-1)*reverse),
                        ordinary_survivor_cap=min(z,4*(n//2)*starts))
        for name,k in (("three",3), ("five",5)):
            small = sum(c*comb(i,j)*2**j*3**(i-j) for i,c in enumerate(counts)
                        for j in range(min(i+1,k)))
            expected[name] = 2*(z5-small)
        for key,total in expected.items():
            digits = len(row[key].split(".")[1])
            assert abs(Fraction(row[key])-Fraction(total,z)) <= Fraction(1,2*10**digits)

    # One bond has a 3 by 3 killed generator. Expand products of its three
    # exponential modes and integrate over time. The first-hit transform is
    # the occupation integral divided by its value from the empty state.
    def green(row, trial):
        n = row["n"]
        eps = D(1)/trial["slow"]
        half = D("0.5")
        d = half*(1+eps)

        def det(x):
            return (d-x)*((3-x)*(1-x)-2)-half*(1-x)

        roots = []
        for low,high in ((D(0),half),(half,D(2)),(D(2),D(5))):
            assert det(low)*det(high) < 0
            for _ in range(265):
                mid = (low+high)/2
                if det(low)*det(mid) <= 0:
                    high = mid
                else:
                    low = mid
            roots.append((low+high)/2)
        coeff = [[],[],[]]
        for i,x in enumerate(roots):
            y,z = roots[(i+1)%3],roots[(i+2)%3]
            denom = (x-y)*(x-z)
            for j,v in enumerate(((d-y)*(d-z)+half, y+z-d-3, D(1))):
                coeff[j].append(v/denom)
        assert all(abs(sum(v)-int(i==0)) < D("1e-65") for i,v in enumerate(coeff))
        polynomials = {(0,0): {(0,0):D(1)}}
        p = q = D(0)
        for ell,w in enumerate(weights(n)[1:],1):
            old,polynomials = polynomials,{}
            rates = {(r,s):1/(r*roots[0]+s*roots[1]+(ell-r-s)*roots[2]+eps*comb(n-2*ell,2))
                     for r in range(ell+1) for s in range(ell-r+1)}
            for a in range(ell+1):
                for b in range(ell-a+1):
                    j = 1 if a else (2 if b else 0)
                    values = {}
                    for (r,s),c in old[a-int(j==1), b-int(j==2)].items():
                        for addr,v in zip(((r+1,s),(r,s+1),(r,s)),coeff[j]):
                            values[addr] = values.get(addr,0)+c*v
                    polynomials[a,b] = values
                    if b < 5 and a+b:
                        continue
                    integral = sum(c*rates[t] for t,c in values.items())
                    if a+b == 0:
                        base = integral
                    else:
                        h = integral/base
                        assert 0 <= h <= 1
                        mass = w*comb(ell,a)*comb(ell-a,b)*2**(ell-a+1)
                        p += mass*h
                        q += mass*h*h
        for key,answer in (("past",p),("both",q)):
            assert abs(D(trial[key])-answer/int(row["z"])) <= D("5.01e-33"), (key,trial,answer)

    study, = [r for r in data["sizes"] if r["n"] == 48]
    assert [v["slow"] for v in study["strict"]] == [1,10**6,10**9,10**12]
    assert (Fraction(study["strict"][-1]["both"])-Fraction(study["uninterrupted_cap"])
            > Fraction(97513525,10**8))
    with localcontext() as context:
        context.prec = 86
        for trial in study["strict"]:
            green(study, trial)
    print("Research note 44 | certificate geometry, passage rates, matching counts and occupation integrals checked.")


def shared_spin():
    """Separate checks by branching, magnetic amplitudes and backward probabilities."""
    from math import comb
    f = Fraction
    d = read(EXP/"shared_spin.json")
    for n, a, b, count in d["slices"]:
        assert count == comb(n, a+b)*comb(a+b, b)
    assert len(d["slices"]) == 4 and len(d["spins"]) == 11
    for n, a, b, first, second in d["spins"]:
        r = f(a*b, (n-a)*(n-b))
        assert f(first) == r
        assert f(second) == r*f((a-1)*(b-1), (n-a-1)*(n-b-1)) <= r*r
    assert [100, 2, 2, "1/2401", "1/22591009"] in d["spins"]
    # Spin one at magnetic weight one. Normalize the three one-down vectors.
    basis = [(1,-1,0,0), (0,0,1,-1), (1,1,-1,-1)]
    def dot(u, v):
        return sum(a*b for a, b in zip(u, v))
    def scatter(u, v):
        w = (u[0], u[2], u[1], u[3])
        return f(u == v, 3)+f(2*dot(w,v)**2, 3*dot(u,u)*dot(v,v))
    t0, t1, t2 = [[[f(x) for x in row] for row in matrix] for matrix in d["transitions"]]
    assert t0 == [[f(1, 2)]*2]*2 and t2 == [[1]]
    assert t1 == [[scatter(u,v) for v in basis] for u in basis]
    assert all(row == list(col) and sum(row) == 1 for row, col in zip(t1, zip(*t1)))

    # Independently propagate amplitudes from the product of two singlets.
    # Bits 3,2,1,0 represent spins 1,2,3,4.
    def exchange(psi, i):
        return [psi[w ^ (3 << i)] if ((w >> i) & 3) in (1, 2) else psi[w] for w in range(16)]

    def pulse(psi, sign=1):
        return [(a-sign*1j*sqrt(2)*b)/sqrt(3) for a,b in zip(psi, exchange(psi, 1))]

    def part(psi, triplet, i=2):
        return [(a+(1 if triplet else -1)*b)/2 for a,b in zip(psi, exchange(psi, i))]

    def same(v, w):
        return max(abs(a-b) for a,b in zip(v, w)) < 1e-13

    def weight(v):
        return sum(abs(a)**2 for a in v)

    initial = [{5:0.5, 6:-0.5, 9:-0.5, 10:0.5}.get(w,0) for w in range(16)]
    after = pulse(initial)
    assert same(pulse(after,-1), initial)
    echo = 0
    for first in (0,1):
        state = part(after, first)
        assert same(state, part(after, first, 0))
        echo += weight(part(pulse(state,-1), 0))
        for coin in (0,1):
            turned = exchange(state,0) if coin else state
            for second in (0,1):
                final = part(pulse(turned), second)
                assert abs(weight(final)-0.25) < 1e-13
                assert same(final, part(final, second, 0))
                # The normalized final ray is fixed by the last reading alone.
                target = part(after, second)
                overlap = sum(a.conjugate()*b for a,b in zip(target, final))
                assert abs(abs(overlap)**2-weight(target)*weight(final)) < 1e-13
    assert abs(echo-0.5) < 1e-13

    # Count singlets by adding spins one by one, including the outer branches.
    outer = [1]
    for _ in range(96):
        outer = [(outer[j-1] if j else 0)+(outer[j+1] if j+1 < len(outer) else 0)
                 for j in range(len(outer)+1)]
    weights = [2*outer[0], 3*outer[2], outer[4]]
    cases = [(d["monitoring"], [f(w, sum(weights)) for w in weights], f(25, 97)),
             (d["unrestricted"], [f(w, 16) for w in (2,9,5)], f(1, 4))]
    lengths = [0,12,48,96,192,384,768]
    for study, prior, cap in cases:
        assert study["n"] == 100 and [f(x) for x in study["weights"]] == prior
        assert f(study["solo"]) == cap == (prior[0]/2)/(prior[0]/2+prior[1]/3)
        assert [row["L"] for row in study["table"]] == lengths

    # Condition on the last ST and walk into its past. Count arrivals at ST.
    past = [(1,0,0)]
    for length in range(max(lengths)+1):
        if length in lengths:
            k = (5*length+11)//12
            assert sum(sum(t) for t in past) == 6**length
            g = 1-f(sum(comb(length,i) for i in range(k)), 2**length)
            bad = 1-f(sum(sum(t) for t in past[:k]), 6**length)
            for study, prior, cap in cases:
                row = study["table"][lengths.index(length)]
                assert row["threshold"] == k
                p, q = prior[0]*g/2, prior[1]*bad/3
                for key, expected in dict(accept=p+q, both=p, false=q,
                                          retained=g, precision=p/(p+q)).items():
                    assert abs(f(row[key])-expected) <= f(1, 2*10**12)
        newer = [[0,0,0] for _ in range(len(past)+1)]
        for i, (a,b,c) in enumerate(past):
            newer[i+1][0] = 3*a+b+2*c
            newer[i][1] = a+3*b+2*c
            newer[i][2] = 2*(a+b+c)
        past = newer
    print("Research note 43 | spin multiplicities, exchange probabilities and reverse histories checked.")


def twin_origins():
    """Independent coefficient recurrences and checks on the two sampling laws."""
    from math import factorial, log2
    f = Fraction
    data = read(EXP/"twin_origins.json")

    def check(given, x):
        assert abs(float(given)-float(x)) < 5.2e-13, (given, x)

    # Z' = (mu + 4*c*x**3 + 2*M*lambda*x*f'/f) Z.
    # Obtain f'/f from its own differential equation, without powers of series.
    M, N, lam = 4096, 126, f(1, 20)
    c = f(13*M, 100)*lam**2
    parts = []
    assert len(data["samples"]) == 3
    for row in data["samples"]:
        assert row["N"] == N and row["k"] == 12
        d = f(row["single"])
        deriv = [f(0) if row["even"] else f(1)]
        for j in range(N//2):
            deriv.append((int(j == 0)-sum(deriv[i]*deriv[j-i] for i in range(j+1)))/(j+1))
        weights = [deriv[j]*lam**(j+1) for j in range(N//2+1)]

        def series(mu, m):
            z = [f(1)]
            for n in range(1, N+1):
                r = mu*z[-1]+(4*c*z[n-4] if n >= 4 else 0)
                r += 2*m*sum(weights[j]*z[n-2*j-2] for j in range(n//2))
                z.append(r/n)
            return z

        z = series(100, M)
        parts.append(z[N])
        t = N-4
        unmarked = series(0, M)
        competitors = series(100, M-1)

        def mean(i):
            return sum(weights[j]*z[i-2*j-2] for j in range(i//2))/z[i]

        k = mean(N)
        r = lam**2*z[t]/z[N]/k
        space = range(0, t//2+1, 2 if row["even"] else 1)
        counts = {i: lam**i*competitors[t-2*i]/factorial(i)/z[t] for i in space}
        assert sum(counts.values()) == 1 and sum(i*p for i, p in counts.items()) == mean(t)
        q = 1/(1+2*d+2*mean(t))
        high = sum(p/(1+2*d+2*i) for i, p in counts.items())
        busy = 1-counts[0]
        miss = sum(unmarked[t-i]*100**i/factorial(i)/(1+20*i) for i in range(t+1))/z[t]
        for key, x in dict(bonds=M*k, free=100*z[N-1]/z[N], releases=M*r*k/2,
                           candidates=r, residual=mean(t), crowded=busy, slot_loss=miss,
                           pair_min=q, pair_max=high, one_min=r*q, one_max=r*high,
                           unique_turnover_min=r*(q-busy-4*miss),
                           both_turnover_min=r*(q*q-busy-8*miss),
                           mean_duration=1/(r+d)).items():
            if key == "mean_duration" and not row["even"] and not d:
                assert row[key] is None
            else:
                check(row[key], x)
    assert parts[1] == parts[2] and abs(log2(parts[1]/parts[0])-float(data["conditioning_bits"])) < 5.1e-11
    for k, persistence, strict, whole in data["chronology"]:
        p = f(persistence)
        assert f(strict) == p**(k+1) and f(whole) == 1/(1+(k+1)*(1/p-1))
    for n, width, case, a, b, flux, total in data["hidden"]:
        x, y = float(f(flux)/a)**(1/n), float(f(flux)/b)**(1/n)
        assert abs(float(total)-x-y) < 5.1e-11 and x+y <= 1
        if not case:
            assert f(flux)*2**n == a == b
    for row in data["small"]:
        q, both = f(row["pair"]), f(row["both"])
        lo, hi = f(row["minimum"]), f(row["maximum"])
        assert lo <= q <= hi and lo*lo <= both <= q and both >= 2*q-1
    # At the threshold point, expand the integral after cancelling exp(-x).
    # The alternating tail beyond degree 28 is below the first omitted term.
    x, term, partial = f(9, 4), f(1), f(1)
    for i in range(1, 29):
        term *= -2*x/(2*i+1)
        partial += term
    assert x*partial < f(9, 14)
    assert abs(float(data["poisson_bound"])-float(x*partial)) < 1e-11
    print("Research note 42 | checked stationary weights, assembly, provenance and reverse encounters.")


def return_times():
    """Count compatible histories without building a stationary transition table."""
    from itertools import product
    from math import comb, log2
    f = Fraction
    data = read(EXP/"return_times.json")
    assert data["independent"] == {"policies": 5**4, "best": "1/2"}
    assert len(data["paths"]) == 8

    # A string of mismatches with j runs gives 2**j distinct short
    # strings. Two initial long bits fix the remaining long values.
    def support(length):
        return 4*sum(comb(length+1, 2*j)*2**j for j in range((length+1)//2+1))

    # Draw the pair of old alternatives, a starting branch and a fallback.
    # Keep these fixed when changing both new inputs.
    counts = [0, 0, 0]
    for a, b, direct, reserve in product(range(2), repeat=4):
        good = 0
        for u, v in product(range(2), repeat=2):
            left = u if direct else a
            copy = reserve if u == a else direct
            right = v if copy else b
            good += (u, v) == (left, right)
            counts[1] += direct*copy
        counts[0] += good
        counts[2] += 4*(good == 4)
    values = [f(data["routes"][k]) for k in ("correct", "both_direct", "all_interventions")]
    assert [f(x, 64) for x in counts] == values == [f(5, 8), f(3, 8), f(1, 4)]

    for row in data["paths"]:
        r, rule = row["R"], row["rule"]
        assert row["states"] == (support(r) if rule == "runs" else 4**(r+1))
        edges = support(r+1) if rule == "runs" else 4**(r+2)
        assert row["transitions"] == edges
        # At equal launch the two error counts against the shifted streams
        # are independent fair binomials under *uniform edge counting*.
        matches = 4*comb(2*(r+1), r+1)
        assert row["failed_reverse_edges"] == (edges-matches if rule == "immediate" else 0)
        assert row["checked_inverse_inputs"] == (edges if rule == "delay" else 0)
        chance, noisy = f(1, 4), f(99, 100)**2
        success = [list(map(f, pair)) for pair in row["direct_and_best"]]
        if rule == "runs":
            assert success == [[values[0]]*2, [chance, f(1, 2)], [values[0]]*2]
        else:
            offset = {"immediate": 0, "delay": 1, "cut": 5}[rule]
            for lag, pair in enumerate(success):
                overlap = max(0, 2-abs(offset-lag))
                assert pair == [noisy if offset == lag else chance,
                                f(99, 100)**overlap*f(1, 2)**(2-overlap)]
    assert len(data["overlap"]) == 30
    for k, h, pairs, same in data["overlap"]:
        assert pairs == 2**(k+min(h, k)) and f(same) == f(1, 2**k)
    assert data["repair"] == {"inputs": 8*4, "repair": "1/8"}

    def entropy(p):
        return -p*log2(p)-(1-p)*log2(1-p)

    for flip, end, kl in data["relay"]:
        change = 2*f(flip)*(1-f(flip))
        assert f(end) == f(1, 100)+f(98, 100)*change
        assert abs(float(kl)-entropy(float(f(end)))+entropy(.01)) < 5.1e-13
    for length, m, tv in data["terminal"]:
        assert f(tv) == 1-f(1, 2**max(0, m+1-length))
    for r, p, rank in data["separator"]:
        assert rank == (1 if f(p) == f(1, 2) else 2**r)
    assert 10*(1-entropy(.01)) > 9.19
    assert 5*(2-entropy(.0199)-.0199*log2(3)) > 8
    for n, prob, distance in data["density"]:
        assert distance == 2*n+3 and f(prob) == (f(1, n)-f(1, n+1))/2
    print("Research note 41 | checked timing, provenance, relay loss and separator costs.")


def oriented_memory():
    """Use microscopic shifts, four spatial modes and a stopped path automaton."""
    from itertools import product
    from math import comb, prod
    f = Fraction
    data = read(EXP/"oriented_memory.json")

    def check(x, y):
        assert abs(float(x)-float(y)) < 5.1e-12, (x, y)

    # Forward pushes, including the untouched oldest input and both new bits.
    counts = []
    for a, b in product((1, -1), repeat=2):
        count = 0
        for c, x, y, u, v in product((0, 1), repeat=5):
            q = (c, x, y)
            r = (u, c, x) if b == 1 else (x, y, u)
            end = (v, *r[:2]) if a == 1 else (*r[1:], v)
            count += (r[0], q[0]) == end[1:]
        counts.append(str(f(count, 32)))
    assert counts == data["contact"]["backward"]
    assert data["contact"]["swapped"] == 8*2*2
    assert data["links"] == 4*4**4*2

    # Four sites. Conditional spin expectation is 2/5 times the neighbour sum.
    # Correlations from the high-temperature expansion of the four-cycle.
    cov = [1, f(10, 17), f(8, 17), f(10, 17)]
    for j in range(4):
        score = 0
        for k, freq in enumerate((f(1, 5), f(1), f(9, 5), f(1))):
            cs = (1, 0, -1, 0)
            amp = sum(x*cs[(i*k) % 4] for i, x in enumerate(cov))
            w = 3/(3+freq)
            score += amp*cs[(j*k) % 4]*(w/2+w*w/4)/(1+freq)/4
        assert f(data["square"][j]) == score

    # Count a finite ring with a designated free site, or two matching ones.
    path = [1, 5]
    for _ in range(18):
        path.append(5*path[-1]+path[-2])
    ring = path[-1]+path[-3]
    check(data["per_site"], 4*path[-2]/ring)
    check(data["eligible"], path[-3]/ring)
    check(data["single"], 2*path[-3]/(4*path[-2]))

    for row in data["repair"]:
        n, z, rate = row["n"], f(row["z"]), row["nu"]
        l, lam = n//2, 1+2*f(row["death"])
        # Independent first-step solve. State = defects and progress in
        # seeing unanimity, losing it and regaining it before inspection.
        w = [comb(n, i)*z**i for i in range(l+1)]
        states = [(i, phase) for phase in range(4) for i in range(l+1)
                  if phase == 3 or (phase == 1) == (i == 0)]
        system = []
        for i, phase in states:
            eq = [f(0)]*(len(states)+1)
            eq[states.index((i, phase))] = lam
            if phase == 3:
                eq[-1] = lam
            for j, sites in ((i-1, i), (i+1, n-i)):
                if not sites:
                    continue
                x, y = z**i, z**min(j, n-j)
                jump = rate*sites*y/(x+y)
                eq[states.index((i, phase))] += jump
                if j > l:
                    continue
                flag = phase
                if (phase in (0, 2) and j == 0) or phase == 1:
                    flag += 1
                eq[states.index((j, flag))] -= jump
            system.append(eq)
        for j, rowj in enumerate(system):
            for rowi in system[j+1:]:
                if rowi[j]:
                    q = rowi[j]/rowj[j]
                    rowi[:] = [x-q*y for x, y in zip(rowi, rowj)]
        v = [f(0)]*len(states)
        for j in reversed(range(len(v))):
            v[j] = (system[j][-1]-sum(x*y for x, y in zip(system[j], v)))/system[j][j]
        one = sum(mass*v[states.index((i, int(i == 0)))] for i, mass in enumerate(w))/sum(w)
        replaced = sum((-1)**j*comb(4*n, j)*lam/(lam+j*rate) for j in range(4*n+1))
        lower = max(0, replaced-4*(1-one))/lam
        upper = min(one, replaced)/lam
        for key, x in (("excursion", one), ("replaced", replaced), ("lower", lower), ("upper", upper)):
            check(row[key], x)
        loss = 2*(n-l)*w[-1]*rate/(lam*sum(w))
        check(row["age_max"], 1 if loss >= f(1, 2) else 1/(2-2*loss))
        if (n, z, rate, lam) == (11, f(1, 100), 2000, f(501, 500)):
            base = (lower, upper)

    for row in data["phases"]:
        r, q = row["rate"], row["sinh"]
        m = (1-q**-4)**.125
        b = float(f(row["chi"]))*m
        low, high = [float(t)*(r/(1+r))**3 for t in base]
        pair = low*max(0, 1-1.5*(1-b))
        gap = b*(float(f(counts[0]))-float(f(counts[-1])))
        values = dict(order=m, gap=gap, far=gap*m, audited_gap_min=low*gap,
                      audited_gap_max=high*gap, correct_min=low*(3+5*b)/8,
                      reverse_max=high*(5-3*b)/8, genuine_min=pair,
                      edge_min=pair*path[-3]/ring, two_distant_min=max(0, 2*pair-1))
        for name, value in values.items():
            check(row[name], value)
    print("Research note 40 | checked shifts, spatial modes, thermal repairs and time direction.")


def after_separation():
    """Recheck contact energies, phase modes and delayed observation without NumPy."""
    from itertools import product
    from math import sin, cos, exp, fsum, log, pi, ceil
    from cmath import sqrt as csqrt
    data = read(EXP / "after_separation.json")
    for r in data["gates"]:
        v = r["n"]**2
        assert r["states"] == 2*v*(v+1)
        bound = {True: 4, False: 5, None: 3}[r["live"]]
        assert r["transitions"] == 2*v*(9*v+1+bound)
        assert Fraction(r["mass"]) == 2*v*(v+Fraction(7, 4))
    # A directed three-cycle, with a probability 1/2 of switching at every label.
    f = (1, 0, -1)
    forward, backward = [[Fraction(4*f[i]+2*f[(i+d) % 3]+f[(i-d) % 3], 7)
                          for i in range(3)] for d in (1, -1)]
    assert forward != backward
    for d, prediction in ((1, forward), (-1, backward)):
        assert all(2*prediction[i] == f[i]+prediction[(i+d) % 3] for i in range(3))
        assert sum(x*x for x in prediction)/2 == Fraction(1, 7)
        assert sum(x*y for x, y in zip(prediction, f))/2 == Fraction(5, 14)

    # Solve for the probability of leaving on -- after entering at ++.
    # A mismatch is equally likely to hit either boundary by spin reversal
    # and exchanging the two parts. Try joint resets and separate ones.
    for row in data["boundary"]:
        u = Fraction(row["activity"])
        for joint in (True, False):
            loop = u/4 if joint else Fraction()
            mixed = u/2 if joint else u
            # Other events return immediately to ++.
            q = (loop+mixed/2)/(1+loop*2+mixed)
            assert q == Fraction(row["change"])
            assert 2*q/(1-2*q) == Fraction(row["odds"])

    def check(label, value):
        assert isclose(float(t[label]), value, rel_tol=3e-8, abs_tol=1e-18), (n, m, label, value, t[label])

    for t in data["trials"]:
        n, m, r = t["n"], t["space"]+1, t["distance"]
        x, y = n**-1.25, n**-1.5
        assert r == ceil(.5/sqrt(m*y))
        check("bound_time", 1/x)
        check("delay", (1-y)/y)
        flux = 1/(1/x+4*n**m)
        gap = (1-cos(2*pi/n))/(4*m)
        check("ordinary_upper", .5+.25/sqrt(4*n**m*gap))
        check("per_tick", flux)
        check("before_deadline", ceil(1/y)*flux)
        # Diagonalize the two velocity modes over the complex numbers.
        # A conjugate pair gives a real quadratic expression for each age.
        modes = []
        live = slow = 0.
        for k in range(1, n//2, 2):
            z = 2*pi*k/n
            w = 8/(n*sin(z/2))**2
            a, b, v = (1+cos(z))/2, 1/n, sin(z)/2
            slow += w*x/(1-(1-x)*a*a)
            h = csqrt(v*v-b*b).real
            t0 = complex(a-b, h)
            total = x/(1-(1-x)*abs(t0)**2)
            diff = x/(1-(1-x)*t0**2)
            live += w*((total+diff.real)/2+b/h*diff.imag+
                       (b*b+v*v)/(h*h)*(total-diff.real)/2)
            modes.append((k, w, (1-cos(z))/(2*m)))
        check("live", live)
        check("passive", slow)
        check("change_live", (1-live)/2)
        check("change_passive", (1-slow)/2)

        # Integrate the inverse denominator by a Laplace transform on a log
        # grid. The angular sum has half-integer modes for an odd phase tilt.
        c = (1-y)/(2*m)
        a0 = [1-cos(2*pi*j/n) for j in range(n)]
        ah = [cos(2*pi*(j+.5)/n) for j in range(n//2)]
        grid = []
        for i in range(-216, ceil(log(68/y)/.18)+1):
            s = exp(.18*i)
            a = fsum(exp(-s*c*v) for v in a0)/n
            grid.append((s*c, .18*s*exp(-s*y)*a**(m-1), a))
        g0 = fsum(u*a for _, u, a in grid)
        den = 1+(1-y)*g0/4
        check("survival", 1/den)
        # Sum the indicator of distant points in real Fourier modes.
        far = [n-2*r+1]+[-sin((2*r-1)*pi*j/n)/sin(pi*j/n) for j in range(1, n)]
        def distant(b):
            return y/n*fsum(w/(y+(1-y)*b+c*v) for w, v in zip(far, a0))

        hit = distant(0)/den
        check("reach", hit)
        ab = ax = 0.
        omitted = 0.
        for k, w, cost in modes:
            ab += w*distant(cost)/den
            value = w*distant(cost/2)
            if abs(value) < 1e-14:
                omitted += abs(value)
                continue
            rho = cos(pi*k/n)
            terms = [1-rho*a for a in ah]
            gk = fsum(u*fsum(exp(-s*v) for v in terms)*2/n for s, u, _ in grid)
            ax += value/(1+(1-y)*gk/4)
        assert omitted < 2e-11
        correct = (hit+ab+2*ax)/4
        check("conditional_both", correct/hit)
        check("fraction_all", correct)
        check("credited_rate", flux*correct)

    # Smallest torus. No spectral formulas. Propagate the spatial difference
    # and each of the two phases, dropping reunited paths before inspection.
    t = data["trials"][0]
    n, m, r = t["n"], t["space"]+1, t["distance"]
    assert (n, m) == (8, 2)
    y = n**-1.5
    states = list(product(range(n), repeat=3))
    neighbours = []
    for i, a, b in states:
        targets = []
        for j in range(3):
            for step in (-1, 1):
                row = [i, a, b]
                row[j] = (row[j]+step) % n
                targets.append((row[0]*n*n+row[1]*n+row[2], (2 if j == 0 else 1)/16))
        targets.append((i*n*n+a*n+b, .25 if i == 0 and a == b else .5))
        neighbours.append(targets)
    p = [2/n if i == 0 and a == b and a < n//2 else 0. for i, a, b in states]
    alive = both = reach = 0.
    for _ in range(720):
        alive += y*sum(p)
        for (i, a, b), v in zip(states, p):
            if r <= i <= n-r:
                reach += y*v
                if a < n//2 and b < n//2:
                    both += y*v
        p = [(1-y)*sum(p[j]*w for j, w in neighbours[i]) for i in range(n**3)]
    assert sum(p) < 1e-13
    for label, value in (("survival", alive), ("reach", reach), ("fraction_all", both)):
        check(label, value)
    # Resolve the next join without the reflection and exchange reductions.
    ordinary = data["ordinary"]
    assert ordinary["states"] == len(states)
    target = [(.25 if a < n//2 else -.25) if i == 0 and a == b else 0.
              for i, a, b in states]
    u = [0.]*len(states)
    for _ in range(850):
        u = [v+fsum(u[j]*w for j, w in adj) for v, adj in zip(target, neighbours)]
    sq = fsum(v**2 for v in u)/len(u)
    success = .5+.5*fsum(map(abs, u))/len(u)
    corr = 4*fsum(tar*w for tar, w in zip(target, u))/n
    for key, number in (("optimal", success), ("squared", sq), ("exit_correlation", corr)):
        assert abs(number-Fraction(ordinary[key])) < 1e-12
    gap = (1-cos(2*pi/n))/(4*m)
    assert gap*sq <= corr*(1-corr)/256
    assert success < float(t["ordinary_upper"])
    print("Research note 39 | checked spontaneous contacts, tilted walks, two readers and phase dynamics.")



def event_memory():
    """Check the kinetic model by a killed walk and solve the exit equations."""
    from decimal import Decimal as D, localcontext
    from itertools import product
    from math import comb
    d = read(EXP / "event_memory.json")
    f = Fraction
    for r in d["rings"]:
        n = r["n"]
        states = 2*sum(comb(n, m)*2**max(1, m) for m in range(n+1))
        assert states == r["states"] and r["enlarged_inputs"] == states*2**(n//2)
        assert r["changes"] == r["live"]*n*4*3**(n-2)*2**(n//2)
    for r in d["flights"]:
        assert r["ordered_pair_checks"] == 8*r["n"]**2
    for r in d["projections"]:
        n, e = r["n"], f(r["reverse"])
        assert r["states"] == 2*n*n
        # A colour is forgotten when a walk exits either end.
        a = [1-e]+[f()]*(n-2)+[e]
        for target in r["curve"]:
            assert sum(t*t for t in a) == f(target)
            a = [(1-e)*(a[i-1] if i else 0)+e*(a[i+1] if i+1 < n else 0) for i in range(n)]
        if e == f(1, 2):
            assert sum(map(f, r["curve"])) <= 1

    # Assemble the four quantum output densities and then propagate the
    # signed state by the unconditional channel, using only rational entries.
    def density(b, s):
        return ((1+f(s, 2)+f(b, 3))/2, f(b, 6), (1-f(s, 2)-f(b, 3))/2)

    def apply(rho, marked=False):
        ans = [f()]*3
        for b, s in product((1, -1), repeat=2):
            u, v, w = density(b, s)
            assert u+w == 1 and u*w > v*v
            coeff = rho[0 if s == 1 else 2]*(b if marked else 1)/2
            ans = [t+coeff*m for t, m in zip(ans, (u, v, w))]
        return ans

    pi = [f(1, 2), f(), f(1, 2)]
    assert apply(pi) == pi
    v = apply(pi, True)
    for target in d["qubit"]["squared"]:
        assert v[0] == -v[2] and 4*(v[0]**2+v[1]**2) == f(target)
        v = apply(v)
    assert f(d["qubit"]["total"]) == sum(map(f, d["qubit"]["squared"]))+4*v[0]**2*4/3

    def check(x, expected):
        assert abs(D(x)-expected) <= D("6e-18")*abs(expected), (x, expected)

    def exit_law(l, left):
        # Tridiagonal elimination for the probability of exiting to the left.
        # Reflect and solve again for very small right-exit probabilities.
        upper, rhs = [], []
        for i in range(l):
            denom = 1+left*upper[-1] if i else 1
            upper.append(-(1-left)/denom)
            rhs.append(left*rhs[-1]/denom if i else left)
        for j in range(l-2, -1, -1):
            rhs[j] -= upper[j]*rhs[j+1]
        return rhs

    with localcontext() as ctx:
        ctx.prec = 84
        for row in d["delays"]:
            k = row["delay"]
            u = D(k)/(k+1)
            bound = u**k*(1-u)
            check(row["sharp_squared"], bound)
            check(row["normal_accuracy"], (1+bound.sqrt())/2)
        for row in d["races"]:
            l, fwd = row["half"], 1-f(row["reverse"])
            p = D(fwd.numerator)/fwd.denominator
            a = exit_law(l, p)
            b = exit_law(l, 1-p)[::-1]
            assert max(abs(x+y-1) for x, y in zip(a, b)) < D("1e-74")
            far = range(l//4, 3*l//4)
            latest = sum(a[j] for j in far)/len(far)
            other = sum(b[j] for j in far)/len(far)
            good, swapped = latest*a[-1], other*b[0]
            check(row["newest"], latest)
            check(row["genuine_order"], good)
            check(row["opposite_order"], swapped)
            check(row["all_distances"], sum(a)*a[-1]/l)
            # Count exact matches of the two reports, including accidents.
            accuracy = D(0)
            for x, y, old in product((1, -1), repeat=3):
                for prob, word in ((good, (x, y)), (swapped, (y, x)),
                                   (latest*b[-1], (x, old)), (other*a[0], (y, old))):
                    if word == (x, y):
                        accuracy += prob/8
            check(row["two_values"], accuracy)

        for row in d["sizes"]:
            l = row["half"]
            p = D(1)/l
            for _ in range(15):
                p -= (l*p-1-(1-p)**(2*l))/(l+2*l*(1-p)**(2*l-1))
            for key, prob in (("best", p), ("fixed", D("0.1")), ("dilute", D("0.01")/l)):
                q = 1-prob
                # Two sectors of zero walls. Sum the binomial counts of
                # configurations with a specified wall pair occupied.
                odds = prob/q
                z = 1+(1+odds)**(2*l)
                weight = odds**2/z
                check(row[key]["wall_probability"], prob)
                check(row[key]["fraction_two_opposite"], l*l*weight)
                check(row[key]["per_fixed_opposite_pair"], weight)
                check(row[key]["two_given_encounter"], 1/(1+odds)**(2*l-2))
    print("Research note 38 | verified delayed recall, stationary counts, two-event order and quantum outputs.")



def living_traces():
    """Construct the posterior from Gibbs weights and test a small detached forest."""
    from collections import Counter
    from decimal import Decimal as D, localcontext
    from itertools import product
    data = read(EXP / "living_traces.json")
    f = Fraction
    for case in data["dynamics"]:
        m = case["edges"]
        # A matched edge gives two compatible bond states of total weight three.
        states = sum(2**k for k in ([2]*2+[1]*4+[0]*2 if m == 2 else [3]*2+[1]*6))
        mass = sum(3**k for k in ([2]*2+[1]*4+[0]*2 if m == 2 else [3]*2+[1]*6))
        assert (states, states**2, mass*8*6**(2*m)) == (
            case["states"], case["positive_flows"], case["weight"])
        assert case["paired_inputs"] == states*8
        assert case["changed_at_site_2"] == (16 if m == 2 else 96)*case["live"]

    # Two pendant pairs on the same vertex. Enumerate the joint equilibrium
    # spin weights, then condition both snapshots on the spins.
    for t in (f(1, 2), f(1)):
        visible, marked, history, current = (Counter() for _ in range(4))
        edges = ((0, 1), (1, 2), (0, 3), (3, 4))
        for spins in product((-1, 1), repeat=5):
            x = spins[0]
            eq = [spins[i] == spins[j] for i, j in edges]
            for old in product(*[range(1+same) for same in eq]):
                for now in product(*[range(1+same) for same in eq]):
                    p = f(2**sum(old), 2*4**4)
                    for i, j, same in zip(old, now, eq):
                        p *= (1-t)*(i == j)+t*(f(2**j, 3) if same else 1)
                    body = tuple(spins[k+1] if now[k:k+2] == (0, 1) else 0 for k in (0, 2))
                    flags = tuple(2*int(all(old[k:k+2]))-1 for k in (0, 2))
                    visible[now, body, x] += p
                    y = tuple(s*m for s, m in zip(body, flags))
                    marked[x, y] += p
                    current[spins, now] += p
                    history[spins, now, old] += p
        assert sum(visible.values()) == 1
        for w, body, x in visible:
            assert visible[w, body, x] == visible[w, body, -x]
        for (s, w, o), mass in history.items():
            prob = current[s, w]
            for (i, j), u, v in zip(edges, w, o):
                a = (1-t)*u+f(2, 3)*t*(s[i] == s[j])
                prob *= a if v else 1-a
            assert mass == prob
        z = f(1, 4)*t/3*(1-t/3)
        assert sum(x*sum(y)*p for (x, y), p in marked.items()) == 4*z
        assert sum(sum(y)**2*p for (_, y), p in marked.items()) == f(1, 2)+8*z*z

    def check(x, y):
        assert abs(D(x)-y) <= D("6e-19")*max(abs(y), D("1e-700")), (x, y)

    with localcontext() as ctx:
        ctx.prec = 82
        for r in data["trees"]:
            b, n, p, t = r["b"], r["n"], D(r["theta"]), D(r["turnover"])
            a, u, d = 2*p/(1+p), p*(1-p), n-1
            close = t*(1-a)
            z = p*p*close*(1-close)
            check(r["old_and_detached"], z)
            # Work from path failure rather than success.
            miss = 1-z
            for _ in range(d):
                miss = 1-p+p*miss**b
            hit = 1-miss**b
            check(r["both_have_copy"], hit**2)
            size = 1+2*(b*(b**n-1)//(b-1)+b**n)
            assert size == int(r["sites"])
            check(r["fraction_of_events"], hit**2/(size-p*(size-1)))
            check(r["expected_copies"], b**n*p**d*z)
            check(r["select_upper"], a*t*(1-close)**n)
            check(r["marked_select_upper"], (1-close)**d)
            opt = min(D(1), (1+p)/((n+1)*(1-p)))
            check(r["best_turnover"], opt)
            check(r["uniform_upper"], a*opt*(1-opt*(1-a))**n)
            for name, test in r["memory"].items():
                growth = (b*p*p)**d
                h = min(D(1), {"exact": D(1), "scaled": 4/growth.sqrt(), "weaker": 1/growth}[name])
                check(test["bias"], h)
                check(test["squared_bias_sum"], b**n*h*h)
                # Propagate the unnormalized conditional mean and variance of
                # the sum. Random parent signs add variance at every level.
                mu, variance = 2*b*h*z, b*(u-(2*h*z)**2)
                information = sum((h*z)**2/(u/2+e*h*(z-u/2)) for e in (-1, 1))*b
                for _ in range(d):
                    variance = b*(variance+mu*mu*(1-p*p))
                    mu *= b*p
                    information *= b*p*p
                acc = (1+mu*mu/(variance+mu*mu))/2
                check(test["success_lower"], acc)
                check(test["both_lower"], acc*acc)
                check(test["advantage_upper"], min(D(1), information.sqrt())/2)
    print("Research note 37 | checked detached signs, former bonds, event frequencies and memory costs.")


def shared_distance():
    """Independent finite records, direct sums and a two-reader game."""
    from collections import Counter
    from decimal import Decimal as D, localcontext
    from itertools import product
    data = read(EXP / "shared_distance.json")
    q = Fraction
    assert data["gates"] == [
        dict(live=flag, gates=10**2, collisions=8**2, both_changed=64*flag, reversed=20000)
        for flag in (True, False)]
    # Give a three-cell open chain integer weights 5 for a vacancy and 9
    # for a matching bond. Sum microstates before any independence assumption.
    micro = [(x, x, None) for x in (0, 1)] + list(product([0, 1], repeat=3))
    counts = Counter()
    for line in product(micro, repeat=3):
        occ = tuple(c[2] is not None for c in line)
        bad = tuple(l[1]^r[0] for l, r in zip(line, line[1:]))
        counts[occ, bad] += 5**(3-sum(occ))*9**(2-sum(bad))
    assert sum(counts.values()) == 2*9**3*10**2
    for (occ, bad), v in counts.items():
        assert v == 2*4**sum(occ)*5**(3-sum(occ))*9**(2-sum(bad))
    # At fixed carrier separation: sum both exterior ports and all empty signs.
    # Verify the predicted binary symmetric channel between the occupied cells.
    for g in range(1, 7):
        pair = Counter()
        for bits in product([0, 1], repeat=g+1):
            agree = sum(l == r for l, r in zip(bits, bits[1:]))
            pair[bits[0], bits[-1]] += 9**agree
        for u, v in product([0, 1], repeat=2):
            assert 2*pair[u, v] == 10**g + (-1)**(u^v)*8**g

    f = data["flights"]
    assert f["paired_movies"] == 2*4*8**2 and f["paired_cuts"] == 4608
    for rec in f["examples"]:
        a, b = sorted((rec["a"], rec["b"]))
        grow = list(range(1, 2*a, 2))
        path = grow+[2*a]*(b-a)+grow[::-1]
        assert path == rec["distances"] and sum(path) == 2*a*b
        # Enumerate all possible starts of an interval of width g at each layer.
        assert rec["sums"] == [sum(i+g <= w for w in path for i in range(w)) for g in range(1, 7)]
    for i in range(1, 65):
        for g in range(1, i+1):
            # A backward cone from either point has radius t.
            assert sum(max(0, i-g+1-2*t) for t in range(i+1)) == (i-g+2)**2//4
    for sample in data["gapped"]:
        p = q(sample["p"])
        # A typical slab spans an empty interior with probability (1-p)^(g-1).
        for g, area in enumerate(sample["expected_areas"], 1):
            assert q(area)*p*p/2 == (1-p)**(g-1)

    # All deterministic local strategies against a best response on either side.
    # The threshold argument also works with a finite alphabet and atomic tails.
    for weights in ([1, 2, 3, 7, 5, 1], [12, 1, 2, 3], [1]*7, [64, 32, 16, 8, 4, 2, 1, 1]):
        n = len(weights)
        best = 0
        for left in product([0, 1], repeat=n):
            value = 0
            for v, mass in enumerate(weights):
                win_left = sum(weights[u] for u in range(v+1, n) if left[u])
                win_right = sum(weights[u] for u in range(v) if not left[u])
                value += mass*max(win_left, win_right)
            best = max(best, value)
        assert best == max(2*sum(weights[:j])*sum(weights[j:]) for j in range(n+1))

    def check(value, expected):
        x = D(value)
        assert abs(x-expected) <= D(10)**x.as_tuple().exponent/2, (x, expected)

    with localcontext() as ctx:
        ctx.prec = 68
        for rec in data["rows"]:
            m = rec["m"]
            assert rec["distance"] == 2*m-1
            p = 1/D(m)
            r = 1-p
            far = r**(2*m-2)
            check(rec["reach"], far)
            check(rec["density"], far/(2*m*m))
            check(rec["inbound"], far*p/(2*(1-r*r)))
            tie = p*p/(1-r*r)
            check(rec["tie"], tie)
            # Compare every threshold through the median and two beyond.
            tail, options = D(1), []
            while not options or tail >= r*r/2:
                options.append(2*tail*(1-tail)/(1-tie))
                tail *= r
            assert options.index(max(options)) == rec["threshold"]
            check(rec["joint"], max(options))
            check(rec["individual"], (1+max(options))/2)
            # Directly sum over the actual independent first-arrival times.
            # For each a use the running suffix b >= 3*m-1-a. No power-sum formula.
            for row in rec["reads"]:
                param = q(row["ratio"])
                odds = D(4*(m-1))**(D(param.numerator)/param.denominator)
                bad = 1/(1+odds)
                check(row["defect"], bad)
                decay = 1-2*bad
                total = l = right = both = suffix = marked = D(0)
                pa, pb = p*r**(m-1), p*r**(2*m-2)
                x, y = D(1), decay**(2*m-1)
                for _ in range(m):
                    suffix += pb
                    marked += pb*(1+y)/2
                    total += pa*suffix
                    l += pa*suffix*(1+x)/2
                    right += pa*marked
                    both += pa*marked*(1+x)/2
                    pa, pb = pa*r, pb/r
                    x, y = x*decay**2, y/decay**2
                check(rec["fixed"], total)
                for key, value in (("left", l), ("right", right), ("both", both)):
                    check(row[key], value/total)
                check(row["all_births"], both)
        out = data["limits"]
        check(out["reach"], D(-2).exp())
        check(out["fixed"], D(-4).exp())
        check(out["density_times_m2"], D(-2).exp()/2)
        check(out["critical"], (4*D(1).exp()+4*D(-1).exp()+D(-2).exp()-3)/16)
    print("Research note 36 | checked equilibrium, moving cuts, direct sums and handoff order.")


def copying_geometry():
    """Check the ring, geometry, hit times and readout bounds independently."""
    from collections import Counter
    from decimal import Decimal as D, localcontext
    from itertools import product
    from math import comb, factorial, prod
    data = read(EXP / "copying_geometry.json")
    # Choose the connected component containing vertex 1.
    connected = {1: 1}
    for row in data["graphs"]:
        n = row["n"]
        connected[n] = 2**comb(n, 2) - sum(
            comb(n-1, k-1)*connected[k]*2**comb(n-k, 2) for k in range(1, n))
        assert row["connected"] == connected[n]
        assert row["ternary"] == 1
        assert row["binary"] == (1 if n < 4 else 1+factorial(n-1)//2)

    ring = data["ring"]
    pi = {w: Fraction(p) for w, p in ring["stationary"].items()}
    assert len(pi) == 81 and sum(pi.values()) == 1 and min(pi.values()) > 0
    # Allocate the 96 equiprobable outcomes to neighbours or local draws.
    transitions = {}
    income = Counter()
    for w in pi:
        t = Counter()
        for i in range(4):
            choices = "012"*2 + w[(i+1) % 4]*9 + w[i-1]*9
            for c in choices:
                t[w[:i]+c+w[i+1:]] += 1
        assert sum(t.values()) == ring["denominator"] == 96
        transitions[w] = t
        for v, k in t.items():
            income[v] += pi[w]*k
    assert {w: p/96 for w, p in income.items()} == pi
    assert sum(pi[w]*transitions[w][v] != pi[v]*transitions[v][w]
               for w, v in combinations(pi, 2)) == ring["current_edges"] == 264
    assert ring["path"] == ["0002", "0102", "0112", "0012", "0002"]
    for label, step in (("forward", 1), ("backward", -1)):
        path = ring["path"][::step]
        assert ring[label] == [transitions[u][v] for u, v in zip(path, path[1:])]
    assert Fraction(prod(ring["forward"]), prod(ring["backward"])) == Fraction(121, 40)
    assert ring["ratio"] == "121/40"

    # Close all maps achievable by internal donor replacement in short windows.
    # Two lines cannot cross without merging. A complete turnover is possible.
    for b in range(2, 6):
        initial = (tuple(range(b)), 0)
        seen, todo = {initial}, [initial]
        while todo:
            origins, touched = todo.pop()
            assert tuple(sorted(origins)) == origins
            for i in range(b):
                for j in {i-1, i+1} & set(range(b)):
                    child = (origins[:i]+(origins[j],)+origins[i+1:], touched | (1 << i))
                    if child not in seen:
                        seen.add(child)
                        todo.append(child)
        assert any(mask == (1 << b)-1 for _, mask in seen)

    def check(stored, value, side=0):
        z = D(stored)
        unit = D(10)**z.as_tuple().exponent
        if side:
            assert 0 <= (z-value)*side < unit, (z, value)
        else:
            assert abs(z-value) <= unit/2, (z, value)

    with localcontext() as ctx:
        ctx.prec = 82
        for row in data["cubic"]:
            q = Fraction(row["copy"])
            # Odds for a binary redraw written as exact rational rates.
            rates = [(1-q)/2+q*i/6 for i in range(7)]
            a = [D(p.numerator)/p.denominator for p in (x/(1-x) for x in rates)]
            h = [p.ln() for p in a]
            for v, f in zip(row["log_odds"], h[4:], strict=True):
                check(v, f)
            # Smallest radius for all pairs of allowed slope intervals to meet.
            e = max((i*h[j+3]-j*h[i+3])/(i+j) for i, j in combinations(range(1, 4), 2))
            check(row["loss"], e)
            check(row["factor"], e.exp())
            check(row["ising_coupling"], (h[6]-e)/12)
            for s, v in zip(data["sweeps"], row["witnesses"], strict=True):
                n = s["sites"]
                assert s["length"]*100 == n
                assert sum(s["counts"]) == n and sum(i*k for i, k in enumerate(s["counts"])) == 3*n
                seam = (a[0]*a[2]/a[1]**2).ln()
                check(v, e+20*seam/n, -1)
                check(v, sum(f*k for f, k in zip(h, s["counts"], strict=True))/n, -1)

        # Solve the discounted meeting recurrence on a truncated interval.
        # Boundary ratios give both a lower and an upper value at every probe.
        r = D("0.99")
        mu = 2/(r+1/r)
        noise = (1-r)**2/(1+r*r)
        def hits(n, edge):
            ratio = D(edge)
            result = {}
            for i in range(6500, 0, -1):
                ratio = 1/(2+n*noise/mu-ratio)
                if i <= 400:
                    result[i] = ratio
            return result
        for edge in (0, 1):
            p2, p3 = hits(2, edge), hits(3, edge)
            for row in data["age"]:
                d = row["distance"]
                a, c = (prod(p[i] for i in range(1, d+1)) for p in (p2, p3))
                check(row["same"], a)
                check(row["order"], (1+a-c)/2)
                check(row["mean"], 1/noise + d*(1+r*r)/(2*(1-r*r)))
        scale = data["scale"]
        k = D("1.5").sqrt()
        c = (k.ln()/(k-1))
        check(scale["best"], c)
        check(scale["score"], (1+(-c).exp()*(1-1/k))/2)

        row = data["isolated"]
        b, m = row["b"], row["guard"]
        assert (b, m) == (4097, 60)
        w, r = D(b-1).ln(), D(4499)/4500
        mu = 2/(r+1/r)
        check(row["copy"], mu)
        check(row["window"], w)
        # Product of per-site probabilities for nonempty, permitted updates only.
        outer = (w*(mu/2-1)).exp()-(-w).exp()
        inner = (w*(mu-1)).exp()-(-w).exp()
        g = outer**2*inner**(b-2)
        check(row["eligible_floor"], g*g, -1)
        check(row["eligible_cap"], g*g, 1)
        fail = 2*(m*(1+(w/m).ln())).exp()/g
        check(row["movement_failure_cap"], fail, 1)
        a = (3/mu-1)/2
        z = a-(a*a-1).sqrt()
        gap = min(r**d-z**d for d in range(b-1-2*m, b))
        check(row["order_floor"], (1+(1-fail)*gap)/2, -1)

        row = data["far"]
        b, d, m = row["b"], row["distance"], row["channels"]
        assert (b, d, m) == (100, 1000, 8)
        r = D("0.99999")
        check(row["mean"], (1+r*r)/(1-r)**2 + d*(1+r*r)/(2*(1-r*r)))
        # Probability of reaching the next size before loss, from each size.
        ratio, reach = D(0), D(1)
        for k in range(1, d+1):
            ratio = 1/(2+k*(1-r)**2/(2*r)-ratio)
            reach *= ratio
        check(row["selected_floor"], reach, -1)
        assert Fraction(row["selected_cap"]) == Fraction(1, d+1)
        assert Fraction(row["eight_selected_cap"]) == Fraction(1, (d+1)**m)
        assert 1-(1-r)**2*(d**3+3*d*d+2*d)/(24*r) < reach*(d+1) < 1
        # Pair-time per successful birth from the occupation identity.
        assert (d+1)*(r**d)*(1+r*r)/(1-r)**2 > D("1.98e13")
        agree = ((1+r**d)/2)**m
        check(row["agreement"], agree)
        blocked = 1-((1+r)/2)**(m*(b-1))
        for prefix, dist in [("", d), ("renewed_", d+2*b-2)]:
            p = (r**dist)**m
            check(row[prefix+("same_floor" if prefix else "same")], p, -1 if prefix else 0)
            check(row[prefix+"short_cap"], D(1)/factorial(m)+blocked/p, 1)
            check(row[prefix+"large_cap"], (agree/factorial(m)/p).sqrt(), 1)
            check(row[prefix+"balanced_cap"], agree/factorial(m)/p, 1)
        x = ((1+D(4)*b).sqrt()-1)/(2*b)
        top = x*x*(1-x)**b*(1+x)**(b-2)
        check(row["one_block_cap"], top, 1)
        check(row["all_blocks_cap"], top**(2*m), 1)
    print("Research note 35 | checked graph counts, ring flows, sweep bounds and local histories.")


def renewed_bodies():
    """Independent counts, named lineage equations and a last-completion recursion."""
    from functools import lru_cache
    from math import comb, exp, factorial, log, prod
    from decimal import Decimal as D, localcontext
    q = Fraction
    data = read(EXP / "renewed_bodies.json")
    r, m, theta = data["r"], data["m"], q(data["theta"])

    def weights(n):
        w = [q(1)]
        for k in range(n//2):
            w.append(w[-1]*comb(n-2*k, 2)/(n*(k+1)))
        return w

    for row in data["graphs"]:
        n = row["n"]
        w = weights(n)
        assert sum(w) == q(row["normalization"])
        total = arcs = changed = 0
        for k, mass in enumerate(w):
            f = n-2*k
            ways = int(mass*n**k)
            total += ways*2**k
            arcs += ways*2**k*comb(f, 2)*(k+2)*2
            if k:
                # For each old target position, fix the other donor values.
                for j in range(k):
                    times = ways*k*comb(k-1, j)*2*f
                    arcs += times*(k+1)**2
                    changed += times*2*(j+1)*(k-j)
        assert (total, arcs, changed) == (row["states"], row["marked_arcs"],
                                         row["changed_replacements"])

    bell = [1]
    for row in data["origins"]:
        k = row["k"]
        bell.append(sum(comb(k-1, i)*bell[i] for i in range(k)))
        assert row["count"] == bell[k]
        assert q(row["same"]) == prod(q(3*j, 3*j+2) for j in range(1, k))
        assert q(row["equal"]) == prod(q(3*j+1, 3*j+2) for j in range(1, k))

    for row in data["finite"]:
        n, size, d, h = row["n"], row["r"], q(row["d"]), q(row["theta"])
        w = weights(n)
        val = {(k, a, i): q(x) for k, a, i, x in row["certificate"]}
        joint = 0
        for k in range(size, n//2+1):
            joint += w[k]*val[k, size, size]
            # Assign the cohort the first slots, then resolve the next donor
            # by name. No use of the aggregated transition coefficients.
            def lookup(pop, subset):
                return val[pop, len(subset), sum(v < size for v in subset)]
            for a in range(1, size+1):
                for members in combinations(range(k), a):
                    active = set(members)
                    x = lookup(k, active)
                    residual = q(0)
                    if k < n//2:
                        residual += d*comb(n-2*k, 2)/n*(lookup(k+1, active)-x)
                    for slot in range(k):
                        for death, rate in ((False, 1), (True, d)):
                            if death and slot < size:
                                after = 0
                            elif slot not in active:
                                after = lookup(k-death, active)
                            else:
                                tail = active-{slot}
                                after = h*int(not tail)
                                for donor in range(k):
                                    if donor != slot:
                                        after += lookup(k-death, tail | {donor})
                                after /= k-1+h
                            residual += rate*(after-x)
                    assert residual == 0
        assert joint/sum(w) == q(row["joint"])

    for row in data["examples"]:
        h = q(row["theta"])
        same = prod(q(i)/(i+h) for i in range(1, r))
        equal = prod((i+h/2)/(i+h) for i in range(1, r))
        age = sum(1/(i*(i-1+h)) for i in range(1, r+1))
        for name, value in [("agree", equal**m), ("same", same**m), ("single_mean_age", age)]:
            assert abs(q(row[name])-value) <= q(1, 2*10**15)
    success = prod(q(i)/(i+theta) for i in range(1, r))**m
    cond = prod(q(i)/(i+theta/2) for i in range(1, r))**m
    assert abs(q(data["same_given_agreement"])-cond) < q(1, 10**15)
    assert abs(q(data["order"])-q(1, factorial(m))) < q(1, 10**15)
    assert data["decoy"] == dict(correct_pairs=2**m, correct_after_one_change=m*2**m,
                                tested_changes=m*4**m, correct_before_and_after=0)

    # Advance one of the unfinished channels at a time, with a competing
    # death. Keep both successful merges and failures in the denominator.
    with localcontext() as c:
        c.prec = 70
        kappa = (3-D(5).sqrt())/4
        h = D(theta.numerator)/theta.denominator
        for row in data["limit"]:
            b = q(row["b"])
            beta = kappa*b.numerator/b.denominator

            @lru_cache(None)
            def finish(state):
                if sum(state) == 0:
                    return D(1)
                num, den = D(0), r*beta
                for j, count in enumerate(state, 1):
                    if count:
                        changes = list(state)
                        changes[j-1] -= 1
                        if j > 1:
                            changes[j-2] += 1
                        den += count*j*(j-1+h)
                        num += count*j*(h if j == 1 else j-1)*finish(tuple(changes))
                return num/den

            assert abs(finish((0,)*(r-1)+(m,))-D(row["during_lives"])) < D("5.1e-37")
            assert abs(beta-D(row["formations_per_time"])) < D("5.1e-16")

        x = data["replacement"]
        n, low, high = x["n"], x["low"], x["high"]
        d = q(x["d"])
        w, t, turns = x["w"], x["t"], x["turns"]
        assert (n, low, high, d, w, t, turns) == (10**9+1, n//8, (n+3)//4,
                                                  q(1, 10**6*n), 128, 2500*n, 40)
        assert 9*q(4, 5)**1600*(1+n*t) < q(1, 10**30)
        p = D(d.numerator)/d.denominator
        terms = [D("1e-30"), r*p*t, r*m*(-h*2*t/n).exp(),
                 m*h*(1+p)*w/(low-1),
                 r*comb(m, 2)*(1+p)*t*(h/(low-1))**2,
                 r*D(-w).exp()*sum(D(w)**j/factorial(j) for j in range(turns)),
                 D(2*r*r)/(2**turns)+D(4*r*m*(r+1))/(n-2*high)]
        for term, key in zip(terms, ("population", "life", "late", "recent", "simultaneous",
                                    "few_changes", "reuse")):
            value = x["either_direction_failure_caps"][key]
            assert 0 <= D(value)-term < D("1e-18")
        lower = D(success.numerator)/success.denominator-sum(terms)
        upper = D("1e-30")+factorial(r)*(D(2*w)/(low-1))**(r-1)+D(-r*w).exp()
        assert 0 <= D(x["ordinary_cap"])-upper < D("1e-15")
        assert 0 <= lower-D(x["slow_floor"]) < D("1e-15")
        assert 0 <= lower*lower-D(x["both_directions_floor"]) < D("1e-15")
        assert q(x["rate_floor"]) <= d*low*(1-q(1,10**30))
        assert q(x["rate_cap"]) >= d*(high+n*q(1,10**30))
        more = theta+q(n, 10**6)
        extra = prod(q(i)/(i+more) for i in range(1, r))**m
        assert 0 <= q(data["extra_seed_cap"])-extra < q(1,10**55)

    hold = data["handoff"]
    s = q(hold["strict_s"])
    assert s == q(1, 100000) and q(hold["strict_d"]) == d*s
    floor = q(x["slow_floor"])-r*w*s-q(4*r*r, n-2*high)
    assert 0 <= floor-q(hold["strict_floor"]) < q(1, 10**15)
    assert 0 <= floor**2-q(hold["strict_both_floor"]) < q(1, 10**15)

    # Propagate probabilities over all combinations of unresolved counts.
    # Float comparison only. The archived bounds use interval arithmetic.
    @lru_cache(None)
    def trial(state):
        if not sum(state):
            return 1.
        total, win = death, 0.
        for j, count in enumerate(state, 1):
            if not count:
                continue
            new = list(state)
            new[j-1] -= 1
            if j > 1:
                new[j-2] += 1
            win += count*j*(eta if j == 1 else j-1)*trial(tuple(new))
            total += count*j*(j-1+eta)
        return win/total

    eta = float(theta)
    N = hold["grid"]
    left, cap = 1., 0.
    best = (0., 0)
    for j in range(1, N+1):
        chance = (j/N)**3
        death = r*float(kappa)*1e-6/chance
        trial.cache_clear()
        lifetime = trial((0,)*(r-1)+(m,))
        if j == N:
            keep = 0.
        else:
            delay = -2*log(chance)/(1-chance)
            keep = (exp(-chance*delay)*(1-exp(-(1-chance)*delay/2))**2)**r
            if j == hold["best_index"]:
                assert abs(delay-float(hold["window"])) < 1e-11
                assert abs(chance-float(hold["redraw"])) < 1e-13
        cap = max(cap, lifetime*left)
        best = max(best, (lifetime*keep, j))
        left = keep
    assert best[1] == hold["best_index"]
    assert abs(best[0]-float(hold["feasible"])) < 1e-11
    assert abs(cap-float(hold["global_cap"])) < 1e-11


    for row in data["reversal"]:
        k = row["k"]
        noise = theta/(k-1+theta)
        ratio = (2-noise)/noise
        match_before = 1-theta/(2*(theta+1))
        value = float(1-noise/2-match_before)*log(float(ratio))
        flip = (1-noise)*(1-match_before)+noise/2
        assert abs(float(row["single_witness_nats"])-value) < 1e-14
        assert abs(q(row["change"])-flip) < q(1,10**15)
    print("Research note 34 | checked replacement, common origins, lifetime, ordering and reversal.")



def contact_history():
    """Independent forward sets, physical arrival counts and a quadrature check."""
    from math import comb, exp, factorial, fsum, log, sqrt
    from itertools import permutations, product
    d = read(EXP / "contact_history.json")

    def forward(n, oldest_first):
        # Pass every earlier identifier to both ends. Earlier identifiers
        # never disappear in this deliberately generous test.
        words = [0]*n
        for k, (a, b) in enumerate(oldest_first):
            words[a] = words[b] = words[a] | words[b] | (1 << k)
        return int(bool(words[0] & words[1]))

    for row in d["contacts"]:
        n = row["n"]
        edges = list(combinations(range(n), 2))
        for k, count in enumerate(row["ordered_hits"]):
            assert count == sum(forward(n, seq) for seq in product(edges, repeat=k))
    for row in d["paths"]:
        n = row["n"]
        assert row["total"] == factorial(n-1) and row["valid"] == 2**(n-2)
        if n < 9:
            seq = (0, *range(2, n), 1)
            pairs = list(zip(seq, seq[1:]))
            assert row["valid"] == sum(forward(n, q) for q in permutations(pairs))

    def physical(n, c):
        # Condition on the actual number of contacts. Unlike the main
        # calculation this includes all contacts outside either growing set.
        m = comb(n, 2)
        t = c*m/n
        weight = exp(-t)
        dist = {(1, 1): 1.}
        hit = ans = 0.
        for k in range(1, int(t+22*sqrt(t)+70)):
            updated = {}
            for (a, b), p in dist.items():
                free = n-a-b
                other = comb(free, 2)+comb(a, 2)+comb(b, 2)
                hit += p*(a*b/m)
                updated[a, b] = updated.get((a, b), 0.) + p*(other/m)
                if free:
                    updated[a+1, b] = updated.get((a+1, b), 0.) + p*(a*free/m)
                    updated[a, b+1] = updated.get((a, b+1), 0.) + p*(b*free/m)
            weight *= t/k
            dist = updated
            ans += hit*weight
        assert abs(hit+fsum(dist.values())-1) < 2e-11
        return ans

    for row in d["small"]:
        for c, value in zip(row["contacts"], row["shared"]):
            assert abs(physical(row["n"], float(c))-float(value)) < 3e-11

    def mix(k):
        # Integrate the exponential mixture directly using 8-point
        # Gauss-Legendre panels. The tail after 42 is at most exp(-42).
        rule = ((.1834346424956498, .3626837833783620),
                (.5255324099163290, .3137066458778873),
                (.7966664774136267, .2223810344533745),
                (.9602898564975363, .1012285362903763))
        def panel(i):
            for node, w in rule:
                for sign in (-1, 1):
                    x = (i+.5+sign*.5*node)/64
                    yield w*exp(-x)*k*x/(1+k*x)/128
        return fsum(term for i in range(42*64) for term in panel(i))

    x = float(d["median_offset"])
    assert abs(mix(exp(2*x)/2)-.5) < 1e-11
    for row in d["limit"]:
        assert abs(mix(exp(2*float(row["offset"]))/2)-float(row["probability"])) < 2e-11
    for row in d["large"]:
        n = row["n"]
        c = log(n)/2+x
        def ends(u):
            center = mix((exp(2*u)-1)/(2*n))
            gap = 4*exp(3*u)/(3*n*n)
            return center-2*gap, center+gap
        lower, upper = ends(c)
        assert abs(lower-float(row["lower"])) < 1e-11
        assert abs(upper-float(row["upper"])) < 1e-11
        reduced = ends(c-.5)[1]+(1+6*log(c))/c**3
        score = lower + exp(-1+1.5/n)*(1-2*reduced)
        assert abs(score-float(row["pooled_or_floor"])) < 1e-11

    f = d["flags"]
    yes, no = ([float(v) for v in f[key]] for key in ("true_cells", "false_cells"))
    assert abs(sum(yes)-.5) < 3e-12 and abs(sum(no)-.5) < 3e-12
    assert abs(sum(yes[:2])+sum(no[2:])-float(f["single"])) < 4e-12
    assert abs(sum(yes[:3])+no[3]-float(f["pooled_or"])) < 4e-12
    assert abs(yes[0]+no[3]-float(f["both"])) < 3e-12
    for a, b in product(range(4), repeat=2):
        val = 0.
        for i, j in product((0, 1), repeat=2):
            left, right = (a >> (1-i)) & 1, (b >> (1-j)) & 1
            if left == right:
                val += (yes if left else no)[i*2+j]
        assert abs(val-float(f["joint_scores"][4*a+b])) < 4e-12
    assert max(map(float, f["joint_scores"])) == .5

    # The intervention propagates precisely when the bridge is first.
    assert len(d["interventions"]) == 12
    for row in d["interventions"]:
        assert row["both_changed"] == 16*int(row["relay"] and row["order"][0] == "M")
    n, c = d["sparse"]["n"], d["sparse"]["c"]
    a, b = exp(-.99*c), exp(-c/2)
    miss = 2*(a/(1-c*exp(1)*a)+b*(c*exp(1)*b)**99/(1-c*exp(1)*b))
    assert abs(miss+float(d["sparse"]["connected_floor"])-1) < 2e-12
    assert abs((exp(2*c)-1)/(2*n)-float(d["sparse"]["fork_cap"])) < 2e-12
    # Compute component moments by exposing one fresh tree at a time.
    from decimal import Decimal as D, localcontext
    for row in d["components"]:
        k, j = row["k"], row["j"]
        ways = 1
        for t in range(j):
            ways *= comb(6-t*k, k)*(3 if k == 3 else 1)
        assert sum(row["counts"]) == ways*2**comb(6-j*k, 2)
    with localcontext() as context:
        context.prec = 64
        n = d["objects"]["n"]
        assert n == 10**12 and d["objects"]["degree_scale"] == "ln(n)/4"
        c = D(n).ln()/4
        for row in d["objects"]["cases"]:
            k, r = row["k"], row["r"]
            moments = [D(1)]
            for t in range(2*r):
                m = n-t*k
                empty = (-(comb(m, 2)-comb(m-k, 2))*c/n).exp()
                ways = comb(m, k)*(3 if k == 3 else 1)
                moments.append(moments[-1]*ways*empty*(c/n)**(k-1))
            # Two ordered selections sharing exactly i objects.
            variance = sum(comb(r, i)*factorial(r)//factorial(r-i)*moments[2*r-i]
                           for i in range(r+1))/moments[r]**2-1
            assert abs(D(row["mean"])-moments[1]) <= D("5e-13")
            coef = D((n-1)*k**r*(r+1))/(2*r*comb(n, r))
            power = D(k-1)/c
            # Integrate the capped power over a uniform probability variable.
            v = (coef**power-power*coef)/(1-power)
            cap = (v+variance/2+(variance*v+variance**2/4).sqrt())*(1+variance)
            for name, val in [("enough_floor", 1/(1+variance)), ("relative_sd_cap", variance.sqrt()),
                              ("conditional_cap", cap), ("planted_cap", v)]:
                delta = D(row[name])-val
                assert 0 <= (delta if name.endswith("_cap") else -delta) < D("1e-12")
            for name, factor in [("frontier", k), ("limit", 4)]:
                assert abs(D(row[name])-D(-factor*(r-1)*(k-1)).exp()) < D("5e-13")

    print("Research note 33 | checked isolated trees, shared activations, classifiers and interventions.")


def assembly_order():
    """Enumerate components, check local balance and solve by the next cut."""
    from collections import defaultdict
    from itertools import product
    from math import comb, factorial, fsum, prod
    from decimal import Decimal as D, localcontext
    saved = read(EXP / "assembly_order.json")

    # All states, including every unequal prefix, in three chains.
    # State = (first word, second word, pending pair, direction).
    for n in range(1, 5):
        for mode in ("plain", "directed", "independent"):
            weight, rate = {}, defaultdict(Fraction)
            odd = mode != "plain"
            def sign(s):
                return s if odd else 0

            def reverse(state):
                a, b, p, v = state
                return (a, b, p, -v)

            for k in range(n+1):
                for x, y in product(product((0, 1), repeat=k), repeat=2):
                    c = Fraction(1, 2**k)
                    plus = (x, y, (), sign(1) if k < n else 0)
                    minus = reverse(plus)
                    if k == n:
                        weight[plus] = c
                        continue
                    weight[plus] = weight[minus] = c/(1+odd)
                    if odd:
                        down = 0 if not k else (1 if mode == "independent" else 2*(x[-1] == y[-1]))
                        rate[minus, plus] += 2-down
                        if down == 2:  # Optional symmetric scattering at a traversable node.
                            rate[minus, plus] += Fraction(1, 3)
                            rate[plus, minus] += Fraction(1, 3)
                    for a, b in product((0, 1), repeat=2):
                        if a != b and mode != "independent":
                            continue
                        factor = Fraction(1, 2) if mode == "independent" else Fraction(1)
                        mid = (x, y, (a, b), sign(1))
                        weight[mid] = weight[reverse(mid)] = c*factor/(1+odd)
                        top = (x+(a,), y+(b,), (), sign(1) if k+1 < n else 0)
                        rate[plus, mid] += factor
                        rate[mid, top] += 1
                        rate[reverse(mid), minus] += 1
                        rate[reverse(top), reverse(mid)] += factor*(1 if k+1 == n and odd else 2)
            assert sum(weight.values()) == 2**(n+2)-3
            balance = defaultdict(Fraction)
            release = Fraction(0)
            for (x, y), v in rate.items():
                flux = weight[x]*v
                assert flux == weight[reverse(y)]*rate.get((reverse(y), reverse(x)), 0)
                balance[x] -= flux
                balance[y] += flux
                if len(y[0]) == n:
                    release += flux if odd else flux/2  # half of incoming partial visits came from below
            assert not any(balance.values()) and release == 2**(n-1)

    def alternate(n, hit, one):
        # First later cut j after a cut i. Remove every possible earlier
        # first cut. Pay 1/2 independently for each overwritten level.
        good = [0]*(n+1)
        good[n] = one
        for i in range(n-1, 0, -1):
            first = {}
            for j in range(i+1, n+1):
                first[j] = hit(i, j)-sum(w*hit(k, j) for k, w in first.items())
                good[i] += first[j]*good[j]/2**(j-i-1)
        return good[1]/hit(1, n)

    def direct(n, r):
        # Record the full stack of disagreements with the first completion
        # at each depth. On first reaching a level append 0, on a revisit
        # append 0 or 1 with equal probability. Solve the absorption problem
        # on this augmented chain without using cuts or first-return sums.
        initial = ((0,), 1, 1)
        order = [initial]
        equations = {}
        for state in order:
            stack, high, sign = state
            law = defaultdict(Fraction)
            for direction in (1, -1):
                prob = 1-r if direction == sign else r
                if not prob:
                    continue
                if direction < 0:
                    targets = (stack[:-1],)
                elif len(stack) == high:
                    targets = (stack+(0,),)
                else:
                    targets = (stack+(0,), stack+(1,))
                for new in targets:
                    if not new:
                        continue
                    if len(new) == n:
                        if not any(new):
                            law[None] += prob/len(targets)
                    else:
                        target = (new, max(high, len(new)), direction)
                        law[target] += prob/len(targets)
                        if target not in order:
                            order.append(target)
            equations[state] = law
        # Eliminate the other states, retaining the initial equation.
        for key in order[:0:-1]:
            row = equations.pop(key)
            scale = 1-row.pop(key, 0)
            for other in equations.values():
                if key in other:
                    factor = other.pop(key)/scale
                    for dest, p in row.items():
                        other[dest] += p*factor
        row = equations[initial]
        return row[None]/(1-row[initial])


    for n, prob, passage, correct in saved["exact"]:
        r = Fraction(prob)
        # Split at the first velocity reversal, instead of a resistance sum.
        # A run of length d hits its target without reversal with probability
        # (1-r)^d. A downward start at i can be obtained by reflection.
        nums = [0, Fraction(1)]
        for size in range(2, n+1):
            # To extend the interval by one, cross the shorter segment.
            # A failed attempt to depart from the last level can return to it.
            nums.append(nums[-1]*(1-r)/(1-r*(1-nums[-1])))
        assert nums[n] == Fraction(passage)
        if n <= 5:
            assert direct(n, r) == Fraction(passage)*Fraction(correct)
        assert alternate(n, lambda i, j: nums[j-i+1], Fraction(1)) == Fraction(correct)

    # Independent high-precision computation at all displayed sizes.
    with localcontext() as ctx:
        ctx.prec = 65
        for row in saved["sizes"]:
            n, z = row["n"], row["partition"]
            assert z == sum(3*2**k for k in range(n))+2**n
            for rec in row["laws"]:
                if rec["model"] == "barrier":
                    base = 10*(n-2)
                    rr = [0]+[base**min(i-1, n-i) for i in range(1, n+1)]
                    prefix = [sum(rr[:j+1]) for j in range(n+1)]
                    def hit(i, j):
                        return D(rr[i])/(prefix[j]-prefix[i-1])
                else:
                    r = D(".5") if rec["model"] == "even" else D(rec["model"].split()[-1])
                    nums = [D(0), D(1)]
                    for size in range(2, n+1):
                        nums.append(nums[-1]*(1-r)/(1-r*(1-nums[-1])))
                    def hit(i, j):
                        return nums[j-i+1]
                lags = [[0]+[hit(i, j) if i <= j else 0 for j in range(1, n+1)]
                        for i in range(1, n+1)]
                f = alternate(n, lambda i, j: lags[i-1][j], D(1))
                assert isclose(float(rec["first"]), float(f), rel_tol=2e-12)
                assert isclose(float(rec["full_rate"]), float(hit(1, n)/z), rel_tol=2e-12)
                assert isclose(float(rec["correct_fraction"]), float(f*hit(1, n)/2**(n-1)), rel_tol=2e-12)
            # Given renewal, the number of independent successful modules is binomial.
            for row2 in row["replacement"]:
                e = D(row2["random_fraction"])
                u = D(1)/(200*n)
                # P(no random renewal | at least one renewal).
                retain = (u**e-u)/(1-u)
                check = ((1+retain)/2)**(2*n)
                assert isclose(float(check), float(row2["correct_given_renewal"]), rel_tol=2e-12)

    for row in saved["populations"]:
        m, n = row["ends"], row["n"]
        w = 2**n
        # Integer unnormalized partial matching weights with common denominator.
        weights = []
        for j in range(m//2+1):
            choices = comb(m, 2*j)*factorial(2*j)//(2**j*factorial(j))
            weights.append(choices*(3*w-3)**j*(w*(m-1))**(m//2-j))
        total = sum(weights)
        free = sum((m-2*j)*x for j, x in enumerate(weights))/total
        assert isclose(free, float(row["mean_free"]), rel_tol=2e-12)
        f = m-2*weights.index(max(weights[:-1]))
        assert f == row["modal_free"]
        prob = fsum((x/total)*(1-prod(1-i/w for i in range(m-2*j))) for j, x in enumerate(weights))
        assert abs(prob-float(row["any_agreement"])) < 2e-12
        # Integrate the reciprocal of the number of other compatible partners.
        upper = fsum((comb(f-2, b)/2**(f-2))/(1+b) for b in range(f-1))
        assert abs(upper-float(row["equal_pair_origin_upper"])) < 2e-12
    print("Research note 32 | checked assembly fluxes, first orders, turnover and partner ambiguity.")


def internal_clocks():
    """Verify motion, thermal weights, paired actions and two-reader limits."""
    from itertools import product
    from math import comb, exp, fsum, log2
    d = read(EXP / "internal_clocks.json")
    assert d["even"] == {"assignments": 3**6-1, "length": 6, "all_forward_equalities": 0}

    # Exhaust all labelled branches on three two-direction, three-position hands.
    # A branch label contains the old and new sign on a refresh.
    def reverse(x):
        q, s = x
        return q, tuple(-v for v in s)

    def actions(x):
        q, s = x
        parts = {}
        start = 0
        for i in range(3):
            dest = list(q)
            dest[i] = (dest[i]+s[i]) % 3
            parts[(i, 0, 0)] = ((tuple(dest), s), start, 1/6)
            start += 1/6
            for value in (-1, 1):
                width = 1/(6*(1+exp(-value*(sum(s)-s[i]))))
                parts[(i, s[i], value)] = ((q, s[:i]+(value,)+s[i+1:]), start, width)
                start += width
        assert abs(start-1) < 1e-14
        return parts

    def weight(x):
        return exp(sum(x[1])**2/4)

    atlas = {(q, s): actions((q, s)) for q in product(range(3), repeat=3)
             for s in product((-1, 1), repeat=3)}

    def move(x, u, v):
        for (i, a, b), (y, base, p) in atlas[x].items():
            if base <= u < base+p:
                z, offset, r = atlas[reverse(y)][i, -b, -a]
                assert z == reverse(x) and isclose(weight(x)*p, weight(y)*r, rel_tol=1e-13)
                return y, (u-base)/p, offset+r*v
        raise AssertionError("Bad partition")

    for x, branches in atlas.items():
        for _, start, width in branches.values():
            u, v = start + width*.41, .687
            y, a, b = move(x, u, v)
            z, c, e = move(reverse(y), b, a)
            assert z == reverse(x) and abs(e-u)+abs(c-v) < 1e-12

    rows = d["equilibria"]
    assert [(int(r["N"]), r["beta"]) for r in rows] == [
        (n, beta) for beta in ("0", "1", "1.5") for n in (40, 100, 200, 400, 800)]
    for row in rows:
        n, beta, a = row["N"], float(row["beta"]), row["a"]
        mid = n//2
        # Obtain the law by transition ratios, then solve for the hit
        # probability by shooting with unit first difference.
        up = [(1-i/n)/(1+exp(2*beta*(1-(2*i+1)/n))) for i in range(n+1)]
        down = up[::-1]
        w = [1.]
        for i in range(n):
            w.append(w[-1]*up[i]/down[i+1])
        mass = fsum(w)
        pi = [x/mass for x in w]
        assert fsum(pi[:a]) < .25 <= fsum(pi[:a+1])
        delta = 1.
        shoot = [0.]*(a+1)+[1.]
        for i in range(a+1, mid):
            delta *= down[i]/up[i]
            shoot.append(shoot[-1]+delta)
        h = [t/(2*shoot[-1]) for t in shoot]
        err = 2*fsum(pi[i]*h[i] for i in range(mid)) + pi[mid]*.5
        # Expected first arrival by summing equilibrium mass over each
        # edge conductance, weighted by the binomial chance of crossing it.
        first = fsum((1-2*sum(comb(n, j) for j in range(i))/2**n)
                     * (fsum(pi[i:mid])+pi[mid]/2)/(pi[i]*down[i]*n)
                     for i in range(a+1, mid+1))
        # Compatible ordered pairs of blocks by convolution on their union.
        ways = [sum(comb(15, t)*comb(15, r-t) for t in range(8, 16) if r-t >= 8)
                for r in range(31)]
        pair = 0
        for i in range(n+1):
            chance = h[i] if i <= mid else 1-h[n-i]
            num = sum(ways[r]*comb(n-30, i-r) for r in range(16, min(i, 30)+1))
            pair += 2*pi[i]*chance*(num/comb(n, i))
        for key, actual in (("switch_rate_per_refresh", 2*pi[a]*up[a]*h[a+1]),
                            ("optimal_error", err), ("uniform_first_sweeps", first),
                            ("both_majorities", pair)):
            assert isclose(actual, float(row[key]), rel_tol=2e-11), (n, beta, key)
    row = rows[-2]
    assert row["N"] == 400 and row["a"] == 28

    # Integer enclosures. Horner evaluation of the first 1,451 Taylor
    # terms for exp(x), x <= 300. The omitted tail is smaller than
    # the final term. Round outwards after each multiply and divide.
    unit = 10**48
    def bracket(num, den):
        assert 0 <= num <= 300*den
        lo, hi = unit, 2*unit
        for i in range(1450, 0, -1):
            lo = unit + num*lo//(i*den)
            hi = unit + (num*hi+i*den-1)//(i*den)
        assert (hi-lo)*10**40 < lo
        return lo, hi

    half = [bracket(3*i*i, 400) for i in range(201)]
    low, high = zip(*(half[abs(k-200)] for k in range(401)))
    cs = [comb(200, i) for i in range(201)]
    z = sum(comb(400, k)*low[k] for k in range(401))
    # Bound the union of all bad samples and missed sign reversals.
    bad = sum(cs[i]*cs[j]*high[i+j] for i in range(141) for j in range(200-i, 201))
    loss = Fraction(4*400000*bad + 399999*comb(400, 200)*high[200], z)
    # exp(3*399/400) < 21 gives flip probability > 1/22.
    # (1 + 1/8800)^8800 > 2.7 by the first six terms.
    assert bracket(3*399, 400)[1] < 21*unit
    assert sum(Fraction(comb(8800, i), 8800**i) for i in range(6)) > Fraction(27, 10)
    loss += 400*Fraction(10, 27)**(399999//8800) + Fraction(4, 2**1500)
    assert loss < Fraction(653, 10**9)
    assert 2*4**400000*10**5486 < 5**250000 * 3**150000
    # Using lower weights shifts normalized TV by < 1e-40. Each marginal
    # shifts by at most that much, hence the dependence score by < 3e-40.
    joint = [[cs[i]*cs[j]*low[i+j]*((i+j >= 200)+(i+j > 200))
              for j in range(201)] for i in range(201)]
    marg = list(map(sum, joint))
    assert sum(marg) == z
    tv = Fraction(sum(abs(v*z-marg[i]*marg[j]) for i, line in enumerate(joint)
                      for j, v in enumerate(line)), 2*z*z)
    assert tv+Fraction(3, 10**40) < Fraction(83095, 10**6)
    assert 1414213**2 < 2*10**12
    assert isclose(float(tv), float(row["conditional_tv"]), rel_tol=1e-12)
    mi = fsum((v/z)*log2((v*z)/(marg[i]*marg[j])) for i, line in enumerate(joint)
              for j, v in enumerate(line) if v)
    assert isclose(mi, float(row["conditional_bits"]), rel_tol=1e-11)
    change = row["collective_flip"]
    assert float(change["motion_upper"]) == 101/(400000*.25**2)
    assert isclose(float(change["rate_floor"]), float(row["one_band_mass"])/50)
    assert float(change["sweeps_upper"]) < .492
    print("Research note 31 | checked reversal, hit rates, motion bounds and two-reader limits.")


def geometry_news():
    """Use the map recurrence, a backward search, and a closed channel formula."""
    from math import comb, prod
    d = read(EXP / "geometry_news.json")
    poly = [{1:1},{2:1}]
    for row in d["surfaces"]:
        n = len(poly)
        assert n == row["n"]
        v = {}
        for k in range(n+1,0,-2):
            top = (2*n-1)*(2*poly[-1].get(k-1,0)+(n-1)*(2*n-3)*poly[-2].get(k,0))
            assert top % (n+1) == 0
            v[k] = top//(n+1)
        assert {int(k):a for k,a in row["vertices"].items()} == v
        poly.append(v)
    assert len(poly) == 8
    for row in d["geometry"]:
        n = row["n"]
        catalan = comb(4*n-4,2*n-2)//(2*n-1)
        assert row["cases"] == catalan * sum(poly[n].values()) == sum(row["greedy"].values())
        assert row["s3"] == {str((n+1-v)//2):6**(n-1)*(2+Fraction(2)**(v+1-n)) for v in poly[n]}
    tail = d["tail"]
    assert (tail["n"],tail["cap"],tail["pairs"]) == (10**6,60,40780)
    assert Fraction(tail["failure_bound"]) == Fraction(1000001,2**60)

    def swap(i,j):
        return [(x^(3<<j) if x>>j&3 in (1,2) else
                 x if (x>>i&1)==(x>>j&1) else x^(3<<i)^(3<<j))
                if x>>i&3 in (0,3) else x for x in range(32)]

    gates = [swap(0,2),swap(1,3),swap(2,0),swap(3,1)]
    identity = tuple(range(32))
    visited = {identity}
    front = [identity]
    sizes, hist, earliest = [], {}, {}
    while front:
        depth = len(sizes)
        sizes.append(len(front))
        children = []
        for y in front:
            if all((y[x]>>3)&1 == (x>>1)&1 for x in identity):
                v = str(sum((y[x^2]^y[x])==8 for x in identity)//2)
                hist[v] = hist.get(v,0)+1
                earliest.setdefault(v,depth)
            for g in gates:
                child = tuple(y[i] for i in g)
                if child not in visited:
                    visited.add(child)
                    children.append(child)
        front = children
    s = d["schedule"]
    assert len(visited) == s["reachable"] == 12960
    assert sizes == s["layers"] and hist == s["visibility_counts"] and earliest == s["shortest"]
    for key,expected in (("wire",6),("coherent",16)):
        y = identity
        for i in s[key]:
            y = tuple(gates[i][x] for x in y)
        assert all((y[x]>>3)&1 == (x>>1)&1 for x in identity)
        assert sum((y[x^2]^y[x])==8 for x in identity) == 2*expected
    assert len(s["six_pass"]) == 3 and len(s["ring"]) == 10
    for b,length in zip(d["torus"],(2,10,100),strict=True):
        assert b["hops"] == length and b["width"] == 2*length+4
        assert b["links"] == b["width"]*b["height"]*3 and b["contacts"] == 12*length+2
        assert b["terminal_vertices"] == 12 and b["both"]*4 == b["cases"] == 32
    assert [x["inputs"] for x in d["route"]] == [2**j for j in range(5,14,2)]*2

    scale = 10**12
    for row in d["readings"]:
        p = Fraction(row["p"])
        a = p*(1-p)
        z = (1-3*a)**row["hops"]
        assert Fraction(row["order_trials"]) == 2*a*a
        assert row["order"] == int((1+(1-2*a)*z)*scale/2)
        joint = []
        for h,m in enumerate((1-p,p)):
            hit = m+(1-m)*z
            miss = m*(1-z)
            assert row["given_"+str(h)] == int(((1-a)*hit+a*miss)*scale)
            joint.append((1-2*a)*hit*hit+2*a*hit*miss)
        assert row["both_words"] == int(prod(joint)*scale)
    for row in d["finite"]:
        p,f = Fraction(row["p"]),row["faces"]
        even = lambda n: sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(0,n+1,2))
        expected = 2*p*p*(1-p)**2*even(f-4)/even(f)
        assert Fraction(row["eligible"]) == expected
        assert Fraction(row["both_given_eligible"]) == (p*p+(1-p)**2)**2*even(f-8)/even(f-4)
    print("Research note 30 | checked map counts, event selection, transport and coherence by backward composition.")


def loop_records():
    """Recompute tours in the full count of ones. Check geometry via power differences."""
    from decimal import Decimal as D, localcontext
    from math import factorial, comb, exp, expm1, fsum, isqrt, log
    data = read(EXP / "loop_records.json")
    scale = 10**12
    assert [row["n"] for row in data["contacts"]] == list(range(2,7))
    for row in data["contacts"]:
        n = row["n"]
        total = factorial(n)*2**(n+1)
        assert total == row["proposals"] == row["splits"]*2 == row["neutral"]*4
        assert row["shapes"] == comb(n,2)
        assert row["pairs"] == row["control"] == [total//8]*4
    for row in data["balanced"]:
        assert row["total"] == row["words"]**row["readers"] and row["common"] == row["words"]
    assert [v["pairs"] for v in data["micro"]] == [2*r*2**r for r in (1,3,5,7,9)]
    assert data["bare"]["1"] == 950000000000 and data["bare"]["1000"] == scale//2

    def probability(n, limit):
        if n <= 100:
            return int(sum(Fraction((n-i-j)*(n-i-j-1),n*(n-1))**max(i,j)
                           for i in range(1,limit+1) for j in range(1,min(limit,n-i)+1))
                       *scale/(2*n*(n-1)))
        terms = []
        for s in range(2,min(n-2,2*limit,12*isqrt(n)+12)+1):
            loss = s*(2*n-1-s)/(n*(n-1))
            logq = log(1-loss)
            low = (s+1)//2
            count = min(s-1,limit)-low+1
            terms.append(exp(low*logq)*(-2*expm1(count*logq)/loss - int(s%2 == 0)))
        return int(fsum(terms)*scale/(2*n*(n-1)))

    assert [v["n"] for v in data["intact"]] == [10**i for i in range(1,7)]
    for row in data["intact"]:
        n = row["n"]
        assert row["full"] == probability(n,n)
        assert row["limited"] == probability(n,isqrt(n))
    assert [t["width"] for t in data["tours"]] == [1,3,9,15,21,27,33,39,45,45,45,45]
    for t in data["tours"]:
        r = t["width"]
        p, u = Fraction(t["p"]), Fraction(t["common"])
        h = r//2
        weights = [comb(r,i)*(p/(1-p))**min(i,r-i) for i in range(r+1)]
        flux = weights[h]*(r-h)/(sum(weights)*r)
        assert flux == Fraction(t["crossing"])
        assert t["horizon"] == 1000
        assert t["both_available"] == probability(10**6,t["qualifying"])
        with localcontext() as ctx:
            ctx.prec = 30
            dec = lambda v: D(v.numerator)/v.denominator
            # Start with positive majority at birth. Evolve a probability, no signed states.
            v = [dec(2*w/sum(weights)) if i<=h else D(0) for i,w in enumerate(weights)]
            ratios = [p if i<h else (1 if i==h else 1-p) for i in range(r+1)]
            up = [dec(Fraction(r-i,2*r)*ratios[i]) for i in range(r+1)]
            down = list(reversed(up))
            stay = [1-a-b for a,b in zip(up,down)]
            contrast, good = D(1), 0
            for length in range(1,1001):
                for _ in range(r):
                    nxt = [a*b for a,b in zip(v,stay)]
                    for i in range(r):
                        nxt[i+1] += up[i]*v[i]
                        nxt[i] += down[i+1]*v[i+1]
                    v = nxt
                contrast *= (1-2*sum(v[h+1:]))*dec(1-2*u)**length
                if contrast >= D("0.98"):
                    good = length
                if abs(contrast) < D("1e-20"):
                    break
            assert t["qualifying"] == good
            assert abs((1+contrast)*scale/2 - t["accuracy"]) < D("1.000001")
            assert t["guaranteed"] == sum((r*flux+u)*i*(i+1)*50<=1 for i in range(1,1001))
    print("Research note 29 | verified selection, tour availability and full population dynamics.")


def shared_ancestry():
    """Independent finite checks by path counts and the extra entry at each lag."""
    from decimal import Decimal, localcontext
    from math import comb
    d = read(EXP / "shared_ancestry.json")
    assert [s["n"] for s in d["trees"]] == list(range(2,7))
    for row in d["trees"]:
        n = row["n"]
        trees = n**(n-2)
        assert row["orientations"] == (1 << (n-1))*trees == sum(row["sources"])
        assert row["rooted_cases"] == row["sources"][1] == n*trees
        assert row["lengths"] == n-1
        paths, attachment = [], 1
        for k in range(1,n):
            if k>1:
                attachment *= n-k
            paths.append(attachment*(k+1)*n**(n-k-1)//n)
        assert sum(paths) == trees
        assert comb(n,2)*sum(i*a for i,a in enumerate(paths)) == sum(row["sources"][2:3])
        assert sum(row["common_ancestor"]) == sum((k+1)*x*2**(n-1-k)
                                                for k,x in enumerate(paths,1))
    assert [s["n"] for s in d["weighting"]] == [16,64,256,1024]
    for row in d["weighting"]:
        n = row["n"]
        # One defect, by the distance tail sum on the complete graph.
        remaining = Fraction(1)
        total = 0
        for k in range(2,n):
            remaining *= Fraction(n-k,n)
            total += remaining
        ratio = (n-1)*total/2
        assert row["ratio_floor"] == int(ratio)
        if row["two_to_one"] is not None:
            assert Fraction(row["two_to_one"]) == ratio
        for bits,p in row["tests"]:
            assert 0 <= p <= int(10**12/(1+ratio/2**bits))
            if bits == 0:
                assert p == n*10**12//(2**(n-1))
    assert [dict(s["tests"])[j] for j,s in zip((6,9,12,15),d["weighting"])] == [
        722243688886,632909227091,589861646369,569014619885]

    with localcontext() as context:
        context.prec = 65
        for row in d["geometry"]:
            n, length = row["n"], row["length"]
            t = [Decimal(1),Decimal(1)]
            for m in range(2,2*length+1):
                t.append(t[-1]*max(n-m,0)/n)
            def check(k,x):
                assert abs(x*(10**12)-row[k]) < 1
            # Diagonal sum for a common block, with endpoints added separately.
            def shared(h):
                b = length+1-h
                if b<1:
                    return Decimal(0)
                return (sum(min(m-1,2*b-m+1)*t[m+h-1] for m in range(2,2*b+1))
                        + 2*sum(t[h+1:length+1]))/n
            p = shared(1)
            check("any",p)
            check("short",p+(2-sum(t[length+1:]))/n)
            check("block16",shared(16))
            check("expected_slots",sum(t[1:length+1])*(n-1)/n)
            # Growing both lists by one slot adds at most one shared ancestor.
            total = 0
            for u in range(1,length+1):
                # At least the longer arm must reach lag u. The shorter
                # archive may already terminate at the root.
                inc = (2*(u-1)*t[u]+sum((2*(u-j)+1)*t[u+j] for j in range(1,u+1)))/n
                total += inc
            check("mean",total)
            check("prior",total/n)
            # Both lists full is a separate, stricter event.
            both = sum((2*j-1+2*(j<length))*t[length+j] for j in range(1,length+1))/n
            assert both <= inc
            check("shared_full",both)
    assert len(d["geometry"])==8
    assert [s["cutoff"] for s in d["noisy"]] == [0,3,34,346,1000]
    for s in d["noisy"]:
        p = Fraction(1,s["denominator"])
        signal = 1-2*p
        cutoff = s["cutoff"]
        assert signal**cutoff >= Fraction(1,2)
        assert cutoff == s["length"] or signal**(cutoff+1) < Fraction(1,2)
        assert s["last_accuracy"] == int((1+signal**s["length"])*5*10**11)
        # Independent summation over diagonals using the distance product.
        n = s["n"]
        a,b,value = 1,1,0
        for k in range(2,2*cutoff+1):
            a = a*(n-k)
            b = b*n
            value = value*n+a*(k+1 if k<=cutoff else 2*cutoff+1-k)
        assert s["available"] == (value*10**12//(b*n) if cutoff else 0)
    for r in d["dephasing"]:
        n = r["n"]
        assert r["lost"] == int((1-Fraction(n-1,n)**(n-1))*10**12)
    assert [(s["short"],s["positive_excess"],s["weight"]) for s in d["cycle"]] == [
        (k,k,4096) for k in (2048,3712,4096)]
    x = d["transfer"]
    assert x["prepared"] == x["prepared_switches"] == 128
    assert x["unprepared"] == x["unprepared_switches"] == x["common_images"] == 2**14
    assert x["unprepared_correct"] == 4096 and x["mixed_trace"]==0
    assert [(a["accepted"],a["correct"],a["false_endpoint"]) for a in d["alignment"]] == [
        (0,0,64),(6,6,58),(44,44,20)]
    print("Research note 28 | checked directed trees, distance tails, archive growth and cyclic alternatives.")


def common_history():
    """Verify the upper and lower tests without importing the spin dynamics."""
    from math import comb

    d = read(EXP / "common_history.json")
    assert [s["slots"] for s in d["transport"]] == [3,6,9]
    for s in d["transport"]:
        t = s["slots"]
        assert (s["updates"],s["sites"]) == (2*t+4,8*t+32)
        assert s["independent_words"] == (4**t if t<=6 else None)
        assert s["mirror_words"] == 2**(t+1)
        assert s["switched_pairs"] == s["both_deny_flip"] == s["frozen_unchanged"] == t*2**t
        assert s["net_slot"] == s["switched_pairs"] and not s["both_net"]

    def matching(t):
        # Generic augmenting paths. No fixed pair partition or parity decomposition.
        assignment = {}
        def augment(a, visited):
            for j in range(t):
                if ((a >> j) & 3) not in (0,3):
                    continue
                b = a ^ (3 << j)
                if b not in visited:
                    visited.add(b)
                    if b not in assignment or augment(assignment[b],visited):
                        assignment[b] = a
                        return True
            return False
        return sum(augment(a,set()) for a in range(2**(t+1)))

    assert [s["slots"] for s in d["perturbation"]] == [1,2,4,8,12,16]
    for s in d["perturbation"]:
        t = s["slots"]
        assert s["cases"] == t*2**t
        assert s["multiplicities"] == [2*comb(t,k) for k in range(1,t+1)]
        assert s["best_hits"] == s["observed_inputs"] == 2**(t+1)-2
        assert s["both_hits"] == s["parity_bound"] == 2**(t+1)-2**((t+2)//2)
        if t<=8:
            assert matching(t) == s["both_hits"]
    assert d["axis"] == dict(slots=10, offsets=4, trials=65536, best_hits=16456,
                             candidate_collisions=96, joint_ambiguous=136)
    assert d["axis"]["best_hits"] <= 2**14 + comb(4,2)*2**4
    assert [s["epsilon"] for s in d["noise"]] == ["0","1/100","1/8","1/2"]
    for s in d["noise"]:
        u = 1-Fraction(s["epsilon"])
        assert s["slots"] == 6 and s["histories"] == 64
        assert s["left"] == s["right"] == s["weight"]*u**6
        assert s["both"] == s["weight"]*u**7
    assert [s["optimal_permutations"] for s in d["matching"]] == [36,36,40320]
    for s in d["matching"]:
        p = Fraction(s["wall_law"])
        assert s["slots"] == 3
        assert s["best_weight"] == s["total_weight"]*(1-2*p*(1-p))**3
    assert d["spectrum"] == dict(pairs=6561, positive=625, saturating=1,
                                max_squared="9/16", singular_values=["1","1/2","1/2","1/4"])
    assert [s["slots"] for s in d["examples"]] == [8,16,32,64,128]
    for s in d["examples"]:
        t = s["slots"]
        assert Fraction(s["fair_both"]) == Fraction(1,2**t)
        assert Fraction(s["quarter_both"]) == Fraction(5,8)**t
        assert Fraction(s["joint_switch"])*t == 2 - Fraction(2,2**(t//2))
        assert Fraction(s["single_switch"])*t == 2 - Fraction(2,2**t)
        assert Fraction(s["noisy_both"]) == Fraction(99,100)**(t+1)
        assert Fraction(s["noisy_one"]) == Fraction(99,100)**t
    print("Research note 27 | checked chronology bounds, independent matchings and controls.")


def disjoint_records():
    """Verify disjoint record accounting independently of the ring simulator."""
    from math import comb
    d = read(EXP / "disjoint_records.json")
    assert len(d["reversal"]) == 4 and all(min(row)>0 for row in d["reversal"])
    s, ex = d["spontaneous"], d["experiments"]
    assert s["possible"] == 16*4096*128 and len(s["by_ring"]) == 16
    assert list(map(sum, zip(*s["by_ring"]))) == [s["births"],s["two"]]
    assert (s["births"],s["neither"],s["one"],s["two"]) == (8265,6830,1360,75)
    c = ex["cases"]
    assert list(c) == ["base","flip","other","retain"]
    for row in (s,*c.values(),d["extended"]):
        n = row["births"]
        assert n == row["neither"]+row["one"]+row["two"]
        for side in ("right_","left_"):
            assert n == sum(row[side+name] for name in ("clear","absorb","transfer"))
        assert row["last_step"] <= row["two"] <= row["turn_window"] <= n
        assert row["both_correct"] <= row["agree"] <= row["two"]
    for row in (s,c["base"],c["flip"],d["extended"]):
        assert row["two"] == row["both_correct"]
    assert ex["paired"] == [329,325,217,217,217,32331]
    assert ex["damage"] == [0,329]
    assert c["other"]["two"] == c["other"]["agree"] == 337 and c["other"]["both_correct"] == 172
    assert (c["retain"]["two"],c["retain"]["agree"],c["retain"]["both_correct"]) == (315,166,69)
    assert d["extended"]["last_step"] == 2 and d["extended"]["same_turn"] == 31
    for bit,counts in enumerate(ex["observed_full_pairs"]):
        for i,row in enumerate(counts):
            for j,n in enumerate(row):
                if n:
                    assert (i//4 ^ i%2) == (j//4 ^ j%2) == bit
        assert sum(map(sum,counts)) == (153 if bit else 176)
    a = d["independence"]
    assert a["configurations"] == 16*4**7 and a["probe"] == [16,8]
    for j,(r,l,both,total) in enumerate(a["marginals_joint_count"]):
        assert r == l == 64 and total == a["configurations"]//2
        assert r*l == both*(4 if j<2 else 1)
    h = d["direction"]
    assert h["local_inputs"] == 32 and h["birth_only"] == h["absorption_only"] == 2*254
    assert h["neither"] == 254**2 and h["both"] == 4
    v = d["limits"]
    a = Fraction(125,128)
    lower = (a**30/64)**2
    upper = (Fraction(2,3)*(a**19-a**31))**2
    assert all(isclose(float(x),y) for x,y in zip([lower,upper],v["window"],strict=True))
    assert sum(v["bijection_weights"]) == comb(16,8)
    assert v["bijection_weights"] == [comb(8,k)**2 for k in range(9)]
    # Integrate the upper tail of correct votes, including fractional ties.
    for m,k,scores,denom in v["envelope"]:
        expected = sum(min(2**m,k*sum(comb(m,i) for i in range(m+1) if max(i,m-i)>=j))
                       for j in range(1,m+1))
        assert scores == expected and denom == m*2**m
    for labels,readers,k,total,true,correct in d["provenance"]:
        assert readers%k == 0 and total == labels**(readers//k)
        assert true == labels and correct == readers*true
    print("Research note 26 | checked disjoint readout, transfer windows and source attribution.")


def main():
    index.main()
    edition.check()
    documents()
    bao()
    decision()
    monotone()
    clock_frontier()
    shared_record()
    whole_state()
    primitive_changes()
    neutral_histories()
    space_records()
    recurrent_records()
    record_forecasts()
    shared_past()
    moving_relations()
    record_window()
    overlap_order()
    collision_order()
    observer_dimension()
    relational_expansion()
    expansion_signals()
    history_volume()
    separating_groups()
    renewing_records()
    growing_space()
    internal_standards()
    shared_scattering()
    ordered_memory()
    expansion_repair()
    reversible_archive()
    disjoint_records()
    common_history()
    loop_records()
    returning_carriers()
    local_pasts()
    common_assembly()
    reuse_records()
    between_records()
    age_order()
    collision_evidence()
    writing_repair()
    shared_renewal()
    shared_spin()
    twin_origins()
    return_times()
    oriented_memory()
    after_separation()
    event_memory()
    living_traces()
    shared_distance()
    copying_geometry()
    renewed_bodies()
    contact_history()
    assembly_order()
    internal_clocks()
    geometry_news()
    shared_ancestry()
    print("Offline checks passed. Model assumptions and external citations need separate review.")


if __name__ == "__main__":
    main()

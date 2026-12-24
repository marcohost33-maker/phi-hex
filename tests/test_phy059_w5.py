"""PHY059 - W5: Geometrie-Orakel, Rueckgewinnung, Entscheidungsregeln."""
from __future__ import annotations

import copy
import math

import numpy as np
import pytest

import conftest

p59 = conftest._load("phy059_w5",
                     "261224 PHY059 w5 triangular kagome unbiased rg-flow v01.py")
p56, p55, p54 = p59._p56, p59._p55, p59._p54
NAMES = list(p59.LATTICES)


@pytest.mark.parametrize("name,z,ups0", [
    ("triangular", 6, math.sqrt(3)), ("kagome", 4, math.sqrt(3) / 2)])
def test_geometry_oracles(name, z, ups0):
    g = p59.build(name, 8)
    adj = [sorted(r) for r in g.nbr.tolist()]
    assert all(len(set(r)) == z and i not in r for i, r in enumerate(adj))
    assert all(i in adj[j] for i, r in enumerate(adj) for j in r)
    edges = {frozenset(e) for e in zip(g.ei.tolist(), g.ej.tolist())}
    assert len(edges) == len(g.ei) == z * g.n // 2
    assert edges == {frozenset((i, j)) for i, r in enumerate(adj) for j in r}
    assert np.allclose(np.hypot(g.dx, g.dy), 1.0)
    for d2 in (g.dx ** 2, g.dy ** 2):       # Upsilon(T=0) exakt und isotrop
        assert np.sum(d2) / g.area == pytest.approx(ups0)
    assert abs(np.sum(g.dx * g.dy)) < 1e-9
    assert g.area == pytest.approx(g.n * p59.LATTICES[name]["area_per_site"])
    for s in g.shift:                       # Translation = Automorphismus
        assert sorted(s.tolist()) == list(range(g.n))
        assert all(sorted(s[adj[i]].tolist()) == adj[s[i]]
                   for i in range(g.n))


@pytest.mark.parametrize("name", NAMES)
def test_displacements_close_around_triangles(name):
    """Kantenvektoren sind ein Gradient: Summe um jedes Elementardreieck 0."""
    g = p59.build(name, 8)
    vec = {}
    for a, b, x, y in zip(g.ei, g.ej, g.dx, g.dy):
        vec[int(a), int(b)] = np.array([x, y])
        vec[int(b), int(a)] = -np.array([x, y])
    n = 0
    for (a, b), v in vec.items():
        for c in g.nbr[b].tolist():
            if (c, a) in vec:
                assert np.allclose(v + vec[b, c] + vec[c, a], 0.0)
                n += 1
    assert n == 6 * g.n * (2 if name == "triangular" else 2 / 3)


@pytest.mark.skipif(not p55.HAVE_NUMBA, reason="numba optional")
@pytest.mark.parametrize("name,z", [("triangular", 6), ("kagome", 4)])
def test_low_temperature_matches_harmonic_theory(name, z):
    """<cos> = 1 - T (N-1)/(2 N_b) + O(T^2), Kantentransitivitaet (Foster)."""
    T, n = 0.02, p59.build(name, 8).n
    r = [p59.mc_point((name, 8, T, p55.MODE_LOCAL, 4, 400, 4000,
                       590_900_000 + s, False)) for s in range(4)]
    want = 1.0 - T * (n - 1) / (n * z)
    assert np.mean([v["bond_cos"] for v in r]) == pytest.approx(want, abs=6e-5)


@pytest.mark.skipif(not p55.HAVE_NUMBA, reason="numba optional")
@pytest.mark.parametrize("name", NAMES)
def test_backends_agree_bitwise_on_new_lattices(name):
    g = p59.build(name, 8)
    a, b = (p55._call(fn, g, 1.2, p55.MODE_FIXED, 3, 2, 3, 590_999_001, True)
            for fn in (p55.run_python, p55.run_numba))
    assert a.tobytes() == b.tobytes()


def _synthetic(name, tc, rng):
    c = p59.LATTICES[name]
    L, T = (v.ravel().astype(float) for v in np.meshgrid(
        list(c["ladder"]), c["t_grid"], indexing="ij"))
    x = p54.flow_x(L, T, {"Tc": tc, "a": 0.85, "l0": 1.4, "q": 5.0,
                          "r": -10.0})
    se = np.full(len(L), 7e-4)
    noise = se * rng.standard_normal((2, len(L)))
    return {"L": L, "T": T, "xy": x + noise[0], "se_y_s": se,
            "xr": x - 0.008 + noise[1], "se_r_s": se,
            "z_hot": rng.standard_normal(len(L))}


@pytest.fixture(scope="module")
def control():
    import json
    d = json.loads((p59._ROOT / "results" / p56.CAMPAIGNS["control"]["file"])
                   .read_text(encoding="utf-8"))
    return p56.points(d)


@pytest.mark.parametrize("name,rel", [
    ("triangular", 1.4654 / 1.465), ("triangular", 1.44 / 1.465),
    ("kagome", 1.0), ("kagome", 0.825 / 0.815)])
def test_estimator_recovers_truth_on_registered_design(name, rel, control):
    tc = p59.LATTICES[name]["tc0"] * rel
    p = _synthetic(name, tc, np.random.default_rng(4))
    r = p59.analyse(p, name, control, n_boot=20)
    assert len(r["variants"]) == 10
    assert abs(r["primary"]["Tc"] / tc - 1) < 5e-4
    # g-Term exakt, Matching traegt die Log-Korrektur der Kontrolle
    assert abs(r["variants"]["flow_g"]["Tc"] / tc - 1) < 1.5e-3
    assert abs(r["variants"]["match_square"]["Tc"] / tc - 1) < 2.5e-3


@pytest.mark.parametrize("rel", [0.985, 1.0, 1.015])
def test_matching_is_exact_between_identical_flows(rel):
    """Kontrolle und Ziel folgen demselben Fluss: T_c ohne Modellversatz."""
    c = p56.CAMPAIGNS["control"]
    L, T = (v.ravel().astype(float) for v in np.meshgrid(
        list(c["ladder"]), c["t_grid"], indexing="ij"))
    sq = {"L": L, "T": T, "se_y_s": np.full(len(L), 7e-4), "xy": p54.flow_x(
        L, T, {"Tc": p56.T_SQUARE_REF, "a": 0.95, "l0": 0.8, "q": 5.0,
               "r": -10.0})}
    tc = 1.465 * rel
    p = _synthetic("triangular", tc, np.random.default_rng(1))
    p["xy"] = p["xr"] = p54.flow_x(p["L"], p["T"], {
        "Tc": tc, "a": 0.85, "l0": 1.4, "q": 5.0, "r": -10.0})
    r = p59.match_square(p, sq, tc, 48, n_boot=2)
    assert abs(r["Tc"] / tc - 1) < 2e-4
    assert abs(r["log_scale"] - 0.6) < 0.05


def test_jobs_are_registered_disjoint_and_unbiased():
    seeds = []
    for n, c in p59.LATTICES.items():
        for L in c["ladder"]:
            j = p59.jobs_for(n, L)
            assert {(v[3], v[4]) for v in j} == {(p55.MODE_FIXED, 3)}
            seeds += [v[7] for v in j]
    for camp, c in p56.CAMPAIGNS.items():
        seeds += [v[7] for L in c["ladder"] for v in p56.jobs_for(camp, L)]
    assert len(set(seeds)) == len(seeds) and max(seeds) < 2 ** 32


def test_decision_rules_fail_closed():
    ok = {"a": True, "b": True}
    assert p59.decide("triangular", 1.465, 0.002, ok) == "HIGH_POSITION"
    assert p59.decide("triangular", 1.418, 0.002, ok) == "LOW_POSITION"
    assert p59.decide("kagome", 0.815, 0.001, ok) == "LOW_POSITION"
    assert p59.decide("kagome", 0.8235, 0.001, ok) == "INCONCLUSIVE"
    assert p59.decide("kagome", 0.815, float("nan"), ok) == "INCONCLUSIVE"
    for bad in ({}, {"a": True, "b": False}, {"a": None}):
        assert p59.decide("kagome", 0.815, 0.001, bad) == "INCONCLUSIVE"
    lab = [p59.external_check(t, 0.001)["label"]
           for t in (1.4654, 1.4703, 1.418)]
    assert lab == ["EXTERNAL_CONSISTENT", "EXTERNAL_TENSION",
                   "EXTERNAL_INCONSISTENT"]


def test_validate_rejects_tampered_products():
    d = {"lattice": "kagome", "complete": True, "rows": [
        {"lattice": "kagome", "L": j[1], "T": j[2], "seed": j[7], "hot": j[8],
         "ups_over_t": 0.7, "g_quarter": 0.5, "g_half": 0.4}
        for L in p59.LATTICES["kagome"]["ladder"]
        for j in p59.jobs_for("kagome", L)]}
    p59.validate(d)
    for f in (lambda q: q["rows"].pop(),
              lambda q: q["rows"].append(q["rows"][0]),
              lambda q: q["rows"][3].update(g_half=float("nan")),
              lambda q: q["rows"][3].update(lattice="triangular"),
              lambda q: q.update(complete=False)):
        q = copy.deepcopy(d)
        f(q)
        with pytest.raises(ValueError):
            p59.validate(q)


def test_fingerprint_contains_adjudicator_and_estimators():
    f = p59.FINGERPRINT
    assert p59.SELF in f and len(set(f)) == len(f)
    assert all((p59._ROOT / x).exists() for x in f)
    assert set(p59.KERNEL_FILES) <= set(f) & set(p56.FINGERPRINT)


def _product(name, tc, seed=11):
    """Vollstaendiges synthetisches Rohprodukt aus der Fluss-Theorie."""
    rng = np.random.default_rng(seed)
    c, rows = p59.LATTICES[name], []
    for L in c["ladder"]:
        for j in p59.jobs_for(name, L):
            x = float(p54.flow_x(L, j[2], {"Tc": tc, "a": 0.85, "l0": 1.4,
                                           "q": 5.0, "r": -10.0}))
            k, kr = (p54.K_BKT * (1 + v) for v in (x, x - 0.0085))
            r = p54.corr_ratio(kr, p54.TAU_HEX)
            rows.append({
                "lattice": name, "L": L, "T": j[2], "seed": j[7], "hot": j[8],
                "ups_over_t": p54.helicity_over_t(k, p54.TAU_HEX)
                + 2e-3 * rng.standard_normal(),
                "g_quarter": 0.5, "g_half": 0.5 * r
                * (1 + 5e-4 * rng.standard_normal())})
    return {"lattice": name, "complete": True, "rows": rows,
            "provenance": p59.provenance()}


@pytest.mark.parametrize("name,tc,verdict", [
    ("triangular", 1.4654, "HIGH_POSITION"),
    ("triangular", 1.4235, "LOW_POSITION"), ("kagome", 0.815, "LOW_POSITION")])
def test_adjudication_end_to_end_and_tamper_evident(name, tc, verdict):
    import json

    def rd(f):
        return json.loads((p59._ROOT / "results" / f).read_text("utf-8"))
    ctrl = rd(p56.CAMPAIGNS["control"]["file"])
    o2 = json.loads(p55.RESULT.read_text("utf-8"))
    geo = {"overall_pass": True, "provenance": p59.provenance()}
    d = _product(name, tc)
    r = p59.adjudicate_one(d, ctrl, o2, geo)
    assert all(r["gates"].values()), r["gates"]
    assert r["verdict"] == verdict
    assert abs(r["T_BKT"] - tc) < 3 * r["sigma_tot"] < 0.011 * tc
    assert abs(r["per_site_consistency"]["mean_diff"]) > 0.05
    json.dumps(r, allow_nan=False)
    assert r["verdict"] in p59.to_text({"attribution": "x", "lattices": [r]})
    if name == "kagome":
        bad = copy.deepcopy(d)
        bad["provenance"]["source_sha256"][p59.SELF] = "0" * 64
        r = p59.adjudicate_one(bad, ctrl, o2, geo)
        assert not r["gates"]["G0_CODE_AND_SPEC_FROZEN"]
        assert r["verdict"] == "INCONCLUSIVE"

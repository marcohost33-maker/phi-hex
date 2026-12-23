"""PHY054-PHY057: exakte Torus-Referenzen, Stoppregel-Audit O2, W4 v04."""
from __future__ import annotations

import copy
import math
import os
import subprocess
import sys

import numpy as np
import pytest

import conftest

p57 = conftest._load("phy057_adjudication",
                     "261223 PHY057 w4 v04 adjudication v01.py")
p56 = p57._p56
p55, p54 = p56._p55, p56._p54


def _p(tc, a, l0, q):
    return {"Tc": tc, "a": a, "l0": l0, "q": q, "r": -5.0 if q else 0.0}


# ------------------------------------------------------------------ PHY054
def test_hasenbusch_constants_and_modular_invariance():
    assert all(p54.self_check().values())


@pytest.mark.parametrize("L,tol", [(16, 6e-4), (48, 6e-6)])
def test_theta_formula_matches_finite_harmonic_honeycomb(L, tol):
    """Unabhaengiges Orakel: Fourier-Summe des 2x2-Laplace-Operators."""
    k = 2 * np.pi * np.arange(L) / L
    k1, k2 = np.meshgrid(k, k, indexing="ij")
    det = 9 - np.abs(1 + np.exp(1j * k1) + np.exp(1j * k2)) ** 2
    det[0, 0] = np.inf

    def var(r):
        return np.sum(3 / det * (1 - np.cos(k1 * r))) / L ** 2
    lattice = var(L // 2) - var(L // 4)
    k0 = 1 / math.sqrt(3)       # Steifigkeit je Flaeche bei J = 1
    theta = math.log(abs(p54.theta1(0.5, p54.TAU_HEX)
                         / p54.theta1(0.25, p54.TAU_HEX))) / (2 * math.pi * k0)
    assert abs(lattice / theta - 1) < tol


def test_inversions_round_trip():
    for x in (-0.1, 0.0, 0.2):
        k = p54.K_BKT * (1 + x)
        assert p54.x_from_helicity(
            p54.helicity_over_t(k, p54.TAU_HEX), p54.TAU_HEX
        ) == pytest.approx(x, abs=1e-9)
        assert p54.x_from_ratio(
            p54.corr_ratio(k, p54.TAU_HEX), p54.TAU_HEX
        ) == pytest.approx(x, abs=1e-9)


def test_flow_solves_kosterlitz_equation_and_critical_limit():
    ell = np.linspace(3, 6, 2001)
    for T in (0.55, 0.57):
        p = _p(0.56, 1.0, 1.2, 0.0)
        x = p54.flow_x(np.exp(ell), T, p)
        t = (0.56 - T) / 0.56
        res = np.gradient(x, ell, edge_order=2) + 2 * (x ** 2 - t)
        assert np.max(np.abs(res)) < 1e-5
    x = float(p54.flow_x(100, 0.56, _p(0.56, 1.0, 1.2, 0.0)))
    assert x == pytest.approx(1 / (2 * (math.log(100) + 1.2)), rel=1e-6)


@pytest.mark.parametrize("tc", [0.566, 0.576])
def test_estimator_recovers_both_hypotheses(tc):
    c = p56.CAMPAIGNS["honeycomb"]
    L, T = (a.ravel().astype(float) for a in np.meshgrid(
        list(c["ladder"]), c["t_grid"], indexing="ij"))
    rng = np.random.default_rng(3)
    se = np.full(len(L), 1e-3)
    x = p54.flow_x(L, T, _p(tc, 0.8, 1.4, 5.0)) + se * rng.standard_normal(len(L))
    r = p56.estimate({"L": L, "T": T, "xy": x, "se_y_s": se}, p56.PRIMARY, 0.57)
    assert abs(r["Tc"] - tc) < 4 * r["se"] < 1e-3


def test_fit_and_se_fail_closed():
    with pytest.raises(ValueError):
        p54.fit_flow([1, 2], [1, 1], [0, 0], [1, 1], 0.5)
    with pytest.raises(ValueError):
        p54.fit_flow([1] * 9, [1] * 9, [0] * 9, [1] * 9, 0.5, ("a", "Tc"))
    with pytest.raises(ValueError):
        p54.smooth_se([8, 8], [1, 2], [0.1, 0.0], 16)


# ------------------------------------------------------------------ PHY055
def _ring(mode, n_step, seeds=6, n_meas=20_000):
    v = [p55.mc_point(("ring", 16, 0.5, mode, n_step, 200, n_meas,
                       55_900_000 + s, False)) for s in range(seeds)]
    g = np.array([r["g_quarter"] for r in v])
    ex = p55.ring_exact(16, 2.0, 4)
    return (g.mean() - ex) / (g.std(ddof=1) / math.sqrt(seeds)), g.mean() - ex


@pytest.mark.skipif(not p55.HAVE_NUMBA, reason="numba optional")
def test_fixed_cluster_count_is_unbiased_target_rule_is_not():
    """Kern von Befund O2, gegen die exakte Transfermatrix-Loesung."""
    _, d_fixed = _ring(p55.MODE_FIXED, 3)
    z_target, d_target = _ring(p55.MODE_TARGET, 0)
    assert abs(d_fixed) < 0.01
    assert d_target > 0.04 and z_target > 10


def test_ring_exact_against_direct_quadrature():
    """N=4 per Transfermatrix-Diskretisierung statt Bessel-Summe."""
    m, beta = 96, 1.3
    a = 2 * np.pi * np.arange(m) / m
    t = np.exp(beta * np.cos(a[:, None] - a[None]))
    c = np.cos(a[:, None] - a[None])
    t2 = t @ t
    assert p55.ring_exact(4, beta, 1) == pytest.approx(
        np.sum(t * c * (t2 @ t).T) / np.sum(t2 * t2.T), rel=1e-10)


@pytest.mark.skipif(not p55.HAVE_NUMBA, reason="numba optional")
def test_val_bit_and_guard(monkeypatch):
    assert p55.backend_bit_identity()
    monkeypatch.setattr(p55, "_VAL_BIT_OK", None)
    monkeypatch.setattr(p55, "backend_bit_identity", lambda: False)
    with pytest.raises(RuntimeError, match="VAL-BIT"):
        p55.production_kernel()


@pytest.mark.parametrize("name,L", [("honeycomb", 12), ("square", 12),
                                    ("square_skew", 52)])
def test_geometry(name, L):
    g = p55.build(name, L)
    for i in range(g.n):                       # Nachbarschaft symmetrisch
        for j in g.nbr[i]:
            assert i in g.nbr[j]
    for s in g.shift:                          # Translationen sind Bijektionen
        assert len(set(s.tolist())) == g.n
    y = 0.5 * (np.sum(g.dx ** 2) + np.sum(g.dy ** 2)) / g.area
    assert y == pytest.approx(1 / math.sqrt(3) if name == "honeycomb" else 1.0)
    assert np.allclose(np.hypot(g.dx, g.dy), 1.0)
    if name == "square_skew":
        assert abs(g.tau - p54.TAU_HEX) < 1e-3


# -------------------------------------------------------------- PHY056/057
def _product(camp, tc, bias=0.0):
    c = p56.CAMPAIGNS[camp]
    rng = np.random.default_rng(11)
    rows = []
    for L in c["ladder"]:
        for j in p56.jobs_for(camp, L):
            tau = p56._tau(c["lattice"], L)
            x = float(p54.flow_x(L, j[2], _p(tc, 0.9, 1.3, 3.0)))
            k = p54.K_BKT * (1 + x)
            rows.append({
                "lattice": c["lattice"], "L": L, "T": j[2], "seed": j[7],
                "hot": j[8], "g_quarter": 0.5,
                "ups_over_t": p54.helicity_over_t(k, tau)
                + 2e-3 * rng.standard_normal(),
                "g_half": 0.5 * (p54.corr_ratio(k * (1 + bias), tau)
                                 + 1e-3 * rng.standard_normal())})
    return {"campaign": camp, "lattice": c["lattice"], "complete": True,
            "rows": rows, "provenance": {
                "source_sha256": {f: p56._sha(f) for f in p56.FINGERPRINT},
                "spec_sha256": p56._sha(p56.SPEC)}}


@pytest.fixture(scope="module")
def products():
    return _product("honeycomb", 0.5661), _product("control", p56.T_SQUARE_REF)


def test_seed_namespaces_disjoint():
    s = [j[7] for c in p56.CAMPAIGNS for L in p56.CAMPAIGNS[c]["ladder"]
         for j in p56.jobs_for(c, L)]
    assert len(set(s)) == len(s)
    assert min(s) > 500_000_000


def test_adjudication_end_to_end(products):
    r = p57.adjudicate(*products, {"overall_pass": True})
    assert all(r["gates"].values()), r["gates"]
    assert r["verdict"] == "LOW_POSITION"
    assert abs(r["T_BKT"] - 0.5661) < 3 * r["sigma_tot"]
    assert abs(r["normalization_O1"]["per_site_z"]) > 20
    assert "VERDIKT" in p57.to_text(r)


def test_gates_block_verdict(products):
    h, c = products
    assert p57.adjudicate(h, c, {"overall_pass": False})[
        "verdict"] == "INCONCLUSIVE"
    c2 = copy.deepcopy(c)
    c2["provenance"]["source_sha256"][p56.KERNEL_FILES[-1]] = "x"
    r = p57.adjudicate(h, c2, {"overall_pass": True})
    assert not r["gates"]["G2_SAME_KERNEL_AS_CONTROL"]
    assert r["verdict"] == "INCONCLUSIVE"
    h2 = copy.deepcopy(h)
    h2["provenance"]["spec_sha256"] = "x"
    r = p57.adjudicate(h2, c, {"overall_pass": True})
    assert not r["gates"]["G0_ESTIMATOR_FROZEN"]
    assert r["verdict"] == "INCONCLUSIVE"
    r = p57.adjudicate(_product("honeycomb", 0.5661, 0.06), c,
                       {"overall_pass": True})
    assert not r["gates"]["G7_RATIO_CHANNEL_CONSISTENT"]


def test_validate_fail_closed(products):
    h = products[0]
    for mut in ("drop", "nan", "seed"):
        d = copy.deepcopy(h)
        if mut == "drop":
            d["rows"].pop()
        elif mut == "nan":
            d["rows"][0]["g_half"] = float("nan")
        else:
            d["rows"][0]["seed"] += 1
        with pytest.raises(ValueError):
            p56.validate(d)


def test_decide_is_symmetric_and_gated():
    ok = {"a": True}
    assert p57.decide(0.566, 0.001, ok) == "LOW_POSITION"
    assert p57.decide(0.574, 0.001, ok) == "HIGH_POSITION"
    assert p57.decide(0.5685, 0.001, ok) == "INCONCLUSIVE"
    assert p57.decide(0.566, 0.001, {"a": False}) == "INCONCLUSIVE"


def test_blas_pin_is_forced():
    code = ("import os,runpy,sys;"
            "runpy.run_path(sys.argv[1], run_name='x');"
            "print(os.environ['OPENBLAS_NUM_THREADS'])")
    f = p54.__file__
    out = subprocess.run([sys.executable, "-c", code, f], text=True,
                         capture_output=True, check=True,
                         env={**os.environ, "OPENBLAS_NUM_THREADS": "7"})
    assert out.stdout.strip() == "1"

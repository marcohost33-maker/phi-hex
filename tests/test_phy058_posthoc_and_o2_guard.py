"""PHY058 (nachtraeglich) und Waechter gegen Rueckfall in Befund O2."""
from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
import pytest

import conftest

p58 = conftest._load("phy058_posthoc",
                     "261223 PHY058 post-hoc O2 impact and legacy refit v01.py")
p56, p54 = p58._p56, p58._p54
SRC = Path(__file__).resolve().parents[1] / "src"

# Module mit der verzerrten Zielwert-Stoppregel (Audit O2). Eingefroren:
# neue Module duerfen NICHT hinzukommen, sie messen ueber PHY055 MODE_FIXED.
LEGACY_TARGET_RULE = {
    "PHY026", "PHY027", "PHY028", "PHY029", "PHY030", "PHY031", "PHY032",
    "PHY033", "PHY039", "PHY040", "PHY041", "PHY043", "PHY045",
    "PHY046", "PHY048", "PHY049", "PHY051", "PHY052"}
_USES = re.compile(r"wolff_sweep|measure_helicity_wolff|production_run_backend"
                   r"|_p45\.mc_point|target_flips|\w+\._(?:nb|py)_run\b")


def test_no_new_module_uses_the_biased_sweep():
    hits = {(m.group() if (m := re.search(r"PHY\d{3}", f.name)) else f.name)
            for f in SRC.glob("*.py")
            if _USES.search(f.read_text(encoding="utf-8"))}
    # Gleichheit statt Teilmenge: ein ueberfluessiger Eintrag waere ein Freibrief.
    assert hits == LEGACY_TARGET_RULE, hits ^ LEGACY_TARGET_RULE


def test_guard_pattern_detects_known_entry_points():
    for snippet in ("w.wolff_sweep(th, adj, beta)", "_p45.mc_point(job)",
                    "run = _p45.production_run_backend()", "_p45._nb_run(x)"):
        assert _USES.search(snippet)
    assert not _USES.search("_p55.mc_point(job)")


def test_campaigns_measure_with_fixed_cluster_count():
    for camp, c in p56.CAMPAIGNS.items():
        for L in c["ladder"]:
            assert {(j[3], j[4]) for j in p56.jobs_for(camp, L)} == {
                (p56._p55.MODE_FIXED, 3)}


def _points(tc, a, l0, t_grid, ladder, rng):
    L, T = (v.ravel().astype(float) for v in np.meshgrid(
        ladder, t_grid, indexing="ij"))
    x = p54.flow_x(L, T, {"Tc": tc, "a": a, "l0": l0, "q": 5.0, "r": -10.0})
    se = np.full(len(L), 6e-4)
    return {"L": L, "T": T, "xy": x + se * rng.standard_normal(len(L)),
            "se_y_s": se}


@pytest.mark.parametrize("tc", [0.566, 0.574])
def test_matching_recovers_injected_temperature(tc):
    rng = np.random.default_rng(5)
    c = p56.CAMPAIGNS
    sq = _points(p56.T_SQUARE_REF, 0.95, 0.8, c["control"]["t_grid"],
                 list(c["control"]["ladder"]), rng)
    hon = _points(tc, 0.8, 1.4, c["honeycomb"]["t_grid"],
                  list(c["honeycomb"]["ladder"]), rng)
    r = p58.match_to_square(hon, sq, n_boot=20)
    assert abs(r["Tc"] - tc) < max(4 * r["se"], 5e-4)
    assert r["se"] < 1.5e-3


def test_legacy_square_control_is_recovered():
    r = p58.legacy_refit("square")
    assert abs(r["Tc"] / r["reference"] - 1) < 2e-3


def test_cubic_flow_reduces_to_registered_flow_and_recovers_truth():
    rng = np.random.default_rng(7)
    c = p56.CAMPAIGNS["honeycomb"]
    pt = _points(0.566, 0.8, 1.4, c["t_grid"], list(c["ladder"]), rng)
    par = {"Tc": 0.566, "a": 0.8, "l0": 1.4, "q": 5.0, "r": -10.0}
    diff = p58.flow_cubic(pt["L"], pt["T"], {**par, "g": 0.0}) - p54.flow_x(
        pt["L"], pt["T"], par)
    assert np.max(np.abs(diff)) < 1e-6
    true_g = {**par, "g": 0.5}
    pt["xy"] = p58.flow_cubic(pt["L"], pt["T"], true_g) + pt[
        "se_y_s"] * rng.standard_normal(len(pt["L"]))
    r = p58.fit_flow_cubic(pt, par)
    assert not r["at_bound"]
    assert abs(r["Tc"] - 0.566) < 4 * r["se"]


RES = SRC.parent / "results"


def _json(name):
    return json.loads((RES / name).read_text(encoding="utf-8"))


def test_committed_v04_products_stay_bound_to_the_frozen_code():
    h, k = (_json(p56.CAMPAIGNS[c]["file"]) for c in ("honeycomb", "control"))
    p56.validate(h)
    p56.validate(k)
    assert h["complete"] and k["complete"]
    sha = h["provenance"]["source_sha256"]
    assert sha == {f: p56._sha(f) for f in p56.FINGERPRINT}
    assert h["provenance"]["spec_sha256"] == p56._sha(p56.SPEC)
    for f in p56.KERNEL_FILES:
        assert k["provenance"]["source_sha256"][f] == sha[f]


def test_committed_verdict_follows_from_product():
    p57 = conftest._load("phy057_posthoc",
                         "261223 PHY057 w4 v04 adjudication v01.py")
    rep = _json("261223 PHY057 w4 v04 adjudication report.json")
    prim = p56.estimate(
        p56.points(_json(p56.CAMPAIGNS["honeycomb"]["file"])),
        p56.PRIMARY, p56.CAMPAIGNS["honeycomb"]["tc0"])
    assert abs(prim["Tc"] - rep["T_BKT"]) < 1e-6
    assert len(rep["gates"]) == 8
    assert p57.decide(rep["T_BKT"], rep["sigma_tot"],
                      rep["gates"]) == rep["verdict"] == "LOW_POSITION"


def test_audit_o2_report_is_the_scale_4_run():
    # Der CLI-Standard (scale=1) wuerde diesen Report ueberschreiben.
    assert _json("261223 PHY055 wolff stopping-rule audit report.json")[
        "overall_pass"] is True
    txt = (RES / "261223 PHY055 wolff stopping-rule audit report.txt"
           ).read_text(encoding="utf-8")
    assert "scale=4" in txt

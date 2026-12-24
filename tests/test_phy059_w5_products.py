"""PHY059/060: eingecheckte W5-Produkte, Code und Verdikte gehoeren zusammen."""
from __future__ import annotations

import json

import pytest

import conftest

p59 = conftest._load("phy059_w5",
                     "261224 PHY059 w5 triangular kagome unbiased rg-flow v01.py")
p56 = p59._p56


def _json(name):
    return json.loads((p59._ROOT / "results" / name).read_text("utf-8"))


def _verdict(name):
    return next(r for r in _json(p59.REPORT_FILE)["lattices"]
                if r["lattice"] == name)


@pytest.mark.parametrize("name,verdict", [
    ("triangular", "HIGH_POSITION"), ("kagome", "LOW_POSITION")])
def test_products_are_bound_and_verdict_follows(name, verdict):
    d, rep = _json(p59.LATTICES[name]["file"]), _verdict(name)
    p59.validate(d)
    assert d["provenance"]["source_sha256"] == {
        f: p56._sha(f) for f in p59.FINGERPRINT}
    assert d["provenance"]["spec_sha256"] == p56._sha(p59.SPEC)
    c = p59.LATTICES[name]
    prim = p56.estimate(p59.points(d), {**p56.PRIMARY, "l_min": c["l_min"]},
                        c["tc0"])
    assert abs(prim["Tc"] - rep["T_BKT"]) < 1e-6
    assert len(rep["gates"]) == 8 and all(rep["gates"].values())
    assert p59.decide(name, rep["T_BKT"], rep["sigma_tot"],
                      rep["gates"]) == rep["verdict"] == verdict


def test_external_check_and_per_site_hypothesis_as_documented():
    r = _verdict("triangular")
    assert r["external_check"] == p59.external_check(r["T_BKT"],
                                                     r["sigma_tot"])
    assert r["external_check"]["label"] == "EXTERNAL_CONSISTENT"
    # PHY060: per Site liegt zu tief, erreicht 1.418 aber NICHT.
    s = {x["set"]: x["recipes"] for x in _json(
        "261224 PHY060 naive crossing bias report.json")["sets"]}
    v = s["triangular per_site"]
    assert 1.43 < v["hks_b1"][0] < v["hks_free"][0] < v["L240"][0] < 1.44

"""PHY057 - Adjudikation W4 v04 (Regeln aus der Spec, vor den Daten fixiert).

Autor: Coworker Research / Coworkerz, 2026-12-23
Spec: spec/261223 PHI HEX w4 honeycomb preregistration v04 rg-flow.md
Liest nur persistierte Produkte (PHY055-Audit, PHY056-Kontrolle und
-Produktion) und schreibt genau einen Bericht.
"""
from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path

_SRC = Path(__file__).resolve().parent
_ROOT = _SRC.parent


def _load(name: str, filename: str):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, _SRC / filename)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


_p56 = _load("phy056_w4_v04",
             "261223 PHY056 w4 v04 unbiased helicity rg-flow v01.py")
REPORT = _ROOT / "results" / "261223 PHY057 w4 v04 adjudication report.json"
AREA_HONEYCOMB = 3.0 * math.sqrt(3.0) / 4.0

T_SPLIT = 0.570            # Mitte zwischen W4-v02-Lage und Literatur-Lage
CONTROL_TOL = 0.0020       # |Tc_control/0.89294 - 1|
Z_HOT_RMS_MAX = 1.35
CONS_TOL = 0.005           # |<X_R-X_Y>_honeycomb - <X_R-X_Y>_control| + 3 SE
REFERENCES = {             # Wert, Fehler, Herkunft
    "W4_v02_repo": (0.5649, 0.0040, "PHY046, Stoppregel O2 verzerrt"),
    "HT_series_a": (0.5675, 0.0013, "1/(2*0.881(2)); Konvention erschlossen"),
    "Jiang_2024": (0.572, 0.003, "arXiv:2406.14812"),
    "deAndrade_WL": (0.576, 0.003, "arXiv:2406.12076"),
    "deAndrade_SA": (0.575, 0.008, "arXiv:2406.12076"),
}


def decide(tc: float, sigma: float, gates: dict) -> str:
    if not all(gates.values()):
        return "INCONCLUSIVE"
    if tc + 2.0 * sigma < T_SPLIT:
        return "LOW_POSITION"
    if tc - 2.0 * sigma > T_SPLIT:
        return "HIGH_POSITION"
    return "INCONCLUSIVE"


def adjudicate(prod: dict, control: dict, audit: dict) -> dict:
    for d, c in ((prod, "honeycomb"), (control, "control")):
        if d["campaign"] != c:
            raise ValueError("wrong product")
    sp, sc = (d["provenance"]["source_sha256"] for d in (prod, control))
    same_kernel = all(sp.get(f) == sc.get(f) is not None
                      for f in _p56.KERNEL_FILES)
    frozen = (sp == {f: _p56._sha(f) for f in _p56.FINGERPRINT}
              and prod["provenance"].get("spec_sha256")
              == _p56._sha(_p56.SPEC))
    h, k = _p56.analyse(prod), _p56.analyse(control)
    delta = k["primary"]["Tc"] / _p56.T_SQUARE_REF - 1.0
    tc = h["primary"]["Tc"]
    s_ctrl = abs(delta) * tc
    sigma = math.sqrt(h["sigma_stat"] ** 2 + h["sigma_syst"] ** 2 + s_ctrl ** 2)
    cons, cc = h["consistency"], k["consistency"]
    d_cons = cons["mean_diff"] - cc["mean_diff"]
    d_se = math.hypot(cons["se"], cc["se"])
    gates = {
        "G0_ESTIMATOR_FROZEN": frozen,
        "G1_AUDIT_O2_PASS": audit["overall_pass"] is True,
        "G2_SAME_KERNEL_AS_CONTROL": same_kernel,
        "G3_CONTROL_RECOVERS_SQUARE": abs(delta) <= CONTROL_TOL,
        "G4_FIT_OK": (h["primary"]["chi2_dof"] <= _p56.MAX_CHI2_DOF
                      and not h["primary"]["at_bound"]),
        "G5_SIGMA_TOT": sigma <= _p56.SIGMA_MAX,
        "G6_COLD_HOT": h["z_hot_rms"] <= Z_HOT_RMS_MAX,
        "G7_RATIO_CHANNEL_CONSISTENT": (abs(d_cons)
                                        <= CONS_TOL + 3.0 * d_se),
    }
    site = _p56.points(prod, k_scale=AREA_HONEYCOMB)
    p = h["points"]
    n = [i for i in range(len(p["L"])) if p["L"][i] >= 48
         and _p56.PRIMARY["x_lo"] < p["xy"][i] < _p56.PRIMARY["x_hi"]]
    w = [1.0 / (p["se_r_s"][i] ** 2 + site["se_y_s"][i] ** 2) for i in n]
    d = [p["xr"][i] - site["xy"][i] for i in n]
    md = sum(a * b for a, b in zip(w, d)) / sum(w)
    o1 = {"control_mean_diff": cc["mean_diff"], "per_area_mean_diff": cons["mean_diff"],
          "per_site_mean_diff": md, "per_site_se": sum(w) ** -0.5,
          "per_site_z": md * sum(w) ** 0.5}
    return {
        "module": "PHY057_w4_v04_adjudication_v01",
        "attribution": "Coworker Research / Coworkerz", "spec": _p56.SPEC,
        "T_BKT": tc, "sigma_stat": h["sigma_stat"],
        "sigma_syst": h["sigma_syst"], "sigma_control": s_ctrl,
        "sigma_tot": sigma, "verdict": decide(tc, sigma, gates),
        "gates": gates, "control": {
            "Tc": k["primary"]["Tc"], "reference": _p56.T_SQUARE_REF,
            "relative_deviation": delta, "sigma_stat": k["sigma_stat"],
            "sigma_syst": k["sigma_syst"], "primary": k["primary"],
            "consistency": k["consistency"], "z_hot_rms": k["z_hot_rms"]},
        "references": {r: {"T": t, "sigma": s, "note": note,
                           "z": (tc - t) / math.hypot(s, sigma)}
                       for r, (t, s, note) in REFERENCES.items()},
        "normalization_O1": o1, "honeycomb": h,
    }


def to_text(r: dict) -> str:
    c = r["control"]
    h = r["honeycomb"]
    o = ["PHY057 - W4 v04 Adjudikation", r["attribution"], "=" * 70,
         f"T_BKT(honeycomb) = {r['T_BKT']:.5f} +- {r['sigma_tot']:.5f}  "
         f"(stat {r['sigma_stat']:.5f}, Varianten {r['sigma_syst']:.5f}, "
         f"Kontrolle {r['sigma_control']:.5f})",
         f"VERDIKT: {r['verdict']}",
         f"Fit: chi2/dof {h['primary']['chi2_dof']:.2f}, "
         f"n={h['primary']['n']}, p={ {k: round(v, 4) for k, v in h['primary']['p'].items()} }",
         "Varianten: " + ", ".join(f"{k} {v['Tc']:.5f}"
                                   for k, v in h["variants"].items()),
         f"Kontrolle square: {c['Tc']:.5f} (Soll {c['reference']:.5f}, "
         f"{100 * c['relative_deviation']:+.3f} %)", "--- Gates ---"]
    o += [f"  [{'PASS' if v else 'FAIL'}] {k}" for k, v in r["gates"].items()]
    o.append("--- Referenzen (z = Abstand / kombinierter Fehler) ---")
    o += [f"  {k:14s} {v['T']:.4f}({v['sigma']:.4f})  z={v['z']:+.2f}  "
          f"{v['note']}" for k, v in r["references"].items()]
    q = r["normalization_O1"]
    o.append("--- Audit O1 normierungsfrei: <X_R - X_Y> ---")
    o.append(f"  per Flaeche {q['per_area_mean_diff']:+.4f} "
             f"(Kontrolle {q['control_mean_diff']:+.4f})   per Site "
             f"{q['per_site_mean_diff']:+.4f} +- {q['per_site_se']:.4f} "
             f"(z={q['per_site_z']:+.0f})")
    return "\n".join(o) + "\n"


def main() -> None:
    def rd(name):
        return json.loads((_ROOT / "results" / name).read_text("utf-8"))
    rep = adjudicate(rd(_p56.CAMPAIGNS["honeycomb"]["file"]),
                     rd(_p56.CAMPAIGNS["control"]["file"]),
                     json.loads(_p56._p55.RESULT.read_text("utf-8")))
    txt = to_text(rep)
    print(txt)
    REPORT.write_text(json.dumps(rep, indent=1) + "\n", encoding="utf-8",
                      newline="\n")
    REPORT.with_suffix(".txt").write_text(txt, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

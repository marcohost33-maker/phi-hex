"""PHY059 - W5: T_BKT triangular und kagome mit verzerrungsfreiem Kernel.

Autor: Coworker Research / Coworkerz, 2026-12-24
Spec: spec/261224 PHI HEX w5 triangular kagome preregistration v01.md

Kernel PHY055 (feste Clusterzahl), Umkehrung PHY054, Fit und Kontrolle PHY056.
Gegenueber W4 v04 neu und vorab registriert:
  - Matching gegen das Quadratgitter und der g-Term im Fluss (PHY058, dort
    nachtraeglich) zaehlen als Varianten in sigma_syst;
  - Geometrie-Audit (lokale Dynamik gegen Cluster) auf beiden Gittern;
  - Messung, Schaetzer UND Adjudikation stehen im FINGERPRINT.

CLI: audit | triangular | kagome | adjudicate
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import math
import os
import platform
import sys
import time
from pathlib import Path

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import numpy as np  # noqa: E402
from scipy.optimize import least_squares  # noqa: E402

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


_p58 = _load("phy058_posthoc",
             "261223 PHY058 post-hoc O2 impact and legacy refit v01.py")
_p56, _p54 = _p58._p56, _p58._p54
_p55, _p45 = _p56._p55, _p56._p45

SPEC = "spec/261224 PHI HEX w5 triangular kagome preregistration v01.md"
SELF = "src/261224 PHY059 w5 triangular kagome unbiased rg-flow v01.py"
# Beide Dateien erzeugen Messwerte wie in der Kontrolle PHY056.
KERNEL_FILES = _p56.KERNEL_FILES[1:]
FINGERPRINT = _p56.FINGERPRINT + (
    "src/260609 PHY033 kagome tbkt per-site v01.py",
    "src/261223 PHY058 post-hoc O2 impact and legacy refit v01.py", SELF)
N_SEEDS, N_THERM, N_CLUSTER = _p56.N_SEEDS, _p56.N_THERM, _p56.N_CLUSTER
MAX_WORKERS = 4
AUDIT_FILE = "261224 PHY059 geometry audit.json"
REPORT_FILE = "261224 PHY059 w5 adjudication report.json"

LATTICES = {
    "triangular": {
        "seed_base": 591_000_000, "tc0": 1.465, "l_min": 48,
        "l_var": (32, 70),
        "ladder": {32: 20_000, 48: 20_000, 72: 10_000, 108: 10_000,
                   160: 5_000, 240: 5_000},
        "t_grid": tuple(round(1.4200 + 0.0075 * k, 4) for k in range(13)),
        "split": 1.440, "area_per_site": math.sqrt(3.0) / 2.0,
        "references": {
            "HT_series": (1.4654, 0.0017, "arXiv:0806.1496, J_c=0.6824(8)"),
            "MC_1010.3075": (1.4635, 0.0013, "arXiv:1010.3075, J_c=0.6833(6)"),
            "PHY051_repo": (1.4635, 0.0074, "Stoppregel O2 verzerrt"),
            "Sorokin": (1.418, 0.002, "Helicity; Normierung unbelegt")},
        "file": "261224 PHY059 triangular w5 production.json"},
    # Kagome: Gitterperiode 2 NN-Abstaende, darum kleinere L (in Zellen)
    "kagome": {
        "seed_base": 594_000_000, "tc0": 0.815, "l_min": 36,
        "l_var": (24, 52),
        "ladder": {24: 20_000, 36: 20_000, 52: 10_000, 76: 10_000,
                   112: 5_000, 168: 5_000},
        "t_grid": tuple(round(0.7900 + 0.0042 * k, 4) for k in range(13)),
        "split": 0.825, "area_per_site": 2.0 / math.sqrt(3.0),
        "references": {
            "Okabe_Otsuka": (0.825, None,
                             "arXiv:2501.07388, grobe Schaetzung"),
            "PHY033_repo": (0.8479, None, "per Site, Stoppregel O2")},
        "file": "261224 PHY059 kagome w5 production.json"},
}
MAX_CHI2_DOF = 2.0
SIGMA_REL_MAX = 0.0035
CONTROL_TOL = 0.0020
Z_HOT_RMS_MAX = 1.35
CONS_TOL = 0.005
Z_AUDIT_MAX = 4.0
UPS_MIN = 0.40
MATCH_WINDOW = 0.02     # relative Halbbreite in T


# ---------------------------------------------------------------- Gitter ---
def build(name: str, L: int):
    """Rhombus-Torus (Perioden L a1, L a2 unter 60 Grad), Modulus e^{i pi/3}."""
    if L < 8 or L % 4:
        raise ValueError("L must be >= 8 and divisible by 4")
    if name == "triangular":
        nb = 1
        i, j = (v.ravel() for v in np.meshgrid(
            np.arange(L), np.arange(L), indexing="ij"))
        s = np.zeros_like(i)
    elif name == "kagome":
        nb = 3
        i, j, s = (v.ravel() for v in np.meshgrid(
            np.arange(L), np.arange(L), np.arange(3), indexing="ij"))
    else:
        raise ValueError(name)

    def at(a, b):
        return nb * ((a % L) * L + b % L) + s
    shift = [[at(i + r, j), at(i, j + r), at(i + r, j - r)]
             for r in (L // 4, L // 2)]
    if name == "triangular":
        h = math.sqrt(3.0) / 2.0
        steps = [((1, 0), (1.0, 0.0)), ((0, 1), (0.5, h)),
                 ((-1, 1), (-0.5, h))]
        fwd = [at(i + d[0], j + d[1]) for d, _ in steps]
        bwd = [at(i - d[0], j - d[1]) for d, _ in steps]
        n, me = L * L, np.arange(L * L)
        return _p55.Geo(name, L, n, np.stack(fwd + bwd, axis=1),
                        np.concatenate([me] * 3), np.concatenate(fwd),
                        np.repeat([e for _, e in steps], n, axis=0),
                        *shift, n * h, _p54.TAU_HEX)
    lat = _p45.build("kagome", L)
    nbr, deg = _p45._nbr_arrays(lat)
    if lat.n != 3 * L * L or not np.all(deg == 4):
        raise RuntimeError("unexpected kagome geometry")
    return _p55.Geo(name, L, lat.n, nbr, lat.ei, lat.ej, lat.disp, *shift,
                    lat.torus_area, _p54.TAU_HEX)


def mc_point(job: tuple) -> dict:
    """(Gitter, L, T, Modus, n_step, n_therm, n_meas, seed, hot) -> Mittel."""
    name, L, T, mode, n_step, n_therm, n_meas, seed, hot = job
    geo = build(name, L)
    beta = 1.0 / T
    t0 = time.perf_counter()
    o = _p55._call(_p55.production_kernel(), geo, beta, mode, n_step, n_therm,
                   n_meas, seed, hot)
    m = o.mean(axis=0)
    kx = (beta * m[0] - beta ** 2 * np.mean(o[:, 1] ** 2)) / geo.area
    ky = (beta * m[2] - beta ** 2 * np.mean(o[:, 3] ** 2)) / geo.area
    d = geo.n_dir
    return {"lattice": name, "L": L, "T": T, "seed": seed, "hot": bool(hot),
            "ups_over_t": float(0.5 * (kx + ky)),
            "g_quarter": float(m[4:4 + d].mean()),
            "g_half": float(m[4 + d:].mean()),
            "bond_cos": float((m[0] + m[2]) / len(geo.ei)),
            "wall_s": time.perf_counter() - t0}


# -------------------------------------------------------------- Produktion ---
def jobs_for(name: str, L: int) -> list:
    c = LATTICES[name]
    return [(name, L, T, _p55.MODE_FIXED, N_CLUSTER, N_THERM, c["ladder"][L],
             c["seed_base"] + 10_000 * L + 100 * k + s, s % 2 == 1)
            for k, T in enumerate(c["t_grid"]) for s in range(N_SEEDS)]


def provenance() -> dict:
    return {"python": platform.python_version(), "numpy": np.__version__,
            "backend": ("numba " + _p45.numba.__version__
                        if _p45.HAVE_NUMBA else "python"),
            "source_sha256": {f: _p56._sha(f) for f in FINGERPRINT},
            "spec_sha256": _p56._sha(SPEC)}


def produce(name: str, path: Path | None = None) -> dict:
    """Checkpoint je L; Wiederaufnahme nur bei identischer Provenienz."""
    c = LATTICES[name]
    path = path or _ROOT / "results" / c["file"]
    if not (_ROOT / SPEC).exists():
        raise RuntimeError("W5 spec missing: production is locked")
    _p55.production_kernel()
    out = {"module": "PHY059_w5_v01", "lattice": name,
           "attribution": "Coworker Research / Coworkerz",
           "provenance": provenance(), "wall_s": 0.0, "complete": False,
           "rows": []}
    if path.exists():
        old = json.loads(path.read_text(encoding="utf-8"))
        if old["provenance"] != out["provenance"] or old["lattice"] != name:
            raise RuntimeError("checkpoint provenance mismatch")
        out = old
    done = {r["L"] for r in out["rows"]}
    for L in c["ladder"]:
        if L in done:
            continue
        t0 = time.perf_counter()
        out["rows"] += _p45.map_jobs(mc_point, jobs_for(name, L), MAX_WORKERS)
        out["wall_s"] += time.perf_counter() - t0
        out["complete"] = {r["L"] for r in out["rows"]} == set(c["ladder"])
        _p56._write(path, out)
        print(f"{name} L={L} fertig, Wall {out['wall_s']:.0f} s", flush=True)
    return out


def validate(d: dict) -> None:
    """Exakte Job-Identitaet, Endlichkeit, Vollstaendigkeit (fail-closed)."""
    c = LATTICES[d["lattice"]]
    want = {(j[1], j[2], j[7], j[8]) for L in c["ladder"]
            for j in jobs_for(d["lattice"], L)}
    got = [(r["L"], r["T"], r["seed"], r["hot"]) for r in d["rows"]]
    if not d["complete"] or len(got) != len(want) or set(got) != want:
        raise ValueError("incomplete or foreign rows")
    for r in d["rows"]:
        if r["lattice"] != d["lattice"] or not all(
                math.isfinite(r[k])
                for k in ("ups_over_t", "g_quarter", "g_half")):
            raise ValueError("invalid row")


def geometry_audit(n_seeds: int = 16, n_meas: int = 30_000) -> dict:
    """Feste Clusterzahl gegen Metropolis + Ueberrelaxation, L = 16."""
    rep = {"module": "PHY059_geometry_audit", "n_seeds": n_seeds,
           "attribution": "Coworker Research / Coworkerz", "points": [],
           "provenance": provenance()}
    for q, name in enumerate(LATTICES):
        T = LATTICES[name]["tc0"]
        res = {}
        for lab, mode, st in (("fixed", _p55.MODE_FIXED, N_CLUSTER),
                              ("local", _p55.MODE_LOCAL, 4)):
            rows = _p45.map_jobs(mc_point, [
                (name, 16, T, mode, st, 300, n_meas,
                 590_000_000 + 10_000 * q + 1000 * mode + s, False)
                for s in range(n_seeds)], MAX_WORKERS)
            for r in rows:
                r["ratio"] = r["g_half"] / r["g_quarter"]
            res[lab] = {k: _p55._mean_se(rows, k)
                        for k in ("ups_over_t", "bond_cos", "ratio")}
        z = {k: (res["fixed"][k][0] - res["local"][k][0])
             / math.hypot(res["fixed"][k][1], res["local"][k][1])
             for k in res["fixed"]}
        rep["points"].append({"lattice": name, "L": 16, "T": T, **res, "z": z})
    rep["overall_pass"] = all(abs(v) < Z_AUDIT_MAX for p in rep["points"]
                              for v in p["z"].values())
    return rep


# -------------------------------------------------------------- Auswertung ---
def points(d: dict, k_scale: float = 1.0) -> dict:
    """Zellen tief in der ungeordneten Phase (Upsilon/T je Flaeche < 0.40,
    X < -0.36) haben keine sichere Umkehrung und liegen weit unter jeder
    Fit-Grenze (X > -0.10): sie entfallen, je (L, T) im Ganzen."""
    cells: dict = {}
    for r in d["rows"]:
        cells.setdefault((r["L"], r["T"]), []).append(r["ups_over_t"])
    keep = {c for c, v in cells.items() if np.mean(v) >= UPS_MIN}
    rows = [r for r in d["rows"] if (r["L"], r["T"]) in keep]
    # PHY056.points braucht vom Gitternamen nur den Modulus; "honeycomb"
    # steht dort fuer TAU_HEX, das hier ebenfalls gilt.
    return _p56.points({**d, "lattice": "honeycomb", "rows": rows}, k_scale)


def variants(name: str) -> dict:
    """Die acht v04-Varianten mit gittereigenem L-Fenster."""
    c = LATTICES[name]
    lo, hi = c["l_var"]
    out = {}
    for k, v in _p56.VARIANTS.items():
        key, lm = {"lmin_32": (f"lmin_{lo}", lo),
                   "lmin_70": (f"lmin_{hi}", hi)}.get(k, (k, c["l_min"]))
        out[key] = {**v, "l_min": lm}
    return out


def _local_x(p: dict, center: float, l_min: int, x=None):
    """X(L, T) nahe `center`: je L gewichtete Quadratik in T, Fenster +-2 %.

    PHY058 glaettet ueber das ganze T-Gitter; am Gitterrand verschiebt das
    T_c um bis zu 0.45 % (synthetisch), hier bleiben < 0.02 %."""
    x = p["xy"] if x is None else x
    ls, co, cv = [], [], []
    for L in sorted(set(p["L"][p["L"] >= l_min])):
        d = (p["T"] / center - 1.0) / MATCH_WINDOW
        m = (p["L"] == L) & (np.abs(d) < 1.0)
        if m.sum() < 5:
            raise ValueError("matching window holds too few temperatures")
        w = 1.0 / p["se_y_s"][m]
        A = np.vander(d[m], 3, increasing=True)
        cov = np.linalg.inv((A * w[:, None]).T @ (A * w[:, None]))
        ls.append(L)
        co.append(cov @ (A.T @ (w ** 2 * x[m])))
        cv.append(cov)
    ls, co, cv = np.log(ls), np.array(co), np.array(cv)

    def at(T: float):
        v = ((T / center - 1.0) / MATCH_WINDOW) ** np.arange(3)
        return ls, co @ v, np.sqrt(np.einsum("i,kij,j->k", v, cv, v))
    return at


def match_square(p: dict, control: dict, center: float, l_min: int,
                 n_boot: int = 50) -> dict:
    """T_c, bei dem X(T_c, L) bis auf eine Laengenskala auf der GEMESSENEN
    kritischen Kurve des Quadratgitters liegt (gleicher Torus)."""
    def curve(ell, c):
        z = 2.0 * (ell + c[0])
        return 1.0 / z + c[1] / z ** 2

    def solve(xp, xs, t_sq):
        ell, y, e = _local_x(control, _p56.T_SQUARE_REF, l_min, xs)(t_sq)
        c = least_squares(lambda v: (curve(ell, v) - y) / e, [0.8, 0.0]).x
        at = _local_x(p, center, l_min, xp)

        def res(v):
            ell, y, e = at(center * v[0])
            return (y - curve(ell + v[1], c)) / e
        r = least_squares(res, [1.0, 0.5], x_scale=[0.002, 0.5])
        return center * r.x[0], r.x[1], 2.0 * r.cost, len(r.fun) - 2
    tc, lam, chi2, dof = solve(None, None, _p56.T_SQUARE_REF)
    rng = np.random.default_rng(59_000_002)
    b = [solve(p["xy"] + p["se_y_s"] * rng.standard_normal(len(p["xy"])),
               control["xy"] + control["se_y_s"]
               * rng.standard_normal(len(control["xy"])),
               1.0 / (1.1199 + 1e-4 * rng.standard_normal()))[0]
         for _ in range(n_boot)]
    return {"Tc": float(tc), "se": float(np.std(b, ddof=1)),
            "log_scale": float(lam), "chi2": float(chi2), "dof": dof}


def analyse(p: dict, name: str, control: dict, n_boot: int = 200) -> dict:
    """p, control: Punkte aus `points` bzw. PHY056.points(Kontrolle)."""
    c = LATTICES[name]
    cfg = {**_p56.PRIMARY, "l_min": c["l_min"]}
    prim = _p56.estimate(p, cfg, c["tc0"])
    var = {k: _p56.estimate(p, v, c["tc0"]) for k, v in variants(name).items()}
    # Der g-Fit aus PHY058 ist fuer T ~ 0.567 skaliert; der Fluss haengt nur
    # von T/T_c ab, darum in reduzierten Einheiten rechnen.
    f = 0.567 / c["tc0"]
    pu = {**p, "T": p["T"] * f}
    g = _p58.fit_flow_cubic(pu, {**prim["p"], "Tc": prim["Tc"] * f},
                            c["l_min"])
    var["flow_g"] = {**g, "Tc": g["Tc"] / f, "se": g["se"] / f}
    var["match_square"] = match_square(p, control, prim["Tc"], c["l_min"])
    rng = np.random.default_rng(59_000_001)
    boot = [_p56.estimate(p, cfg, prim["Tc"], p["xy"] + p["se_y_s"]
                          * rng.standard_normal(len(p["xy"])))["Tc"]
            for _ in range(n_boot)]
    stat = (max(float(np.std(boot, ddof=1)), prim["se"])
            * max(1.0, math.sqrt(prim["chi2_dof"])))
    return {"primary": prim, "variants": var, "sigma_stat": stat,
            "sigma_syst": max(abs(v["Tc"] - prim["Tc"]) for v in var.values()),
            "consistency": _p56.consistency(p, c["l_min"]),
            "z_hot_rms": float(np.sqrt(np.mean(p["z_hot"] ** 2))),
            "points": {k: v.tolist() for k, v in p.items()}}


def decide(name: str, tc: float, sigma: float, gates: dict) -> str:
    if not gates or not all(v is True for v in gates.values()):
        return "INCONCLUSIVE"
    split = LATTICES[name]["split"]
    if tc + 2.0 * sigma < split:
        return "LOW_POSITION"
    if tc - 2.0 * sigma > split:
        return "HIGH_POSITION"
    return "INCONCLUSIVE"


def external_check(tc: float, sigma: float) -> dict:
    """triangular gegen die Hochtemperaturreihe (Aussenprobe der Methode)."""
    t, s, _ = LATTICES["triangular"]["references"]["HT_series"]
    z = (tc - t) / math.hypot(s, sigma)
    return {"z": z, "label": ("EXTERNAL_CONSISTENT" if abs(z) <= 2 else
                              "EXTERNAL_TENSION" if abs(z) <= 3 else
                              "EXTERNAL_INCONSISTENT")}


def adjudicate_one(d: dict, control: dict, audit_o2: dict,
                   audit_geo: dict) -> dict:
    validate(d)
    _p56.validate(control)
    name = d["lattice"]
    c = LATTICES[name]
    src, sc = d["provenance"]["source_sha256"], control["provenance"][
        "source_sha256"]
    now = {f: _p56._sha(f) for f in FINGERPRINT}
    k = _p56.analyse(control)
    delta = k["primary"]["Tc"] / _p56.T_SQUARE_REF - 1.0
    ctrl_pts = _p56.points(control)
    a = analyse(points(d), name, ctrl_pts)
    tc = a["primary"]["Tc"]
    s_ctrl = abs(delta) * tc
    sigma = math.sqrt(a["sigma_stat"] ** 2 + a["sigma_syst"] ** 2 + s_ctrl ** 2)
    cc = k["consistency"]
    d_cons = a["consistency"]["mean_diff"] - cc["mean_diff"]
    d_se = math.hypot(a["consistency"]["se"], cc["se"])
    gates = {
        "G0_CODE_AND_SPEC_FROZEN": (
            src == now and d["provenance"]["spec_sha256"] == _p56._sha(SPEC)),
        "G1_AUDITS_PASS": (audit_o2["overall_pass"] is True
                           and audit_geo["overall_pass"] is True
                           and audit_geo["provenance"]["source_sha256"] == src),
        "G2_SAME_KERNEL_AS_CONTROL": all(
            src.get(f) == sc.get(f) is not None for f in KERNEL_FILES),
        "G3_CONTROL_RECOVERS_SQUARE": abs(delta) <= CONTROL_TOL,
        "G4_FIT_OK": (a["primary"]["chi2_dof"] <= MAX_CHI2_DOF
                      and not a["primary"]["at_bound"]),
        "G5_SIGMA_TOT": sigma <= SIGMA_REL_MAX * tc,
        "G6_COLD_HOT": a["z_hot_rms"] <= Z_HOT_RMS_MAX,
        "G7_RATIO_CHANNEL_CONSISTENT": abs(d_cons) <= CONS_TOL + 3.0 * d_se,
    }
    gates = {g: bool(v) for g, v in gates.items()}
    site = _p56.consistency(points(d, k_scale=c["area_per_site"]), c["l_min"])
    out = {"lattice": name, "T_BKT": tc, "sigma_stat": a["sigma_stat"],
           "sigma_syst": a["sigma_syst"], "sigma_control": s_ctrl,
           "sigma_tot": sigma, "verdict": decide(name, tc, sigma, gates),
           "gates": gates, "control_relative_deviation": delta,
           "control_consistency": cc,
           "references": {r: {"T": t, "sigma": s, "note": note,
                              "relative": tc / t - 1.0,
                              "z": ((tc - t) / math.hypot(s, sigma)
                                    if s is not None else None)}
                          for r, (t, s, note) in c["references"].items()},
           # normierungsfrei; per Site gewichtet im per-Site-Fenster
           "per_site_consistency": site, "analysis": a}
    if name == "triangular":
        out["external_check"] = external_check(tc, sigma)
    return out


def to_text(rep: dict) -> str:
    o = ["PHY059 - W5 Adjudikation triangular / kagome", rep["attribution"],
         "=" * 70]
    for r in rep["lattices"]:
        a, p = r["analysis"], r["analysis"]["primary"]
        o += [f"--- {r['lattice']} ---",
              f"T_BKT = {r['T_BKT']:.5f} +- {r['sigma_tot']:.5f}  "
              f"(stat {r['sigma_stat']:.5f}, Varianten {r['sigma_syst']:.5f},"
              f" Kontrolle {r['sigma_control']:.5f})",
              f"VERDIKT: {r['verdict']} (Trennwert "
              f"{LATTICES[r['lattice']]['split']})",
              f"Fit: chi2/dof {p['chi2_dof']:.2f}, n={p['n']}, z_hot rms "
              f"{a['z_hot_rms']:.2f}",
              "Varianten: " + ", ".join(f"{k} {v['Tc']:.5f}"
                                        for k, v in a["variants"].items())]
        o += [f"  [{'PASS' if v else 'FAIL'}] {k}"
              for k, v in r["gates"].items()]
        for k, v in r["references"].items():
            z = "z=  -  " if v["z"] is None else f"z={v['z']:+.2f}"
            o.append(f"  {k:13s} {v['T']:.4f}  {z}  "
                     f"{100 * v['relative']:+.2f} %  {v['note']}")
        if "external_check" in r:
            o.append(f"  AUSSENPROBE HT-Reihe: {r['external_check']['label']}"
                     f" (z={r['external_check']['z']:+.2f})")
        o.append(f"  <X_R - X_Y> per Flaeche "
                 f"{a['consistency']['mean_diff']:+.4f} (Kontrolle "
                 f"{r['control_consistency']['mean_diff']:+.4f}), per Site "
                 f"{r['per_site_consistency']['mean_diff']:+.4f}")
    return "\n".join(o) + "\n"


def _read(name: str) -> dict:
    return json.loads((_ROOT / "results" / name).read_text(encoding="utf-8"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("task", choices=("audit", *LATTICES, "adjudicate"))
    task = ap.parse_args().task
    if task in LATTICES:
        produce(task)
        return
    if task == "audit":
        rep = geometry_audit()
        _p56._write(_ROOT / "results" / AUDIT_FILE, rep)
        for p in rep["points"]:
            print(p["lattice"], {k: round(v, 2) for k, v in p["z"].items()})
        print("PASS" if rep["overall_pass"] else "FAIL")
        return
    args = (_read(_p56.CAMPAIGNS["control"]["file"]),
            json.loads(_p55.RESULT.read_text("utf-8")), _read(AUDIT_FILE))
    rep = {"module": "PHY059_w5_adjudication_v01", "spec": SPEC,
           "attribution": "Coworker Research / Coworkerz",
           "lattices": [adjudicate_one(_read(c["file"]), *args)
                        for c in LATTICES.values()]}
    txt = to_text(rep)
    print(txt)
    out = _ROOT / "results" / REPORT_FILE
    _p56._write(out, rep)
    out.with_suffix(".txt").write_text(txt, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

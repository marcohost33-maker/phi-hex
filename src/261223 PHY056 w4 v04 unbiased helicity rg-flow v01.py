"""PHY056 - W4 v04: T_BKT honeycomb mit verzerrungsfreiem Kernel + RG-Fluss.

Autor: Coworker Research / Coworkerz, 2026-12-23
Spec: spec/261223 PHI HEX w4 honeycomb preregistration v04 rg-flow.md

Zwei Kampagnen mit demselben Kernel und demselben Schaetzer:
  control    Quadratgitter auf fast hexagonalem Torus (T_BKT bekannt:
             1/1.1199 = 0.89294); dient zur FESTLEGUNG des Schaetzers.
  honeycomb  Produktion; erst nach dem Pre-Data-Commit der Spec v04.
Primaer: Upsilon je Flaeche -> X = pi K_eff/2 - 1 (exakte Torus-Umkehrung,
PHY054), 4-Parameter-RG-Fluss-Fit. Sekundaer (normierungsfrei): Vergleich
mit dem Korrelationsverhaeltnis G(L/2)/G(L/4) aus DENSELBEN Laeufen.
"""
from __future__ import annotations

import argparse
import hashlib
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


_p54 = _load("phy054_rg_flow",
             "261223 PHY054 gauss torus reference and rg-flow estimator v01.py")
_p55 = _load("phy055_stop_rule",
             "261223 PHY055 wolff stopping-rule audit v01.py")
_p45 = _p55._p45

FINGERPRINT = (
    "src/260607 PHY031 honeycomb tbkt per-site v01.py",
    "src/260926 PHY045 helicity normalization O1 test v01.py",
    "src/261223 PHY054 gauss torus reference and rg-flow estimator v01.py",
    "src/261223 PHY055 wolff stopping-rule audit v01.py",
    "src/261223 PHY056 w4 v04 unbiased helicity rg-flow v01.py",
)
# Code, der die Messwerte erzeugt (muss in Kontrolle und Produktion gleich sein)
KERNEL_FILES = FINGERPRINT[:2] + FINGERPRINT[3:4]
SPEC = "spec/261223 PHI HEX w4 honeycomb preregistration v04 rg-flow.md"
N_SEEDS = 16
N_THERM = 400          # Sweeps
N_CLUSTER = 3          # feste Clusterzahl je Messung (Audit O2)
MAX_WORKERS = 4
T_SQUARE_REF = 1.0 / 1.1199
CAMPAIGNS = {
    "control": {
        "lattice": "square_skew", "seed_base": 561_000_000, "tc0": 0.89,
        "ladder": {32: 20_000, 52: 20_000, 76: 10_000, 112: 10_000,
                   164: 5_000, 224: 5_000},
        "t_grid": tuple(round(0.866 + 0.0045 * k, 4) for k in range(11)),
        "file": "261223 PHY056 square-skew control production.json"},
    "honeycomb": {
        "lattice": "honeycomb", "seed_base": 562_000_000, "tc0": 0.57,
        "ladder": {32: 20_000, 48: 20_000, 72: 10_000, 108: 10_000,
                   160: 5_000, 240: 5_000},
        "t_grid": tuple(round(0.548 + 0.003 * k, 4) for k in range(13)),
        "file": "261223 PHY056 honeycomb w4 v04 production.json"},
}
# Schaetzer (am Kontrollgitter festgelegt, Spec v04 Abschnitt 4)
_B = _p54.BASE
PRIMARY = {"l_min": 48, "x_lo": -0.05, "x_hi": 0.20, "free": _B}
VARIANTS = {
    "lmin_32": {**PRIMARY, "l_min": 32},
    "lmin_70": {**PRIMARY, "l_min": 70},
    "x_hi_0.15": {**PRIMARY, "x_hi": 0.15},
    "x_lo_0": {**PRIMARY, "x_lo": 0.0},
    "x_lo_-0.10": {**PRIMARY, "x_lo": -0.10},
    "cubic_w": {**PRIMARY, "free": _B + ("w",)},
    "cubic_no_r": {**PRIMARY, "free": _B[:4] + ("w",)},
    "lattice_e": {**PRIMARY, "free": _B + ("e",)},
}
MAX_CHI2_DOF = 2.0
SIGMA_MAX = 0.002


def seed_for(camp: str, L: int, k: int, s: int) -> int:
    return CAMPAIGNS[camp]["seed_base"] + 10_000 * L + 100 * k + s


def _sha(rel: str) -> str:
    # Zeilenenden-neutral (Windows-Checkout)
    b = (_ROOT / rel).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(b).hexdigest().upper()


def _write(path: Path, obj: dict) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1, allow_nan=False) + "\n",
                   encoding="utf-8", newline="\n")
    os.replace(tmp, path)


def jobs_for(camp: str, L: int) -> list:
    c = CAMPAIGNS[camp]
    return [(c["lattice"], L, T, _p55.MODE_FIXED, N_CLUSTER, N_THERM,
             c["ladder"][L], seed_for(camp, L, k, s), s % 2 == 1)
            for k, T in enumerate(c["t_grid"]) for s in range(N_SEEDS)]


def provenance() -> dict:
    return {"python": platform.python_version(), "numpy": np.__version__,
            "backend": ("numba " + _p45.numba.__version__
                        if _p45.HAVE_NUMBA else "python"),
            "source_sha256": {r: _sha(r) for r in FINGERPRINT}}


def produce(camp: str) -> dict:
    """Alle L-Bloecke, Checkpoint je vollstaendigem Block; Wiederaufnahme nur
    bei identischer Provenienz."""
    c = CAMPAIGNS[camp]
    path = _ROOT / "results" / c["file"]
    if camp == "honeycomb" and not (_ROOT / SPEC).exists():
        raise RuntimeError("spec v04 missing: honeycomb production is locked")
    _p55.production_kernel()
    prov = provenance()
    if camp == "honeycomb":
        prov["spec_sha256"] = _sha(SPEC)
    out = {"module": "PHY056_w4_v04_rg_flow_v01", "campaign": camp,
           "lattice": c["lattice"], "ladder": {str(k): v for k, v
                                               in c["ladder"].items()},
           "t_grid": list(c["t_grid"]), "n_seeds": N_SEEDS,
           "n_therm": N_THERM, "n_cluster": N_CLUSTER, "provenance": prov,
           "wall_s": 0.0, "complete": False, "rows": []}
    if path.exists():
        old = json.loads(path.read_text(encoding="utf-8"))
        if old["provenance"] != prov:
            raise RuntimeError("checkpoint provenance mismatch")
        out = old
    done = {r["L"] for r in out["rows"]}
    for L in c["ladder"]:
        if L in done:
            continue
        t0 = time.perf_counter()
        out["rows"] += _p45.map_jobs(_p55.mc_point, jobs_for(camp, L),
                                     MAX_WORKERS)
        out["wall_s"] += time.perf_counter() - t0
        out["complete"] = {r["L"] for r in out["rows"]} == set(c["ladder"])
        _write(path, out)
        print(f"{camp} L={L} fertig, Wall {out['wall_s']:.0f} s", flush=True)
    return out


def validate(d: dict) -> None:
    """Exakte Job-Identitaet, Endlichkeit, Vollstaendigkeit (fail-closed)."""
    c = CAMPAIGNS[d["campaign"]]
    want = {(j[1], j[2], j[7], j[8]) for L in c["ladder"]
            for j in jobs_for(d["campaign"], L)}
    got = [(r["L"], r["T"], r["seed"], r["hot"]) for r in d["rows"]]
    if not d["complete"] or len(got) != len(want) or set(got) != want:
        raise ValueError("incomplete or foreign rows")
    for r in d["rows"]:
        if r["lattice"] != c["lattice"] or not all(
                math.isfinite(r[k]) for k in ("ups_over_t", "g_quarter",
                                              "g_half")):
            raise ValueError("invalid row")


def points(d: dict, k_scale: float = 1.0) -> dict:
    """Je (L,T): X_Y, X_R mit Jackknife-SE. k_scale != 1 nur fuer die
    Gegenprobe der Normierung (per Site: k_scale = Flaeche/Site)."""
    rows: dict = {}
    for r in d["rows"]:
        rows.setdefault((r["L"], r["T"]), []).append(r)
    cols = {k: [] for k in ("L", "T", "xy", "se_y", "xr", "se_r", "z_hot")}
    for (L, T), rr in sorted(rows.items()):
        rr = sorted(rr, key=lambda r: r["seed"])
        tau = _tau(d["lattice"], L)
        y = np.array([r["ups_over_t"] for r in rr]) * k_scale
        g = np.array([[r["g_quarter"], r["g_half"]] for r in rr])
        n = len(rr)

        def fy(m):
            return _p54.x_from_helicity(float(y[m].mean()), tau)

        def fr(m):
            q = g[m].mean(axis=0)
            return _p54.x_from_ratio(float(q[1] / q[0]), tau)
        full = np.arange(n)
        jy = [fy(np.delete(full, i)) for i in range(n)]
        jr = [fr(np.delete(full, i)) for i in range(n)]
        f = math.sqrt(n - 1)
        hot = np.array([r["hot"] for r in rr])
        a, b = y[hot], y[~hot]
        cols["L"].append(L)
        cols["T"].append(T)
        cols["xy"].append(fy(full))
        cols["se_y"].append(f * float(np.std(jy)))
        cols["xr"].append(fr(full))
        cols["se_r"].append(f * float(np.std(jr)))
        cols["z_hot"].append((a.mean() - b.mean()) / math.sqrt(
            a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)))
    p = {k: np.array(v, float) for k, v in cols.items()}
    p["se_y_s"] = _p54.smooth_se(p["L"], p["T"], p["se_y"], N_SEEDS)
    p["se_r_s"] = _p54.smooth_se(p["L"], p["T"], p["se_r"], N_SEEDS)
    return p


def _tau(lattice: str, L: int) -> complex:
    if lattice == "honeycomb":
        return _p54.TAU_HEX
    return complex(0.5, _p55.skew_height(L) / L)


def estimate(p: dict, cfg: dict, tc0: float, x=None) -> dict:
    x = p["xy"] if x is None else x
    # Fenster immer aus den gemessenen Werten p["xy"], nicht aus Resamples
    m = ((p["L"] >= cfg["l_min"]) & (p["xy"] > cfg["x_lo"])
         & (p["xy"] < cfg["x_hi"]))
    r = _p54.fit_flow(p["L"][m], p["T"][m], x[m], p["se_y_s"][m], tc0,
                      cfg["free"])
    r["n"] = int(m.sum())
    return r


def analyse(d: dict, n_boot: int = 200) -> dict:
    validate(d)
    c = CAMPAIGNS[d["campaign"]]
    p = points(d)
    prim = estimate(p, PRIMARY, c["tc0"])
    var = {k: estimate(p, v, c["tc0"]) for k, v in VARIANTS.items()}
    rng = np.random.default_rng(56_000_001)
    boot = [estimate(p, PRIMARY, prim["Tc"],
                     p["xy"] + p["se_y_s"] * rng.standard_normal(len(p["xy"]))
                     )["Tc"] for _ in range(n_boot)]
    stat = max(float(np.std(boot, ddof=1)), prim["se"]) * max(
        1.0, math.sqrt(prim["chi2_dof"]))
    syst = max(abs(v["Tc"] - prim["Tc"]) for v in var.values())
    return {"points": {k: v.tolist() for k, v in p.items()},
            "primary": prim, "variants": var, "sigma_stat": stat,
            "sigma_syst": syst, "consistency": consistency(p),
            "z_hot_max": float(np.max(np.abs(p["z_hot"]))),
            "z_hot_rms": float(np.sqrt(np.mean(p["z_hot"] ** 2)))}


def consistency(p: dict, l_min: int = 48) -> dict:
    """Normierungsfreier Gegencheck: gewichtetes Mittel X_R - X_Y im Fenster."""
    m = ((p["L"] >= l_min) & (p["xy"] > PRIMARY["x_lo"])
         & (p["xy"] < PRIMARY["x_hi"]))
    e = p["xr"][m] - p["xy"][m]
    w = 1.0 / (p["se_r_s"][m] ** 2 + p["se_y_s"][m] ** 2)
    mean = float(np.sum(w * e) / np.sum(w))
    return {"mean_diff": mean, "se": float(1.0 / math.sqrt(np.sum(w))),
            "chi2": float(np.sum(w * (e - mean) ** 2)), "n": int(m.sum())}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("campaign", choices=sorted(CAMPAIGNS))
    ap.add_argument("--analyse-only", action="store_true")
    a = ap.parse_args()
    if not a.analyse_only:
        produce(a.campaign)
    data = json.loads((_ROOT / "results" / CAMPAIGNS[a.campaign]["file"])
                      .read_text(encoding="utf-8"))
    r = analyse(data)
    print("primary", {k: r["primary"][k] for k in
                      ("p", "se", "chi2_dof", "n", "at_bound")})
    for k, v in r["variants"].items():
        print(f"  {k:12s} Tc={v['Tc']:.5f} se={v['se']:.5f} "
              f"chi2/dof={v['chi2_dof']:.2f} n={v['n']}")
    print({k: r[k] for k in ("sigma_stat", "sigma_syst", "consistency",
                             "z_hot_max", "z_hot_rms")})

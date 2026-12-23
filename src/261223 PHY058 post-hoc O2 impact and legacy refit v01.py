"""PHY058 - NACHTRAEGLICH: Wirkung von Audit O2 auf alte Daten, Neu-Fit.

Autor: Coworker Research / Coworkerz, 2026-12-23
Nicht vorregistriert, aendert kein Verdikt.
(a) PHY049 (W4 v03, verzerrter Kernel) gegen PHY056 (korrigiert): X_R minus
    RG-Fluss des v04-Fits, je L gemittelt im Primaerfenster.
(b) Neu-Fit der alten Upsilon-Daten (PHY046/048/051, verzerrter Kernel) mit dem
    v04-Schaetzer. Die O2-Verzerrung ist darin NICHT korrigiert.
(c) Matching gegen das Quadratgitter (Idee: Hasenbusch/Pinn): am BKT-Punkt
    ist X(L) auf gleichem Torus universell bis auf eine Laengenskala. Gesucht
    ist T, bei dem X_honeycomb(T, L) auf die GEMESSENE kritische Kurve des
    Quadratgitters (T = 1/1.1199) faellt. Ein gemeinsamer Fehler des
    RG-Fluss-Modells hebt sich dabei weitgehend heraus.
(d) Nicht registrierte Modellvariante: naechste Ordnung IM Fluss,
    dX/dl = -2 (X^2 - t)(1 + g X), numerisch integriert. Verschiebt sie T_c
    staerker als sigma_tot, waere der registrierte Fehler zu klein.
"""
from __future__ import annotations

import hashlib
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
_p54 = _p56._p54
np = _p56.np
OUT = _ROOT / "results" / "261223 PHY058 post-hoc O2 impact report.json"
LEGACY = {
    "square": ("260926 PHY048 square pipeline validation report.json",
               _p54.TAU_SQUARE, 0.89, 0.892943),
    "triangular": ("260928 PHY051 triangular area-helicity report.json",
                   _p54.TAU_HEX, 1.46, 1.4654),
    "honeycomb": ("260926 PHY046 honeycomb w4 wolff area-helicity report.json",
                  _p54.TAU_HEX, 0.57, None),
    "kagome": ("260928 PHY051 kagome area-helicity report.json",
               _p54.TAU_HEX, 0.82, None),
}


def _read(name: str) -> dict:
    return json.loads((_ROOT / "results" / name).read_text(encoding="utf-8"))


def ratio_offsets(points, flow) -> list:
    """Je L gewichtetes Mittel X_R - X_Fluss, nur Punkte im Primaerfenster."""
    out = []
    for L in sorted({p[0] for p in points}):
        sel = [(xr - float(_p54.flow_x(L, T, flow)), se)
               for ell, T, xr, se in points if ell == L
               and _p56.PRIMARY["x_lo"] < float(_p54.flow_x(L, T, flow))
               < _p56.PRIMARY["x_hi"]]
        if sel:
            w = [1 / s ** 2 for _, s in sel]
            out.append({"L": int(L), "n": len(sel), "se": sum(w) ** -0.5,
                        "mean": sum(a * d for a, (d, _) in zip(w, sel))
                        / sum(w)})
    return out


def legacy_ratio_points(d: dict) -> list:
    cell: dict = {}
    for r in d["rows"]:
        cell.setdefault((r["L"], r["T"]), []).append(
            (r["g_quarter"], r["g_half"]))
    raw = []
    for (L, T), v in sorted(cell.items()):
        v = np.array(v)

        def f(m):
            return _p54.x_from_ratio(float(m[1] / m[0]), _p54.TAU_HEX)
        jk = [f(np.delete(v, i, 0).mean(0)) for i in range(len(v))]
        raw.append((L, T, f(v.mean(0)), math.sqrt(len(v) - 1) * np.std(jk)))
    a = np.array(raw)
    se = _p54.smooth_se(a[:, 0], a[:, 1], a[:, 3], d["n_seeds"])
    return [(L, T, x, float(s)) for (L, T, x, _), s in zip(raw, se)]


def legacy_refit(name: str) -> dict:
    fn, tau, tc0, ref = LEGACY[name]
    d = _read(fn)
    pr = d["production"]
    ups = (d.get("data") or {}).get("ups_area") or pr["ups_area"]
    rows = []
    for L, curves in ups.items():
        for T, v in zip(pr["t_grid"], curves):
            v = np.array(v, float) / T
            if v.ndim != 1 or len(v) < 3:
                raise ValueError("seed values required")
            if v.mean() > 0.35:
                x = _p54.x_from_helicity(float(v.mean()), tau)
                rows.append((int(L), T, x, math.pi / 2 * v.std(ddof=1)
                             / math.sqrt(len(v))))
    a = np.array(rows)
    se = _p54.smooth_se(a[:, 0], a[:, 1], a[:, 3], pr["n_seeds"])
    p = {"L": a[:, 0], "T": a[:, 1], "xy": a[:, 2], "se_y_s": se}
    prim = _p56.estimate(p, _p56.PRIMARY, tc0)
    var = {k: _p56.estimate(p, v, tc0)["Tc"] for k, v in _p56.VARIANTS.items()}
    return {"Tc": prim["Tc"], "se": prim["se"], "chi2_dof": prim["chi2_dof"],
            "variants": var, "reference": ref,
            "syst": max(abs(v - prim["Tc"]) for v in var.values())}


def _at_temperature(p: dict, T0: float, x=None):
    """X(L) bei T0: je L gewichtete Quadratik in T; Rueckgabe L, X, SE."""
    x = p["xy"] if x is None else x
    out = []
    for L in sorted(set(p["L"])):
        m = p["L"] == L
        d = p["T"][m] - T0
        w = 1.0 / p["se_y_s"][m]
        A = np.column_stack([np.ones_like(d), d / 0.01, (d / 0.01) ** 2])
        cov = np.linalg.inv((A * w[:, None]).T @ (A * w[:, None]))
        out.append((L, float(cov[0] @ (A.T @ (w ** 2 * x[m]))),
                    math.sqrt(cov[0, 0])))
    return tuple(np.array(v) for v in zip(*out))


def match_to_square(hon: dict, sq: dict, l_min: int = 48, n_boot: int = 200,
                    seed: int = 58_000_001) -> dict:
    """T_c(honeycomb) aus dem Matching; Fehler per parametrischem Bootstrap
    beider Datensaetze, dazu die Unsicherheit 1e-4 von beta_c(square)."""
    from scipy.optimize import least_squares

    def curve(ell, c):          # kritische Kurve mit naechster Log-Ordnung
        z = 2.0 * (ell + c[0])
        return 1.0 / z + c[1] / z ** 2

    def solve(xh, xs, t_sq):
        L, y, e = _at_temperature(sq, t_sq, xs)
        k = L >= l_min
        c = least_squares(lambda v: (curve(np.log(L[k]), v) - y[k]) / e[k],
                          [0.8, 0.0]).x

        def res(v):
            Lh, yh, eh = _at_temperature(hon, v[0], xh)
            j = Lh >= l_min
            return (yh[j] - curve(np.log(Lh[j]) + v[1], c)) / eh[j]
        r = least_squares(res, [0.567, 0.5], x_scale=[0.001, 0.5],
                          diff_step=1e-4)
        return r.x[0], r.x[1], 2 * r.cost, len(r.fun) - 2
    rng = np.random.default_rng(seed)
    tc, lam, chi2, dof = solve(None, None, _p56.T_SQUARE_REF)
    b = [solve(hon["xy"] + hon["se_y_s"] * rng.standard_normal(len(hon["xy"])),
               sq["xy"] + sq["se_y_s"] * rng.standard_normal(len(sq["xy"])),
               1.0 / (1.1199 + 1e-4 * rng.standard_normal()))[0]
         for _ in range(n_boot)]
    return {"Tc": float(tc), "se": float(np.std(b, ddof=1)),
            "log_scale": float(lam), "chi2": float(chi2), "dof": dof}


def flow_cubic(L, T, p: dict, n: int = 80) -> np.ndarray:
    """Fluss mit g-Term; Start analytisch (g = 0) bei ln L + l0 = 1.2, RK4.
    Ein Startfehler durch g ist in l0 absorbiert."""
    L, T = np.asarray(L, float), np.asarray(T, float)
    u = (p["Tc"] - T) / p["Tc"]
    t = p["a"] * u * (1.0 + p["q"] * u)
    s = np.sqrt(np.abs(t)) + 1e-9
    x = np.where(t > 0, s / np.tanh(2.4 * s), s / np.tan(2.4 * s))
    h = (np.log(L) + p["l0"] + p["r"] * u - 1.2) / n

    def f(y):
        return -2.0 * (y * y - t) * (1.0 + p["g"] * y)
    for _ in range(n):
        k1 = f(x)
        k2 = f(x + h * k1 / 2)
        k3 = f(x + h * k2 / 2)
        x = x + h * (k1 + 2 * k2 + 2 * k3 + f(x + h * k3)) / 6
    return x


def fit_flow_cubic(p: dict, start: dict, l_min: int = 48) -> dict:
    from scipy.optimize import least_squares
    c = _p56.PRIMARY
    m = (p["L"] >= l_min) & (p["xy"] > c["x_lo"]) & (p["xy"] < c["x_hi"])
    names = ("Tc", "a", "l0", "q", "r", "g")
    r = least_squares(
        lambda v: (flow_cubic(p["L"][m], p["T"][m], dict(zip(names, v)))
                   - p["xy"][m]) / p["se_y_s"][m],
        [{**start, "g": 0.0}[k] for k in names],
        x_scale=[0.005, 1.0, 1.0, 3.0, 5.0, 1.0],
        bounds=([0.5, 0.01, -2, -50, -100, -4], [1.0, 20, 20, 50, 100, 10]))
    if not r.success:
        raise RuntimeError("cubic flow fit did not converge")
    cov = np.linalg.pinv(r.jac.T @ r.jac)
    return {"Tc": float(r.x[0]), "se": float(math.sqrt(cov[0, 0])),
            "g": float(r.x[5]), "g_se": float(math.sqrt(cov[5, 5])),
            "chi2": float(2 * r.cost), "dof": int(m.sum()) - 6,
            "at_bound": bool(np.any(r.active_mask))}


def main() -> None:
    prod = _read(_p56.CAMPAIGNS["honeycomb"]["file"])
    _p56.validate(prod)
    p = _p56.points(prod)
    control = _read(_p56.CAMPAIGNS["control"]["file"])
    _p56.validate(control)
    ctrl = _p56.points(control)
    flow = _p56.estimate(p, _p56.PRIMARY, 0.57)["p"]
    rep = {"module": "PHY058_post_hoc_O2_impact_v01", "post_hoc": True,
           "attribution": "Coworker Research / Coworkerz",
           "ratio_offset_phy049_biased": ratio_offsets(legacy_ratio_points(
               _read("260927 PHY049 honeycomb correlation-ratio production"
                     ".json")), flow),
           "ratio_offset_phy056_fixed": ratio_offsets(
               list(zip(p["L"], p["T"], p["xr"], p["se_r_s"])), flow),
           "matching": {f"lmin_{m}": match_to_square(p, ctrl, m)
                        for m in (32, 48, 70)},
           "cubic_flow": {
               k: {f"lmin_{m}": fit_flow_cubic(d, f, m)
                   for m in (32, 48, 70)}
               for k, d, f in (("honeycomb", p, flow), ("control", ctrl,
                               _p56.estimate(ctrl, _p56.PRIMARY,
                                             _p56.CAMPAIGNS["control"]["tc0"])["p"]))},
           "input_sha256": {f: hashlib.sha256(
               (_ROOT / "results" / f).read_bytes()).hexdigest().upper()
               for f in (_p56.CAMPAIGNS["honeycomb"]["file"],
                         _p56.CAMPAIGNS["control"]["file"],
                         *(v[0] for v in LEGACY.values()))},
           "legacy_refit": {k: legacy_refit(k) for k in LEGACY}}
    o = ["PHY058 - NACHTRAEGLICH, nicht vorregistriert", rep["attribution"],
         "=" * 70, "(a) <X_R - X_Fluss(v04)> je L"]
    for lab in ("phy049_biased", "phy056_fixed"):
        o.append(f"  {lab}: " + "  ".join(
            f"L={r['L']}:{r['mean']:+.4f}({r['se']:.4f})"
            for r in rep["ratio_offset_" + lab]))
    o.append("(b) Neu-Fit alter Upsilon-Daten (O2-Verzerrung enthalten)")
    for k, r in rep["legacy_refit"].items():
        o.append(f"  {k:10s} T_c={r['Tc']:.4f} +- {r['se']:.4f} (stat) "
                 f"+- {r['syst']:.4f} (Varianten)  chi2/dof="
                 f"{r['chi2_dof']:.2f}  Ref={r['reference']}")
    o.append("(c) Matching an die gemessene kritische Kurve des Quadratgitters")
    for k, r in rep["matching"].items():
        o.append(f"  {k}: T_c={r['Tc']:.5f} +- {r['se']:.5f}  "
                 f"chi2/dof={r['chi2']:.1f}/{r['dof']}")
    o.append("(d) Fluss mit g-Term (nicht registriert)")
    for k, v in rep["cubic_flow"].items():
        for m, r in v.items():
            o.append(f"  {k:9s} {m}: T_c={r['Tc']:.5f} +- {r['se']:.5f}  "
                     f"g={r['g']:+.2f}({r['g_se']:.2f})  "
                     f"chi2/dof={r['chi2']:.1f}/{r['dof']}")
    txt = "\n".join(o) + "\n"
    print(txt)
    OUT.write_text(json.dumps(rep, indent=1) + "\n", encoding="utf-8",
                   newline="\n")
    OUT.with_suffix(".txt").write_text(txt, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

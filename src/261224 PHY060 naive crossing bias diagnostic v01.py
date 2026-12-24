"""PHY060 - Diagnose: wie weit liegen uebliche Helicity-Rezepte daneben?

Autor: Coworker Research / Coworkerz, 2026-12-24
EXPLORATIV, kein Verdikt, keine Aussage ueber einzelne publizierte Arbeiten.

Frage aus W4 v04: Warum liegen publizierte honeycomb-Werte (0.572 bis 0.576)
ueber 0.5661(7)? Geprueft wird, was gaengige Rezepte auf UNSEREN Daten geben:
  crossing  roher Schnittpunkt Upsilon_L(T) = 2T/pi je L
  hks_b1    T*(L) = Tc + a / ln^2 L
  hks_free  T*(L) = Tc + a / (ln L + c)^2
Massstab ist das Quadratgitter: dort ist T_BKT bekannt (1/1.1199), eine
Abweichung ist also ein Fehler des Rezepts. Fehler: Seed-Bootstrap.
Fuer triangular zusaetzlich `per_site` (Upsilon je Gitterplatz im selben
Kriterium): Hypothese VOR den W5-Daten notiert, dass dieser Fehlgriff die
Lage 1.418 erzeugt.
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


_p59 = _load("phy059_w5",       # setzt den BLAS-Pin vor dem numpy-Import
             "261224 PHY059 w5 triangular kagome unbiased rg-flow v01.py")
_p56 = _p59._p56
import numpy as np  # noqa: E402

OUT = _ROOT / "results" / "261224 PHY060 naive crossing bias report.json"
W4_REPORT = "261223 PHY057 w4 v04 adjudication report.json"


def cells(d: dict):
    """L, T und Upsilon/T als Feld [L, T, Seed]."""
    c: dict = {}
    for r in sorted(d["rows"], key=lambda r: r["seed"]):
        c.setdefault(r["L"], {}).setdefault(r["T"], []).append(r["ups_over_t"])
    Ls, T = sorted(c), sorted(next(iter(c.values())))
    return (np.array(Ls, float), np.array(T),
            np.array([[c[L][t] for t in T] for L in Ls]))


def crossing(T, y) -> float:
    """Nullstelle von y - 2/pi (kubische Glaettung); NaN ausserhalb des
    gemessenen Fensters (keine Extrapolation) oder ohne Eindeutigkeit."""
    m, h = 0.5 * (T[0] + T[-1]), 0.5 * (T[-1] - T[0])
    r = np.roots(np.polyfit((T - m) / h, y - 2.0 / math.pi, 3))
    r = r[(np.abs(r.imag) < 1e-9) & (np.abs(r.real) <= 1.0)].real
    return float(m + h * r[0]) if len(r) == 1 else math.nan


def hks(L, t, free: bool):
    """Tc aus T*(L); lineare Regression, c auf festem Raster (free)."""
    ok = np.isfinite(t)
    L, t = np.log(L[ok]), t[ok]
    if len(t) < (4 if free else 3):
        return math.nan
    best = (math.inf, math.nan)
    for c in (np.linspace(-1.5, 6.0, 301) if free else (0.0,)):
        A = np.column_stack([np.ones_like(L), 1.0 / (L + c) ** 2])
        s = np.linalg.lstsq(A, t, rcond=None)[0]
        best = min(best, (float(np.sum((A @ s - t) ** 2)), float(s[0])))
    return best[1]


def recipes(d: dict, scale: float = 1.0, n_boot: int = 200,
            seed: int = 60_000_001) -> dict:
    L, T, y = cells(d)
    y = y * scale

    def run(v):
        t = np.array([crossing(T, row) for row in v])
        return np.concatenate([t, [hks(L, t, False), hks(L, t, True)]])
    full = run(y.mean(axis=2))
    rng = np.random.default_rng(seed)
    n = y.shape[2]
    b = np.array([run(np.take_along_axis(
        y, rng.integers(0, n, y.shape), axis=2).mean(axis=2))
        for _ in range(n_boot)])
    out = {}
    for i, k in enumerate([f"L{int(v)}" for v in L] + ["hks_b1", "hks_free"]):
        ok = np.isfinite(b[:, i])
        if math.isfinite(full[i]) and ok.mean() > 0.9:
            out[k] = [float(full[i]), float(np.std(b[ok, i], ddof=1))]
        else:
            out[k] = None               # Schnittpunkt nicht im Messfenster
    return out


def main() -> None:
    def rd(f):
        return json.loads((_ROOT / "results" / f).read_text(encoding="utf-8"))
    sq, hon = (rd(_p56.CAMPAIGNS[c]["file"]) for c in ("control", "honeycomb"))
    for d in (sq, hon):
        _p56.validate(d)
    sets = [("square", sq, 1.0, _p56.T_SQUARE_REF),
            ("honeycomb", hon, 1.0, rd(W4_REPORT)["T_BKT"])]
    w5 = _ROOT / "results" / _p59.REPORT_FILE
    if w5.exists():                     # erst nach der W5-Adjudikation
        for r in rd(_p59.REPORT_FILE)["lattices"]:
            c = _p59.LATTICES[r["lattice"]]
            d = rd(c["file"])
            _p59.validate(d)
            sets.append((r["lattice"], d, 1.0, r["T_BKT"]))
            sets.append((r["lattice"] + " per_site", d, c["area_per_site"],
                         r["T_BKT"]))
    rep = {"module": "PHY060_naive_crossing_bias_v01", "exploratory": True,
           "attribution": "Coworker Research / Coworkerz", "sets": []}
    o = ["PHY060 - EXPLORATIV: uebliche Helicity-Rezepte auf eigenen Daten",
         rep["attribution"], "=" * 70]
    for name, d, s, ref in sets:
        r = recipes(d, s)
        rep["sets"].append({"set": name, "scale": s, "T_reference": ref,
                            "recipes": r})
        o.append(f"--- {name} (Bezug {ref:.5f}) ---")
        o += [f"  {k:9s} " + (f"{v[0]:.5f} +- {v[1]:.5f}  "
                              f"{100 * (v[0] / ref - 1):+.2f} %" if v else
                              "kein Schnittpunkt im Messfenster")
              for k, v in r.items()]
    txt = "\n".join(o) + "\n"
    print(txt)
    _p56._write(OUT, rep)
    OUT.with_suffix(".txt").write_text(txt, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

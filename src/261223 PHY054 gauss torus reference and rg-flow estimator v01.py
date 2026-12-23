"""PHY054 - Exakte Gauss-Torus-Referenzen und RG-Fluss-Schaetzer fuer T_BKT.

Autor: Coworker Research / Coworkerz, 2026-12-23

In der kritischen Phase ist das XY-Modell bei grossem L ein Gauss-Modell mit
Steifigkeit K auf dem Torus (Modulus tau) samt Windungssektoren. Daraus folgen
OHNE freie Parameter
  Upsilon_Flaeche/T = K (1 - <S>),  S = 2 pi^2 K |i tau - j|^2 / Im tau
  G(1/2)/G(1/4)     = |th1(1/2)/th1(1/4)|^(-1/(2 pi K)) * W(1/2)/W(1/4)
Umkehrung liefert je Observable K_eff(L,T) und X = pi K_eff/2 - 1. Am
BKT-Punkt gilt X -> 0 mit X = 1/(2 ln L + C); daneben die integrierte
Kosterlitz-Gleichung dX/dl = -2 (X^2 - t), t = a u (1 + q u), u = (Tc-T)/Tc.

Orakel (Tests): Hasenbusch 2005 (cond-mat/0502556) fuer tau = i,
0.63650817819 und Steigung 0.318899454; endliches harmonisches
Honeycomb-Gitter (Fourier-Summe); Modul-Invarianz tau -> tau - 1.
Kein T_BKT-Claim aus diesem Modul.
"""
from __future__ import annotations

import cmath
import math
import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import numpy as np  # noqa: E402
from scipy.optimize import brentq, least_squares  # noqa: E402
from scipy.special import digamma  # noqa: E402

TAU_SQUARE = 1j
TAU_HEX = cmath.exp(1j * math.pi / 3.0)
K_BKT = 2.0 / math.pi
_K_LO, _K_HI = 0.12, 8.0


def theta1(z: complex, tau: complex, n: int = 14) -> complex:
    q = cmath.exp(1j * math.pi * tau)
    return 2.0 * sum((-1) ** k * q ** ((k + 0.5) ** 2)
                     * cmath.sin((2 * k + 1) * math.pi * z) for k in range(n))


def _windings(tau: complex, n: int = 5):
    r = np.arange(-n, n + 1)
    i, j = np.meshgrid(r, r, indexing="ij")
    s = 2.0 * math.pi ** 2 * np.abs(i * tau - j) ** 2 / tau.imag
    return i.ravel(), s.ravel()


def helicity_over_t(K: float, tau: complex) -> float:
    """Upsilon_Flaeche/T des Gauss-Torus (Mittel beider Richtungen)."""
    _, s = _windings(tau)
    w = np.exp(-K * s)
    return float(K * (1.0 - np.sum(K * s * w) / np.sum(w)))


def corr_ratio(K: float, tau: complex) -> float:
    """G(1/2)/G(1/4) entlang der reellen Periode."""
    i, s = _windings(tau)
    w = np.exp(-K * s)
    wind = (np.sum(w * np.cos(math.pi * i))
            / np.sum(w * np.cos(0.5 * math.pi * i)))
    sw = abs(theta1(0.5, tau) / theta1(0.25, tau)) ** (-1.0 / (2 * math.pi * K))
    return float(sw * wind)


def x_from_helicity(ups_over_t: float, tau: complex) -> float:
    k = brentq(lambda K: helicity_over_t(K, tau) - ups_over_t, 0.25, _K_HI)
    return math.pi * k / 2.0 - 1.0


def x_from_ratio(ratio: float, tau: complex) -> float:
    k = brentq(lambda K: corr_ratio(K, tau) - ratio, _K_LO, _K_HI)
    return math.pi * k / 2.0 - 1.0


def flow_x(L, T, p):
    """X(L,T); p = (Tc, a, l0, q[, c]); c: Schema-Term c (X^2 - t)."""
    L, T = np.asarray(L, float), np.asarray(T, float)
    u = (p[0] - T) / p[0]
    q = p[3] if len(p) > 3 else 0.0
    t = p[1] * u * (1.0 + q * u)
    ell = np.log(L) + p[2]
    s = np.sqrt(np.abs(t)) + 1e-9
    arg = 2.0 * s * ell
    x = np.where(t > 0, s / np.tanh(np.maximum(arg, 1e-12)),
                 s / np.tan(np.clip(arg, 1e-12, 3.1)))
    return x + p[4] * (x * x - t) if len(p) > 4 else x


def smooth_se(L, T, se, n_seeds: int) -> np.ndarray:
    """Je L: ln(var) linear in T (Bias von ln chi^2 korrigiert). Verhindert,
    dass zufaellig kleine Seed-Streuungen einzelne Punkte uebergewichten."""
    L, T, se = (np.asarray(v, float) for v in (L, T, se))
    if n_seeds < 3 or np.any(~np.isfinite(se)) or np.any(se <= 0):
        raise ValueError("smooth_se needs finite positive SE and >= 3 seeds")
    h = 0.5 * (n_seeds - 1)
    corr = float(digamma(h) - math.log(h))
    out = np.empty_like(se)
    for ell in np.unique(L):
        m = L == ell
        y = 2.0 * np.log(se[m]) - corr
        deg = 1 if m.sum() >= 4 else 0
        out[m] = np.exp(0.5 * np.polyval(np.polyfit(T[m], y, deg), T[m]))
    return out


def fit_flow(L, T, x, se, tc0: float, n_par: int = 4) -> dict:
    """Gewichteter LSQ-Fit des RG-Flusses. n_par 3 (q=0), 4, 5 (mit c)."""
    if n_par not in (3, 4, 5):
        raise ValueError("n_par must be 3, 4 or 5")
    L, T, x, se = (np.asarray(v, float) for v in (L, T, x, se))
    if len(x) <= n_par:
        raise ValueError("too few points")
    if not all(np.all(np.isfinite(v)) for v in (L, T, x, se)) or np.any(se <= 0):
        raise ValueError("non-finite input or non-positive SE")
    scale = np.array([0.01 * tc0, 1.0, 1.0, 3.0, 1.0])[:n_par]
    best = None
    for a0 in (0.8, 1.6):
        for l0 in (0.5, 1.5):
            p0 = np.array([tc0, a0, l0, 0.0, 0.0])[:n_par]
            lo = np.array([0.8 * tc0, 1e-3, -2.0, -50.0, -5.0])[:n_par]
            hi = np.array([1.2 * tc0, 20.0, 20.0, 50.0, 5.0])[:n_par]
            r = least_squares(lambda p: (flow_x(L, T, p) - x) / se, p0,
                              x_scale=scale, bounds=(lo, hi))
            if r.success and (best is None or r.cost < best.cost):
                best = r
    if best is None:
        raise RuntimeError("flow fit did not converge")
    cov = np.linalg.pinv(best.jac.T @ best.jac)
    dof = len(x) - n_par
    return {"p": [float(v) for v in best.x], "Tc": float(best.x[0]),
            "se": float(math.sqrt(cov[0, 0])), "chi2": float(2 * best.cost),
            "dof": dof, "chi2_dof": float(2 * best.cost / dof),
            "at_bound": bool(np.any(best.active_mask))}


def self_check() -> dict:
    h = 5e-4
    slope = (helicity_over_t(K_BKT * (1 + h), TAU_SQUARE)
             - helicity_over_t(K_BKT * (1 - h), TAU_SQUARE)) / (4 * h)
    return {
        "hasenbusch_const": abs(helicity_over_t(K_BKT, TAU_SQUARE)
                                - 0.63650817819) < 5e-11,
        "hasenbusch_slope": abs(slope - 0.318899454) < 1e-7,
        "modular_t": abs(corr_ratio(0.7, TAU_HEX)
                         - corr_ratio(0.7, TAU_HEX - 1)) < 1e-12,
    }


if __name__ == "__main__":
    for name, tau in (("square", TAU_SQUARE), ("hex", TAU_HEX)):
        print(f"{name:7s} (Upsilon/T)* = {helicity_over_t(K_BKT, tau):.11f}  "
              f"R* = {corr_ratio(K_BKT, tau):.11f}")
    print(self_check())

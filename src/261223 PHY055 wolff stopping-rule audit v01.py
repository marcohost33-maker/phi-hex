"""PHY055 - Audit O2: Stoppregel des Wolff-Sweeps; verzerrungsfreier Kernel.

Autor: Coworker Research / Coworkerz, 2026-12-23

BEFUND O2. Der Wolff-Sweep des Repos (PHY026, PHY045 und alle Module, die ihn
benutzen) baut Cluster, bis die Zahl geflippter Spins einen Zielwert erreicht
("while flipped < target"), und misst dann. Dieser Zeitpunkt haengt von der
Konfiguration ab: die Messung folgt bevorzugt auf GROSSE Cluster. Jeder
einzelne Cluster-Zug erfuellt detaillierte Balance, die gemessene Teilfolge
ist trotzdem nicht Boltzmann-verteilt. Richtig ist eine vorab FESTE Zahl von
Cluster-Zuegen zwischen zwei Messungen.

Nachweise: (A) XY-Ring, exakt loesbar (Transfermatrix, Bessel-Funktionen);
(B) 2D-Gitter gegen lokales Metropolis + Ueberrelaxation, ohne Cluster.

Kernel: eine Quelle, zwei Backends (Python/Numba) mit Bit-Identitaets-Gate
VAL-BIT; Produktion nur ueber `production_kernel()`.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import math
import os
import sys
import time
from pathlib import Path

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import numpy as np  # noqa: E402

_SRC = Path(__file__).resolve().parent
_ROOT = _SRC.parent
RESULT = _ROOT / "results" / "261223 PHY055 wolff stopping-rule audit report.json"


def _load(name: str, filename: str):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, _SRC / filename)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


_p45 = _load("phy045_normalization",
             "260926 PHY045 helicity normalization O1 test v01.py")
HAVE_NUMBA = _p45.HAVE_NUMBA

MODE_TARGET, MODE_FIXED, MODE_LOCAL = 0, 1, 2
_VAL_BIT_OK: bool | None = None


# ---------------------------------------------------------------- Gitter ---
class Geo:
    """Nachbarn, Kanten, Verschiebungen, Korrelations-Partner, Modulus."""

    def __init__(self, name, L, n, nbr, ei, ej, disp, quarter, half, area, tau):
        self.name, self.L, self.n = name, L, n
        self.nbr = np.ascontiguousarray(nbr, dtype=np.int32)
        self.ei = np.asarray(ei, dtype=np.int32)
        self.ej = np.asarray(ej, dtype=np.int32)
        self.dx = np.array(disp[:, 0], dtype=float)
        self.dy = np.array(disp[:, 1], dtype=float)
        self.n_dir = len(quarter)
        self.shift = np.ascontiguousarray(list(quarter) + list(half),
                                          dtype=np.int32)
        self.area, self.tau = float(area), complex(tau)


def skew_height(L: int) -> int:
    """Gerade L; Hoehe, die L*sqrt(3)/2 am naechsten liegt."""
    return round(L * math.sqrt(3.0) / 2.0)


def build(name: str, L: int) -> Geo:
    """'honeycomb' (PHY031-Builder), 'square', 'square_skew' (Quadratgitter
    auf fast hexagonalem Torus: Perioden (L,0), (L/2,h)), 'ring'."""
    if L <= 0 or L % 4:
        raise ValueError("L must be positive and divisible by 4")
    if name == "honeycomb":
        lat = _p45.build("honeycomb", L)
        nbr, deg = _p45._nbr_arrays(lat)
        if lat.n != 2 * L * L or not np.all(deg == 3):
            raise RuntimeError("unexpected honeycomb geometry")
        i, j, s = np.meshgrid(np.arange(L), np.arange(L), np.arange(2),
                              indexing="ij")

        def at(a, b):
            return (2 * ((a % L) * L + b % L) + s).ravel()
        sh = [[at(i + r, j), at(i, j + r), at(i + r, j - r)]
              for r in (L // 4, L // 2)]
        return Geo(name, L, lat.n, nbr, lat.ei, lat.ej, lat.disp, *sh,
                   lat.torus_area, complex(0.5, math.sqrt(3.0) / 2.0))
    if name in ("square", "square_skew"):
        skew = name == "square_skew"
        h = skew_height(L) if skew else L
        off = L // 2 if skew else 0
        x, y = np.meshgrid(np.arange(L), np.arange(h), indexing="xy")
        x, y = x.ravel(), y.ravel()

        def at(a, b):
            k = np.floor_divide(b, h)
            return np.mod(a - k * off, L) + L * (b - k * h)
        n = L * h
        nbr = np.stack([at(x + 1, y), at(x, y + 1), at(x - 1, y),
                        at(x, y - 1)], axis=1)
        me = np.arange(n)
        disp = np.zeros((2 * n, 2))
        disp[:n, 0] = 1.0
        disp[n:, 1] = 1.0
        q, hf = [at(x + L // 4, y)], [at(x + L // 2, y)]
        if not skew:
            q.append(at(x, y + L // 4))
            hf.append(at(x, y + L // 2))
        return Geo(name, L, n, nbr, np.concatenate([me, me]),
                   np.concatenate([nbr[:, 0], nbr[:, 1]]), disp, q, hf, n,
                   complex(off / L, h / L))
    if name == "ring":
        me = np.arange(L)
        nbr = np.stack([(me + 1) % L, (me - 1) % L], axis=1)
        disp = np.column_stack([np.ones(L), np.zeros(L)])
        return Geo(name, L, L, nbr, me, nbr[:, 0], disp,
                   [(me + L // 4) % L], [(me + L // 2) % L], L, 1j)
    raise ValueError(name)


# ---------------------------------------------------------------- Kernel ---
def _make_kernel(jit):
    """Dieselbe Quelle fuer beide Backends (jit = numba.njit oder Identitaet)."""

    @jit
    def cluster(sp, nbr, beta, stack, incl):
        """Ein Wolff-Cluster; Reflexion bei Aufnahme. Gibt Clustergroesse."""
        n = sp.shape[0]
        z = nbr.shape[1]
        psi = np.random.random() * 2.0 * math.pi
        rx = math.cos(psi)
        ry = math.sin(psi)
        i = int(np.random.random() * n)
        p = sp[i, 0] * rx + sp[i, 1] * ry
        sp[i, 0] -= 2.0 * p * rx
        sp[i, 1] -= 2.0 * p * ry
        incl[i] = 1
        stack[0] = i
        head = 0
        tail = 1
        while head < tail:
            i = stack[head]
            head += 1
            # sp[i] ist schon reflektiert: Projektion vor dem Flip = -Projektion
            pi_i = -(sp[i, 0] * rx + sp[i, 1] * ry)
            for m in range(z):
                j = nbr[i, m]
                if incl[j] == 1:
                    continue
                p = sp[j, 0] * rx + sp[j, 1] * ry
                w = 2.0 * beta * pi_i * p
                if w > 0.0:
                    u = np.random.random()
                    # w - w^2/2 <= 1 - exp(-w) <= w spart die meisten exp()
                    if u < w and (u < w - 0.5 * w * w
                                  or u < 1.0 - math.exp(-w)):
                        incl[j] = 1
                        sp[j, 0] -= 2.0 * p * rx
                        sp[j, 1] -= 2.0 * p * ry
                        stack[tail] = j
                        tail += 1
        for k in range(tail):
            incl[stack[k]] = 0
        return tail

    @jit
    def local(sp, nbr, beta):
        """1 Metropolis-Sweep (uniformer Vorschlag) + 2 Ueberrelaxationen."""
        n = sp.shape[0]
        z = nbr.shape[1]
        for rep in range(3):
            for i in range(n):
                hx = 0.0
                hy = 0.0
                for m in range(z):
                    hx += sp[nbr[i, m], 0]
                    hy += sp[nbr[i, m], 1]
                if rep == 0:
                    a = 2.0 * math.pi * np.random.random()
                    x = math.cos(a)
                    y = math.sin(a)
                    d = (x - sp[i, 0]) * hx + (y - sp[i, 1]) * hy
                    if d >= 0.0 or np.random.random() < math.exp(beta * d):
                        sp[i, 0] = x
                        sp[i, 1] = y
                else:
                    h2 = hx * hx + hy * hy
                    if h2 > 1e-12:
                        q = 2.0 * (sp[i, 0] * hx + sp[i, 1] * hy) / h2
                        sp[i, 0] = q * hx - sp[i, 0]
                        sp[i, 1] = q * hy - sp[i, 1]

    @jit
    def measure(sp, ei, ej, dx, dy, shift, out):
        """out = (Tx, Sx, Ty, Sy, G(shift_0), G(shift_1), ...)."""
        tx = 0.0
        sx = 0.0
        ty = 0.0
        sy = 0.0
        for b in range(ei.shape[0]):
            i = ei[b]
            j = ej[b]
            c = sp[i, 0] * sp[j, 0] + sp[i, 1] * sp[j, 1]
            s = sp[i, 1] * sp[j, 0] - sp[i, 0] * sp[j, 1]
            tx += c * dx[b] * dx[b]
            sx += s * dx[b]
            ty += c * dy[b] * dy[b]
            sy += s * dy[b]
        out[0] = tx
        out[1] = sx
        out[2] = ty
        out[3] = sy
        n = sp.shape[0]
        for q in range(shift.shape[0]):
            g = 0.0
            for i in range(n):
                j = shift[q, i]
                g += sp[i, 0] * sp[j, 0] + sp[i, 1] * sp[j, 1]
            out[4 + q] = g / n

    @jit
    def run(sp, nbr, ei, ej, dx, dy, shift, beta, mode, n_step, n_therm,
            n_meas, seed):
        """n_therm Vorlauf-Sweeps (Zielwert-Regel, dort wird nicht gemessen),
        dann 50 verworfene und n_meas gemessene Bloecke im Modus `mode`."""
        np.random.seed(seed)
        n = sp.shape[0]
        stack = np.zeros(n, dtype=np.int32)
        incl = np.zeros(n, dtype=np.uint8)
        out = np.zeros((n_meas, 4 + shift.shape[0]))
        for _ in range(n_therm):
            f = 0
            while f < n:
                f += cluster(sp, nbr, beta, stack, incl)
        for k in range(50 + n_meas):
            if mode == 0:
                f = 0
                while f < n:
                    f += cluster(sp, nbr, beta, stack, incl)
            elif mode == 1:
                for _ in range(n_step):
                    cluster(sp, nbr, beta, stack, incl)
            else:
                for _ in range(n_step):
                    local(sp, nbr, beta)
            if k % 50 == 0:
                for i in range(n):
                    r = 1.0 / math.sqrt(sp[i, 0] ** 2 + sp[i, 1] ** 2)
                    sp[i, 0] *= r
                    sp[i, 1] *= r
            if k >= 50:
                measure(sp, ei, ej, dx, dy, shift, out[k - 50])
        return out

    return run


run_python = _make_kernel(lambda f: f)
if HAVE_NUMBA:
    run_numba = _make_kernel(_p45.numba.njit(cache=False, fastmath=False))


def _start(geo: Geo, hot: bool, seed: int) -> np.ndarray:
    sp = np.zeros((geo.n, 2))
    if hot:
        a = np.random.default_rng(seed).uniform(0.0, 2.0 * math.pi, geo.n)
        sp[:, 0], sp[:, 1] = np.cos(a), np.sin(a)
    else:
        sp[:, 0] = 1.0
    return sp


def _call(fn, geo, beta, mode, n_step, n_therm, n_meas, seed, hot=False):
    return fn(_start(geo, hot, seed), geo.nbr, geo.ei, geo.ej, geo.dx, geo.dy,
              geo.shift, beta, mode, n_step, n_therm, n_meas, seed)


def backend_bit_identity() -> bool:
    """VAL-BIT: Python == Numba bitweise, alle Modi, drei Gitter."""
    if not HAVE_NUMBA:
        return False
    for name, L in (("honeycomb", 8), ("square_skew", 8), ("ring", 16)):
        geo = build(name, L)
        for mode in (MODE_TARGET, MODE_FIXED, MODE_LOCAL):
            a = _call(run_python, geo, 1.7, mode, 2, 2, 3, 55_999_001, True)
            b = _call(run_numba, geo, 1.7, mode, 2, 2, 3, 55_999_001, True)
            if a.tobytes() != b.tobytes():
                return False
    return True


def production_kernel():
    """Einziger Zugang fuer Messungen: Numba nur nach VAL-BIT."""
    global _VAL_BIT_OK
    if not HAVE_NUMBA:
        return run_python
    if _VAL_BIT_OK is None:
        _VAL_BIT_OK = backend_bit_identity()
    if not _VAL_BIT_OK:
        raise RuntimeError("PHY055 VAL-BIT failed")
    return run_numba


def mc_point(job: tuple) -> dict:
    """(Gitter, L, T, Modus, n_step, n_therm, n_meas, seed, hot) -> Mittel."""
    name, L, T, mode, n_step, n_therm, n_meas, seed, hot = job
    geo = build(name, L)
    beta = 1.0 / T
    t0 = time.perf_counter()
    o = _call(production_kernel(), geo, beta, mode, n_step, n_therm, n_meas,
              seed, hot)
    m = o.mean(axis=0)
    kx = (beta * m[0] - beta ** 2 * np.mean(o[:, 1] ** 2)) / geo.area
    ky = (beta * m[2] - beta ** 2 * np.mean(o[:, 3] ** 2)) / geo.area
    d = geo.n_dir
    return {"lattice": name, "L": L, "T": T, "seed": seed, "hot": bool(hot),
            "ups_over_t": float(kx if name == "ring" else 0.5 * (kx + ky)),
            "g_quarter": float(m[4:4 + d].mean()),
            "g_half": float(m[4 + d:].mean()),
            "bond_cos": float((m[0] + m[2]) / len(geo.ei)),
            "wall_s": time.perf_counter() - t0}


# ----------------------------------------------------------------- Audit ---
def ring_exact(N: int, beta: float, r: int) -> float:
    """<cos(th_0 - th_r)> des XY-Rings: sum I_n^(N-r) I_(n+1)^r / sum I_n^N."""
    from scipy.special import ive
    n = np.arange(-60, 61)
    a, b = ive(n, beta), ive(n + 1, beta)
    return float(np.sum(a ** (N - r) * b ** r) / np.sum(a ** N))


def _mean_se(rows, key):
    v = np.array([r[key] for r in rows])
    return float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v)))


def audit(n_seeds: int = 16, scale: float = 1.0, max_workers: int = 4) -> dict:
    rep = {"module": "PHY055_wolff_stopping_rule_audit_v01",
           "attribution": "Coworker Research / Coworkerz",
           "date": "2026-12-23", "n_seeds": n_seeds, "ring": [], "lattice": []}
    modes = (("target", MODE_TARGET, 0), ("fixed2", MODE_FIXED, 2),
             ("fixed5", MODE_FIXED, 5))
    t0 = time.perf_counter()
    N, beta = 16, 2.0
    for lab, mode, st in modes + (("local", MODE_LOCAL, 8),):
        rows = _p45.map_jobs(mc_point, [
            ("ring", N, 1 / beta, mode, st, 200, int(100_000 * scale),
             55_100_000 + 1000 * mode + 100 * st + s, False)
            for s in range(n_seeds)], max_workers)
        e = {"mode": lab, "N": N, "beta": beta}
        for key, r in (("bond_cos", 1), ("g_quarter", N // 4),
                       ("g_half", N // 2)):
            m, se = _mean_se(rows, key)
            ex = ring_exact(N, beta, r)
            e[key] = {"mean": m, "se": se, "exact": ex, "z": (m - ex) / se}
        rep["ring"].append(e)
    for name, L, T, nm in (("square", 16, 0.8929, 40_000),
                           ("honeycomb", 16, 0.57, 30_000)):
        for lab, mode, st in modes + (("local", MODE_LOCAL, 4),):
            rows = _p45.map_jobs(mc_point, [
                (name, L, T, mode, st, 300, int(nm * scale),
                 55_200_000 + 10_000 * L + 1000 * mode + 100 * st + s, False)
                for s in range(n_seeds)], max_workers)
            for r in rows:
                r["ratio"] = r["g_half"] / r["g_quarter"]
            rep["lattice"].append({
                "lattice": name, "L": L, "T": T, "mode": lab,
                **{k: dict(zip(("mean", "se"), _mean_se(rows, k)))
                   for k in ("ups_over_t", "g_quarter", "g_half", "ratio")}})
    for name in ("square", "honeycomb"):
        rr = {r["mode"]: r for r in rep["lattice"] if r["lattice"] == name}
        for r in rr.values():
            a, b = r["ups_over_t"], rr["local"]["ups_over_t"]
            r["z_ups_vs_local"] = ((a["mean"] - b["mean"])
                                   / math.hypot(a["se"], b["se"])
                                   if r["mode"] != "local" else 0.0)
    ring = {r["mode"]: r for r in rep["ring"]}
    keys = ("bond_cos", "g_quarter", "g_half")
    rep["gates"] = {
        "FIXED_AND_LOCAL_MATCH_EXACT_RING": all(
            abs(ring[m][k]["z"]) < 4 for m in ("fixed2", "fixed5", "local")
            for k in keys),
        "TARGET_RULE_FALSIFIED_ON_RING": max(
            abs(ring["target"][k]["z"]) for k in keys) > 5,
        "FIXED_MATCHES_LOCAL_2D": all(
            abs(r["z_ups_vs_local"]) < 4 for r in rep["lattice"]
            if r["mode"].startswith("fixed")),
        "TARGET_RULE_FALSIFIED_2D": all(
            r["z_ups_vs_local"] > 5 for r in rep["lattice"]
            if r["mode"] == "target"),
    }
    rep["overall_pass"] = all(rep["gates"].values())
    rep["wall_s"] = time.perf_counter() - t0
    return rep


def to_text(rep: dict) -> str:
    o = ["PHY055 - Audit O2: Stoppregel des Wolff-Sweeps",
         f"{rep['attribution']}, {rep['date']}", "=" * 70,
         "--- A: XY-Ring N=16, beta=2, exakt loesbar ---"]
    for r in rep["ring"]:
        o.append(f"  {r['mode']:7s} " + "  ".join(
            f"{k}={r[k]['mean']:.5f}+-{r[k]['se']:.5f} (z={r[k]['z']:+.1f})"
            for k in ("bond_cos", "g_quarter", "g_half")))
    o.append("  exakt   " + "  ".join(
        f"{k}={rep['ring'][0][k]['exact']:.5f}"
        for k in ("bond_cos", "g_quarter", "g_half")))
    o.append("--- B: 2D gegen Metropolis + Ueberrelaxation (local) ---")
    for r in rep["lattice"]:
        o.append(f"  {r['lattice']:9s} L={r['L']} T={r['T']} {r['mode']:7s} "
                 f"Ups/T={r['ups_over_t']['mean']:.5f}"
                 f"+-{r['ups_over_t']['se']:.5f} "
                 f"(z={r['z_ups_vs_local']:+.1f})  "
                 f"R={r['ratio']['mean']:.5f}+-{r['ratio']['se']:.5f}")
    o.append("--- Gates ---")
    o += [f"  [{'PASS' if v else 'FAIL'}] {k}" for k, v in rep["gates"].items()]
    o.append(f"  OVERALL: {'PASS' if rep['overall_pass'] else 'FAIL'}"
             f"   Wall {rep['wall_s']:.0f} s")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--scale", type=float, default=1.0)
    a = ap.parse_args()
    report = audit(scale=a.scale)
    txt = to_text(report)
    print(txt)
    if a.scale == 1.0:
        RESULT.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8",
                          newline="\n")
        RESULT.with_suffix(".txt").write_text(txt, encoding="utf-8",
                                              newline="\n")

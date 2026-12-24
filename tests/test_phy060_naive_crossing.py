"""PHY060 (explorativ): Rezepte auf synthetischen Daten mit bekanntem T_c."""
from __future__ import annotations

import math

import numpy as np
import pytest

import conftest

p60 = conftest._load("phy060_naive",
                     "261224 PHY060 naive crossing bias diagnostic v01.py")
p54 = p60._p56._p54


def test_crossing_is_exact_and_never_extrapolates():
    T = np.linspace(1.0, 1.1, 11)
    y = 2 / math.pi + 0.3 * (1.043 - T) - 2.0 * (1.043 - T) ** 3
    assert p60.crossing(T, y) == pytest.approx(1.043, abs=1e-9)
    assert math.isnan(p60.crossing(T, y + 1.0))


@pytest.mark.parametrize("c,free", [(0.0, False), (1.25, True)])
def test_hks_recovers_its_own_ansatz(c, free):
    L = np.array([32, 48, 72, 108, 160, 240.0])
    t = 0.566 + 0.4 / (np.log(L) + c) ** 2
    assert p60.hks(L, t, free) == pytest.approx(0.566, abs=1e-7)
    assert math.isnan(p60.hks(L[:2], t[:2], free))


def test_raw_crossing_overshoots_for_exact_kosterlitz_flow():
    """Der Versatz ist Physik (Log-Korrektur), kein Rauschen: exakter Fluss."""
    T = np.round(0.548 + 0.003 * np.arange(13), 4)
    rows = [{"L": L, "T": t, "seed": s, "ups_over_t": p54.helicity_over_t(
        p54.K_BKT * (1 + float(p54.flow_x(L, t, {
            "Tc": 0.566, "a": 0.76, "l0": 1.6, "q": 6.0, "r": -15.0}))),
        p54.TAU_HEX)} for L in (48, 72, 108, 160, 240) for t in T
        for s in range(3)]
    r = p60.recipes({"rows": rows}, n_boot=3)
    raw = [r[f"L{L}"][0] for L in (48, 72, 108, 160, 240)]
    assert all(a > b > 0.566 * 1.012 for a, b in zip(raw, raw[1:]))
    assert 0.566 < r["hks_b1"][0] < raw[-1]

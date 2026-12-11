#!/usr/bin/env python3
"""Pressure p = -dE/dV at the lattice constant of each force/stress run, from a third-order Birch-Murnaghan fit of the
RPA total energies E(a) (chain_energies.txt: element, a [A], E [Ha] per primitive cell)."""
import sys
import numpy as np
from scipy.optimize import curve_fit

HA_PER_A3_TO_BAR = 4.3597447222e-18 / 1e-30 / 1e5
ATOMS_PER_CUBE = {"Al": 4, "Ca": 4, "Pb": 4, "Ag": 4, "Na": 2, "Cs": 2}  # fcc / bcc, one atom per primitive cell
POINT = {"Al": 4.01, "Na": 4.10, "Cs": 5.87, "Ca": 5.36, "Pb": 4.78, "Ag": 3.99}


def birch_murnaghan(v, e0, v0, b0, b1):
    x = (v0 / v)**(2 / 3) - 1
    return e0 + 9 * v0 * b0 / 16 * (x**3 * b1 + x**2 * (6 - 4 * (v0 / v)**(2 / 3)))


data = {}
for line in open(sys.argv[1] if len(sys.argv) > 1 else "chain_energies.txt"):
    el, a, e = line.split()
    data.setdefault(el, []).append((float(a), float(e)))
for el, pts in data.items():
    a, e = np.array(sorted(pts)).T
    v = a**3 / ATOMS_PER_CUBE[el]
    p, _ = curve_fit(birch_murnaghan, v, e, p0=(e.min(), v[np.argmin(e)], 0.003, 4.0), maxfev=20000)
    rms = np.sqrt(np.mean((birch_murnaghan(v, *p) - e)**2)) * 27211.386
    vp, h = POINT[el]**3 / ATOMS_PER_CUBE[el], 1e-4
    pres = -(birch_murnaghan(vp + h, *p) - birch_murnaghan(vp - h, *p)) / (2 * h) * HA_PER_A3_TO_BAR
    a0 = (p[1] * ATOMS_PER_CUBE[el])**(1 / 3)
    print(f"{el:2s} a0 {a0:.4f} A  B0 {p[2] * HA_PER_A3_TO_BAR / 1e4:6.1f} GPa  B0' {p[3]:5.2f}  fit rms {rms:5.2f} meV"
          f"  p(a = {POINT[el]:.4f}) {pres:8.0f} bar")

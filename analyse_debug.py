#!/usr/bin/env python3
"""Finite differences of the DEBUG runs vs analytic forces and pv_virial, with Richardson extrapolation.
Usage: analyse_debug.py <dir> <system>   (reads <system>_f_<dx>.out, <system>_s_<dx>.out, steps h, 2h, 4h, ...)
Prints per component: analytic, FD(h1), FD(h2), Richardson (r^2 FD(h1) - FD(h2))/(r^2 - 1), r = h2/h1, and the difference
analytic - Richardson.
"""
import glob
import re
import sys


def forces(path):
    """{(atom, xyz): (numerical, analytical)} from the DEBUG summary table, force in Ha/bohr"""
    out = {}
    for line in open(path):
        m = re.match(r"\s*DEBUG\|\s+(\d+)\s+([xyz])\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s*$", line)
        if m:
            out[(int(m.group(1)), m.group(2))] = (float(m.group(3)), float(m.group(4)))
    return out


def virials(path):
    """numerical and analytical pv_virial (Ha)"""
    lines = open(path).read().splitlines()
    res = {}
    for i, line in enumerate(lines):
        for key in ("Numerical", "Analytical"):
            if f"DEBUG| {key} pv_virial" in line:
                res[key] = [[float(x) for x in lines[i + j].split()[1:4]] for j in (1, 2, 3)]
    return res


d, system = sys.argv[1], sys.argv[2]
fout = sorted(glob.glob(f"{d}/{system}_f_*.out"))
steps = [float(p.rsplit("_", 1)[1][:-4]) for p in fout]
fs = [forces(p) for p in fout]
if fs:
    print(f"forces (Ha/bohr) {system}, steps {steps} A: analytic | FD(h) per step | Richardson of consecutive steps"
          " (h1, h2) | analytic - Richardson")
    for key in sorted(fs[0]):
        ana = fs[0][key][1]
        num = [f[key][0] for f in fs]
        rich = [((steps[i + 1] / steps[i])**2 * num[i] - num[i + 1]) / ((steps[i + 1] / steps[i])**2 - 1)
                for i in range(len(num) - 1)]
        print(f"  atom {key[0]} {key[1]} {ana:12.8f} | " + " ".join(f"{x:12.8f}" for x in num) + " | "
              + " ".join(f"{x:12.8f}" for x in rich) + " | " + " ".join(f"{ana - x:9.1e}" for x in rich))
sout = sorted(glob.glob(f"{d}/{system}_s_*.out"))
vs = [virials(p) for p in sout]
vs = [v for v in vs if "Numerical" in v]
for n in range(len(vs) - 1):
    v1, v2 = vs[n], vs[n + 1]
    r2 = (float(sout[n + 1].rsplit("_", 1)[1][:-4]) / float(sout[n].rsplit("_", 1)[1][:-4]))**2
    rich = [[(r2 * v1["Numerical"][i][j] - v2["Numerical"][i][j]) / (r2 - 1) for j in range(3)] for i in range(3)]
    print(f"pv_virial (Ha) {system} steps {sout[n]} / {sout[n + 1]}: analytic | Richardson | analytic - Richardson")
    for i in range(3):
        print("  " + " ".join(f"{v1['Analytical'][i][j]:12.7f}" for j in range(3)) + "  |  "
              + " ".join(f"{rich[i][j]:12.7f}" for j in range(3)) + "  |  "
              + " ".join(f"{v1['Analytical'][i][j] - rich[i][j]:10.2e}" for j in range(3)))

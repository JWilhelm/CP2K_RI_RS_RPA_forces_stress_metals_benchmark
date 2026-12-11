#!/usr/bin/env python3
"""Reads all finite-difference outputs (RUN_TYPE DEBUG) and writes the table of all test cases.
Usage: python3 collect_table.py > table_all_test_cases.md   (run in the repository folder)
Forces: every folder has <case>_f_<dx>.out for two steps dx (Angstrom); stress: <case>_s_<dx>.out for two strain steps.
The finite-difference value is the Richardson extrapolation of the two central differences,
(r^2 FD(h1) - FD(h2)) / (r^2 - 1) with r = h2/h1. Listed: largest |analytic - Richardson| over all force components
(Ha/bohr) and over all components of the virial pv_virial (Ha)."""
import glob
import os
import re


def forces(path):
    """{(atom, xyz): (finite difference, analytic)} in Ha/bohr from the DEBUG summary"""
    out = {}
    for line in open(path, errors="replace"):
        m = re.match(r"\s*DEBUG\|\s+(\d+)\s+([xyz])\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s*$", line)
        if m:
            out[(int(m.group(1)), m.group(2))] = (float(m.group(3)), float(m.group(4)))
    return out


def virial(path):
    """numerical and analytical pv_virial (Ha) from the DEBUG summary"""
    lines = open(path, errors="replace").read().splitlines()
    res = {}
    for i, line in enumerate(lines):
        for key in ("Numerical", "Analytical"):
            if f"DEBUG| {key} pv_virial" in line:
                res[key] = [[float(x) for x in lines[i + j].split()[1:4]] for j in (1, 2, 3)]
    return res


def steps(folder, case, kind):
    files = glob.glob(os.path.join(folder, f"{case}_{kind}_*.out"))
    return sorted(files, key=lambda f: float(re.search(rf"_{kind}_([0-9.]+)\.out$", f).group(1)))


def richardson(v1, v2, h1, h2):
    r = h2 / h1
    return (r * r * v1 - v2) / (r * r - 1)


def step_of(path, kind):
    return float(re.search(rf"_{kind}_([0-9.]+)\.out$", path).group(1))


def force_deviation(folder, case):
    f = steps(folder, case, "f")
    if len(f) < 2:
        return None, None
    a, b = forces(f[0]), forces(f[1])
    h1, h2 = step_of(f[0], "f"), step_of(f[1], "f")
    dev = max(abs(a[k][1] - richardson(a[k][0], b[k][0], h1, h2)) for k in a)
    return dev, max(abs(v[1]) for v in a.values())


def virial_deviation(folder, case):
    s = steps(folder, case, "s")
    if len(s) < 2:
        return None, None
    a, b = virial(s[0]), virial(s[1])
    h1, h2 = step_of(s[0], "s"), step_of(s[1], "s")
    dev = max(abs(a["Analytical"][i][j] - richardson(a["Numerical"][i][j], b["Numerical"][i][j], h1, h2))
              for i in range(3) for j in range(3))
    return dev, max(abs(x) for row in a["Analytical"] for x in row)


def fmt(x):
    return "–" if x is None else f"{x:.1e}"


print("# Table of all test cases\n")
print("Largest deviation of the analytic forces (Ha/bohr) and virial (Ha) from finite differences (Richardson")
print("extrapolation of two steps), with the largest analytic force and virial component for scale. "
      "'–': not computed.\n")
print("| folder | largest deviation force | largest force | largest deviation virial | largest virial |")
print("|---|---|---|---|---|")
for folder in sorted(glob.glob("finite_differences/*")) + sorted(glob.glob("regression_tests/tikhonov_*")):
    cases = sorted({re.sub(r"_[fs]_[0-9.]+\.out$", "", os.path.basename(p))
                    for p in glob.glob(os.path.join(folder, "*_[fs]_*.out"))})
    for case in cases:
        df, f = force_deviation(folder, case)
        dv, v = virial_deviation(folder, case)
        name = folder if len(cases) == 1 else f"{folder} ({case})"
        print(f"| {name} | {fmt(df)} | {fmt(f)} | {fmt(dv)} | {fmt(v)} |")

print("\n# Pressure against the equation of state\n")
print("Analytic pressure 1/3 Tr(stress) against -dE/dV of a Birch-Murnaghan fit of the RPA energies E(a) in")
print("`pressure_vs_equation_of_state/chain_energies.txt` (`pressure_vs_equation_of_state/pressure_from_chain.py`).\n")
print("| metal | output | analytic 1/3 Tr (bar) |")
print("|---|---|---|")
outs = sorted(glob.glob("pressure_vs_equation_of_state/*/*_force_stress_*.out")) + \
    ["scaling_1_vs_4_nodes/1_node/Al_prod_force_stress.out", "scaling_1_vs_4_nodes/4_nodes/Al_prod_force_stress.out"]
for out in outs:
    tr = [line.split()[-1] for line in open(out, errors="replace") if "STRESS| 1/3 Trace" in line]
    print(f"| {os.path.basename(out).split('_')[0]} | `{out}` | {float(tr[-1]):.0f} |" if tr else f"| {out} | no stress |")

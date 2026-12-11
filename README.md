# RI-RS RPA forces and stress tensor for metals in CP2K: benchmark against finite differences

This repository contains all inputs, outputs and scripts of the benchmark for the CP2K pull request "RI-RS RPA with k-points: forces and stress tensor for metals (Fermi-Dirac smearing)".

## What is tested

The analytic forces and the analytic stress tensor of the RPA total energy with k-points (`&WF_CORRELATION&RI_RS_RPA`) are computed for metals, where the SCF uses Fermi-Dirac smearing and the orbitals are partially occupied. They are checked in two ways:

- against finite differences of the RPA total energy (`RUN_TYPE DEBUG`) in small cells,
- against the equation of state: the pressure from the stress tensor (one third of its trace) is compared with −dE/dV of a fit of RPA total energies E(a), with production settings.

The current CP2K master stops for all these inputs with "RI_RS_RPA forces and stress are not implemented with smearing" (outputs in `regression_tests/current_master/`).

## Test set for finite differences

- Al₂ (3x3x3 k-mesh, 4x4x4 k-mesh, and the ideal fcc positions, where bands are degenerate), Na₂, Mg₂, Cu₂, Pb₂, Fe₂ (spin-polarised, UKS with multiplicity 5) and H₃.
- Geometry: cells with two atoms (H₃: three atoms); the atoms are moved away from the lattice sites and the cell is distorted, so that forces and stress are far from zero.
- Method: PBE SCF with Fermi-Dirac smearing (3000 K; H₃ 5000 K), GTH-PBE pseudopotentials, DZVP-MOLOPT-SR-GTH, plane-wave cutoff 500 Ry, 3x3x3 k-mesh, RI-RS RPA with `RI_AO_RATIO 3`, `RS_AO_RATIO 8`, `TIKHONOV 1.0E-6`, `REGULARIZATION_RI 1.0E-6` and 12 time and frequency points.
- Every system is computed with two displacements (0.002 and 0.005 Å) and two strains (0.005 and 0.010). The finite-difference value is the Richardson extrapolation of the two central differences.
- Mg₂ is also computed with a cutoff of 1200 Ry, with `RI_AO_RATIO 5`, with `RS_AO_RATIO 12`, at 1000 K, and with plain PBE at 500, 1200 and 2400 Ry (see "Mg₂ at 500 Ry" below).

## Folders and files

| Path | Content |
|---|---|
| `finite_differences/` | one folder for every test case with the inputs and outputs of the two displacements (`<name>_f_<step>`) and the two strains (`<name>_s_<step>`) |
| `finite_differences/h3_pull_request_binary/` | H₃ computed again with the binary of the pull request |
| `regression_tests/this_pull_request/` | outputs of the two new regression tests with the pull request |
| `regression_tests/current_master/` | inputs and outputs of the two new regression tests with the current CP2K master (both stop) |
| `regression_tests/tikhonov_1e-6/`, `tikhonov_1e-8*/` | finite-difference tests of the input of the regression tests with `TIKHONOV 1.0E-6` and `1.0E-8` |
| `pressure_vs_equation_of_state/` | force and stress runs of Na, Cs, Ca, Pb and Ag with production settings, the RPA energies E(a) (`chain_energies.txt`), the fit script `pressure_from_chain.py` and its result `eos_pressures.txt` |
| `scaling_1_vs_4_nodes/` | force and stress run of fcc Al with production settings on 1 and on 4 nodes, with the memory over time (`memory.log`) |
| `analyse_debug.py` | prints all force and virial components of one test case: analytic, finite differences of both steps, Richardson extrapolation |
| `collect_table.py` | reads all outputs and writes `table_all_test_cases.md` |
| `table_all_test_cases.md` | table of all test cases: largest deviation of the forces (Ha/bohr) and of the virial (Ha) from finite differences, and the analytic pressures |

The table is made with `python3 collect_table.py > table_all_test_cases.md` in the repository folder. The components of one test case are printed with `python3 analyse_debug.py finite_differences/cu2 cu2`.

## Result

Forces and stress agree with finite differences for all systems. Largest deviation over all components:

| | forces (Ha/bohr) | virial (Ha) |
|---|---|---|
| Al₂, 3x3x3 | 8.1e-9 | 3.6e-8 |
| Al₂, 4x4x4 | 6.7e-9 | 1.1e-7 |
| Al₂, ideal fcc positions | 1.2e-8 | 3.2e-8 |
| H₃ | 3.4e-8 | 5.3e-8 |
| Pb₂ | 1.1e-8 | 2.1e-7 |
| Cu₂ | 4.4e-7 | 2.2e-6 |
| Fe₂, spin-polarised | 4.4e-7 | 2.2e-6 |
| Na₂ | 4.6e-6 | 1.3e-6 |
| Mg₂, 1200 Ry | 1.8e-7 | 4.9e-7 |

For Na₂ the deviation is the error of the finite differences: there the two displacement steps differ from each other more than for the other systems.

Example, Cu₂ (Fermi-Dirac smearing at 3000 K, 3x3x3 k-mesh), force on atom 2 in Ha/bohr:

| | finite differences | current CP2K master | pull request |
|---|---|---|---|
| x | -0.45305750 | stops | -0.45305794 |
| y | 0.48048644 | stops | 0.48048671 |
| z | 0.06294566 | stops | 0.06294572 |

## Mg₂ at 500 Ry

With the cutoff of 500 Ry of the other systems, the forces of Mg₂ deviate from finite differences by 4.5e-5 Ha/bohr and the virial by 6.8e-4 Ha. The cause is the plane-wave cutoff and not the RPA part: the pseudopotential of Mg includes the 2s and 2p electrons, and plain PBE without RPA deviates at 500 Ry even more.

| Mg₂ | largest deviation of the forces (Ha/bohr) |
|---|---|
| PBE, 500 Ry | 3.2e-4 |
| PBE, 1200 Ry | 1.1e-7 |
| PBE, 2400 Ry | 9.0e-9 |
| RPA, 500 Ry | 4.5e-5 |
| RPA, 500 Ry, `RI_AO_RATIO 5` | 4.3e-5 |
| RPA, 500 Ry, `RS_AO_RATIO 12` | 4.8e-5 |
| RPA, 500 Ry, 1000 K | 1.8e-4 |
| RPA, 1200 Ry | 1.8e-7 |

A larger RI basis or a larger RI-RS grid does not reduce the deviation at 500 Ry; the cutoff of 1200 Ry does.

## Pressure against the equation of state

Six metals with production settings: QZ-RPA basis sets, GTH-HF pseudopotentials, cutoff 2400 Ry, `RI_AO_RATIO 5`, `RS_AO_RATIO 16`, Fermi-Dirac smearing at 1000 K, 12x12x12 k-mesh. −dE/dV comes from a Birch–Murnaghan fit of seven to nine RPA total energies E(a).

| metal | a (Å) | pressure from the stress tensor (bar) | −dE/dV (bar) |
|---|---|---|---|
| Cs | 5.87 | 1270 | 1270 |
| Al | 4.01 | 2323 | 2318 |
| Na | 4.10 | 4016 | 4042 |
| Ca | 5.36 | 15372 | 15371 |
| Ag | 3.99 | 80846 | 80944 |
| Pb | 4.78 | 88265 | 87919 |

The two pressures agree within 0.64 % for all six metals.

The Al run is the one in `scaling_1_vs_4_nodes/1_node/`. On 4 nodes the optimisation of the RI-RS grid ends in a different minimum (total energy 7.6e-6 Ha higher), and the pressure is 2455 bar.

## Input of the regression tests 18 and 19

The two new regression tests (metallic H₃ at 5000 K, forces and stress) use `TIKHONOV 1.0E-6`. With `TIKHONOV 1.0E-8`, as in the spin-polarised tests 12 and 13, the analytic forces and virial of this metallic input scatter from run to run by up to 6e-6 Ha/bohr and 4e-5 Ha, while the finite-difference energies are stable. This is also so with tighter thresholds, with 12 time points, at 1000 K and with one OpenMP thread (folders `tikhonov_1e-8*`). With `TIKHONOV 1.0E-6` the forces agree with finite differences within 3.7e-8 Ha/bohr and the virial within 1.3e-7 Ha.

## Which binary computed what

Most finite-difference runs were computed with the same force code before it was moved onto the current CP2K master. H₃ was computed again with the binary of the pull request (`finite_differences/h3_pull_request_binary/`) and gives the same agreement (3.4e-8 Ha/bohr, 4.2e-8 Ha). All finite-difference runs are queued again with the binary of the pull request; their outputs will be added here.

## Runs that ran out of memory

Cu₂ and Fe₂ were first started four runs on one node and ran out of memory, because the RI-RS code sizes its buffers from the free memory of the node. They were repeated with one run on one node; these are the runs in `finite_differences/cu2/` and `finite_differences/fe2/`.

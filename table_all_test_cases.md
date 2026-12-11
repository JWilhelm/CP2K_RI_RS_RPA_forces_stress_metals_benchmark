# Table of all test cases

Largest deviation of the analytic forces (Ha/bohr) and virial (Ha) from finite differences (Richardson
extrapolation of two steps), with the largest analytic force and virial component for scale. '–': not computed.

| folder | largest deviation force | largest force | largest deviation virial | largest virial |
|---|---|---|---|---|
| finite_differences/al2_k3 | 8.1e-09 | 9.7e-04 | 3.6e-08 | 1.1e-01 |
| finite_differences/al2_k4 | 6.7e-09 | 4.6e-04 | 1.1e-07 | 5.0e-02 |
| finite_differences/al2sym | 1.2e-08 | 0.0e+00 | 3.2e-08 | 1.0e-01 |
| finite_differences/cu2 | 4.4e-07 | 4.8e-01 | 2.2e-06 | 5.3e+00 |
| finite_differences/fe2 | 4.4e-07 | 1.6e-02 | 2.2e-06 | 1.5e-01 |
| finite_differences/h3 | 3.4e-08 | 4.0e-02 | 5.3e-08 | 8.6e-02 |
| finite_differences/h3_pull_request_binary | 3.4e-08 | 4.0e-02 | 4.2e-08 | 8.5e-02 |
| finite_differences/mg2 | 4.5e-05 | 5.2e-02 | 6.8e-04 | 2.0e-01 |
| finite_differences/mg2_c1200 | 1.8e-07 | 7.0e-04 | 4.9e-07 | 1.8e-01 |
| finite_differences/mg2_pbe | 3.2e-04 | 2.3e-02 | – | – |
| finite_differences/mg2_pbe_c1200 | 1.1e-07 | 5.2e-03 | – | – |
| finite_differences/mg2_pbe_c2400 | 9.0e-09 | 6.1e-04 | – | – |
| finite_differences/mg2_ri5 | 4.3e-05 | 5.3e-02 | – | – |
| finite_differences/mg2_rs12 | 4.8e-05 | 5.3e-02 | – | – |
| finite_differences/mg2_t1000 | 1.8e-04 | 5.5e-02 | – | – |
| finite_differences/na2 | 4.6e-06 | 5.6e-03 | 1.3e-06 | 3.8e-02 |
| finite_differences/pb2 | 1.1e-08 | 9.6e-02 | 2.1e-07 | 2.7e+00 |
| regression_tests/tikhonov_1e-6 | 3.7e-08 | 4.1e-02 | 1.3e-07 | 8.2e-02 |
| regression_tests/tikhonov_1e-8 | 6.1e-06 | 4.1e-02 | 2.6e-05 | 8.2e-02 |
| regression_tests/tikhonov_1e-8_nt12 | 5.2e-06 | 4.1e-02 | 2.0e-05 | 8.2e-02 |
| regression_tests/tikhonov_1e-8_omp1 | 4.5e-06 | 4.1e-02 | 4.3e-05 | 8.2e-02 |
| regression_tests/tikhonov_1e-8_t1000 | 4.6e-06 | 3.3e-02 | 2.2e-05 | 5.4e-02 |
| regression_tests/tikhonov_1e-8_tight_eps | 3.1e-06 | 4.1e-02 | 4.2e-05 | 8.2e-02 |

# Pressure against the equation of state

Analytic pressure 1/3 Tr(stress) against -dE/dV of a Birch-Murnaghan fit of the RPA energies E(a) in
`pressure_vs_equation_of_state/chain_energies.txt` (`pressure_vs_equation_of_state/pressure_from_chain.py`).

| metal | output | analytic 1/3 Tr (bar) |
|---|---|---|
| Ag | `pressure_vs_equation_of_state/Ag/Ag_force_stress_a3.9900.out` | 80846 |
| Ca | `pressure_vs_equation_of_state/Ca/Ca_force_stress_a5.3600.out` | 15372 |
| Cs | `pressure_vs_equation_of_state/Cs/Cs_force_stress_a5.8700.out` | 1270 |
| Na | `pressure_vs_equation_of_state/Na/Na_force_stress_a4.1000.out` | 4016 |
| Pb | `pressure_vs_equation_of_state/Pb/Pb_force_stress_a4.7800.out` | 88265 |
| Al | `scaling_1_vs_4_nodes/1_node/Al_prod_force_stress.out` | 2323 |
| Al | `scaling_1_vs_4_nodes/4_nodes/Al_prod_force_stress.out` | 2455 |

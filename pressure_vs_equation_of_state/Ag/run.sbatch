#!/bin/bash
#SBATCH -N 1 --ntasks-per-node=12 --cpus-per-task=16 --exclusive --mem=0 -t 16:00:00 -p normal -A hpc-prf-dyncrys --qos=nhr_high_normal --no-requeue
# 0241 pressure check Ag a 3.9900 (fresh grid), RPA E + forces + stress, runtime_m5
module load chem CP2K/2026.2-foss-2025b-cpu >/dev/null 2>&1
B=/scratch/hpc-prf-metdyn/eprop2d1_Jan/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp
RT=$B/0000_build_otus_metal_forces/runtime_m5
export CP2K_DATA_DIR=$B/0000_build_otus_metal_forces/source_m1/data OMP_NUM_THREADS=16 OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
export LD_LIBRARY_PATH=$RT:$B/0000_build_otus_forces/libint_install/lib:$LD_LIBRARY_PATH
( while true; do echo "$(date +%H:%M:%S) $(free -g | awk '/Mem:/{print $3}') GB used"; sleep 60; done ) > memory.log &
srun -n 12 -c 16 --cpu-bind=cores $(ls $RT/cp2k.* | head -1) -i Ag_force_stress_a3.9900.inp -o Ag_force_stress_a3.9900.out > Ag_force_stress_a3.9900.log 2>&1
date

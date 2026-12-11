#!/bin/bash
#SBATCH -N 4 --ntasks-per-node=12 --cpus-per-task=16 --exclusive --mem=0 -t 04:00:00 -p normal -A hpc-prf-dyncrys --qos=nhr_high_normal --no-requeue
# 0241 production-size test, 4-node scaling: fcc Al, QZ-RPA, 12x12x12, 1000 K, RPA energy + forces + stress (runtime_m5). Memory sampled every 60 s.
module load chem CP2K/2026.2-foss-2025b-cpu >/dev/null 2>&1
B=/scratch/hpc-prf-metdyn/eprop2d1_Jan/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp
RT=$B/0000_build_otus_metal_forces/runtime_m5
export CP2K_DATA_DIR=$B/0000_build_otus_metal_forces/source_m1/data OMP_NUM_THREADS=16 OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
export LD_LIBRARY_PATH=$RT:$B/0000_build_otus_forces/libint_install/lib:$LD_LIBRARY_PATH
( while true; do echo "$(date +%H:%M:%S) $(free -g | awk '/Mem:/{print $3}') GB used"; sleep 60; done ) > memory.log &
srun -n 48 -c 16 --cpu-bind=cores $(ls $RT/cp2k.* | head -1) -i Al_prod_force_stress.inp -o Al_prod_force_stress.out > Al_prod_force_stress.log 2>&1
date

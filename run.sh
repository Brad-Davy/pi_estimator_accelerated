#!/bin/bash
#SBATCH --job-name=python_test
#SBATCH --output=python_test.out
#SBATCH --error=python_test.err
#SBATCH --time=01:00:00
#SBATCH --partition=htc-m-maz
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1

# Run a Python command
mpirun -n $SLURM_NTASKS python3 main.py $iterations

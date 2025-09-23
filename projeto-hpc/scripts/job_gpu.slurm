#!/bin/bash
# scripts/job_cpu.slurm
#SBATCH --job-name=dicom_processor
#SBATCH --output=../results/job_%j.out
#SBATCH --error=../results/job_%j.err
#SBATCH --time=00:30:00
#SBATCH --ntasks=8
#SBATCH --cpus-per-task=2
#SBATCH --mem=4G

module load openmpi/4.1.1 python/3.8

echo "Starting at $(date)"
srun python3 ../src/main_mpi.py
echo "Finished at $(date)"
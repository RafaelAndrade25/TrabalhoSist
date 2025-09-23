#!/bin/bash
echo "=== Running Local Tests ==="

# Gerar dados de teste
python3 ../data_sample/generate_sample.py


echo "1. Serial version:"
python3 ../src/serial_pipeline.py


echo "2. MPI version:"
mpiexec -n 2 python3 ../src/main_mpi.py


echo "3. OpenMP version:"
../bin/main_omp
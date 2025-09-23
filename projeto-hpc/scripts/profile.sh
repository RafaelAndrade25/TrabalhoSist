#!/bin/bash
# scripts/profile.sh
echo "=== Profiling ==="

# Tempo de execução serial
time python3 ../src/serial_pipeline.py

# Perfil MPI com diferentes números de processos
for procs in 1 2 4 8; do
    echo "Testing with $procs processes:"
    mpiexec -n $procs python3 ../src/main_mpi.py
done

# Análise de uso de memória
/usr/bin/time -v python3 ../src/serial_pipeline.py
# src/main_mpi.py
from mpi4py import MPI
import os
import time
import numpy as np
from utils import process_single_dicom


def mpi_pipeline(input_dir="data_sample"):
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    if rank == 0:
        # Mestre: lista arquivos e distribui
        files = [f for f in os.listdir(input_dir) if f.endswith('.dcm')]
        chunks = np.array_split(files, size)
    else:
        chunks = None

    # Distribuir chunks para todos os processos
    local_files = comm.scatter(chunks, root=0)

    # Processamento local
    t0 = time.time()
    local_stats = []
    for file in local_files:
        filepath = os.path.join(input_dir, file)
        stats = process_single_dicom(filepath)
        local_stats.append(stats)
    t1 = time.time()

    # Coletar resultados
    all_stats = comm.gather(local_stats, root=0)

    if rank == 0:
        # Consolidar estatísticas
        flat_stats = [item for sublist in all_stats for item in sublist]
        total_time = t1 - t0
        print(f"MPI Result: {len(flat_stats)} files in {total_time:.2f}s using {size} processes")
        return flat_stats
# src/serial_pipeline.py
import os
import time
import json
from utils import process_single_dicom, generate_sample_dicom


def serial_pipeline(input_dir: str = "data_sample", output_file: str = None) -> dict:

    # Verificar se existem arquivos DICOM
    if not os.path.exists(input_dir):
        print(f"Directory {input_dir} not found. Generating sample data...")
        generate_sample_dicom(output_dir=input_dir, num_files=5)

    dicom_files = [f for f in os.listdir(input_dir) if f.endswith('.dcm')]

    if not dicom_files:
        print("No DICOM files found. Generating sample data...")
        generate_sample_dicom(output_dir=input_dir, num_files=5)
        dicom_files = [f for f in os.listdir(input_dir) if f.endswith('.dcm')]

    print(f"Found {len(dicom_files)} DICOM files")

    # Processamento serial
    results = {
        'total_files': len(dicom_files),
        'successful_processing': 0,
        'failed_processing': 0,
        'total_processing_time': 0,
        'files': []
    }

    start_time = time.time()

    for filename in dicom_files:
        filepath = os.path.join(input_dir, filename)
        print(f"Processing: {filename}")

        result = process_single_dicom(filepath)
        results['files'].append(result)

        if result['success']:
            results['successful_processing'] += 1
            results['total_processing_time'] += result['processing_time']
            print(f"  ✓ Success ({result['processing_time']:.3f}s)")
        else:
            results['failed_processing'] += 1
            print(f"  ✗ Failed: {result['error']}")

    results['pipeline_total_time'] = time.time() - start_time
    results['average_time_per_file'] = (
        results['total_processing_time'] / results['successful_processing']
        if results['successful_processing'] > 0 else 0
    )

    # Salvar resultados se especificado
    if output_file:
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"Results saved to: {output_file}")

    # Relatório resumido
    print("\n" + "=" * 50)
    print("SERIAL PIPELINE RESULTS")
    print("=" * 50)
    print(f"Total files processed: {results['total_files']}")
    print(f"Successful: {results['successful_processing']}")
    print(f"Failed: {results['failed_processing']}")
    print(f"Total processing time: {results['pipeline_total_time']:.3f}s")
    print(f"Average time per file: {results['average_time_per_file']:.3f}s")
    print("=" * 50)

    return results


if __name__ == "__main__":
    # Executar pipeline serial quando rodado diretamente
    serial_pipeline()
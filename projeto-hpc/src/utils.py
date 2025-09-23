# src/utils.py
import pydicom
import numpy as np
import os
from typing import Dict, Any


def anonymize_dicom(dataset: pydicom.Dataset) -> pydicom.Dataset:

    # Lista de tags sensíveis para remover/anonymizar
    anonymization_rules = {
        'PatientName': 'Anonymous',
        'PatientID': '000000',
        'PatientBirthDate': '',
        'PatientSex': '',
        'PatientAge': '',
        'InstitutionName': 'Anonymous Hospital',
        'ReferringPhysicianName': 'Anonymous Doctor',
        'StudyDescription': '',
        'SeriesDescription': '',
        'PhysiciansOfRecord': '',
        'PerformingPhysicianName': '',
    }

    # Aplicar regras de anonimização
    for tag, replacement in anonymization_rules.items():
        if hasattr(dataset, tag):
            if replacement:
                setattr(dataset, tag, replacement)
            else:
                # Remove o atributo se replacement for string vazia
                try:
                    delattr(dataset, tag)
                except AttributeError:
                    pass

    return dataset


def compress_dicom(dataset: pydicom.Dataset, compression_level: int = 5) -> pydicom.Dataset:

    # Em uma implementação real, aqui seria aplicada compressão real
    # Esta é uma versão simplificada que apenas adiciona metadados
    dataset.CompressionLevel = compression_level
    dataset.LossyImageCompression = "01"  # Simula compressão com perdas
    dataset.LossyImageCompressionRatio = 1.0 + (compression_level * 0.1)

    return dataset


def calculate_statistics(dataset: pydicom.Dataset) -> Dict[str, Any]:

    stats = {
        'file_size': 0,
        'image_dimensions': (0, 0),
        'pixel_stats': {},
        'modality': getattr(dataset, 'Modality', 'Unknown'),
        'study_date': getattr(dataset, 'StudyDate', 'Unknown')
    }

    try:
        # Estatísticas de arquivo
        if hasattr(dataset, 'filename'):
            if os.path.exists(dataset.filename):
                stats['file_size'] = os.path.getsize(dataset.filename)

        # Estatísticas da imagem
        if hasattr(dataset, 'PixelData'):
            pixel_array = dataset.pixel_array

            stats['image_dimensions'] = pixel_array.shape
            stats['pixel_stats'] = {
                'min': float(np.min(pixel_array)),
                'max': float(np.max(pixel_array)),
                'mean': float(np.mean(pixel_array)),
                'std': float(np.std(pixel_array)),
                'median': float(np.median(pixel_array)),
                'dtype': str(pixel_array.dtype)
            }

            # Histograma básico (primeiros 10 bins para não ser muito pesado)
            hist, bins = np.histogram(pixel_array, bins=10)
            stats['histogram'] = {
                'counts': hist.tolist(),
                'bins': bins.tolist()
            }

    except Exception as e:
        stats['error'] = f"Error calculating statistics: {str(e)}"

    return stats


def process_single_dicom(filepath: str, compression_level: int = 5) -> Dict[str, Any]:

    result = {
        'filepath': filepath,
        'success': False,
        'error': None,
        'processing_time': 0,
        'original_size': 0,
        'anonymized': False,
        'compressed': False,
        'statistics': {}
    }

    try:
        import time
        start_time = time.time()

        # 1. Ler arquivo DICOM
        dataset = pydicom.dcmread(filepath)
        result['original_size'] = os.path.getsize(filepath)

        # 2. Anonimização
        dataset = anonymize_dicom(dataset)
        result['anonymized'] = True

        # 3. Compressão (simulada)
        dataset = compress_dicom(dataset, compression_level)
        result['compressed'] = True

        # 4. Cálculo de estatísticas
        result['statistics'] = calculate_statistics(dataset)

        # 5. Tempo de processamento
        result['processing_time'] = time.time() - start_time
        result['success'] = True

    except Exception as e:
        result['error'] = f"Error processing {filepath}: {str(e)}"
        result['success'] = False

    return result


def generate_sample_dicom(output_dir: str = "data_sample", num_files: int = 10):
    """
    Gera arquivos DICOM sintéticos para teste (VERSÃO CORRIGIDA)
    """
    import pydicom
    from pydicom.dataset import FileDataset, FileMetaDataset
    from pydicom.uid import ExplicitVRLittleEndian
    import numpy as np
    import os

    os.makedirs(output_dir, exist_ok=True)

    for i in range(num_files):
        try:
            # Criar imagem sintética (128x128 pixels)
            pixel_data = np.random.randint(0, 256, (128, 128), dtype=np.uint8)

            # Criar File Meta Information (OBRIGATÓRIO)
            file_meta = FileMetaDataset()
            file_meta.MediaStorageSOPClassUID = '1.2.840.10008.5.1.4.1.1.2'  # CT Image Storage
            file_meta.MediaStorageSOPInstanceUID = f"1.2.3.4.5.{i}"  # UID único
            file_meta.TransferSyntaxUID = ExplicitVRLittleEndian  # Syntax de transferência
            file_meta.ImplementationClassUID = "1.2.3.4.5.6"  # UID da implementação

            # Criar dataset principal
            filename = os.path.join(output_dir, f"sample_{i:03d}.dcm")
            ds = FileDataset(filename, {}, file_meta=file_meta, preamble=b"\0" * 128)

            # Metadados obrigatórios
            ds.SOPClassUID = file_meta.MediaStorageSOPClassUID
            ds.SOPInstanceUID = file_meta.MediaStorageSOPInstanceUID
            ds.StudyInstanceUID = f"1.2.3.4.5.7.{i}"  # UID único do estudo
            ds.SeriesInstanceUID = f"1.2.3.4.5.8.{i}"  # UID único da série

            # Metadados básicos do paciente (serão anonimizados depois)
            ds.PatientName = f"Test^Patient_{i}"
            ds.PatientID = f"12345{i:03d}"
            ds.StudyDate = "20240101"
            ds.Modality = "CT"
            ds.StudyDescription = f"Sample Study {i}"
            ds.SeriesDescription = f"Sample Series {i}"

            # Dados da imagem
            ds.Rows, ds.Columns = pixel_data.shape
            ds.SamplesPerPixel = 1
            ds.BitsAllocated = 8
            ds.BitsStored = 8
            ds.HighBit = 7
            ds.PixelRepresentation = 0
            ds.PhotometricInterpretation = "MONOCHROME2"
            ds.PixelData = pixel_data.tobytes()

            # Salvar arquivo corretamente
            ds.save_as(filename, write_like_original=False)
            print(f"Generated valid DICOM: {filename}")

        except Exception as e:
            print(f"Error generating sample {i}: {e}")


# ATUALIZAR também a função process_single_dicom para usar force=True
def process_single_dicom(filepath: str, compression_level: int = 5) -> Dict[str, Any]:
    """
    Processa um único arquivo DICOM através do pipeline completo (VERSÃO CORRIGIDA)
    """
    result = {
        'filepath': filepath,
        'success': False,
        'error': None,
        'processing_time': 0,
        'original_size': 0,
        'anonymized': False,
        'compressed': False,
        'statistics': {}
    }

    try:
        import time
        start_time = time.time()

        # 1. Ler arquivo DICOM COM force=True para arquivos sem cabeçalho completo
        dataset = pydicom.dcmread(filepath, force=True)
        result['original_size'] = os.path.getsize(filepath)

        # 2. Anonimização
        dataset = anonymize_dicom(dataset)
        result['anonymized'] = True

        # 3. Compressão (simulada)
        dataset = compress_dicom(dataset, compression_level)
        result['compressed'] = True

        # 4. Cálculo de estatísticas
        result['statistics'] = calculate_statistics(dataset)

        # 5. Tempo de processamento
        result['processing_time'] = time.time() - start_time
        result['success'] = True

    except Exception as e:
        result['error'] = f"Error processing {filepath}: {str(e)}"
        result['success'] = False

    return result


# Teste do módulo
if __name__ == "__main__":
    # Gerar alguns arquivos de exemplo se executado diretamente
    generate_sample_dicom(num_files=3)
    print("Utils module ready!")
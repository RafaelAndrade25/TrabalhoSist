import pydicom
from pydicom.dataset import FileDataset, FileMetaDataset
import numpy as np
import os


def generate_sample_dicom(output_dir="data_sample", num_files=10):
    os.makedirs(output_dir, exist_ok=True)

    for i in range(num_files):

        pixel_data = np.random.randint(0, 256, (128, 128), dtype=np.uint8)

        ds = FileDataset(f"sample_{i}.dcm", {}, file_meta=FileMetaDataset())
        ds.PatientName = "Test^Patient"
        ds.PatientID = f"12345{i}"
        ds.PixelData = pixel_data.tobytes()
        ds.Rows, ds.Columns = pixel_data.shape
        ds.SamplesPerPixel = 1
        ds.PhotometricInterpretation = "MONOCHROME2"

        ds.save_as(os.path.join(output_dir, f"sample_{i}.dcm"))
import pydicom
import numpy as np
from PIL import Image


def save_preview(dicom_file, png_file):

    ds = pydicom.dcmread(dicom_file)

    img = ds.pixel_array.astype(np.float32)

    img -= img.min()

    if img.max() > 0:
        img /= img.max()

    img *= 255

    Image.fromarray(img.astype(np.uint8)).save(png_file)

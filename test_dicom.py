import pydicom
import numpy as np
from PIL import Image

dicom_file = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images/1.2.840.113619.2.416.1332368965004629349769730682955262789.185.dcm"

print("Loading:", dicom_file)

ds = pydicom.dcmread(dicom_file)

print("Patient :", getattr(ds, "PatientName", "Unknown"))
print("Study   :", getattr(ds, "StudyDescription", "Unknown"))
print("Series  :", getattr(ds, "SeriesDescription", "Unknown"))
print("Size    :", ds.Rows, "x", ds.Columns)

img = ds.pixel_array.astype(np.float32)

img -= img.min()

if img.max() > 0:
    img /= img.max()

img *= 255

Image.fromarray(img.astype(np.uint8)).save("preview.png")

print("Preview saved as preview.png")

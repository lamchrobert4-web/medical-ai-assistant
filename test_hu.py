from models.volume import load_volume
import pydicom
import numpy as np


folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"


volume = load_volume(folder, uid)


# Read first slice metadata
from models.volume import load_series

files = load_series(folder, uid)

ds = pydicom.dcmread(files[0])


slope = float(getattr(ds, "RescaleSlope", 1))
intercept = float(getattr(ds, "RescaleIntercept", 0))


hu = volume * slope + intercept


print()
print("HU conversion")
print("----------------")
print("Volume shape :", volume.shape)
print("Slope        :", slope)
print("Intercept    :", intercept)
print("Min HU       :", hu.min())
print("Max HU       :", hu.max())


bone = np.sum(hu > 300)

print()
print("Pixels above 300 HU:", bone)

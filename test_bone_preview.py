from models.volume import load_volume
import numpy as np
from PIL import Image


folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"


volume = load_volume(folder, uid)

# HU conversion
hu = volume - 1024

# choose middle slice
slice_number = volume.shape[0] // 2

image = hu[slice_number]

# bone only
bone = image > 300


# save CT slice
ct = np.clip((image + 1000) / 2000 * 255, 0, 255)
ct = ct.astype(np.uint8)

Image.fromarray(ct).save("ct_slice.png")


# save bone mask
mask = (bone * 255).astype(np.uint8)

Image.fromarray(mask).save("bone_mask.png")


print("Saved:")
print(" - ct_slice.png")
print(" - bone_mask.png")

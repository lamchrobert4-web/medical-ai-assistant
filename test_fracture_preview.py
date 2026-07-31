from models.volume import load_volume
from models.fracture import analyse

import numpy as np
from PIL import Image


folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"


# Load CT
volume = load_volume(folder, uid)

# Convert to HU
hu = volume - 1024


# Run fracture analysis
result = analyse(hu)


slice_number = result["suspicious_slice"]


print()
print("Saving fracture candidate slice")
print("--------------------------------")
print("Slice:", slice_number)


image = hu[slice_number]


# CT preview
ct = np.clip(
    (image + 1000) / 2000 * 255,
    0,
    255
)

ct = ct.astype(np.uint8)

Image.fromarray(ct).save(
    "fracture_candidate_ct.png"
)



# Bone mask preview

bone = image > 300

mask = (bone * 255).astype(np.uint8)

Image.fromarray(mask).save(
    "fracture_candidate_bone.png"
)


print()
print("Saved:")
print(" - fracture_candidate_ct.png")
print(" - fracture_candidate_bone.png")

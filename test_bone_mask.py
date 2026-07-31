from models.volume import load_volume
import numpy as np


folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"


volume = load_volume(folder, uid)


# Convert to HU
hu = volume - 1024


# Bone threshold
bone_mask = hu > 300


print()
print("Bone Mask")
print("----------------")
print("Volume shape :", bone_mask.shape)
print("Bone voxels  :", np.sum(bone_mask))
print("Percentage   :", 
      round(np.sum(bone_mask) / bone_mask.size * 100, 2),
      "%")

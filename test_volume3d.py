from models.volume import load_volume

folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"

volume = load_volume(folder, uid)

print()
print("3D Volume loaded")
print("----------------")
print("Shape:", volume.shape)
print("Data type:", volume.dtype)
print("Minimum:", volume.min())
print("Maximum:", volume.max())

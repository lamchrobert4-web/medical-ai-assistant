from models.volume import load_volume
from models.fracture import analyse


folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"


uid = (
"1.2.840.113619.2.416."
"283253592278327218210915085863530477591"
)



print("Loading volume...")


volume = load_volume(
    folder,
    uid
)


volume = volume.astype("float32")

volume = volume - 1024



result = analyse(volume)



print()

print("Fracture Result")
print("----------------")


for k,v in result.items():

    print(
        k,
        ":",
        v
    )

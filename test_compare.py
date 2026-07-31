from models.volume import load_volume
from models.preprocess import preprocess
from models.registration import register
from models.compare import compare_regions
from models import localisation


OLD_CT = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/3/Images"

NEW_CT = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"



print("Loading 2014 CT...")
old = load_volume(OLD_CT)


print("Loading current CT...")
new = load_volume(NEW_CT)



print("Preprocessing...")

old = preprocess(old)
new = preprocess(new)



print("Registering...")

old_registered = register(
    old,
    new
)


print(
    "Registered:",
    old_registered.shape
)



print("Creating regions...")


old_regions = {

    "humerus":
        localisation.crop_humerus(
            old_registered
        )

}


new_regions = {

    "humerus":
        localisation.crop_humerus(
            new
        )

}



print(
    "Old humerus:",
    old_regions["humerus"].shape
)

print(
    "New humerus:",
    new_regions["humerus"].shape
)



print("Comparing regions...")


result = compare_regions(
    old_regions,
    new_regions
)



print()

print(result)

import os
import pydicom


ROOT = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED"



def get_first_dicom(folder):

    for root, dirs, files in os.walk(folder):

        for f in files:

            if f.lower().endswith(".dcm"):

                return os.path.join(
                    root,
                    f
                )

    return None



studies = []


for name in sorted(os.listdir(ROOT)):

    path = os.path.join(
        ROOT,
        name,
        "Images"
    )


    if not os.path.isdir(path):
        continue


    dicom = get_first_dicom(path)


    if dicom is None:
        continue


    ds = pydicom.dcmread(
        dicom,
        stop_before_pixels=True
    )


    studies.append({

        "folder": name,

        "date":
            getattr(ds,"StudyDate","unknown"),

        "description":
            getattr(ds,"StudyDescription",""),

        "series":
            getattr(ds,"SeriesDescription",""),

        "path": path

    })



studies.sort(
    key=lambda x: x["date"]
)



print()
print("Available studies")
print("=" * 60)


for i, s in enumerate(studies):

    print()

    print(
        i,
        s["date"]
    )

    print(
        "Folder:",
        s["folder"]
    )

    print(
        "Study:",
        s["description"]
    )

    print(
        "Series:",
        s["series"]
    )



print()


old_id = int(
    input("Old study number: ")
)


new_id = int(
    input("New study number: ")
)



old_study = studies[old_id]
new_study = studies[new_id]



print()

print(
    "Comparing:",
    old_study["date"],
    "→",
    new_study["date"]
)



from models.volume import load_volume
from models.preprocess import preprocess
from models.registration import register
from models.compare import compare



print()
print("Loading old CT...")


old_volume = load_volume(
    old_study["path"]
)



print("Loading new CT...")


new_volume = load_volume(
    new_study["path"]
)



print("Preprocessing...")


old_volume = preprocess(
    old_volume
)


new_volume = preprocess(
    new_volume
)



print("Registering...")


old_volume = register(
    old_volume,
    new_volume
)



print(
    "Registered:",
    old_volume.shape
)



print("Comparing...")


result = compare(
    old_volume,
    new_volume
)



print()

print(result)

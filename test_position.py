import pydicom

from models.volume import load_series


folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

series_uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"


files = load_series(
    folder,
    series_uid
)


print("Total slices:", len(files))


for i in [0, 100, 221, 300, 386]:

    path = files[i]

    ds = pydicom.dcmread(
        path,
        stop_before_pixels=True
    )

    print()
    print("--------------------")
    print("Slice:", i)
    print("Instance:", getattr(ds, "InstanceNumber", "NA"))

    if hasattr(ds, "ImagePositionPatient"):
        print(
            "Position:",
            ds.ImagePositionPatient
        )

    if hasattr(ds, "SliceLocation"):
        print(
            "Location:",
            ds.SliceLocation
        )

    if hasattr(ds, "PatientPosition"):
        print(
            "Patient position:",
            ds.PatientPosition
        )

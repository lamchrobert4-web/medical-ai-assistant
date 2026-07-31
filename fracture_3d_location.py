import os
import json
import numpy as np
import pydicom

from models.volume import load_series


# ===============================
# DICOM SERIES
# ===============================

folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

series_uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"


files = load_series(
    folder,
    series_uid
)


# ===============================
# FRACTURE SLICE
# ===============================

slice_number = 221


ds = pydicom.dcmread(
    files[slice_number]
)


pixels = ds.pixel_array.astype(
    np.float32
)


slope = float(
    getattr(ds,"RescaleSlope",1)
)

intercept = float(
    getattr(ds,"RescaleIntercept",0)
)


hu = (
    pixels*slope
    +
    intercept
)


# ===============================
# FIND CANDIDATE POINTS
# ===============================

bone = hu > 300


prev_ds = pydicom.dcmread(
    files[slice_number-1]
)

next_ds = pydicom.dcmread(
    files[slice_number+1]
)


prev_hu = (
    prev_ds.pixel_array
    *
    float(getattr(prev_ds,"RescaleSlope",1))
    +
    float(getattr(prev_ds,"RescaleIntercept",0))
)


next_hu = (
    next_ds.pixel_array
    *
    float(getattr(next_ds,"RescaleSlope",1))
    +
    float(getattr(next_ds,"RescaleIntercept",0))
)


gap = (
    (prev_hu > 300)
    &
    (next_hu > 300)
    &
    (~bone)
)


points = np.argwhere(
    gap
)


# ===============================
# DICOM COORDINATES
# ===============================

origin = np.array(
    ds.ImagePositionPatient,
    dtype=float
)


spacing = np.array(
    ds.PixelSpacing,
    dtype=float
)



locations=[]


for row,col in points:


    x = (
        origin[0]
        +
        col * spacing[1]
    )


    y = (
        origin[1]
        +
        row * spacing[0]
    )


    z = origin[2]


    locations.append(
        [
            round(float(x),2),
            round(float(y),2),
            round(float(z),2)
        ]
    )



# ===============================
# REPORT
# ===============================


report = {

    "slice":
        slice_number,

    "candidate_points":
        len(locations),

    "patient_coordinates_mm":
        locations[:20]

}


os.makedirs(
    "results",
    exist_ok=True
)


with open(
    "results/fracture_3d_location.json",
    "w"
) as f:

    json.dump(
        report,
        f,
        indent=4
    )


print()
print("3D Fracture Location")
print("--------------------")

print(
    "Slice:",
    slice_number
)

print(
    "Points:",
    len(locations)
)

print()

for p in locations[:10]:

    print(
        "X:",
        p[0],
        " Y:",
        p[1],
        " Z:",
        p[2]
    )


print()
print(
    "Saved:"
)

print(
    "results/fracture_3d_location.json"
)

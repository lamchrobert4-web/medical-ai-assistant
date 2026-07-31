import os
import numpy as np
import matplotlib.pyplot as plt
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
# TARGET SLICE
# ===============================

slice_number = 221


ds = pydicom.dcmread(
    files[slice_number]
)


pixels = ds.pixel_array.astype(
    np.float32
)


# HU conversion

slope = float(
    getattr(ds, "RescaleSlope", 1)
)

intercept = float(
    getattr(ds, "RescaleIntercept", 0)
)


hu = (
    pixels * slope
    +
    intercept
)


# ===============================
# BONE WINDOW
# ===============================

level = 500
width = 2000


low = level - width/2
high = level + width/2


window = np.clip(
    hu,
    low,
    high
)


window = (
    window - low
) / (
    high-low
)



# ===============================
# FRACTURE DETECTION
# ===============================

bone = hu > 300


# cortical gap approximation

previous = np.zeros_like(
    bone
)

following = np.zeros_like(
    bone
)


if slice_number > 0:
    prev_ds = pydicom.dcmread(
        files[slice_number-1]
    )

    previous = (
        prev_ds.pixel_array
        *
        float(getattr(prev_ds,"RescaleSlope",1))
        +
        float(getattr(prev_ds,"RescaleIntercept",0))
    ) > 300



if slice_number < len(files)-1:

    next_ds = pydicom.dcmread(
        files[slice_number+1]
    )

    following = (
        next_ds.pixel_array
        *
        float(getattr(next_ds,"RescaleSlope",1))
        +
        float(getattr(next_ds,"RescaleIntercept",0))
    ) > 300



gap = (
    previous
    &
    following
    &
    (~bone)
)


points = np.argwhere(
    gap
)



# ===============================
# DISPLAY
# ===============================


plt.figure(
    figsize=(8,8)
)


plt.imshow(
    window,
    cmap="gray"
)


if len(points):

    plt.scatter(
        points[:,1],
        points[:,0],
        s=8,
        c="red",
        label=f"{len(points)} candidates"
    )


plt.title(
    f"CT Clavicle - Slice {slice_number}\n"
    f"Possible cortical disruption"
)


plt.axis(
    "off"
)


plt.legend()


os.makedirs(
    "results",
    exist_ok=True
)


output = (
    f"results/"
    f"fracture_overlay_slice_{slice_number}.png"
)


plt.savefig(
    output,
    dpi=200,
    bbox_inches="tight"
)


plt.close()


print("Saved:")
print(output)

print()
print("Slice:")
print(slice_number)

print("Candidate points:")
print(len(points))

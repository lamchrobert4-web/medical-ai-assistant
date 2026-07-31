import os
import math
import numpy as np
import matplotlib.pyplot as plt
import pydicom

from models.volume import load_series


# ===============================
# DICOM SERIES
# ===============================

folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

series_uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"


print("Loading series...")
print()


files = load_series(
    folder,
    series_uid
)


# ===============================
# SLICES TO VIEW
# ===============================

start_slice = 216
end_slice = 226


images = []


for index in range(
    start_slice,
    end_slice + 1
):

    print(
        "Loading slice:",
        index
    )


    ds = pydicom.dcmread(
        files[index]
    )


    pixels = ds.pixel_array.astype(
        np.float32
    )


    # HU conversion

    slope = float(
        getattr(
            ds,
            "RescaleSlope",
            1
        )
    )

    intercept = float(
        getattr(
            ds,
            "RescaleIntercept",
            0
        )
    )


    hu = (
        pixels * slope
        +
        intercept
    )


    # ===============================
    # BONE WINDOW
    # ===============================

    window_level = 500
    window_width = 2000


    low = (
        window_level
        -
        window_width / 2
    )

    high = (
        window_level
        +
        window_width / 2
    )


    hu = np.clip(
        hu,
        low,
        high
    )


    hu = (
        hu - low
    ) / (
        high - low
    )


    images.append(
        (
            index,
            hu
        )
    )


# ===============================
# CREATE MONTAGE
# ===============================


cols = 5

rows = math.ceil(
    len(images)
    /
    cols
)


plt.figure(
    figsize=(
        15,
        rows * 3
    )
)



for number, (slice_no, image) in enumerate(images):


    ax = plt.subplot(
        rows,
        cols,
        number + 1
    )


    ax.imshow(
        image,
        cmap="gray"
    )


    ax.set_title(
        f"Slice {slice_no}"
    )


    ax.axis(
        "off"
    )


plt.tight_layout()


# ===============================
# SAVE
# ===============================


output = (
    "results/"
    "fracture_bone_window.png"
)


os.makedirs(
    "results",
    exist_ok=True
)


plt.savefig(
    output,
    dpi=200,
    bbox_inches="tight"
)


plt.close()



print()
print("==============================")
print("Saved:")
print(output)
print("==============================")

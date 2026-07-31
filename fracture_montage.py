import os
import math
import numpy as np
import matplotlib.pyplot as plt
import pydicom

from models.volume import load_series


folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

series_uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"


results_dir = "results"

os.makedirs(results_dir, exist_ok=True)


# Load DICOM files
files = load_series(
    folder,
    series_uid
)


# Load slices around suspicious area
target = 221
radius = 5


selected = range(
    target-radius,
    target+radius+1
)


images = []


for i in selected:

    ds = pydicom.dcmread(
        files[i]
    )

    img = ds.pixel_array.astype(
        np.float32
    )

    # CT window
    img = np.clip(
        img,
        -500,
        1500
    )

    images.append(
        (i,img)
    )



# Create montage

cols = 4
rows = math.ceil(
    len(images)/cols
)


plt.figure(
    figsize=(12, rows*3)
)


for n,(index,img) in enumerate(images):

    ax = plt.subplot(
        rows,
        cols,
        n+1
    )

    ax.imshow(
        img,
        cmap="gray"
    )

    ax.set_title(
        f"Slice {index}"
    )

    ax.axis(
        "off"
    )


plt.tight_layout()


output = os.path.join(
    results_dir,
    "fracture_montage.png"
)


plt.savefig(
    output,
    dpi=150
)


plt.close()


print("Saved:")
print(output)

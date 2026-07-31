from models.volume import load_volume
from models.fracture import analyse

import numpy as np
from PIL import Image, ImageDraw


folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"


# Load CT
volume = load_volume(folder, uid)

# HU conversion
hu = volume - 1024


# Run analysis
result = analyse(hu)


slice_number = result["suspicious_slice"]

points = result["coordinates"]


print()
print("Creating marked image")
print("---------------------")
print("Slice:", slice_number)
print("Points:", len(points))


# Get slice

image = hu[slice_number]


# Convert to display image

img = np.clip(
    (image + 1000) / 2000 * 255,
    0,
    255
)

img = img.astype(np.uint8)


# Convert grayscale to RGB

rgb = Image.fromarray(img).convert("RGB")


draw = ImageDraw.Draw(rgb)


# Draw red markers

for y, x in points:

    r = 4

    draw.ellipse(
        (
            x-r,
            y-r,
            x+r,
            y+r
        ),
        outline="red",
        width=2
    )


rgb.save(
    "fracture_candidate.png"
)


print()
print("Saved:")
print("fracture_candidate.png")

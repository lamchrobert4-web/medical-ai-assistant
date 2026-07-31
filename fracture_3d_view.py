import os
import numpy as np
import plotly.graph_objects as go
import pydicom

from models.volume import load_series


folder = "/home/rob/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED/5/Images"

series_uid = "1.2.840.113619.2.416.283253592278327218210915085863530477591"


print("Loading DICOM series...")

files = load_series(
    folder,
    series_uid
)


volume = []


for f in files:

    ds = pydicom.dcmread(f)

    img = ds.pixel_array.astype(
        np.float32
    )

    slope = float(
        getattr(ds, "RescaleSlope", 1)
    )

    intercept = float(
        getattr(ds, "RescaleIntercept", 0)
    )

    hu = (
        img * slope
        +
        intercept
    )

    volume.append(hu)



volume = np.array(volume)


print()
print("Volume shape:")
print(volume.shape)



# Bone threshold

bone = volume > 300


z, y, x = np.where(bone)


# reduce points so browser is fast

x = x[::25]
y = y[::25]
z = z[::25]


print()
print("Bone points:")
print(len(x))



# Fracture slice

fracture_slice = 221


fracture = bone[fracture_slice]


fy, fx = np.where(fracture)



fz = np.full_like(
    fx,
    fracture_slice
)



fig = go.Figure()



fig.add_trace(
    go.Scatter3d(
        x=x,
        y=y,
        z=z,
        mode="markers",
        marker=dict(
            size=1,
            color="gray"
        ),
        name="Bone"
    )
)



fig.add_trace(
    go.Scatter3d(
        x=fx,
        y=fy,
        z=fz,
        mode="markers",
        marker=dict(
            size=4,
            color="red"
        ),
        name="Slice 221"
    )
)



fig.update_layout(
    title="CT Clavicle 3D View",
    width=1000,
    height=800
)



os.makedirs(
    "results",
    exist_ok=True
)


output = "results/fracture_3d_view.html"


fig.write_html(
    output
)


print()
print("Saved:")
print(output)

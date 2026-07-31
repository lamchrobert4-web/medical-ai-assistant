import os
import numpy as np

from PIL import Image, ImageDraw


OUTPUT_DIR = "results"

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)



def normalise_image(slice_data):

    """
    Convert CT slice to 8-bit image
    """

    img = slice_data.copy()

    img = img - img.min()

    if img.max() != 0:
        img = (
            img / img.max()
        ) * 255

    return img.astype(
        np.uint8
    )





def save_fracture_preview(
        volume,
        slice_number,
        coords
):

    """
    Save suspicious CT slice with fracture points marked
    """

    slice_data = volume[
        slice_number
    ]


    img = normalise_image(
        slice_data
    )


    image = Image.fromarray(
        img
    ).convert(
        "RGB"
    )


    draw = ImageDraw.Draw(
        image
    )


    for y,x in coords:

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


    filename = (
        f"fracture_slice_{slice_number}.png"
    )


    path = os.path.join(
        OUTPUT_DIR,
        filename
    )


    image.save(
        path
    )


    return path





def analyse(volume):

    print()

    print(
        "Running fracture analysis..."
    )

    print(
        "----------------------------"
    )


    #
    # Bone detection
    #

    bone = volume > 300


    bone_voxels = int(
        np.sum(bone)
    )


    print(
        "Bone voxels:",
        bone_voxels
    )



    #
    # Cortical gap search
    #

    total_gaps = 0

    candidates = []


    for z in range(
        1,
        volume.shape[0]-1
    ):


        previous = bone[z-1]

        current = bone[z]

        following = bone[z+1]


        gap = np.logical_and(
            previous,
            following
        )


        gap = np.logical_and(
            gap,
            np.logical_not(current)
        )


        points = np.argwhere(
            gap
        )


        score = len(points)


        total_gaps += score


        if score > 0:

            candidates.append(
                (
                    score,
                    z,
                    points
                )
            )



    print(
        "Possible gaps:",
        total_gaps
    )



    #
    # Find strongest slice
    #

    if candidates:


        candidates.sort(
            reverse=True,
            key=lambda x:x[0]
        )


        slice_score, suspicious_slice, coords = candidates[0]


    else:


        slice_score = 0

        suspicious_slice = None

        coords = []



    #
    # Confidence
    #

    confidence = min(
        slice_score / 200,
        0.95
    )



    if slice_score > 50:

        finding = (
            "Possible cortical disruption detected"
        )

    else:

        finding = (
            "No obvious fracture pattern detected"
        )



    #
    # Save preview
    #

    preview = None


    if suspicious_slice is not None:

        preview = save_fracture_preview(
            volume,
            suspicious_slice,
            coords
        )



    result = {

        "finding":
            finding,


        "confidence":
            round(
                float(confidence),
                2
            ),


        "bone_voxels":
            bone_voxels,


        "gap_points":
            int(total_gaps),


        "suspicious_slice":
            suspicious_slice,


        "slice_score":
            int(slice_score),


        "candidate_points":
            len(coords),


        "preview":
            preview

    }


    return result

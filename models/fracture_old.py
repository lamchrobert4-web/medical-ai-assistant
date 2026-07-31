import os
import json
import numpy as np


OUTPUT_DIR = "results"

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)



def patient_coordinate(
        ds,
        pixel_y,
        pixel_x
):

    """
    Convert pixel location to DICOM patient coordinates
    """

    ipp = np.array(
        ds.ImagePositionPatient,
        dtype=float
    )

    spacing = np.array(
        ds.PixelSpacing,
        dtype=float
    )


    x = (
        ipp[0]
        +
        pixel_x * spacing[1]
    )


    y = (
        ipp[1]
        +
        pixel_y * spacing[0]
    )


    z = ipp[2]


    return [
        round(float(x),2),
        round(float(y),2),
        round(float(z),2)
    ]





def analyse(volume):


    print()

    print(
        "Running fracture analysis v2..."
    )

    print(
        "----------------------------"
    )


    bone = volume > 300


    bone_voxels = int(
        bone.sum()
    )


    slice_results=[]



    for z in range(
        1,
        volume.shape[0]-1
    ):


        previous = bone[z-1]

        current = bone[z]

        following = bone[z+1]


        gap = (
            previous
            &
            following
            &
            (~current)
        )


        points = np.argwhere(
            gap
        )


        score = len(points)


        if score > 0:

            slice_results.append(
                {
                    "slice":z,
                    "score":int(score),
                    "points":len(points)
                }
            )



    slice_results.sort(
        key=lambda x:x["score"],
        reverse=True
    )


    if slice_results:

        strongest = slice_results[0]

    else:

        strongest = {
            "slice":None,
            "score":0
        }



    confidence = min(
        strongest["score"]/200,
        0.95
    )



    report = {

        "model":
            "fracture_v2",


        "finding":
            "Possible cortical disruption detected",


        "confidence":
            round(
                float(confidence),
                2
            ),


        "bone_voxels":
            bone_voxels,


        "peak_slice":
            strongest["slice"],


        "peak_score":
            strongest["score"],


        "top_slices":
            slice_results[:10]

    }



    with open(
        "results/fracture_report.json",
        "w"
    ) as f:

        json.dump(
            report,
            f,
            indent=4
        )



    return report

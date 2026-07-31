import numpy as np


MODEL_NAME = "fracture"
MODEL_VERSION = "0.5"



def analyse(study_data):


    volume = study_data.get(
        "volume"
    )


    metadata = study_data.get(
        "metadata",
        {}
    )


    if volume is None:

        return {
            "status":"error",
            "message":"No volume supplied"
        }



    slices, height, width = volume.shape



    bone_mask = (
        volume > 0.4
    )


    bone_percentage = float(
        bone_mask.mean()
    )


    slice_score = np.mean(
        bone_mask,
        axis=(1,2)
    )


    changes = np.abs(
        np.diff(slice_score)
    )


    changes[:10] = 0
    changes[-10:] = 0


    suspicious_slice = int(
        np.argmax(
            changes
        )
    )


    maximum_change = float(
        changes[suspicious_slice]
    )


    confidence = min(
        maximum_change * 10,
        1.0
    )



    if confidence > 0.5:

        finding = (
            "Possible cortical "
            "disruption detected."
        )

    else:

        finding = (
            "No obvious fracture "
            "pattern detected."
        )



    return {

        "status":"completed",

        "model":MODEL_NAME,

        "version":MODEL_VERSION,

        "study":
            study_data.get("study"),


        "modality":
            metadata.get("modality"),


        "body":
            metadata.get("body"),


        "description":
            metadata.get("description"),


        "volume_shape":
            list(volume.shape),


        "number_of_slices":
            slices,


        "image_size":
            f"{height} x {width}",


        "bone_percentage":
            bone_percentage,


        "suspicious_slice":
            suspicious_slice,


        "maximum_slice_change":
            maximum_change,


        "confidence":
            round(
                confidence,
                3
            ),


        "finding":
            finding
    }

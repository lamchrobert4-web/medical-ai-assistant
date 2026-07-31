import numpy as np


MODEL_NAME = "scapula"
MODEL_VERSION = "0.1"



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
            "status": "error",
            "model": MODEL_NAME,
            "message": "No CT volume supplied"
        }



    slices, height, width = volume.shape


    bone = volume > 0.4


    bone_percentage = float(
        bone.mean()
    )


    scores = []


    for i in range(
        20,
        slices - 20
    ):

        change = np.abs(
            bone[i].astype(np.float32)
            -
            bone[i-1].astype(np.float32)
        )


        score = float(
            change.mean()
        )


        scores.append(
            (
                score,
                i
            )
        )


    scores.sort(
        reverse=True
    )


    suspicious = []


    for score, index in scores[:5]:

        suspicious.append({

            "slice": int(index),

            "score": round(
                score,
                4
            )

        })



    confidence = min(
        suspicious[0]["score"] * 5,
        1.0
    )



    return {

        "status": "completed",

        "model": MODEL_NAME,

        "version": MODEL_VERSION,

        "body":
            metadata.get("body"),

        "description":
            metadata.get("description"),

        "volume_shape":
            list(volume.shape),

        "bone_percentage":
            bone_percentage,

        "suspicious_slices":
            suspicious,

        "confidence":
            round(
                confidence,
                3
            ),

        "finding":
            "Scapula screening completed."

    }

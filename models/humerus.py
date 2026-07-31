import numpy as np


MODEL_NAME = "humerus"
MODEL_VERSION = "0.1"


def analyse(study_data):

    volume = study_data.get("volume")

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


    if not isinstance(volume, np.ndarray):

        return {
            "status": "error",
            "model": MODEL_NAME,
            "message": "Volume is not NumPy array"
        }



    #
    # Simple bone detection
    #

    bone = volume > 0.60


    bone_percentage = float(
        bone.mean()
    )



    #
    # Slice change analysis
    #

    scores = []


    for i in range(1, volume.shape[0]):

        diff = np.abs(
            volume[i] -
            volume[i-1]
        )

        scores.append(
            float(diff.mean())
        )


    scores = np.array(
        scores
    )


    if len(scores):

        top = np.argsort(
            scores
        )[-5:][::-1]

    else:

        top = []



    suspicious = []


    for index in top:

        suspicious.append({

            "slice":
                int(index + 1),

            "score":
                round(
                    float(scores[index]),
                    4
                )

        })



    confidence = float(
        min(
            scores.max() * 40
            if len(scores)
            else 0,
            0.99
        )
    )


    if confidence > 0.25:

        finding = (
            "Possible humeral cortical disruption detected."
        )

    else:

        finding = (
            "No obvious humerus fracture pattern detected."
        )



    return {

        "status":
            "completed",

        "model":
            MODEL_NAME,

        "version":
            MODEL_VERSION,

        "body":
            metadata.get(
                "body"
            ),

        "description":
            metadata.get(
                "description"
            ),

        "volume_shape":
            list(
                volume.shape
            ),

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
            finding

    }

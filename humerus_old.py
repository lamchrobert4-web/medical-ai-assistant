import numpy as np

MODEL_NAME = "humerus"
MODEL_VERSION = "0.2"


def analyse(study_data):

    volume = study_data.get("volume")
    metadata = study_data.get("metadata", {})

    if volume is None:

        return {

            "status": "error",

            "model": MODEL_NAME,

            "message": "No CT volume supplied."

        }

    if not isinstance(volume, np.ndarray):

        return {

            "status": "error",

            "model": MODEL_NAME,

            "message": "Volume is not a NumPy array."

        }

    #
    # Bone mask
    #

    bone = volume > 0.60

    bone_percentage = float(
        bone.mean()
    )

    #
    # Slice-to-slice screening
    #

    scores = []

    for i in range(1, volume.shape[0]):

        current = volume[i]

        previous = volume[i - 1]

        #
        # Ignore slices with almost no bone
        #

        if (current > 0.60).mean() < 0.02:

            scores.append(0.0)

            continue

        diff = np.abs(
            current -
            previous
        )

        score = float(
            diff.mean()
        )

        scores.append(score)

    scores = np.array(scores)

    suspicious = np.argsort(
        scores
    )[-5:][::-1]

    suspicious_slices = []

    for idx in suspicious:

        suspicious_slices.append({

            "slice":
                int(idx + 1),

            "score":
                round(
                    float(scores[idx]),
                    4
                )

        })

    maximum_change = float(
        scores.max()
    )

    confidence = float(

        min(

            maximum_change * 20,

            0.99

        )

    )

    if confidence > 0.25:

        finding = (

            "Possible proximal humerus fracture detected for review."

        )

    else:

        finding = (

            "No obvious humeral fracture pattern detected."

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

        "maximum_slice_change":
            maximum_change,

        "suspicious_slices":
            suspicious_slices,

        "confidence":
            round(
                confidence,
                3
            ),

        "finding":
            finding

    }

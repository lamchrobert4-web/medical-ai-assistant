import numpy as np


MODEL_NAME = "ribs"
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



    #
    # Bone probability
    # Normalized CT:
    # bone is usually >0.4
    #

    bone = volume > 0.4



    bone_percentage = float(
        bone.mean()
    )



    #
    # Ignore first/last slices
    #

    valid_start = 20
    valid_end = slices - 20



    scores = []



    for i in range(
        valid_start,
        valid_end
    ):

        current = bone[i]


        previous = bone[i-1]


        difference = np.abs(
            current.astype(np.float32)
            -
            previous.astype(np.float32)
        )


        score = float(
            difference.mean()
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
                float(score),
                4
            )

        })



    maximum = suspicious[0]["score"]



    confidence = min(
        maximum * 5,
        1.0
    )



    if confidence > 0.5:

        finding = (
            "Possible rib cortical "
            "abnormality detected."
        )

    else:

        finding = (
            "No obvious rib fracture "
            "pattern detected."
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
            finding

    }

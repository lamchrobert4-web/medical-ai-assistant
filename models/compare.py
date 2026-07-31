import numpy as np


MODEL_NAME = "compare"
MODEL_VERSION = "0.2"


def resize_volume(volume, step=4):

    return volume[
        ::step,
        ::step,
        ::step
    ]



def calculate_change(old_volume, new_volume):

    old = resize_volume(old_volume)
    new = resize_volume(new_volume)


    min_depth = min(
        old.shape[0],
        new.shape[0]
    )


    old = old[:min_depth]
    new = new[:min_depth]


    difference = np.abs(
        old - new
    )


    return {

        "comparison_shape":
            list(old.shape),

        "mean_change":
            round(
                float(difference.mean()),
                4
            ),

        "maximum_change":
            round(
                float(difference.max()),
                4
            )

    }



def classify(change):

    if change > 0.15:

        return "Significant structural change detected."

    elif change > 0.05:

        return "Moderate structural change detected."

    else:

        return "No major structural change detected."



def compare(old_volume, new_volume):

    result = calculate_change(
        old_volume,
        new_volume
    )


    result.update({

        "status":
            "completed",

        "model":
            MODEL_NAME,

        "version":
            MODEL_VERSION,

        "old_shape":
            list(old_volume.shape),

        "new_shape":
            list(new_volume.shape),

        "finding":
            classify(
                result["mean_change"]
            )

    })


    return result



def compare_regions(
    old_regions,
    new_regions
):

    results = {}


    for name in old_regions:


        if name not in new_regions:
            continue


        change = calculate_change(

            old_regions[name],

            new_regions[name]

        )


        change["finding"] = classify(
            change["mean_change"]
        )


        results[name] = change


    return {

        "status":
            "completed",

        "model":
            "bone_followup",

        "version":
            "0.1",

        "regions":
            results

    }

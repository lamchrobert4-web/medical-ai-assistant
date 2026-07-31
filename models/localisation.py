import numpy as np


MODEL_NAME = "shoulder_localisation"
MODEL_VERSION = "0.1"



def crop_shoulder(volume):

    """
    First shoulder region estimator.

    Input:
        normalized CT volume

    Output:
        regions for specialist models
    """


    slices, height, width = volume.shape



    # Remove empty scan ends

    start = int(
        slices * 0.10
    )

    end = int(
        slices * 0.90
    )



    shoulder = volume[
        start:end
    ]



    return {

        "shoulder": shoulder,

        "slice_offset": start,

        "original_shape":
            list(volume.shape)

    }



def crop_ribs(volume):

    """
    Approximate upper rib region.
    """

    slices = volume.shape[0]


    start = int(
        slices * 0.15
    )

    end = int(
        slices * 0.65
    )


    return volume[start:end]



def crop_scapula(volume):

    """
    Approximate scapula region.
    """

    slices = volume.shape[0]


    start = int(
        slices * 0.20
    )

    end = int(
        slices * 0.75
    )


    return volume[start:end]

def crop_humerus(volume):

    depth = volume.shape[0]

    start = int(depth * 0.35)

    end = int(depth * 0.90)

    return volume[start:end]

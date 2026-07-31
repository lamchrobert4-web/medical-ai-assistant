import numpy as np


def normalize(volume):

    volume = volume.astype(
        np.float32,
        copy=False
    )

    minimum = np.min(volume)

    maximum = np.max(volume)


    if maximum == minimum:

        return np.zeros_like(
            volume,
            dtype=np.float32
        )


    volume = (
        volume - minimum
    ) / (
        maximum - minimum
    )


    return volume.astype(
        np.float32,
        copy=False
    )



def preprocess(volume):

    volume = normalize(
        volume
    )

    return volume

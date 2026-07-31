import numpy as np


MODEL_NAME = "registration"
MODEL_VERSION = "0.2"


def centre_crop_or_pad(volume, target_shape):

    result = np.zeros(
        target_shape,
        dtype=np.float32
    )

    source_shape = volume.shape


    src_z, src_y, src_x = source_shape
    dst_z, dst_y, dst_x = target_shape


    # source start
    sz = max(
        (src_z - dst_z) // 2,
        0
    )

    sy = max(
        (src_y - dst_y) // 2,
        0
    )

    sx = max(
        (src_x - dst_x) // 2,
        0
    )


    # destination start
    dz = max(
        (dst_z - src_z) // 2,
        0
    )

    dy = max(
        (dst_y - src_y) // 2,
        0
    )

    dx = max(
        (dst_x - src_x) // 2,
        0
    )


    z = min(
        src_z,
        dst_z
    )

    y = min(
        src_y,
        dst_y
    )

    x = min(
        src_x,
        dst_x
    )


    result[
        dz:dz+z,
        dy:dy+y,
        dx:dx+x
    ] = volume[
        sz:sz+z,
        sy:sy+y,
        sx:sx+x
    ]


    return result



def register(
    old_volume,
    new_volume
):

    aligned_old = centre_crop_or_pad(
        old_volume,
        new_volume.shape
    )


    return aligned_old



def analyse(data):

    old_volume = data["old_volume"]

    new_volume = data["new_volume"]


    aligned = register(
        old_volume,
        new_volume
    )


    return {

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

        "aligned_shape":
            list(aligned.shape)

    }

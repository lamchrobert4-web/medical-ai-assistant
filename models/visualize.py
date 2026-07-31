import os
import numpy as np
import matplotlib.pyplot as plt


def save_slice(volume, index, filename, title=""):

    os.makedirs(
        os.path.dirname(filename),
        exist_ok=True
    )

    plt.figure(figsize=(6,6))

    plt.imshow(
        volume[index],
        cmap="gray"
    )

    plt.title(title)
    plt.axis("off")

    plt.savefig(
        filename,
        bbox_inches="tight"
    )

    plt.close()



def save_difference(old, new, output_dir):

    os.makedirs(
        output_dir,
        exist_ok=True
    )


    difference = np.abs(
        old - new
    )


    # find most changed slices

    scores = difference.mean(
        axis=(1,2)
    )


    indexes = np.argsort(
        scores
    )[-10:]


    images = []


    for i in indexes:

        i = int(i)

        save_slice(
            old,
            i,
            f"{output_dir}/slice_{i}_old.png",
            f"Old CT slice {i}"
        )


        save_slice(
            new,
            i,
            f"{output_dir}/slice_{i}_new.png",
            f"New CT slice {i}"
        )


        save_slice(
            difference,
            i,
            f"{output_dir}/slice_{i}_diff.png",
            f"Difference slice {i}"
        )


        images.append(i)


    return images

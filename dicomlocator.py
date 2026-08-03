import os


IGNORE = {
    "5",
    "unarchived",
    "UNARCHIVED"
}


def find_dicom_folder(root):

    found = []

    for name in sorted(os.listdir(root)):

        full = os.path.join(root, name)

        if not os.path.isdir(full):
            continue

        if name in IGNORE:
            continue

        found.append(full)

    return found

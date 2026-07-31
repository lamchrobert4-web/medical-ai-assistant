import os
from datetime import datetime

from models.dicom_metadata import read_study_metadata


def date_convert(value):

    if not value:
        return ""

    try:
        return datetime.strptime(
            value,
            "%Y%m%d"
        ).strftime("%Y-%m-%d")

    except Exception:
        return value



def scan_patient_folder(base_path):

    studies = []


    for name in sorted(os.listdir(base_path)):

        study_path = os.path.join(
            base_path,
            name,
            "Images"
        )


        if not os.path.isdir(study_path):
            continue


        print(
            "Reading:",
            study_path
        )


        try:

            metadata = read_study_metadata(
                study_path
            )


            metadata["study"]["date_iso"] = date_convert(
                metadata["study"]["date"]
            )


            studies.append(
                metadata
            )


        except Exception as e:

            print(
                "Failed:",
                study_path,
                e
            )


    studies.sort(
        key=lambda x:
            x["study"].get("date","")
    )


    return studies



def print_timeline(studies):

    if not studies:
        print(
            "No studies found"
        )
        return


    first = studies[0]


    print()
    print(
        "PATIENT TIMELINE"
    )
    print(
        "=" * 40
    )


    print(
        "Patient:",
        first["patient"]["name"]
    )

    print(
        "Patient ID:",
        first["patient"]["id"]
    )


    print()


    for study in studies:

        print(
            study["study"]["date_iso"]
        )

        print(
            " ",
            study["study"]["description"]
        )

        print(
            " ",
            study["series"]["description"]
        )

        print(
            " ",
            study["scanner"]["manufacturer"],
            study["scanner"]["model"]
        )

        print()



if __name__ == "__main__":


    path = (
        "/home/rob/Documents/"
        "NHS_Records_DPA_26_3578/"
        "ARCHUNZIPED"
    )


    studies = scan_patient_folder(
        path
    )


    print_timeline(
        studies
    )

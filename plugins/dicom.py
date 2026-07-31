import os
import json
from collections import defaultdict
import pydicom
import warnings
from plugins.dicom_lib.study import (
    show_study,
    list_studies
)

warnings.filterwarnings(
    "ignore",
    message="Invalid value for VR UI"
)

import pydicom


COMMAND = "dicom"
DESCRIPTION = "Read DICOM study information"
VERSION = "1.0"
INDEX_FILE = "data/dicom_index.json"





def save_index(index):

    os.makedirs("data", exist_ok=True)

    with open(INDEX_FILE, "w") as f:
        json.dump(
            index,
            f,
            indent=4
        )

    print("DICOM index saved:", INDEX_FILE)


def load_index():

    if not os.path.exists(INDEX_FILE):
        print("No DICOM index found.")
        return []

    with open(INDEX_FILE) as f:
        return json.load(f)


def run(args=None):

    if not args:
        help()
        return

    command = args[0]

    if command == "info":

        if len(args) < 2:
            print("Missing file")
            return

        show_info(args[1])


    elif command == "index":

        if len(args) < 2:
            print("Missing folder")
            return

        build_index(args[1])


    elif command == "summary":

        summary()


    elif command == "studies":

        list_studies()


    elif command == "study":

        if len(args) < 2:
            print("Missing study number")
            return

        show_study(args[1])


    elif command == "search":

        if len(args) < 2:
            print("Usage: dicom search <text>")
            print("Usage: dicom <text>")
            return

        search(" ".join(args[1:]))
        
        
    elif command == "series":

        if len(args) < 2:
            print("Missing study number")
            return

        series(args[1])


    else:

        print("Unknown DICOM command")


def show_info(filename):

    ds = pydicom.dcmread(
        filename,
        stop_before_pixels=True,
        force=True
    )

    print()
    print("DICOM Information")
    print("-" * 40)

    print("Patient:",
          getattr(ds, "PatientName", "unknown"))

    print("Date:",
          getattr(ds, "StudyDate", "unknown"))

    print("Modality:",
          getattr(ds, "Modality", "unknown"))

    print("Body:",
          getattr(ds, "BodyPartExamined", "unknown"))



def build_index(folder):

    print()
    print("INDEX PATH:", folder)
    print("EXISTS:", os.path.exists(folder))

    print()
    print("Building DICOM index...")
    print("-" * 40)

    studies = {}

    checked = 0
    dicom_count = 0


    for root, dirs, files in os.walk(folder):

        for file in files:
            checked += 1

            if file.upper() == "DICOMDIR":
                continue

            path = os.path.join(root, file)

            try:

                ds = pydicom.dcmread(
                    path,
                    stop_before_pixels=True,
                    force=True
                )

                dicom_count += 1

                date = getattr(
                    ds,
                    "StudyDate",
                    "unknown"
                )

                modality = getattr(
                    ds,
                    "Modality",
                    "unknown"
                )

                body = getattr(
                    ds,
                    "BodyPartExamined",
                    "unknown"
                )

                description = getattr(
                    ds,
                    "StudyDescription",
                    "unknown"
                )


                study_uid = getattr(
                ds,
                "StudyInstanceUID",
                None
                )

                if not study_uid:
                    continue

                key = study_uid


                if key not in studies:

                    studies[key] = {
                    "date": date,
                    "modality": modality,
                    "body": body,
                    "description": description,
                    "images": 0,
                    "path": root,
                    "series": {}
                    }

                studies[key]["images"] += 1

                series_uid = getattr(
                    ds,
                    "SeriesInstanceUID",
                    None
                )

                if series_uid:

                    if series_uid not in studies[key]["series"]:

                        studies[key]["series"][series_uid] = {
                            "number": getattr(
                                ds,
                                "SeriesNumber",
                                "unknown"
                            ),
                            "description": getattr(
                                ds,
                                "SeriesDescription",
                                "unknown"
                            ),
                            "images": 0
                        }

                    studies[key]["series"][series_uid]["images"] += 1


            except Exception:

                continue
 
    index = []


    for key, data in studies.items():

        date = data["date"]
        modality = data["modality"]
        body = data["body"]
        description = data["description"]


        index.append({

            "id": len(index) + 1,

            "date": date,

            "modality": modality,

            "body": body,

            "description": description,

            "images": data["images"],
            
            "path": data["path"],
            
            "series": list(data["series"].values())

        })


    save_index(index)


    print()
    print("Files checked:", checked)
    print("DICOM files:", dicom_count)
    print("Studies:", len(index))



def summary():

    index = load_index()

    if not index:
        return


    images = sum(
        x["images"]
        for x in index
    )


    print()
    print("DICOM Archive Summary")
    print("=" * 40)

    print("Studies:", len(index))
    print("Images :", images)



def studies():

    index = load_index()

    if not index:
        return


    print()
    print("DICOM Studies")
    print("-" * 70)

    print(
        f"{'ID':4} {'DATE':12} {'MOD':6} {'BODY':15} {'IMAGES':8}"
    )


    for s in index:

        print(
            f"{s['id']:4} "
            f"{s['date']:12} "
            f"{s['modality']:6} "
            f"{s['body']:15} "
            f"{s['images']:8}"
        )



def study(number):

    index = load_index()

    try:

        number = int(number)

    except:

        print("Invalid study number")
        return


    for s in index:

        if s["id"] == number:

            print()
            print("Study", number)
            print("=" * 40)

            print("Date:", s["date"])
            print("Modality:", s["modality"])
            print("Body:", s["body"])
            print("Description:",
                  s["description"])

            print("Images:",
                  s["images"])

            print("Path:",
                  s["path"])

            return


    print("Study not found")



def search(text):

    index = load_index()

    text = text.lower()


    print()
    print("Search results")
    print("-" * 40)


    for s in index:

        data = (
            s["description"]
            + " "
            + s["body"]
            + " "
            + s["modality"]
        ).lower()


        if text in data:

            print(
                s["id"],
                s["date"],
                s["modality"],
                s["body"],
                s["images"]
            )



def help():

    print(
"""
DICOM plugin

Use:

 dicom info <file>
 dicom index <folder>
 dicom summary
 dicom studies
 dicom study <number>
 dicom search <text>
"""
    )

def series(number):

    index = load_index()

    if not index:
        return

    try:
        study = index[int(number)-1]

    except:
        print("Study not found")
        return


    print()
    print("DICOM Series")
    print("=" * 40)

    print(
        "Study:",
        study["date"],
        study["description"]
    )

    print()

    print(
        f"{'NO':<5} {'DESCRIPTION':<35} IMAGES"
    )

    print("-" * 55)


    for s in study.get("series", {}).values():

        print(
            f"{s['number']:<5} "
            f"{s['description']:<35} "
            f"{s['images']}"
        )

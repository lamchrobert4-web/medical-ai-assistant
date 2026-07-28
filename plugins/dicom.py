import os
import json
import pydicom
from collections import defaultdict

COMMAND = "dicom"
DESCRIPTION = "Read DICOM study information"
VERSION = "1.0"


INDEX_FILE = "data/dicom_index.json"



def save_index(studies):

    os.makedirs("data", exist_ok=True)

    with open(INDEX_FILE, "w") as f:
        json.dump(
            studies,
            f,
            indent=4
        )

    print("DICOM index saved:", INDEX_FILE)


DEFAULT_NHS = os.path.expanduser(
    "~/Documents/NHS_Records_DPA_26_3578/ARCHUNZIPED")
    

def run(args=None):

    if not args:
        print("DICOM plugin")
        print("Use:")
        print(" dicom info <file>")
        print(" dicom scan <folder>")
        return

    if args[0] == "info":

        if len(args) < 2:
            print("Please give DICOM file.")
            return

        show_info(args[1])

    elif args[0] == "scan":

        if len(args) < 2:
            print("Please give folder.")
            return

        if args[1] == "nhs":
            scan_folder(DEFAULT_NHS)
        else:
            scan_folder(args[1])

    elif args[0] == "summary":

        if len(args) < 2:
            print("Please give folder.")
            return

        if args[1] == "nhs":
            scan_summary(DEFAULT_NHS)
        else:
            scan_summary(args[1])

def show_info(filename):

    if filename.lower().endswith((".exe", ".txt", ".html")):
        print("Not a DICOM image:", filename)
        return

    try:
        ds = pydicom.dcmread(
            filename,
            stop_before_pixels=True
        )

        print()
        print("DICOM Information")
        print("-" * 40)
        print("File:", filename)
        print("Study date:",
              getattr(ds, "StudyDate", "unknown"))
        print("Modality:",
              getattr(ds, "Modality", "unknown"))
        print("Body part:",
              getattr(ds, "BodyPartExamined", "unknown"))

    except Exception as e:
        print("Cannot read DICOM:", e)


def scan_folder(folder):

    count = 0

    print()
    print("Scanning DICOM files...")
    print("-" * 40)

    for root, dirs, files in os.walk(folder):

        for file in files:

            if file.lower().endswith((".exe", ".txt", ".html")):
                continue

            path = os.path.join(root, file)

            try:
                ds = pydicom.dcmread(
                    path,
                    stop_before_pixels=True,
                    force=True
                )

                count += 1


                print(
                    getattr(ds, "StudyDate", "unknown"),
                    getattr(ds, "Modality", ""),
                    getattr(ds, "BodyPartExamined", ""),
                    getattr(ds, "StudyDescription", "")
                )

            except Exception:
                continue

    print("-" * 40)
    print("DICOM files found:", count)

def scan_summary(folder):

    studies = defaultdict(int)

    checked = 0
    dicom_count = 0
    save_index(studies)
    print()
    print("DICOM Summary")
    print("=" * 40)

    for root, dirs, files in os.walk(folder):

        for file in files:

            checked += 1

            path = os.path.join(root, file)

            try:
                ds = pydicom.dcmread(
                    path,
                    stop_before_pixels=True,
                    force=True
                )

                dicom_count += 1

                date = getattr(ds, "StudyDate", "unknown")
                modality = getattr(ds, "Modality", "unknown")
                body = getattr(ds, "BodyPartExamined", "unknown")
                description = getattr(
                    ds,
                    "StudyDescription",
                    "unknown"
                )

                key = f"{date}|{modality}|{body}|{description}"

                studies[key] += 1

            except Exception:
                continue


    print("Files checked:", checked)
    print("DICOM files:", dicom_count)

    print()
    print("Studies")
    print("-" * 40)

    for study, number in studies.items():

        print("Date:", study[0])
        print("Modality:", study[1])
        print("Body:", study[2])
        print("Description:", study[3])
        print("Images:", number)
        print()

def save_index(studies):

    os.makedirs("data", exist_ok=True)

    with open("data/dicom_index.json", "w") as f:
        json.dump(
            studies,
            f,
            indent=4
        )

    print("DICOM index saved.")

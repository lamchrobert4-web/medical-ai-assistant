import os
import json
import pydicom

COMMAND = "dicom"
DESCRIPTION = "Read DICOM study information"
VERSION = "1.0"

INDEX_FILE = "data/dicom_index.json"


def save_index(index):

    os.makedirs("data", exist_ok=True)

    with open(INDEX_FILE, "w") as f:
        json.dump(index, f, indent=4)

    print("DICOM index saved:", INDEX_FILE)


def run(args=None):

    if not args:
        print("DICOM plugin")
        print("Use:")
        print(" dicom info <file>")
        print(" dicom index <folder>")
        print(" dicom summary")
        print(" dicom search <text>")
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

    elif command == "search":

        if len(args) < 2:
            print("Usage: dicom search <text>")
            return

        search(" ".join(args[1:]))

    else:
        print("Unknown DICOM command")


        

def show_info(filename):

    try:
        ds = pydicom.dcmread(
            filename,
            stop_before_pixels=True,
            force=True
        )

        print()
        print("DICOM Information")
        print("-" * 40)
        print("Patient:", getattr(ds, "PatientName", "unknown"))
        print("Date:", getattr(ds, "StudyDate", "unknown"))
        print("Modality:", getattr(ds, "Modality", "unknown"))
        print("Body:", getattr(ds, "BodyPartExamined", "unknown"))

    except Exception as e:
        print("Cannot read DICOM:")
        print(e)


def build_index(folder):

    folder = os.path.expanduser(folder)

    print("INDEX PATH:", repr(folder))
    print("EXISTS:", os.path.exists(folder))

    studies = {}

    print()
    print("Building DICOM index...")
    print("-" * 40)


    checked = 0
    dicom_files = 0


    for root, dirs, files in os.walk(folder):

        for filename in files:

            path = os.path.join(root, filename)

            checked += 1

            try:

                ds = pydicom.dcmread(
                    path,
                    stop_before_pixels=True,
                    force=True
                )

                dicom_files += 1


                key = (
                    str(getattr(ds, "StudyDate", "unknown")),
                    str(getattr(ds, "Modality", "unknown")),
                    str(getattr(ds, "BodyPartExamined", "unknown")),
                    str(getattr(ds, "StudyDescription", "unknown"))
                )


                if key not in studies:
                    studies[key] = 0

                studies[key] += 1


            except Exception:
                continue


    index = []


    for key, images in studies.items():

        index.append(
            {
                "date": key[0],
                "modality": key[1],
                "body": key[2],
                "description": key[3],
                "images": images
            }
        )


    print()
    print("Files checked:", checked)
    print("DICOM files:", dicom_files)
    print("Studies:", len(index))


    save_index(index)

def search(text):

    if not os.path.exists(INDEX_FILE):

        print("No DICOM index found.")
        return


    with open(INDEX_FILE) as f:

        index = json.load(f)


    text = text.lower()

    found = 0


    print()
    print("Search results")
    print("=" * 40)


    for study in index:

        data = " ".join([
            str(study.get("date", "")),
            str(study.get("modality", "")),
            str(study.get("body", "")),
            str(study.get("description", ""))
        ]).lower()


        if text in data:

            found += 1

            print(
                study["date"],
                "|",
                study["modality"],
                "|",
                study["body"],
                "|",
                study["images"],
                "images"
            )


    print()
    print("Found:", found, "studies")

def search(text):

    index = load_index()

    if not index:
        return

    text = text.lower()
    found = 0

    print()
    print("Search Results")
    print("-" * 40)

    for study in index:

        data = " ".join([
            str(study.get("date", "")),
            str(study.get("modality", "")),
            str(study.get("body", "")),
            str(study.get("description", ""))
        ]).lower()

        if text in data:

            found += 1

            print("Date:", study["date"])
            print("Modality:", study["modality"])
            print("Body:", study["body"])
            print("Description:", study["description"])
            print("Images:", study["images"])
            print()

    if found == 0:
        print("No matching studies found.")
    else:
        print(f"Found {found} matching studies.")





def summary():

    if not os.path.exists(INDEX_FILE):

        print("No DICOM index found.")
        print("Run: dicom index <folder>")
        return


    with open(INDEX_FILE) as f:

        index = json.load(f)


    print()
    print("DICOM Archive Summary")
    print("=" * 40)


    total_images = 0
    modalities = {}
    bodies = {}


    for study in index:

        images = study.get("images", 0)

        total_images += images


        modality = study.get(
            "modality",
            "unknown"
        )

        body = study.get(
            "body",
            "unknown"
        )


        modalities[modality] = (
            modalities.get(modality, 0) + 1
        )

        bodies[body] = (
            bodies.get(body, 0) + 1
        )


    print("Studies:", len(index))
    print("Images:", total_images)


    print()
    print("Modalities")
    print("-" * 20)

    for name, count in sorted(modalities.items()):

        print(
            f"{name}: {count}"
        )


    print()
    print("Body Regions")
    print("-" * 20)

    for name, count in sorted(bodies.items()):

        print(
            f"{name}: {count}"
        )


    print()
    print("Study List")
    print("-" * 40)


    for study in index:

        print(
            study["date"],
            "|",
            study["modality"],
            "|",
            study["body"],
            "|",
            study["images"],
            "images"
        )

import os
import pydicom

COMMAND = "dicom"
DESCRIPTION = "Read DICOM study information"
VERSION = "1.0"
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

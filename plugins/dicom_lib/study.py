import json
import os


INDEX_FILE = "data/dicom_index.json"


def load_index():

    if not os.path.exists(INDEX_FILE):

        print("No DICOM index found.")

        return []

    with open(INDEX_FILE) as f:

        return json.load(f)



def show_study(number):

    index = load_index()

    if not index:
        return


    try:
        number = int(number)

    except ValueError:

        print("Invalid study number")

        return



    for study in index:

        if study.get("id") == number:

            print()

            print("DICOM Study")
            print("=" * 40)

            print("ID:",
                  study.get("id", "?"))

            print("Date:",
                  study.get("date", "unknown"))

            print("Modality:",
                  study.get("modality", "unknown"))

            print("Body:",
                  study.get("body", "unknown"))

            print("Description:",
                  study.get("description", "unknown"))

            print("Images:",
                  study.get("images", 0))

            print()

            print("Path:")
            print(
                study.get(
                    "path",
                    "unknown"
                )
            )

            print()

            return



    print("Study not found")



def list_studies():

    index = load_index()

    if not index:
        return


    print()

    print("DICOM Studies")

    print("-" * 70)

    print(
        f"{'ID':4} "
        f"{'DATE':12} "
        f"{'MOD':6} "
        f"{'BODY':15} "
        f"{'IMAGES':8}"
    )


    print("-" * 70)


    for study in index:

        print(
            f"{study.get('id','?'):4} "
            f"{study.get('date',''):12} "
            f"{study.get('modality',''):6} "
            f"{study.get('body',''):15} "
            f"{study.get('images',0):8}"
        )

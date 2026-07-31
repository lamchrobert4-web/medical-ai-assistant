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

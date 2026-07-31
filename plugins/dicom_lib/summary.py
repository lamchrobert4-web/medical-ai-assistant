def summary():

    index = load_index()

    if not index:
        return

    total_images = 0

    modalities = {}
    bodies = {}

    first_date = None
    last_date = None

    largest = None
    smallest = None

    for study in index:

        images = study["images"]
        total_images += images

        modality = study["modality"]
        body = study["body"]
        date = study["date"]

        modalities[modality] = (
            modalities.get(modality, 0) + 1
        )

        bodies[body] = (
            bodies.get(body, 0) + 1
        )

        if first_date is None or date < first_date:
            first_date = date

        if last_date is None or date > last_date:
            last_date = date

        if largest is None or images > largest["images"]:
            largest = study

        if smallest is None or images < smallest["images"]:
            smallest = study

    print()
    print("DICOM Archive Summary")
    print("=" * 50)

    print(f"Studies : {len(index)}")
    print(f"Images  : {total_images}")

    print()
    print("Modalities")
    print("-" * 25)

    for name, count in sorted(modalities.items()):
        print(f"{name:8} {count}")

    print()
    print("Body Parts")
    print("-" * 25)

    for name, count in sorted(
        bodies.items(),
        key=lambda x: x[1],
        reverse=True
    ):
        print(f"{name:15} {count}")

    print()
    print("Date Range")
    print("-" * 25)
    print("First :", first_date)
    print("Last  :", last_date)

    print()
    print("Largest Study")
    print("-" * 25)
    print(largest["date"])
    print(largest["modality"])
    print(largest["body"])
    print(largest["description"])
    print("Images:", largest["images"])

    print()
    print("Smallest Study")
    print("-" * 25)
    print(smallest["date"])
    print(smallest["modality"])
    print(smallest["body"])
    print(smallest["description"])
    print("Images:", smallest["images"])

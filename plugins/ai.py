import requests

COMMAND = "ai"
DESCRIPTION = "Artificial Intelligence analysis"


def help():

    print()
    print("AI plugin")
    print()
    print("Use:")
    print(" ai status")
    print(" ai models")
    print(" ai analyse <study>")
    print(" ai segment <study>")
    print(" ai compare <study1> <study2>")
    print()


def run(args):

    if len(args) == 0:
        help()
        return

    command = args[0].lower()

    if command == "status":

        try:

            r = requests.get(
                "http://127.0.0.1:5000/status",
                timeout=5
            )

            data = r.json()

            print()
            print("AI Server")
            print("-" * 40)
            print("Status :", data["status"])
            print("Version:", data["version"])
            print()

            print("Models")

            for model in data["models"]:
                print(" -", model)

        except Exception as e:

            print("Unable to contact AI server")
            print(e)


    elif command == "models":

        try:

            r = requests.get(
                "http://127.0.0.1:5000/status",
                timeout=5
            )

            data = r.json()

            print()
            print("Models")

            for model in data["models"]:
                print(" -", model)

        except Exception as e:

            print("Unable to contact AI server")
            print(e)


    elif command == "analyse":

        if len(args) < 2:
            print("Missing study number")
            return

        import json

        study_id = int(args[1])

        try:

            with open(
                "data/dicom_index.json",
                "r"
            ) as f:
                studies = json.load(f)


            study = None

            for item in studies:

                if item["id"] == study_id:
                    study = item
                    break


            if study is None:
                print("Study not found:", study_id)
                return


            print()
            print("DICOM Study")
            print("-" * 40)
            print("ID          :", study["id"])
            print("Date        :", study["date"])
            print("Modality    :", study["modality"])
            print("Body        :", study["body"])
            print("Description :", study["description"])
            print("Images      :", study["images"])
            print()


            payload = {
                "study": study["id"],
                "date": study["date"],
                "modality": study["modality"],
                "body": study["body"],
                "description": study["description"],
                "images": study["images"],
                "path": study["path"]
            }


            print("Sending to AI server...")


            r = requests.post(
                "http://127.0.0.1:5000/analyse",
                json=payload,
                timeout=300
            )


            result = r.json()


            print()
            print("AI Result")
            print("-" * 40)

            for key, value in result.items():
                print(
                    f"{key}: {value}"
                )


        except Exception as e:

            print("AI analysis error:")
            print(e)



    elif command == "segment":

        if len(args) < 2:
            print("Missing study number")
            return

        print("Segmenting study", args[1])


    elif command == "compare":

        if len(args) < 3:
            print("Usage: ai compare <study1> <study2>")
            return

        print(
            "Comparing",
            args[1],
            "with",
            args[2]
        )


    else:

        print("Unknown AI command")

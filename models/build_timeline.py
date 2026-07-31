import json
from datetime import datetime


INDEX = "data/dicom_index.json"
NOTES = "data/patient_notes.json"
OUTPUT = "data/timeline.json"


def convert_date(d):

    return datetime.strptime(
        d,
        "%Y%m%d"
    ).strftime("%Y-%m-%d")



with open(INDEX) as f:
    studies = json.load(f)


with open(NOTES) as f:
    notes = json.load(f)



events = []


# Add medical history

for e in notes["events"]:

    events.append({

        "date": e["date"],

        "type": e["type"],

        "description": e["description"]

    })



# Add scans

for s in studies:

    events.append({

        "date":
            convert_date(s["date"]),

        "type":
            "imaging",

        "modality":
            s["modality"],

        "body":
            s["body"],

        "description":
            s["description"],

        "path":
            s["path"]

    })



events.sort(
    key=lambda x:x["date"]
)


timeline = {

    "patient_id":
        notes["patient_id"],

    "injury_regions":
        notes["injury_regions"],

    "events":
        events

}



with open(
    OUTPUT,
    "w"
) as f:

    json.dump(
        timeline,
        f,
        indent=4
    )


print(
    "Created:",
    OUTPUT
)

import json


INPUT = "data/timeline.json"
OUTPUT = "data/trauma_timeline.json"


KEYWORDS = [

    "CLAVICLE",
    "COLLARBONE",
    "RIB",
    "THORAX",
    "CHEST",
    "SHOULDER",
    "SCAPULA",
    "HUMERUS",
    "BRACHIAL",
    "NECK",
    "TRAUMA",
    "FRACTURE"

]


def is_relevant(event):

    text = " ".join([

        str(event.get("body","")),

        str(event.get("description",""))

    ]).upper()


    for word in KEYWORDS:

        if word in text:
            return True


    return False



with open(INPUT) as f:
    timeline = json.load(f)



filtered = []


# keep user trauma events

for event in timeline["events"]:

    if event["type"] != "imaging":

        filtered.append(event)

    elif is_relevant(event):

        event["trauma_related"] = True
        event["relevance"] = "HIGH"

        filtered.append(event)



result = {

    "patient_id":
        timeline["patient_id"],

    "injury_regions":
        timeline["injury_regions"],

    "events":
        filtered

}



with open(OUTPUT,"w") as f:

    json.dump(
        result,
        f,
        indent=4
    )


print(
    "Created:",
    OUTPUT
)

print(
    "Events:",
    len(filtered)
)

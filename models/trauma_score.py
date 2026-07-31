import json


INPUT = "data/timeline.json"
OUTPUT = "data/trauma_timeline.json"


SCORES = {

    # very important for your injury
    "CLAVICLE": 100,
    "COLLARBONE": 100,
    "RIB": 90,
    "SCAPULA": 90,
    "HUMERUS": 80,
    "BRACHIAL": 80,

    # shoulder/chest trauma
    "RIB": 100,
    "RIBS": 100,
    "CHEST WALL": 100,
    "THORAX": 80,
    "CHEST": 70,
    "SHOULDER": 70,
    "CHEST": 50,
    "NECK": 40,
    "CHEST WALL": 100,
    "PORTABLE CHEST": 80,
    "CHEST WALL": 100,
    "PORTABLE CHEST": 80,
    "THORACIC": 80,

    # fracture words
    "FRACTURE": 100,
    "RIGHT": 10,
    "RT": 10,

    # fracture words
    "FRACTURE": 100,
    "RIGHT": 10,
    "RT": 10,
    
    # injury words
    "PINNING": 100,
    "ORTHOPAEDIC": 90,
    "FIXATION": 100,
    "IMPLANT": 100,
    "ORIF": 100,


}



def calculate_score(event):

    text = " ".join([

        str(event.get("body","")),
        str(event.get("description",""))

    ]).upper()


    score = 0


    for key,value in SCORES.items():

        if key in text:
            score = max(
                score,
                value
            )


    return score



def category(score):

    if score >= 90:
        return "CRITICAL"

    if score >= 70:
        return "HIGH"

    if score >= 40:
        return "MEDIUM"

    return "LOW"



with open(INPUT) as f:
    timeline = json.load(f)



events = []


for event in timeline["events"]:

    # keep your manual history

    if event["type"] != "imaging":

        event["relevance"] = "CRITICAL"

        events.append(event)

        continue


    score = calculate_score(event)


    if score > 0:

        event["trauma_related"] = True

        event["trauma_score"] = score

        event["relevance"] = category(score)

        events.append(event)



events.sort(
    key=lambda x:x["date"]
)



result = {

    "patient_id":
        timeline["patient_id"],

    "injury_regions":
        timeline["injury_regions"],

    "events":
        events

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
    len(events)
)

